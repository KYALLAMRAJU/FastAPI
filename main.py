import logging
import math
from collections.abc import AsyncIterator
from contextlib import (
    asynccontextmanager,  # used to create an async context manager for the lifespan of the FastAPI application,
    # allowing us to set up and tear down resources (like database connections) when the app starts and stops.
)
from datetime import UTC, datetime
from typing import Annotated
from uuid import uuid4

import jwt
import sentry_sdk
import uvicorn

# ─── UI IMPORTS (for rendering HTML pages, templates and static files) ────────
from fastapi import Depends, FastAPI, Query, Request  # FastAPI app instance and Request object for template rendering
from fastapi.exception_handlers import (
    # these are the default exception handlers provided by fastapi for handling validation errors and http exceptions respectively
    http_exception_handler,
    request_validation_exception_handler,
)

# ─── API IMPORTS (for building JSON endpoints, error handling and status) ─────
from fastapi.exceptions import (
    RequestValidationError,  # catch validation errors like wrong type in URL params and return custom error messages
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from fastapi.responses import RedirectResponse  # manually return HTML response from endpoint
from fastapi.staticfiles import StaticFiles  # serve static files like css, images, js
from fastapi.templating import Jinja2Templates  # render Jinja2 HTML templates
from sentry_sdk.integrations.logging import LoggingIntegration
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from sqlalchemy import func, select, text
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import Session, selectinload
from starlette import status
from starlette.exceptions import HTTPException  # catch low-level starlette HTTP exceptions before fastapi handles them
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.responses import JSONResponse
from starlette.responses import JSONResponse as _JSONResponse

import models
from auth import get_current_user_ui, verify_access_token
from config import settings

# ─── MODELS & SCHEMAS IMPORTS (for defining data structures and response models) ─────
from database import Base, engine, get_db
from middleware import RequestIDMiddleware, StructuredLoggingMiddleware, setup_logging
from rate_limit import limiter
from routers import api_auth_router, ui_auth_router, users, wish

# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # ⚠️ reload=True spawns a subprocess — PyCharm debugger cannot attach to it → breakpoints won't hit
    # For debugging: set reload=False  → breakpoints work ✅
    # For development: set reload=True → auto-restart on file change ✅ (but no breakpoints)
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=False, log_level="debug")


# Base.metadata.create_all(bind=engine)  # create database tables based on the models defined in our application when the app is synchronous

# so we commented out the above line and added the new lifespan function below because Base.metadata.create_all(bind=engine) is a synchronous operation and it blocks the event loop which can cause performance issues
# in an asynchronous application like FastAPI. By using an async context manager for the lifespan of the application, we can perform the database setup (like creating tables) in an asynchronous manner without blocking
# the event loop, allowing our application to start up faster and handle requests more efficiently.

# what below function code does is   1. when the application starts, it creates the database tables by running Base.metadata.create_all in an asynchronous context using the engine connection.
# 2. when the application shuts down, it disposes of the database engine to clean up any resources and connections.
# This ensures that the database setup and teardown are handled properly without blocking the main event loop of the FastAPI application.

# in layman terms in plain english what it does is
# 1. when the app starts, it creates the database tables in a non-blocking way so the app can start up faster and handle requests without waiting for the database setup to finish.

# so once we use postgresql and alembic in production then no need of using BASE.metadata.create_all at all because alembic will handle the creation of tables based on the models and migrations defined in our application and it
# will also handle the database schema changes in a more controlled and efficient way compared to create_all which is a blunt tool that creates all tables at once without any version control or migration history.


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    # ── Startup ────────────────────────────────────────────────────────────────

    # Gap #16 — Structured JSON logging (must be first so all startup messages are captured)
    setup_logging(level=logging.DEBUG if settings.environment == "development" else logging.INFO)

    # Initialize Sentry error monitoring (Gap #17 — only runs if SENTRY_DSN is set in .env)
    # Sentry MUST be initialized here at startup so it can capture ALL unhandled exceptions from the very first request. Initializing inside an endpoint or
    # middleware would be too late — some errors would never get reported.
    if settings.sentry_dsn:
        sentry_sdk.init(
            dsn=settings.sentry_dsn,
            environment=settings.environment,  # "development" or "production"
            traces_sample_rate=1.0,  # capture 100% of transactions (reduce in high-traffic prod)
            send_default_pii=False,  # do NOT send personal data (emails, IPs) to Sentry
            enable_logs=True,  # Gap #16 bridge: send Python logging records to Sentry Logs tab
            # (requires sentry-sdk >= 2.x)
            integrations=[
                # LoggingIntegration: bridges standard Python logging → Sentry
                # event_level=ERROR  → logging.error() / logging.critical() create a Sentry ERROR event
                # level=WARNING      → logging.warning() and above are captured as breadcrumbs
                LoggingIntegration(
                    level=logging.WARNING,  # breadcrumb threshold (WARNING and above)
                    event_level=logging.ERROR,  # creates a full Sentry event (ERROR and above)
                ),
            ],
        )
        print(f"✅ Sentry initialized (environment={settings.environment})")
    else:
        print("⚠️  Sentry DSN not configured — error monitoring is disabled (set SENTRY_DSN in .env to enable)")

    # #startup
    # async with engine.begin() as conn:
    #     await conn.run_sync(Base.metadata.create_all)
    #     #create all is a synchronous operation that blocks the event loop, so we run it in an async context using the engine connection to avoid blocking and allow the app to start up faster.
    yield
    # shutdown
    await engine.dispose()


# here we are creating an object of the FastAPI class and assigning it to the variable app.This object will be used to define our API endpoints and handle incoming
# requests.
app = FastAPI(debug=True, lifespan=lifespan)  # debug=True → shows full tracebacks in error responses

# ── Gap #19 — Rate limiting (slowapi) ─────────────────────────────────────────
# Attach the shared limiter to app.state so slowapi middleware can find it.
# The actual per-endpoint limits are declared with @limiter.limit() in the routers.
app.state.limiter = limiter


# Custom error handler: when a rate limit is exceeded → 429 JSON response
@app.exception_handler(RateLimitExceeded)
async def rate_limit_exceeded_handler(request: Request, exc: RateLimitExceeded):
    return _JSONResponse(
        status_code=429,
        content={"detail": f"Rate limit exceeded. {exc.detail}. Please slow down and try again later."},
        headers={"Retry-After": "60"},
    )


# ── Middleware stack ───────────────────────────────────────────────────────────
# Starlette applies middleware in LIFO order (last added = outermost = first to run).
# Desired request-processing order:
#   CORSMiddleware → SlowAPIMiddleware → RequestIDMiddleware → StructuredLoggingMiddleware → app
#
# So we add them in REVERSE of that desired order:

# 1. Innermost — Structured Logging (runs after RequestID has already set the ID)
#    Gap #16: logs method, path, status, duration_ms, request_id as JSON
app.add_middleware(StructuredLoggingMiddleware)

# 2. Next — Request ID (attaches UUID to request.state + X-Request-ID header)
#    Gap #21: every log line and response carries a traceable ID
app.add_middleware(RequestIDMiddleware)

# 3. Next — Rate limiting (slowapi ASGI middleware)
#    Gap #19: per-IP limits enforced; actual limits set with @limiter.limit() in routers
app.add_middleware(SlowAPIMiddleware)

# 4. Outermost — CORS (must be outermost to handle OPTIONS preflight before everything else)
#    Gap #18: allows configured frontend origins to call this API from the browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,  # from CORS_ORIGINS in .env
    allow_credentials=True,  # allow cookies (needed for UI auth cookie)
    allow_methods=["*"],  # GET, POST, PUT, PATCH, DELETE, OPTIONS
    allow_headers=["*"],  # Authorization, Content-Type, X-Request-ID, …
    expose_headers=["X-Request-ID"],  # let browser JS read our request-ID header
)

print(f"[DEBUG] Allowed CORS origins at startup: {settings.cors_origins}")

# ── Custom OpenAPI schema — adds BOTH security schemes to Swagger UI ──────────
# This allows users to either:
#   1. Use the OAuth2 password flow (username/password form) — OAuth2PasswordBearer
#   2. Manually paste a Bearer token — HTTPBearer (shows a simple "Value" field)
# Both options will appear in the "Authorize" popup in Swagger UI.


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title="FAST API",
        version="0.1.0",
        description=(
            "Welcome to the FAST API documentation!\n\n"
            "Here you can explore all available API endpoints for the FAST API project.\n\n"
            "Use the endpoints below to interact with the system.\n"
            "For help, contact support@advaitam.com.\n\n"
            "**Features:**\n\n"
            "- User authentication and JWT token management\n"
            "- CRUD operations for wishes, books, and more\n"
            "- Nested serializers and advanced API patterns\n\n"
            "Enjoy using the API!"
        ),
        routes=app.routes,
    )
    # Add HTTPBearer security scheme so users can manually paste a token
    openapi_schema["components"]["securitySchemes"]["BearerToken"] = {
        "type": "http",
        "scheme": "bearer",
        "bearerFormat": "JWT",
        "description": "Paste your JWT token here (without the word 'Bearer')",
    }

    # Add ApiKeyAuth security scheme (like SPECTACULAR_SETTINGS in DRF)
    openapi_schema["components"]["securitySchemes"]["ApiKeyAuth"] = {
        "type": "apiKey",
        "in": "header",
        "name": "X-API-KEY",
        "description": (
            "Custom API Key header (X-API-KEY).\n"
            "\n"
            "**How to use:**\n"
            "- Obtain your API key from the administrator or your profile page.\n"
            "- Click the 'Authorize' button in Swagger UI.\n"
            "- Enter your API key in the 'X-API-KEY' field.\n"
            "- All requests will include this header for authentication.\n"
            "\n"
            "**Example:**\n"
            "    X-API-KEY: your_api_key_here\n"
            "\n"
            "Contact support if you need an API key or have questions."
        ),
    }
    # ── Apply BearerToken security to ALL API endpoints ───────────────────────
    # Without this, Swagger UI shows the BearerToken lock but never sends the
    # Authorization header — because endpoints only had OAuth2PasswordBearer.
    # Now BOTH schemes are attached to each endpoint so either works in Swagger.
    for path in openapi_schema.get("paths", {}).values():
        for method_data in path.values():
            if isinstance(method_data, dict):
                existing = method_data.get("security", [])
                if {"BearerToken": []} not in existing:
                    existing.append({"BearerToken": []})
                # Add ApiKeyAuth to security requirements
                if {"ApiKeyAuth": []} not in existing:
                    existing.append({"ApiKeyAuth": []})
                method_data["security"] = existing

    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi

# here we are mounting the static files directory to serve static files like css, js, images etc. from the static directory in our project.
# The name parameter is used to give a name to this static files route which can be used in the templates to refer to the static files.

app.mount("/static", StaticFiles(directory="static"), name="static")

app.mount("/media", StaticFiles(directory="media"), name="media")

# importing templates from the templates directory and creating an object of Jinja2Templates class and assigning it to the variable templates.
# This object will be used to render the HTML templates when we want to return an HTML response from our API endpoints.

templates = Jinja2Templates(directory="templates")


# app.include_router function is used for including the API routes defined in the separate router files (auth_router, users, wish) into the main FastAPI application.
# It allows us to organize our API endpoints into different modules and keep our codebase clean and modular.tags are used for grouping similar endpoints together.
app.include_router(api_auth_router.router, prefix="/api/auth", tags=["auth"])
app.include_router(ui_auth_router.router)  # login / register / logout (no prefix — /login, /register, /logout)
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(users.password_router, prefix="/api/users", tags=["Forgot Password"])
app.include_router(users.profilepic_router, prefix="/api/users", tags=["Profile Picture Management"])
app.include_router(wish.router, prefix="/api/wish", tags=["wish"])

# ───------------------------------------------------------------------------------ Global Error Handlers ────────────────────────────────────────────────────

# catches all HTTPException (404, 400, 500 etc.) and returns HTML error page

# @app.exception_handler(StarletteHTTPException)
# async def http_exception_handler(request: Request, exc: HTTPException):
#     return templates.TemplateResponse(request, "error.html",context={"status_code": exc.status_code, "detail": exc.detail},status_code=exc.status_code)

# exc here in the below/above lines means the actual exception object that was raised in the API endpoint (like HTTPException(404, detail="post not found") in get_post() below) and it contains
# the status code and detail message of the error which we can access using exc.status_code and exc.detail respectively.

# # catches validation errors (wrong type in URL params etc.) and returns HTML error page

# @app.exception_handler(RequestValidationError)
# async def validation_exception_handler(request: Request, exc: RequestValidationError):
#     return templates.TemplateResponse(request, "error.html",context={"status_code": exc.status_code, "detail": "Invalid input. Please check your request."},status_code=400)
#
# # catches any unexpected server errors and returns HTML error page

# @app.exception_handler(Exception)
# async def general_exception_handler(request: Request, exc: Exception):
#     return templates.TemplateResponse(
#         request, "error.html",context={"status_code": exc.status_code, "detail": "An unexpected error occurred. Please try again later."},status_code=500)


"""
Any error happens in the app
          ↓
What type of error is it?
      ↙                         ↘
StarletteHTTPException        ValidationError (Pydantic)
(404, 400, 500 etc.)          (wrong data type/format sent in request body)
          ↓                         ↓
Was it an /api route?         Was it an /api route?
   ↙          ↘                  ↙          ↘
 YES           NO              YES           NO
  ↓             ↓               ↓             ↓
JSON        error.html        JSON        error.html



HOW THESE API ENDPOINTS CONNECT TO StarletteHTTPException HANDLER ABOVE
─────────────────────────────────────────────────────────────────────────
Every time you see raise HTTPException(...) in the functions below, that exception travels UP to the
@app.exception_handler(StarletteHTTPException) handler we defined above. FastAPI's HTTPException is a
subclass of StarletteHTTPException — so raising HTTPException is the same as triggering the Starlette handler.

In get_post() below — when the loop finishes without finding the id, we raise HTTPException(404) with
detail "post not found". That 404 goes straight to general_http_exception_handler. Inside that handler,
it checks request.url.path.startswith("/api") — since this endpoint starts with /api/posts/{post_id},
the condition is TRUE and it returns a JSON response: {"detail": "post not found"} with status 404.

The TypeError and ValueError catches also raise HTTPException(400) — those too go to the same handler
and since the path starts with /api, they also return JSON responses with status 400.

So the pattern is:
raise HTTPException(404) in /api/posts/{post_id}
        ↓
StarletteHTTPException handler catches it
        ↓
request.url.path = "/api/posts/999" → startswith("/api") = TRUE
        ↓
returns JSONResponse({"detail": "post not found"}, status=404)
"""

# --------------------------------------------------------------------------UI ENDPOINTS-------------------------------------------------------------------------------------------------
"""
HOW THESE UI ENDPOINTS CONNECT TO StarletteHTTPException HANDLER ABOVE
────────────────────────────────────────────────────────────────────────
The same raise HTTPException(...) pattern is used here in the UI endpoints below — but the behaviour
is completely different because the URL path does NOT start with /api.

In get_post() below for /postui/{post_id} — when the post is not found, we raise HTTPException(404)
with detail "post not found". That same exception goes to the same general_http_exception_handler above.
Inside the handler, it checks request.url.path.startswith("/api") — since this path is /postui/999,
the condition is FALSE and instead of returning JSON it renders error.html and shows the user a proper
HTML error page with the 404 message.

So the SAME handler, the SAME raise HTTPException(404) — but a completely different response based on
whether the URL belongs to an API route or a UI route. This is why we have one combined handler instead
of two separate handlers — it reads the URL and decides the response format automatically.

So the pattern is:
raise HTTPException(404) in /postui/{post_id}
        ↓
StarletteHTTPException handler catches it
        ↓
request.url.path = "/postui/999" → startswith("/api") = FALSE
        ↓
returns TemplateResponse(error.html) with status=404 shown as HTML page to browser user
"""

"""

HANDLER 1 — general_http_exception_handler (@app.exception_handler(StarletteHTTPException))
─────────────────────────────────────────────────────────────────────────────────────────────
This handler is registered using @app.exception_handler(StarletteHTTPException) which makes it
the global catcher for ALL HTTP errors that occur anywhere in the application. StarletteHTTPException is
the base-level HTTP exception in FastAPI — it catches not just the errors you manually raise using
HTTPException (like 404, 400 etc.) but also errors that FastAPI raises internally such as visiting an
unknown route. This is why StarletteHTTPException is preferred over FastAPI's own HTTPException for a
global handler — it covers everything at a lower level.

The function receives two parameters — request which is the incoming request object that tells us the
URL the user hit, and exc which is the actual exception object containing exc.status_code (the error
number like 404, 400, 500) and exc.detail (the error message like "post not found").

The first thing the handler does is extract the error message from exc.detail. If exc.detail has a
value it uses it, otherwise it falls back to a generic message so the user never sees a blank error page.

Next it checks whether the request URL starts with "/api". If it does, the request is coming from a
developer, Postman or a frontend application that is consuming the API — these consumers expect a clean
JSON response not an HTML page, so it returns JSONResponse with the status code and detail message as
{"detail": message}. 
If the URL does not start with "/api", it means the request is from a browser user
hitting a UI endpoint — these users need a proper readable error page so it renders error.html passing
status_code, title and detail as context variables, and also sets the correct HTTP status code on the
response so the browser gets the right code (404, 500 etc.) and not a misleading 200.
"""


@app.exception_handler(StarletteHTTPException)
async def general_http_exception_handler(request: Request, exc: StarletteHTTPException):
    message = exc.detail if exc.detail else "An unexpected error occurred. Please try again later."
    # if request is from API endpoint → return JSON response
    if request.url.path.startswith("/api"):
        # return JSONResponse(status_code=exc.status_code,content={"detail": message})
        return await http_exception_handler(request, exc)
    # Auto-redirect for 307 with Location header (session expiry, etc.)
    if exc.status_code == 307 and exc.headers and "Location" in exc.headers:
        from fastapi.responses import RedirectResponse

        return RedirectResponse(exc.headers["Location"], status_code=307)
    # if request is from UI endpoint → return HTML error page
    return templates.TemplateResponse(
        request,
        "error.html",
        context={"status_code": exc.status_code, "title": exc.status_code, "detail": message},
        status_code=exc.status_code,
    )


"""
HANDLER 2 — validation_exception_handler (@app.exception_handler(RequestValidationError))
─────────────────────────────────────────────────────────────────────────────────────
This handler is registered using @app.exception_handler(RequestValidationError) from pydantic. This is a
completely different type of error from StarletteHTTPException. StarletteHTTPException is raised when
something goes wrong at the HTTP level — like a resource not found or a route that doesn't exist.
RequestValidationError is raised by Pydantic when the DATA itself is wrong — for example when you define a
Pydantic model expecting an integer field and someone sends a string, or a required field is missing
entirely in the request body. FastAPI uses Pydantic under the hood to validate all incoming request data
against your defined schemas, and when that validation fails it raises a RequestValidationError.

This handler always responds with status code 400 (Bad Request) because the error is always on the
client side — they sent wrong or incomplete data. Just like the first handler, it checks whether the
request is from an /api route and returns JSON for API consumers or renders error.html for browser users. 
"""


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # Extract the actual error messages from the exception
    errors = exc.errors()
    print(errors)

    # Convert any exception objects in ctx to strings for JSON serialization
    def serialize_error(err):
        if "ctx" in err and isinstance(err["ctx"], dict):
            new_ctx = {}
            for k, v in err["ctx"].items():
                if isinstance(v, Exception):
                    new_ctx[k] = str(v)
                else:
                    new_ctx[k] = v
            err = err.copy()
            err["ctx"] = new_ctx
        return err

    serializable_errors = [serialize_error(e) for e in errors]
    # if request is from API endpoint → return JSON response with details
    if request.url.path.startswith("/api"):
        # Use FastAPI's default handler for validation errors on API routes
        return await request_validation_exception_handler(request, exc)
    # if request is from UI endpoint → return HTML error page with details
    return templates.TemplateResponse(
        request,
        "error.html",
        context={"status_code": 400, "title": 400, "detail": serializable_errors},
        status_code=400,
    )


# --------------------------------------------------------------------------API ENDPOINTS-------------------------------------------------------------------------------------------------


# posts:list[dict]=[] means that the variable posts is expected to be a list of dictionaries. Each dictionary in the list represents a post,
# and the structure of the dictionary can contain various key-value pairs that describe the attributes of a post (such as id, mobilenumber, username, name, astrology_message, etc.).
# The type hinting helps to clarify the expected data structure for the posts variable.
# posts:list[dict] : the syntax represents a type hinting in Python, where posts is a variable that is expected to be a list of dictionaries.
# The list can contain multiple dictionaries, and each dictionary can have various key-value pairs that represent the attributes of a post.
# The type hinting helps to clarify the expected data structure for the posts variable, making it easier for developers to understand what kind of data is expected to be stored in it.
# is a type hint that indicates that the variable posts is expected to be a list of dictionaries. Each dictionary in the list represents a post, and the structure of the dictionary can contain various key-value pairs that describe the attributes of a post (such as id, mobilenumber, username, name, astrology_message, etc.).
# The type hinting helps to clarify the expected data structure for the posts variable, making it easier for developers to understand what kind of data is expected to be stored in it.

# the following is an in-memory list for demonstration purposes. In a real application, you would typically fetch this data from a database or another data source.

wish: list[dict] = [
    # ── testuser1 — wish 1 (status: pending) ──────────────────────────────────
    # ONE USER can have MULTIPLE WISHES — each wish is a SEPARATE dict in this list
    # with its own unique id, astrology_message and status
    {
        "id": 1,
        "astrology_message": "You will have a great day!",
        "status": "pending",
        "userinfo": {
            "uid": 1,  # ← uid=1 = testuser1
            "username": "testuser1",
            "firstname": "John",
            "lastname": "Doe",
            "password": "securepass123",
            "confirmed_password": "securepass123",
            "bio": "A test user for the wish system.",
            "isactive": True,
        },
        "wish_list": {
            "Birthday Gifts": {"item1": "Book", "item2": "Pen", "item3": "Laptop"},
            "Sports Equipment": {"item1": "Bicycle", "item2": "Helmet", "item3": "Gloves"},
        },
    },
    # ── testuser1 — wish 2 (status: completed) ────────────────────────────────
    # SAME user (uid=1, testuser1) but a COMPLETELY SEPARATE wish (id=2)
    # This is what ONE-TO-MANY looks like in practice:
    #   uid=1 exists in wish id=1 AND wish id=2
    #   different id, different astrology_message, different status, different wish_list
    # In the DB: both rows in the wishes table will have user_id=1
    {
        "id": 2,
        "astrology_message": "You will have another great day!",
        "status": "completed",
        "userinfo": {
            "uid": 1,  # ← same uid=1 (testuser1 again)
            "username": "testuser1",  # ← same user, second wish
            "firstname": "John",
            "lastname": "Doe",
            "password": "securepass123",
            "confirmed_password": "securepass123",
            "bio": "A test user for the wish system.",
            "isactive": True,
        },
        "wish_list": {
            "Travel": {"item1": "Bag", "item2": "Camera", "item3": "Map"},
            "Home": {"item1": "Sofa", "item2": "Table", "item3": "Lamp"},
        },
    },
    # ── testuser2 — wish 3 ────────────────────────────────────────────────────
    {
        "id": 3,
        "astrology_message": "Great things are coming your way!",
        "status": "pending",
        "userinfo": {
            "uid": 2,
            "username": "testuser2",
            "firstname": "Jane",
            "lastname": "Doe",
            "password": "securepass123",
            "confirmed_password": "securepass123",
            "bio": "A test user for the wish system.",
            "isactive": True,
        },
        "wish_list": {
            "Personal": {"item1": "Notebook", "item2": "Watch", "item3": "Shoes"},
            "Official": {"item1": "Laptop", "item2": "Mouse", "item3": "Keyboard"},
        },
    },
    # ── testuser3 — wish 4 ────────────────────────────────────────────────────
    {
        "id": 4,
        "astrology_message": "Success is on its way!",
        "status": "pending",
        "userinfo": {
            "uid": 3,
            "username": "testuser3",
            "firstname": "Alice",
            "lastname": "Smith",
            "password": "securepass123",
            "confirmed_password": "securepass123",
            "bio": "A test user for the wish system.",
            "isactive": True,
        },
        "wish_list": {"Fitness": {"item1": "Dumbbells", "item2": "Mat", "item3": "Bottle"}},
    },
]

# Ensure every userinfo has a uid (UUID)
for w in wish:
    if "userinfo" in w and "uid" not in w["userinfo"]:
        w["userinfo"]["uid"] = str(uuid4())


@app.get("/singlewish/{wish_id}", include_in_schema=False)
async def single_wish(request: Request, wish_id: int):
    wish_item = next((w for w in wish if w["id"] == wish_id), None)
    if wish_item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Wish with id {wish_id} not found")
    return templates.TemplateResponse(request, "singlepost.html", {"title": f"Wish #{wish_id}", "wish": wish_item})


@app.get("/api/singlewish/{wish_id}", tags=["wish"], summary="Get a single wish by ID")
async def api_get_single_wish(wish_id: int):
    wish_item = next((w for w in wish if w["id"] == wish_id), None)
    if wish_item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Wish with id {wish_id} not found")
    return wish_item


# other way to pass url is {{url for ("get_post",post_id=post.id)}} in line 35 of home.html

# response_class : the use of this is to specify the type of response that the endpoint will return.
# In this case, it is set to HTMLResponse, which means that the endpoint will return an HTML response when accessed.
# This is useful when you want to return HTML content directly from the endpoint instead of JSON or other formats.

# include_in_schema false means  that this endpoint will not be included in the OpenAPI schema and
# therefore will not be documented in the API docs (like swagger or redoc) which is useful for endpoints that are meant for internal use or for testing purposes and not intended to be part of the public API.

# here for an function we can define multiple decorators with different paths and different response classes and different include_in_schema values as per our requirement
# and all the decorators will point to the same function which will be executed when any of the defined paths are accessed.


# Health Check Endpoint
@app.get("/healthcheck")
async def healthcheck(db: Annotated[AsyncSession, Depends(get_db)]):
    try:
        await db.execute(text("SELECT 1;"))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection failed. Please try again later.",
        ) from e
    return {"Status": "Healthy"}


@app.get("/", include_in_schema=False)
@app.get("/wishfastapi", include_in_schema=False)
async def home_root(request: Request):
    # If logged in → go to dashboard, otherwise → go to login page
    token = request.cookies.get("access_token")
    if token and verify_access_token(token):
        return RedirectResponse(url="/homepage")
    return RedirectResponse(url="/login")


@app.get("/forgotpassword", include_in_schema=False)
async def forgot_password(request: Request):
    return templates.TemplateResponse(request, "email/forgot_password.html", {"title": "Forgot Password"})


@app.get("/resetpassword", include_in_schema=False)
async def reset_password(request: Request):
    response = templates.TemplateResponse(request, "email/reset_password.html", {"title": "Reset Password"})
    response.headers["Referrer-Policy"] = (
        "no-referrer"  # this means that the Referer header will not be sent with any requests made from this page, providing an extra layer of privacy and security for users who access the forgot password and reset password pages.
    )
    return response


@app.get("/homepage", include_in_schema=False)
async def html_response(
    request: Request,
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_ui)],
    page: int = Query(default=1, ge=1, description="Page number for users list"),
    wish_page: int = Query(default=1, ge=1, description="Page number for wishes list"),
):
    page_size = settings.users_per_page
    skip = (page - 1) * page_size

    # ── Total user count + fetch users (admin sees all, non-admin sees only themselves) ──
    if current_user.isadmin:
        total_items: int = (await db.execute(select(func.count()).select_from(models.User))).scalar() or 0
        users_result = await db.execute(
            select(models.User)
            .options(selectinload(models.User.wishes))
            .order_by(models.User.id.asc())
            .offset(skip)
            .limit(page_size)
        )
        all_users = users_result.scalars().all()
    else:
        total_items = 1  # non-admin can only see themselves
        users_result = await db.execute(
            select(models.User).options(selectinload(models.User.wishes)).where(models.User.id == current_user.id)
        )
        all_users = users_result.scalars().all()

    total_pages = math.ceil(total_items / page_size) if total_items > 0 else 1

    # ── Fetch paginated wishes (with userinfo and wish_list items) ─────────────
    wish_skip = (wish_page - 1) * page_size

    # Total wish count (admin sees all, non-admin sees only their own)
    if current_user.isadmin:
        total_wishes: int = (await db.execute(select(func.count()).select_from(models.Wish))).scalar() or 0
        wishes_result = await db.execute(
            select(models.Wish)
            .options(selectinload(models.Wish.userinfo), selectinload(models.Wish.wish_list))
            .order_by(models.Wish.id.desc())
            .offset(wish_skip)
            .limit(page_size)
        )
    else:
        total_wishes: int = (
            await db.execute(
                select(func.count()).select_from(models.Wish).where(models.Wish.user_id == current_user.id)
            )
        ).scalar() or 0
        wishes_result = await db.execute(
            select(models.Wish)
            .options(selectinload(models.Wish.userinfo), selectinload(models.Wish.wish_list))
            .where(models.Wish.user_id == current_user.id)
            .order_by(models.Wish.id.desc())
            .offset(wish_skip)
            .limit(page_size)
        )

    all_wishes = wishes_result.scalars().all()
    total_wish_pages = math.ceil(total_wishes / page_size) if total_wishes > 0 else 1

    # ── Decode token to get expiry time for display in the UI ─────────────────
    token_expires_at = None
    token = request.cookies.get("access_token")
    if token:
        try:
            payload = jwt.decode(token, settings.secret_key.get_secret_value(), algorithms=[settings.algorithm])
            exp = payload.get("exp")
            if exp:
                token_expires_at = datetime.fromtimestamp(exp, UTC).strftime("%d %b %Y, %H:%M UTC")
        except Exception:
            pass

    return templates.TemplateResponse(
        request,
        "home.html",
        context={
            "users": all_users,
            "wishes": all_wishes,
            "current_user": current_user,
            "token_expires_at": token_expires_at,
            "pagination": {
                "total_items": total_items,
                "total_pages": total_pages,
                "current_page": page,
                "page_size": page_size,
                "has_more": page < total_pages,
                "has_prev": page > 1,
            },
            "wish_pagination": {
                "total_items": total_wishes,
                "total_pages": total_wish_pages,
                "current_page": wish_page,
                "page_size": page_size,
                "has_more": wish_page < total_wish_pages,
                "has_prev": wish_page > 1,
            },
        },
    )


# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# ── Sentry Test Endpoints ──────────────────────────────────────────────────────
# These endpoints exist ONLY to verify Sentry integration is working correctly.
# Remove them (or protect with admin auth) before going to production.


# ── Test 1: Unhandled Exception → Sentry ERROR event ─────────────────────────
# Raises a raw Python exception that is NOT caught by any try/except.
# Sentry's ASGI integration catches it automatically and sends a full error event
# to your Sentry dashboard with the stack trace, request info, and environment.
# HOW TO TEST: GET /sentry-test  →  check Sentry dashboard Issues tab.
@app.get("/sentry-test", include_in_schema=False, tags=["debug"])
async def trigger_sentry_error(request: Request):
    """Deliberately raises an unhandled exception to verify Sentry captures it."""
    request_id = getattr(request.state, "request_id", "unknown")
    # Attach extra context so you can see it in the Sentry event details panel
    with sentry_sdk.new_scope() as scope:
        scope.set_tag("test_endpoint", "/sentry-test")
        scope.set_context(
            "debug_info",
            {
                "request_id": request_id,
                "triggered_by": "manual test",
                "purpose": "verify Sentry error capture",
            },
        )
        raise RuntimeError(
            "🔴 This is a DELIBERATE test error — Sentry is working correctly if you see this in your dashboard!"
        )


# ── Test 2: Logging → Sentry Logs tab (enable_logs=True) ─────────────────────
# Uses BOTH the standard Python logging module and the new Sentry Logs API.
# With enable_logs=True in sentry_sdk.init():
#   • logging.warning() / logging.error()  → captured as breadcrumbs + Sentry event
#   • sentry_sdk.logger.warning/error()    → sent directly to Sentry Logs tab
# HOW TO TEST: GET /sentry-log-test  →  check Sentry dashboard Logs tab.
_test_logger = logging.getLogger("app.sentry_test")


@app.get("/sentry-log-test", include_in_schema=False, tags=["debug"])
async def trigger_sentry_log(request: Request):
    """
    Fires log records at WARNING and ERROR so you can verify:
      1. Standard Python logging → Sentry breadcrumbs / events (via LoggingIntegration)
      2. sentry_sdk.logger API  → Sentry Logs tab (via enable_logs=True)
    """
    request_id = getattr(request.state, "request_id", "unknown")

    # ── Standard Python logging (captured by LoggingIntegration) ─────────────
    _test_logger.warning(
        "Sentry test WARNING via standard logging",
        extra={"request_id": request_id, "source": "logging.warning()"},
    )
    _test_logger.error(
        "Sentry test ERROR via standard logging — this creates a Sentry event!",
        extra={"request_id": request_id, "source": "logging.error()"},
    )

    # ── New Sentry Logs API (enable_logs=True required, sent to Logs tab) ────
    # sentry_sdk.logger is a special structured logger — NOT the standard logging module.
    # Records here go directly to the Sentry Logs product (separate from error events).
    sentry_sdk.logger.warning(
        "Sentry test WARNING via sentry_sdk.logger",
        request_id=request_id,
        source="sentry_sdk.logger.warning()",
    )
    sentry_sdk.logger.error(
        "Sentry test ERROR via sentry_sdk.logger",
        request_id=request_id,
        source="sentry_sdk.logger.error()",
    )

    return {
        "status": "ok",
        "request_id": request_id,
        "message": "4 log records fired → check Sentry Issues tab and Logs tab",
        "what_to_check": {
            "Issues tab": "1 error event from logging.error()",
            "Logs tab": "2 entries from sentry_sdk.logger.warning/error()",
            "Breadcrumbs (inside error event)": "logging.warning() shown as breadcrumb",
        },
    }
