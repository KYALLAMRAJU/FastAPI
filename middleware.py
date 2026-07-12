"""
middleware.py — Custom middleware for this FastAPI application.

Implements:
  Gap #21 — RequestIDMiddleware  : generates a UUID per request, attaches to
                                   request.state.request_id and X-Request-ID header.
  Gap #16 — StructuredLoggingMiddleware : logs every request as a JSON line with
                                   method, path, status, duration, and request ID.
  setup_logging()                : configures the Python logging system to emit
                                   structured JSON lines instead of plain text.

Usage in main.py:
  from middleware import RequestIDMiddleware, StructuredLoggingMiddleware, setup_logging

  # Call once at startup:
  setup_logging(level=logging.DEBUG if settings.environment == "development" else logging.INFO)

  # Register middleware (order matters — last added = outermost = first to run):
  app.add_middleware(StructuredLoggingMiddleware)   # innermost → runs after RequestID
  app.add_middleware(RequestIDMiddleware)           # outermost → runs first, sets ID
"""

import json
import logging
import time
import uuid
from collections.abc import Callable

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

# ── Logger used by StructuredLoggingMiddleware ─────────────────────────────────
# Named "app.requests" so it can be configured independently of other loggers.
request_logger = logging.getLogger("app.requests")


# ─────────────────────────────────────────────────────────────────────────────
# JSON Formatter
# ─────────────────────────────────────────────────────────────────────────────

class _JsonFormatter(logging.Formatter):
    """
    Formats every log record as a single JSON line.

    Any extra fields passed via logger.info("msg", extra={...}) are merged
    into the top-level JSON object, making log lines easy to ingest into
    Datadog, Loki, CloudWatch, or any structured log aggregator.

    Example output:
        {"time": "2026-04-24 10:00:00,123", "level": "INFO", "logger": "app.requests",
         "message": "request", "request_id": "abc-123", "method": "GET",
         "path": "/api/users/", "status": 200, "duration_ms": 12.3, "client": "127.0.0.1"}
    """

    # Standard LogRecord attributes we do NOT want to repeat as extra fields
    _STDLIB_ATTRS = frozenset({
        "args", "created", "exc_info", "exc_text", "filename", "funcName",
        "levelname", "levelno", "lineno", "message", "module", "msecs", "msg",
        "name", "pathname", "process", "processName", "relativeCreated",
        "stack_info", "taskName", "thread", "threadName",
    })

    def format(self, record: logging.LogRecord) -> str:
        record.message = record.getMessage()
        entry: dict = {
            "time": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "logger": record.name,
            "message": record.message,
        }
        # Merge any extra={...} fields passed to the logger call
        for key, value in record.__dict__.items():
            if key not in self._STDLIB_ATTRS and not key.startswith("_"):
                entry[key] = value
        # Append exception info if present
        if record.exc_info:
            entry["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(entry, default=str)


# ─────────────────────────────────────────────────────────────────────────────
# setup_logging()
# ─────────────────────────────────────────────────────────────────────────────

def setup_logging(level: int = logging.INFO) -> None:
    """
    Configure the Python logging system to emit structured JSON to stdout.

    Call this ONCE at application startup (inside the lifespan startup block).

    • All loggers under the "app.*" namespace use the JSON formatter.
    • The root uvicorn logger keeps its default format to avoid double-formatting
      Uvicorn's own startup/shutdown messages.

    Args:
        level: Logging level for the "app" namespace.
               Pass logging.DEBUG in development, logging.INFO in production.
    """
    handler = logging.StreamHandler()
    handler.setFormatter(_JsonFormatter())

    # "app" is the parent of all our custom loggers (app.requests, app.auth, etc.)
    app_logger = logging.getLogger("app")
    app_logger.setLevel(level)
    # Remove any previously added handlers to avoid duplicate output on reload
    app_logger.handlers.clear()
    app_logger.addHandler(handler)
    app_logger.propagate = False   # don't bubble up to root logger


# ─────────────────────────────────────────────────────────────────────────────
# Gap #21 — Request ID Middleware
# ─────────────────────────────────────────────────────────────────────────────

class RequestIDMiddleware(BaseHTTPMiddleware):
    """
    Attach a unique UUID to every incoming request.

    • If the client sends an `X-Request-ID` header, that value is reused
      (useful when a load balancer or API gateway already stamps requests).
    • Otherwise a new UUID4 is generated.
    • The ID is stored on `request.state.request_id` for access inside
      endpoints, dependencies, and subsequent middleware.
    • The ID is echoed back in the `X-Request-ID` response header so clients
      and frontend developers can correlate requests with logs.

    Must be registered BEFORE StructuredLoggingMiddleware so the logger can
    read request.state.request_id (i.e. add this middleware AFTER logging in
    the add_middleware() call sequence, because last-added = outermost = first-run).
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Honour an existing ID from upstream (proxy / gateway) or create one
        request_id = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        request.state.request_id = request_id

        response: Response = await call_next(request)

        # Echo the ID back so clients can match their request to server logs
        response.headers["X-Request-ID"] = request_id
        return response


# ─────────────────────────────────────────────────────────────────────────────
# Gap #16 — Structured Logging Middleware
# ─────────────────────────────────────────────────────────────────────────────

class StructuredLoggingMiddleware(BaseHTTPMiddleware):
    """
    Log every HTTP request as a single structured JSON line.

    Fields logged per request:
      request_id  — UUID from RequestIDMiddleware (requires RequestIDMiddleware
                    to be registered as an outer middleware)
      method      — HTTP verb (GET, POST, …)
      path        — URL path (e.g. /api/users/)
      query       — query string, if any
      status      — HTTP response status code
      duration_ms — wall-clock time the endpoint took to respond (milliseconds)
      client      — client IP address

    Log level:
      INFO    for 1xx / 2xx / 3xx
      WARNING for 4xx
      ERROR   for 5xx
    """

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start = time.perf_counter()

        # request.state.request_id is set by RequestIDMiddleware which runs first
        request_id = getattr(request.state, "request_id", "-")

        response: Response = await call_next(request)

        duration_ms = round((time.perf_counter() - start) * 1000, 2)

        extra = {
            "request_id": request_id,
            "method": request.method,
            "path": str(request.url.path),
            "query": str(request.url.query) or None,
            "status": response.status_code,
            "duration_ms": duration_ms,
            "client": request.client.host if request.client else None,
        }

        if response.status_code >= 500:
            request_logger.error("request", extra=extra)
        elif response.status_code >= 400:
            request_logger.warning("request", extra=extra)
        else:
            request_logger.info("request", extra=extra)

        return response


