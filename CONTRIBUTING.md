# Contributing to FASTAPI Project

Thank you for taking the time to contribute! Please read this guide before opening issues or submitting pull requests.

---

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Branch Naming](#branch-naming)
- [Commit Messages](#commit-messages)
- [Pull Request Rules](#pull-request-rules)
- [Code Style](#code-style)
- [Running Tests](#running-tests)
- [Reporting Bugs](#reporting-bugs)

---

## Getting Started

1. **Fork** the repository and clone your fork:
   ```sh
   git clone https://github.com/KYALLAMRAJU/FASTAPI.git
   cd FASTAPI
   ```

2. **Create a virtual environment** and install dependencies:
   ```sh
   python -m venv venv
   venv\Scripts\activate       # Windows
   # source venv/bin/activate  # Linux / macOS
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

3. **Set up your environment file:**
   ```sh
   cp .env.example .env
   # Fill in your local values in .env
   ```

4. **Run migrations:**
   ```sh
   alembic upgrade head
   ```

5. **Start the app:**
   ```sh
   uvicorn main:app --reload --port 8001
   ```

---

## Branch Naming

Use the following prefixes for branch names:

| Prefix | Purpose | Example |
|--------|---------|---------|
| `feature/` | New feature | `feature/refresh-token` |
| `fix/` | Bug fix | `fix/inactive-user-login` |
| `chore/` | Maintenance / tooling | `chore/update-deps` |
| `docs/` | Documentation only | `docs/api-readme` |
| `test/` | Adding or fixing tests | `test/inactive-user-coverage` |
| `refactor/` | Code refactor (no behaviour change) | `refactor/auth-cleanup` |

---

## Commit Messages

Follow the [Conventional Commits](https://www.conventionalcommits.org/) standard:

```
<type>(<scope>): <short summary>

[optional body]
[optional footer]
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

**Examples:**
```
feat(auth): add refresh token endpoint
fix(users): check isactive flag at login
docs(readme): update setup instructions
test(users): add inactive user login test
chore(deps): upgrade pydantic to 2.12.5
```

---

## Pull Request Rules

- PRs must target the `main` branch.
- Every PR must include tests for new or changed behaviour.
- All existing tests must pass before merging.
- PR title must follow the Conventional Commits format.
- At least **1 reviewer approval** is required before merging.
- Do **not** commit directly to `main`.

---

## Code Style

This project uses **Ruff** for linting and formatting, and **mypy** for type checking.

Run linting and formatting before committing:
```sh
# Lint
ruff check .

# Auto-fix lint issues
ruff check . --fix

# Format
ruff format .

# Type check
mypy .
```

All settings are defined in `pyproject.toml`.

---

## Running Tests

The test suite uses `pytest` + `anyio` + `httpx` against a real PostgreSQL test database.

```sh
# Run all tests
pytest

# Run with coverage report
pytest --cov=. --cov-report=html

# Run a specific test file
pytest tests/test_users.py -v

# Run a specific test function
pytest tests/test_users.py::test_create_user -v
```

> ⚠️ Tests require a running PostgreSQL instance. Set `POSTGRES_URL` in your environment or `tests/conftest.py`.

---

## Reporting Bugs

Open a [GitHub Issue](https://github.com/KYALLAMRAJU/FASTAPI/issues) with:

- A clear title describing the problem
- Steps to reproduce
- Expected vs actual behaviour
- Your Python version and OS
- Relevant logs or screenshots

---

> For questions, reach out to [support@advaitam.com](mailto:support@advaitam.com).

