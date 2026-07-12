# Company-Grade Project Checklist

This file tracks all items required for a real company/professional FastAPI project setup.
Audited against the actual codebase — April 2026.

---

## 🔴 CRITICAL — Security & Production Blockers

1. ✅ `.env.example` present and up-to-date (`.env.example` created with all variables: `ENVIRONMENT`, `SQLITE_URL`, `POSTGRES_URL`, `SECRET_KEY`, `ALGORITHM`, `ACCESS_TOKEN_EXPIRE_MINUTES`, `RESET_TOKEN_EXPIRE_MINUTES`, `USERS_PER_PAGE`, `WISH_PER_PAGE`, `MAX_UPLOAD_SIZE_BYTES`, `MAIL_*`, `FRONTEND_URL`, `SENTRY_DSN`)
2. ❌ Login endpoint checks `isactive` (`get_current_user_api` in auth.py does NOT check `isactive` — deactivated users can still log in)
3. ❌ `echo=True` disabled in production (`database.py` line 18 has `echo=True` hardcoded — logs all SQL in prod)
4. ✅ Secret key loaded from `.env` (config.py uses `SecretStr` and `pydantic_settings` — not hardcoded)
5. ❌ `confirmed_password` NOT stored in DB (`models.py` line 20 persists it — it's a validation field only)
6. ❌ Secure cookie `secure=True` flag not set (`ui_auth_router.py` sets `httponly=True` and `samesite=lax` but NOT `secure=True` — cookie sent over HTTP too)
7. ❌ Password strength validation missing (no min length, special char, or digit check enforced on reset/change password endpoints)

---

## 🟠 HIGH — CI/CD, Deployment & DevOps

8. ❌ `Dockerfile` for containerization (not found)
9. ❌ `docker-compose.yml` for local dev with Postgres (not found)
10. ❌ `.github/workflows/ci.yml` for CI pipeline (not found — no automated test/lint on push)
11. ✅ `pyproject.toml` for unified tool config (found — ruff, mypy, pytest, coverage all configured)
12. ❌ `Makefile` for common dev commands (not found — no `make test`, `make run`, `make migrate`)
13. ❌ Automated database migrations in CI/CD (not found)
14. ❌ `staging` environment configuration (only `development` and `production` in config.py — no staging)

---

## 🟡 MEDIUM — Code Quality & Observability

15. ❌ `created_at` / `updated_at` timestamps on `User` and `Wish` models (only `PasswordResetToken` has `created_at` — main models missing)
16. ✅ Structured logging implemented (`middleware.py` — `StructuredLoggingMiddleware` + `_JsonFormatter` emit every request as a JSON line with `request_id`, `method`, `path`, `status`, `duration_ms`, `client`; `setup_logging()` called at lifespan startup)
17. ✅ Sentry error monitoring initialized (`sentry_sdk.init()` called in the lifespan startup block in `main.py` — only activates when `SENTRY_DSN` is set in `.env`; prints a warning if not configured)
18. ✅ CORS middleware configured (`CORSMiddleware` added in `main.py` as outermost middleware; allowed origins loaded from `CORS_ORIGINS` in `.env` via `config.py`; `expose_headers=["X-Request-ID"]` enabled)
19. ✅ Rate limiting on login/auth endpoints (`slowapi` installed; `rate_limit.py` holds shared `Limiter`; `@limiter.limit("5/minute")` on `POST /api/auth/token`; 429 + `Retry-After: 60` returned when exceeded)
20. ❌ Refresh token endpoint (only access tokens exist — no refresh flow, users forced to re-login)
21. ✅ Request ID middleware implemented (`middleware.py` — `RequestIDMiddleware` generates UUID4 per request, stores on `request.state.request_id`, echoes in `X-Request-ID` response header; honours upstream `X-Request-ID` if present)
22. ✅ Health check endpoint exists (`GET /healthcheck` in `main.py` — checks DB connection)
23. ❌ API versioning (no `/api/v1/` prefix — breaking changes will affect all consumers)
24. ❌ `response_model_exclude` on sensitive fields (passwords not excluded from some responses via schema — relies on schema definition only)
25. ❌ Background task error handling (email sending in `BackgroundTasks` has no retry or error logging)

---

## 🟢 LOW — Developer Experience & Standards

26. ✅ `CHANGELOG.md` present (file exists)
27. ✅ `CONTRIBUTING.md` with branch/PR/test rules (file exists)
28. ✅ `pyproject.toml` with ruff/mypy/pytest/coverage config (file exists with all sections)
29. ✅ `mypy` static type checking configured (`[tool.mypy]` section in `pyproject.toml`)
30. ✅ Test for inactive user login (`tests/test_users.py` has `test_inactive_user_cannot_login`)
31. ✅ Alembic `env.py` is async and correct (uses `create_async_engine` and `asyncio.run`)
32. ✅ `README.md` present (file exists)
33. ✅ Cookie auth implemented for UI (`httponly=True`, `samesite=lax` set in `ui_auth_router.py`)
34. ✅ Swagger UI customized (custom `openapi()` with `BearerToken` + `ApiKeyAuth` schemes in `main.py`)
35. ❌ `.pre-commit-config.yaml` for pre-commit hooks (not found — no automatic lint/format before commits)
36. ❌ Code coverage reporting in CI (not found — `htmlcov/` exists locally but not enforced in CI)
37. ❌ Developer onboarding / setup guide (README.md exists but no step-by-step local setup guide)
38. ❌ `tests/__init__.py` in all test directories (present in `tests/` but verify subdirs)

---

## Summary

| Category  | Done | Not Done | Total |
|-----------|------|----------|-------|
| 🔴 Critical | 2 | 5 | 7 |
| 🟠 High   | 1   | 6        | 7     |
| 🟡 Medium | 6   | 5        | 11    |
| 🟢 Low    | 7   | 4        | 11    |
| **Total** | **16** | **20** | **36** |

---

## How to Use
- Check off each item as you implement/fix it.
- Change ❌ to ✅ and update the note.

---

## Why This List?
- Ensures your project meets real company standards for security, maintainability, and developer experience.
- Makes onboarding, audits, and handoffs much easier.
- Helps you avoid common pitfalls before going live or open source.

