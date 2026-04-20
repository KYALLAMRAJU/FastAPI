# FASTAPI Project

This is a FastAPI-based web application with user authentication, wish management, and a modern UI. It demonstrates best practices for structuring a FastAPI project, including:

- JWT authentication and session management
- Modular routers for API and UI endpoints
- SQLAlchemy ORM with Alembic migrations
- Jinja2 templates for HTML rendering
- Static and media file handling
- Custom error handling for both API and UI
- Environment-based configuration
- Test coverage and database seeding utilities

## Features
- User registration, login, and password reset
- Admin dashboard with paginated user and wish lists
- CRUD operations for wishes
- Secure file uploads (profile pictures, etc.)
- Custom OpenAPI schema with API key and JWT support
- Robust error handling (JSON for API, HTML for UI)

## Getting Started

1. **Clone the repository:**
   ```sh
   git clone https://github.com/KYALLAMRAJU/FASTAPI.git
   cd FASTAPI
   ```
2. **Create a virtual environment and install dependencies:**
   ```sh
   python -m venv venv
   venv\Scripts\activate  # On Windows
   pip install -r requirements.txt
   ```
3. **Set up environment variables:**
   - Copy `.env.example` to `.env` and fill in the required secrets.

4. **Run database migrations:**
   ```sh
   alembic upgrade head
   ```

5. **Start the application:**
   ```sh
   uvicorn main:app --reload
   ```

6. **Access the app:**
   - API docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   - Home page: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

## Project Structure

```
FASTAPI/
├── alembic/                # Database migrations
├── media/                  # User-uploaded files
├── routers/                # API and UI routers
├── static/                 # Static files (css, js, images)
├── templates/              # Jinja2 HTML templates
├── tests/                  # Test suite
├── main.py                 # FastAPI app entry point
├── models.py               # SQLAlchemy models
├── database.py             # DB connection setup
├── schemas.py              # Pydantic schemas
├── config.py               # App settings
├── requirements.txt        # Python dependencies
├── .env.example            # Example environment config
└── ...
```

## License
MIT

---

> For questions or support, contact [support@advaitam.com](mailto:support@advaitam.com).

