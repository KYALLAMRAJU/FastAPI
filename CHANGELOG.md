# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Planned
- Refresh token endpoint
- Rate limiting on auth endpoints
- Request ID middleware for tracing
- CORS middleware configuration

---

## [0.2.0] - 2026-04-20

### Added
- Forgot password / reset password flow with secure token hashing
- `PasswordResetToken` model with expiry
- `PATCH /api/users/updatepassword` — logged-in user can change their own password
- Background task email sending via `aiosmtplib`
- Admin-only `GET /api/users` with pagination
- Paginated wishes endpoint for both admin and non-admin users
- Custom OpenAPI schema with `BearerToken` + `ApiKeyAuth` security schemes
- `isactive` / `isadmin` flags on User model
- Health check endpoint `GET /healthcheck`
- HTML error pages for UI routes, JSON responses for `/api` routes
- JWT cookie support for browser-based UI alongside Bearer token for API clients
- Token expiry display on homepage

### Changed
- Switched database layer to fully async SQLAlchemy 2.0 with `async_sessionmaker`
- Replaced synchronous Alembic migrations with async engine in `env.py`
- Moved routers to separate modules: `api_auth_router`, `ui_auth_router`, `users`, `wish`

### Fixed
- `RequestValidationError` ctx serialisation — exception objects now converted to strings before JSON response

---

## [0.1.0] - 2026-01-01

### Added
- Initial FastAPI project setup
- User CRUD: create, read, patch, delete
- Wish CRUD: create, read, update, patch, delete, bulk create
- JWT authentication with `OAuth2PasswordBearer`
- Jinja2 HTML templates: login, register, home, error pages
- SQLAlchemy ORM models: `User`, `Wish`, `WishItem`
- Alembic migrations setup
- Pydantic v2 schemas with `model_validator` and `computed_field`
- Static file serving and media uploads
- `pytest` + `anyio` async test suite with `httpx` test client
- Faker-based database seeding script

