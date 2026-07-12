# 📄 Pagination in FastAPI — Complete Guide

---

## 📌 What is Pagination?

Pagination is the technique of **splitting a large dataset into smaller chunks (pages)** so that:
- The API doesn't return thousands of rows at once
- The client (UI / app) can load data progressively
- The database query is cheaper and faster
- The user experience is better (faster load times, navigation controls)

**Real-world analogy:**  
Google search results — instead of showing 1 billion results at once, it shows 10 per page with "Next" / "Previous" buttons.

**Without pagination:**
```
GET /api/users  →  returns ALL 50,000 users at once  (slow, memory-heavy)
```

**With pagination:**
```
GET /api/users?page=1&page_size=10  →  returns only 10 users  (fast, efficient)
GET /api/users?page=2&page_size=10  →  returns the next 10
GET /api/users?page=3&page_size=10  →  returns the next 10 ...
```

---

## 🔑 Key Concepts

| Term         | Meaning                                         | Formula / Example                       |
|--------------|------------------------------------------------|-----------------------------------------|
| `page`       | Which page the client is requesting (starts at 1, NOT 0) | `page=2` means "give me the 2nd chunk" |
| `page_size`  | How many items to return per page               | `page_size=10` means 10 rows per call   |
| `skip`       | How many rows to **skip over** in the DB        | `skip = (page - 1) × page_size`         |
| `limit`      | The maximum number of rows to **fetch**         | Same value as `page_size`               |
| `total_items`| Total number of rows in the entire DB table     | `SELECT COUNT(*) FROM users` → `23`     |
| `total_pages`| How many pages exist in total                   | `ceil(total_items / page_size)`         |
| `has_more`   | Is there at least one more page after this one? | `True` if `current_page < total_pages`  |

---

## 🧮 The Maths — Worked Example

```
total_items = 23   (there are 23 users in the DB)
page_size   = 10   (client wants 10 per page)

total_pages = ceil(23 / 10) = ceil(2.3) = 3   ← always round UP

┌──────────────────────────────────────────────────────────────┐
│  Page 1 │ skip= 0  │ limit=10 │ rows  1 – 10  (10 users)   │
│  Page 2 │ skip=10  │ limit=10 │ rows 11 – 20  (10 users)   │
│  Page 3 │ skip=20  │ limit=10 │ rows 21 – 23  ( 3 users)   │ ← last page
└──────────────────────────────────────────────────────────────┘

Formula:
    skip = (page - 1) × page_size

    page=1 → skip = (1-1) × 10 =  0   (start from row 1)
    page=2 → skip = (2-1) × 10 = 10   (skip first 10, start from row 11)
    page=3 → skip = (3-1) × 10 = 20   (skip first 20, start from row 21)
```

### Why `ceil` (round up)?

```
total_items=23, page_size=10

23 / 10 = 2.3

If we used floor(2.3) = 2 → we'd only show 20 users, losing 3!
We use ceil(2.3) = 3  → page 3 shows the remaining 3 users
```

---

## 🗃️ The Pydantic Schemas (`schemas.py`)

### `Pagination` — the metadata block

This class carries **all the information the client needs** to build navigation controls (Next / Previous buttons, "Page 2 of 8", etc.).

```python
class Pagination(BaseModel):
    total_items:  int   # Total rows in the ENTIRE table (not just this page)
    total_pages:  int   # How many pages exist = ceil(total_items / page_size)
    current_page: int   # Which page was requested (comes from ?page= query param)
    page_size:    int   # How many items per page (comes from ?page_size= query param)
    skip:         int   # Rows skipped in the DB = (page-1) × page_size
    limit:        int   # Max rows fetched = same as page_size
    has_more:     bool  # True if there is at least one more page after this
```

### `PaginatedUsersResponse` — the complete API response

```python
# Pagination MUST be defined before PaginatedUsersResponse in schemas.py
class PaginatedUsersResponse(BaseModel):
    data:       list[UserResponse]   # The actual page of users (list of user objects)
    pagination: Pagination           # All the page metadata (totals, current page, etc.)
```

**Why separate `data` + `pagination`?**

```
response = {
    "data": [ ...the actual users for this page... ],    # frontend renders these rows
    "pagination": { total_items, total_pages, ... }      # frontend builds navigation from this
}
```
- `data` is what the client **renders** (the table rows)
- `pagination` is what the client uses to **navigate** (page buttons, counts)
- Keeping them separate means the frontend can reuse the same pagination component across different endpoints

---

## ⚙️ How It Works in the Endpoint (`users.py`) — Step by Step

```python
@router.get('', response_model=PaginatedUsersResponse)
async def get_users(
    db: Annotated[AsyncSession, Depends(get_db)],
    current_user: Annotated[models.User, Depends(get_current_user_api)],
    page:      int = Query(default=1,  ge=1,        description="Page number (starts at 1)"),
    page_size: int = Query(default=10, ge=1, le=100, description="Items per page (max 100)"),
):
    # Step 1 — Calculate how many rows to skip
    skip = (page - 1) * page_size

    # Step 2 — Count the total number of rows
    total_items: int = (
        await db.execute(select(func.count()).select_from(models.User))
    ).scalar()

    # Step 3 — Fetch only the rows for this page
    result = await db.execute(
        select(models.User)
        .order_by(models.User.id)   # MUST have consistent ordering
        .offset(skip)               # skip the first N rows
        .limit(page_size)           # fetch at most page_size rows
    )
    users = result.scalars().all()  # returns a Sequence (like a list)

    # Step 4 — Calculate total pages
    total_pages = math.ceil(total_items / page_size) if total_items > 0 else 1

    # Step 5 — Build and return the paginated response
    return PaginatedUsersResponse(
        data=list(users),
        pagination=Pagination(
            total_items=total_items,
            total_pages=total_pages,
            current_page=page,
            page_size=page_size,
            skip=skip,
            limit=page_size,
            has_more=page < total_pages,
        ),
    )
```

---

## 🌐 API Usage — All URL Patterns

```
# Default (page 1, 10 per page)
GET /api/users

# Explicit first page
GET /api/users?page=1&page_size=10

# Second page, 10 per page
GET /api/users?page=2&page_size=10

# Second page, 5 per page (smaller chunks)
GET /api/users?page=2&page_size=5

# Large page (100 max due to le=100 constraint)
GET /api/users?page=1&page_size=100

# Single user lookup (still wrapped in PaginatedUsersResponse, total=1)
GET /api/users?user_id=5

# These will return 422 Unprocessable Entity (FastAPI validates automatically):
GET /api/users?page=0          → page must be ≥ 1
GET /api/users?page=-1         → page must be ≥ 1
GET /api/users?page_size=0     → page_size must be ≥ 1
GET /api/users?page_size=500   → page_size must be ≤ 100
```

---

## 📦 Example Response (Annotated)

```
Request:  GET /api/users?page=2&page_size=3
          (total_items=23, so total_pages = ceil(23/3) = 8)
```

```json
{
    "data": [
        { "id": 4, "username": "faker_achang",    "firstname": "Billy",    "isadmin": false },
        { "id": 5, "username": "faker_kyleblair", "firstname": "Rachel",   "isadmin": false },
        { "id": 6, "username": "faker_ypage",     "firstname": "Elizabeth","isadmin": false }
    ],
    "pagination": {
        "total_items":  23,
        "total_pages":  8,
        "current_page": 2,
        "page_size":    3,
        "skip":         3,
        "limit":        3,
        "has_more":     true
    }
}
```

### Last Page Example

```
Request:  GET /api/users?page=8&page_size=3
          (23 users, page 8 = rows 22–23, only 2 rows)
```

```json
{
    "data": [
        { "id": 22, "username": "faker_abc", ... },
        { "id": 23, "username": "faker_xyz", ... }
    ],
    "pagination": {
        "total_items":  23,
        "total_pages":  8,
        "current_page": 8,
        "page_size":    3,
        "skip":         21,
        "limit":        3,
        "has_more":     false
    }
}
```

---

## ⚠️ Why `.order_by()` is REQUIRED

Without a consistent sort order, the database can return rows in **any order** on each request (especially after inserts/deletes). This causes issues like users appearing on multiple pages or being skipped.

**Always use `.order_by()` in your queries!**

```python
# WRONG — unpredictable order, same rows may repeat across pages
# select(models.User).offset(10).limit(10)

# CORRECT — stable, consistent order guaranteed
select(models.User).order_by(models.User.id).offset(10).limit(10)

# You can also order by other columns:
.order_by(models.User.username)          # alphabetical
.order_by(models.User.id.desc())         # newest first (descending)
.order_by(models.User.firstname, models.User.id)  # multi-column sort
```

---

## 🔁 How to Apply Pagination to Any Other Endpoint

The same 5-step pattern applies to **any** list endpoint. Here's the template:

### Step A — Add a `Paginated<Model>Response` schema in `schemas.py`

```python
# In schemas.py — add this AFTER Pagination class, BEFORE the endpoint file imports it
class PaginatedWishesResponse(BaseModel):
    data:       list[WishResponse]   # replace with your response model
    pagination: Pagination
```

### Step B — Apply the 5-step pattern in your router

```python
import math
from fastapi import Query
from sqlalchemy import func, select

@router.get('', response_model=PaginatedWishesResponse)
async def get_wishes(
    db: ...,
    current_user: ...,
    page:      int = Query(default=1,  ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
):
    # Step 1 — skip
    skip = (page - 1) * page_size

    # Step 2 — count
    total_items = (
        await db.execute(select(func.count()).select_from(models.Wish))
    ).scalar()

    # Step 3 — fetch slice
    result = await db.execute(
        select(models.Wish)
        .order_by(models.Wish.id)   # always order!
        .offset(skip)
        .limit(page_size)
    )
    items = result.scalars().all()

    # Step 4 — total pages
    total_pages = math.ceil(total_items / page_size) if total_items > 0 else 1

    # Step 5 — return
    return PaginatedWishesResponse(
        data=list(items),
        pagination=Pagination(
            total_items=total_items,
            total_pages=total_pages,
            current_page=page,
            page_size=page_size,
            skip=skip,
            limit=page_size,
            has_more=page < total_pages,
        )
    )
```

**Checklist for each new endpoint:**
- Add `Paginated<Model>Response` class in `schemas.py` (after `Pagination`)
- Import `math` and `Query` in the router file
- Add `page` and `page_size` query params
- Run `SELECT COUNT(*)` for `total_items`
- Use `.order_by().offset().limit()` on your query
- Convert result with `list()`
- Return the `Paginated<Model>Response`

---

## ❗ Edge Cases to Handle

| Scenario | What happens | Handled by |
|----------|-------------|------------|
| DB is empty (`total_items=0`) | `total_pages = 1`, `data = []`, `has_more = False` | `if total_items > 0 else 1` |
| Client requests page beyond last (e.g. `page=99` when only 3 exist) | `data = []` (SQL returns no rows), `has_more = False` | SQL `OFFSET` returns empty |
| `page_size` exactly divides `total_items` (e.g. 20 items, 10 per page) | `total_pages = 2` exactly, last page is full | `ceil(20/10) = 2` |
| Single item in DB | `total_pages = 1`, `has_more = False`, `data = [that_item]` | handled naturally |

---

## 🔄 Pagination vs Other Strategies

| Strategy            | How it works                | Pros                    | Cons                        | Best for                  |
|---------------------|----------------------------|-------------------------|-----------------------------|---------------------------|
| Offset pagination   | `OFFSET N LIMIT M`          | Simple, works with any sort | Slow on huge tables (DB scans skipped rows) | Admin panels, small-medium datasets |
| Cursor pagination   | Client sends last-seen ID: `?after_id=50` | Very fast, no row scanning | Can't jump to arbitrary pages | Infinite scroll, social feeds |
| Keyset pagination   | Filter: `WHERE id > last_id LIMIT M` | Fastest, no offset scanning | Complex queries | Large datasets, high performance |

Offset pagination works well because:
- Your datasets (users, wishes) are small-medium
- Admin panels need "jump to page N" functionality
- It's simple to implement and understand

---

## 🆚 Comparison with Django REST Framework

In Django (DRF), pagination is configured globally in `settings.py`:

```python
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10
}
```

DRF then automatically wraps responses:
```json
{
    "count":    23,
    "next":     "http://localhost/api/users/?page=3",
    "previous": "http://localhost/api/users/?page=1",
    "results":  [ ...10 users... ]
}
```

**FastAPI equivalent (what we built):**
```json
{
    "data":       [ ...10 users... ],
    "pagination": { "total_items": 23, "total_pages": 3, "has_more": true, ... }
}
```

**Key differences:**

| Feature                | Django DRF                | FastAPI (ours)           |
|------------------------|---------------------------|--------------------------|
| Setup                  | Global `settings.py` config | Per-endpoint `Query` params |
| Response field name    | `results`                 | `data`                   |
| Navigation             | `next` / `previous` full URLs | `current_page` + `has_more` |
| Total count field      | `count`                   | `total_items`            |
| Extra metadata         | Limited                   | Full (`skip`, `limit`, `total_pages`, etc.) |
| Auto-applied           | Yes (if configured)       | No — must add to each endpoint |

---

## 🧠 Frontend Usage (How the UI Uses the Response)

```javascript
async function fetchUsers(page = 1, pageSize = 10) {
    const response = await fetch(`/api/users?page=${page}&page_size=${pageSize}`, {
        headers: { 'Authorization': `Bearer ${token}` }
    });
    const json = await response.json();

    const { data, pagination } = json;

    // 1. Render the user rows for this page
    renderUserTable(data);

    // 2. Show page info label: "Page 2 of 8 (23 total users)"
    pageLabel.textContent =
        `Page ${pagination.current_page} of ${pagination.total_pages} (${pagination.total_items} total)`;

    // 3. Enable / disable Previous button
    prevButton.disabled = pagination.current_page <= 1;

    // 4. Enable / disable Next button
    nextButton.disabled = !pagination.has_more;

    // 5. Store current state for next/prev click handlers
    currentPage = pagination.current_page;
    currentPageSize = pagination.page_size;
}

// Previous page
prevButton.onclick = () => fetchUsers(currentPage - 1, currentPageSize);

// Next page
nextButton.onclick = () => fetchUsers(currentPage + 1, currentPageSize);
```

---

## 📌 Query Parameter Constraints (Swagger Validation)

```python
page:      int = Query(default=1,  ge=1)          # ge = Greater than or Equal to
page_size: int = Query(default=10, ge=1, le=100)  # le = Less than or Equal to
```

| Constraint | Full name              | Meaning           | Example violation         |
|------------|-----------------------|-------------------|--------------------------|
| `ge=1`     | Greater than or Equal | Value must be ≥ 1 | `page=0` → 422 error     |
| `le=100`   | Less than or Equal   | Value must be ≤ 100 | `page_size=500` → 422 error |
| `gt=0`     | Greater Than         | Value must be > 0 (strictly) | `page=0` → 422 error     |
| `lt=101`   | Less Than            | Value must be < 101 | `page_size=101` → 422 error |

FastAPI validates these **before your function runs** — if the value is invalid, it returns a `422 Unprocessable Entity` error automatically. You don't need to write any validation code.

---

## Common Mistakes (and Fixes)

```python
# MISTAKE 1: Forgetting .order_by() — results are unpredictable
# select(models.User).offset(skip).limit(page_size)  # WRONG: unpredictable order

# FIX: Always add .order_by()
select(models.User).order_by(models.User.id).offset(skip).limit(page_size)

# ------------------------------------------------------------------------------

# MISTAKE 2: Not converting Sequence → list (type warning / validation error)
# return PaginatedUsersResponse(data=users, ...)  # WRONG: type warning/validation error

# FIX: Always wrap with list()
return PaginatedUsersResponse(data=list(users), ...)

# ------------------------------------------------------------------------------

# MISTAKE 3: Dividing by zero when DB is empty
# total_pages = math.ceil(total_items / page_size)   # WRONG: ZeroDivisionError if page_size=0 or confusing 0 pages if total=0
# FIX: Guard against empty table
total_pages = math.ceil(total_items / page_size) if total_items > 0 else 1

# ------------------------------------------------------------------------------

# MISTAKE 4: Using page=0 instead of page=1 for the first page
# skip = page * page_size          # WRONG: page=0 → skip=0 but confusing for API users

# FIX: Use 1-based pages (more natural for users)
skip = (page - 1) * page_size    # page=1 → skip=0 intuitive

# ------------------------------------------------------------------------------

# MISTAKE 5: Defining PaginatedUsersResponse BEFORE Pagination
# class PaginatedUsersResponse(BaseModel):
#     pagination: Pagination   # WRONG: NameError! Pagination not defined yet

# FIX: Define Pagination first in schemas.py
class Pagination(BaseModel): ...
class PaginatedUsersResponse(BaseModel):
    pagination: Pagination   # Pagination already known
```

---

> 💡 **Quick Reference Cheat Sheet**
> ```
> skip        = (page - 1) × page_size
> total_pages = ceil(total_items / page_size)   [or 1 if total_items = 0]
> has_more    = current_page < total_pages
>
> SQL:  SELECT * FROM table ORDER BY id OFFSET skip LIMIT page_size
>
> Defaults:  page=1, page_size=10, max page_size=100
> Errors:    page=0 → 422,  page_size=0 → 422,  page_size > 100 → 422
> ```
