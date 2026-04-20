# JavaScript + FastAPI CRUD Guide
### Complete beginner guide — every file, every linkage, every step explained

---

## 📌 PART 1 — The Big Question: Forms or JavaScript?

This is the most important concept to understand before anything else.

| | Django | FastAPI |
|---|---|---|
| **How pages are served** | Django renders pages AND handles form data on the server | FastAPI is **API-first** — it only speaks JSON, not form data |
| **How you submit data** | `<form method="POST">` → Django receives `form.cleaned_data` | `fetch()` in JavaScript → sends a JSON body to the API |
| **Backend receives** | `application/x-www-form-urlencoded` (text key=value pairs) | `application/json` (structured data) |
| **Typical workflow** | Form → POST to Django view → server redirects | Button click → JS builds JSON → fetch() to API → toast notification |

**Conclusion:** In FastAPI, you use **JavaScript's `fetch()`** instead of HTML form submits.
`fetch()` sends JSON — which is exactly what Pydantic schemas expect.
This is the same approach used in React, Vue, Angular, or any modern frontend.

---

## 📁 PART 2 — Every File and What It Does

```
D:\FASTAPI\
│
├── main.py                  ← THE CENTRAL HUB — starts the server, connects everything
│                              • Creates the FastAPI app
│                              • Mounts /static → serves css, js, images
│                              • Registers routers at their URL prefixes
│                              • Connects the Jinja2 template engine
│
├── routers/
│   ├── users.py             ← All User API endpoints (GET/POST/PATCH/DELETE)
│   └── wish.py              ← All Wish API endpoints (GET/POST/PUT/PATCH/DELETE)
│
├── schemas.py               ← Pydantic schemas — define what JSON the API accepts/returns
│                              • UserCreate, UserPatch, UserResponse
│                              • WishCreate, WishUpdate, WishPatch, WishResponse
│
├── models.py                ← SQLAlchemy ORM models — define the DB table structure
│                              • User table, Wish table, WishItem table
│
├── database.py              ← DB connection setup — creates the async engine + session
│
├── validations.py           ← Pydantic models used inside schemas (user, wishlist classes)
│
├── templates/
│   ├── base.html            ← Parent template — navbar, Bootstrap CSS/JS, loads api.js
│   └── home.html            ← Dashboard page — extends base.html, has all modals + JS
│
└── static/
    ├── css/home.css         ← Your custom CSS styles
    └── js/api.js            ← NEW: all fetch() CRUD functions for Users and Wishes
```

---

## 🔗 PART 3 — How Every File Links to Every Other File

This is the complete linkage chain. Read this once carefully.

```
                        ┌─────────────────────────────────────────────────┐
                        │                   main.py                        │
                        │                                                   │
                        │  app = FastAPI()                                  │
                        │  app.mount("/static", StaticFiles("static"))      │ ← makes api.js accessible
                        │  templates = Jinja2Templates("templates")         │ ← connects template folder
                        │  app.include_router(users.router,                 │ ← attaches /api/users/...
                        │      prefix="/api/users")                         │
                        │  app.include_router(wish.router,                  │ ← attaches /api/wish/...
                        │      prefix="/api/wish")                          │
                        └──────┬──────────┬──────────────┬─────────────────┘
                               │          │              │
                    ┌──────────▼──┐  ┌────▼──────┐  ┌───▼───────────────────┐
                    │ routers/    │  │ routers/  │  │ templates/home.html    │
                    │ users.py    │  │ wish.py   │  │                        │
                    │             │  │           │  │ extends base.html      │
                    │ /create     │  │ /create   │  │ Jinja2 renders users   │
                    │ /{user_id}  │  │ /{user_id}│  │ from DB into HTML      │
                    │ /delete/... │  │ /{wish_id}│  │ → data-user-id="3"     │
                    └──────┬──────┘  └────┬──────┘  └───────────┬───────────┘
                           │              │                      │
                    ┌──────▼──────────────▼──┐         ┌────────▼────────────┐
                    │     schemas.py          │         │   base.html         │
                    │                        │         │                     │
                    │  UserCreate            │         │  loads Bootstrap CSS │
                    │  UserPatch             │         │  loads Bootstrap JS  │
                    │  WishCreate            │         │  loads api.js  ←─────┼── static/js/api.js
                    │  WishPatch  etc.       │         │                     │
                    └──────┬─────────────────┘         └─────────────────────┘
                           │
                    ┌──────▼──────────┐
                    │   models.py     │
                    │                 │
                    │  User table     │
                    │  Wish table     │
                    │  WishItem table │
                    └──────┬──────────┘
                           │
                    ┌──────▼──────────┐
                    │  database.py    │
                    │  fastpi.db      │ ← SQLite database file
                    └─────────────────┘
```

---

## 🖥️ PART 4 — How to Start the Server

Run this from the `D:\FASTAPI` folder:

```powershell
cd D:\FASTAPI
python main.py
```

Then open your browser at: **http://127.0.0.1:8001/homepage**

Other useful URLs:
- **http://127.0.0.1:8001/docs** → Swagger UI — test all API endpoints interactively
- **http://127.0.0.1:8001/api/users** → raw JSON of all users
- **http://127.0.0.1:8001/api/wish** → raw JSON of all wishes

> **How does `python main.py` start the server?**
> At the bottom of `main.py`:
> ```text
> if __name__ == "__main__":
>     uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=False)
> ```
> `uvicorn` is the ASGI server that runs the FastAPI app.
> `"main:app"` means "the `app` variable inside `main.py`".
> `port=8001` means the server listens on port 8001.

---

## 🏗️ PART 5 — The 5-Layer Architecture

Every action (e.g. "Create User") travels through exactly these 5 layers:

```
LAYER 1: BROWSER (HTML + JavaScript)
─────────────────────────────────────────────────────────────────────────────
  File: templates/home.html  +  static/js/api.js

  What happens: User clicks "Create User" button → Bootstrap modal opens →
  User fills form → JS collects values → calls createUser(data) from api.js
  → fetch() builds an HTTP POST request with JSON body


LAYER 2: HTTP REQUEST (network)
─────────────────────────────────────────────────────────────────────────────
  POST /api/users/create
  Headers: Content-Type: application/json
  Body:    {"username":"john","firstname":"John",...}

  This travels from browser → server (same machine during development)


LAYER 3: FASTAPI ROUTER (Python)
─────────────────────────────────────────────────────────────────────────────
  File: routers/users.py  (registered in main.py with prefix="/api/users")

  FastAPI matches the URL "/api/users/create" to the @router.post("/create")
  function. The JSON body is automatically parsed into a UserCreate object.


LAYER 4: PYDANTIC VALIDATION + DATABASE
─────────────────────────────────────────────────────────────────────────────
  File: schemas.py  (defines UserCreate)
  File: models.py   (defines User SQLAlchemy model)
  File: database.py (provides the async DB session)

  Pydantic validates all fields (required, types, password match, etc.)
  If valid → SQLAlchemy saves to fastpi.db → returns UserResponse JSON


LAYER 5: HTTP RESPONSE (network → browser)
─────────────────────────────────────────────────────────────────────────────
  201 Created
  Body: {"id":1,"username":"john","firstname":"John",...}

  JS receives this → shows green toast → reloads page after 1.5s
  The page reload triggers a new GET /homepage → Jinja2 re-renders the
  users table with the new user included
```

---

## 🌉 PART 6 — The Jinja2 → JavaScript Data Bridge

This is the key concept that connects your Python/DB data to the JavaScript buttons.

When you visit `/homepage`, FastAPI runs this Python code:
```text
# main.py
@app.get("/homepage")
async def html_response(request: Request, db: ...):
    users_result = await db.execute(select(models.User)...)
    all_users = users_result.scalars().all()
    return templates.TemplateResponse(request, "home.html", {"users": all_users})
```

Jinja2 receives `all_users` (a Python list of User objects from the database) and renders `home.html`.

In `home.html`, this Jinja2 template code:
```html
{% for user in users %}
<button class="update-user-btn"
        data-user-id="{{ user.id }}"
        data-bio="{{ user.bio | e }}"
        data-isactive="{{ 'true' if user.isactive else 'false' }}">
    Update
</button>
{% endfor %}
```

Becomes this actual HTML sent to the browser (with real DB values substituted):
```html
<button class="update-user-btn"
        data-user-id="3"
        data-bio="I love coding"
        data-isactive="true">
    Update
</button>
```

And JavaScript reads those values back:
```javascript
// In home.html <script> block — event delegation catches all button clicks
document.addEventListener("click", function(e) {
    const btn = e.target.closest(".update-user-btn");
    if (btn) {
        const userId   = btn.dataset.userId;               // "3"            ← from {{ user.id }}
        const bio      = btn.dataset.bio;                  // "I love coding" ← from {{ user.bio }}
        const isactive = btn.dataset.isactive === "true";  // true            ← from Python bool
        // ... open modal pre-filled with this data
    }
});
```

**The complete chain:**
```
DB (fastpi.db) → SQLAlchemy (models.py) → Jinja2 (home.html) → HTML data-* attr → JS dataset.*
     User.id=3  →   user.id  attribute  →  {{ user.id }}     →  data-user-id="3" → dataset.userId
```

---

## 🔌 PART 7 — How `main.py` Builds the URLs

This is why `/api/users/create` works. In `main.py`:

```text
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(wish.router,  prefix="/api/wish",  tags=["wish"])
```

And in `routers/users.py`:
```text
router = APIRouter()

@router.get('')                         # → GET  /api/users
@router.post('/create')                 # → POST /api/users/create
@router.patch('/{user_id}')             # → PATCH /api/users/{user_id}
@router.delete('delete/{user_id}')      # → DELETE /api/users/delete/{user_id}
```

**Formula: `prefix` from `main.py` + `path` from `router.method()` = full URL**

```
prefix="/api/users"  +  "/create"       =  POST   /api/users/create
prefix="/api/users"  +  "/{user_id}"    =  PATCH  /api/users/{user_id}
prefix="/api/users"  +  "delete/{...}"  =  DELETE /api/users/delete/{user_id}
prefix="/api/wish"   +  "/create"       =  POST   /api/wish/create
prefix="/api/wish"   +  "/{wish_id}"    =  DELETE /api/wish/{wish_id}
```

---

## 📦 PART 8 — How `api.js` Gets Loaded

**Step 1** — `main.py` mounts the static folder:
```text
app.mount("/static", StaticFiles(directory="static"), name="static")
```
This tells FastAPI: "serve everything in the `static/` folder at the `/static/` URL".
So `static/js/api.js` becomes accessible at `http://127.0.0.1:8001/static/js/api.js`.

**Step 2** — `base.html` loads it on every page:
```html
<!-- Bootstrap JS must load FIRST — api.js uses bootstrap.Modal and bootstrap.Toast -->
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

<!-- api.js loads AFTER Bootstrap — so bootstrap.Modal is available when api.js runs -->
<script src="{{ url_for('static', path='js/api.js') }}"></script>
```

`{{ url_for('static', path='js/api.js') }}` is Jinja2 syntax that generates `/static/js/api.js`.

Since `base.html` is the **parent of every page** (all templates do `{% extends "base.html" %}`), `api.js` is automatically available on every page. All its functions (`createUser`, `patchUser`, `deleteUser`, etc.) become global JavaScript functions.

**Load order matters — Bootstrap must come before api.js:**
```
1. Bootstrap CSS   (CDN)       → visual styles
2. home.css        (your CSS)  → your overrides
3. Bootstrap JS    (CDN)       → provides bootstrap.Modal, bootstrap.Toast ← api.js needs this
4. api.js          (your JS)   → can safely use bootstrap.Toast inside showToast()
5. <script> in home.html       → can safely call createUser(), patchUser() etc.
```

---

## 📦 PART 9 — Pydantic Schema ↔ JavaScript Object Mapping

Every JavaScript object you send via `fetch()` must exactly match the Pydantic schema field by field.

### UserCreate (`POST /api/users/create`)

```text
# schemas.py — what FastAPI expects
class UserCreate(BaseModel):
    username:           str            = Field(min_length=1, max_length=25)  # required
    firstname:          str            = Field(...)                           # required
    lastname:           str            = Field(...)                           # required
    password:           SecretStr      = Field(...)                           # required
    confirmed_password: SecretStr      = Field(...)                           # required, must match
    bio:                Optional[str]  = Field("")                            # required if isactive=True
    isactive:           Optional[bool] = Field(True)                          # default: true
```

```javascript
// api.js — what JS sends — must match field for field
const data = {
    username:           "johndoe",      // ← maps to username field
    firstname:          "John",         // ← maps to firstname field
    lastname:           "Doe",          // ← maps to lastname field
    password:           "secret123",    // ← maps to password (SecretStr)
    confirmed_password: "secret123",    // ← maps to confirmed_password
    bio:                "Hello!",       // ← maps to bio
    isactive:           true            // ← maps to isactive (JS boolean)
};
```

### UserPatch (`PATCH /api/users/{user_id}`)

```text
# schemas.py
class UserPatch(BaseModel):
    password:           Optional[str]  = Field(...)    # Field(...) = REQUIRED even in PATCH
    confirmed_password: Optional[str]  = Field(...)    # REQUIRED, must match password
    bio:                Optional[str]  = Field("")     # optional, has default ""
    isactive:           Optional[bool] = Field(True)   # optional, has default True
```

```javascript
// Must always send password + confirmed_password (they are Field(...) = required)
const data = {
    password:           "newpassword",
    confirmed_password: "newpassword",
    bio:                "Updated bio",   // optional
    isactive:           true             // optional
};
```

### WishCreate (`POST /api/wish/create`)

```text
# schemas.py
class WishCreate(BaseModel):
    user_id:           int                                         # required — must be existing user ID
    astrology_message: str                                         # required
    status:            Literal["pending","completed","cancelled"]  # default: "pending"
    wish_list:         dict[str, wishlist]                         # optional, default: {}
```

```javascript
const data = {
    user_id:           1,
    astrology_message: "Great day ahead!",
    status:            "pending",
    wish_list: {                                    // dict[str, wishlist]
        "Personal": { item1: "Book", item2: "Pen",    item3: "Laptop" },
        "Fitness":  { item1: "Mat",  item2: "Bottle", item3: "Gloves" }
        //  ^key       ^wishlist object — item1, item2, item3 all required
    }
};
```

### WishPatch (`PATCH /api/wish/{user_id}?wish_id={wish_id}`)

```text
# schemas.py
class WishPatch(BaseModel):
    astrology_message: Optional[str]                                         = None   # send ONLY if changing
    status:            Optional[Literal["pending","completed","cancelled"]]   = None   # send ONLY if changing
    wish_list:         Optional[dict[str, wishlist]]                          = None   # send ONLY if changing
```

```javascript
// True PATCH — only include what you want to change, omit the rest
const data = { status: "completed" };   // only status changes, message stays untouched
```

---

## 📄 PART 10 — api.js Structure

```
api.js
├── apiFetch(url, options)           ← base wrapper used by ALL functions below
│     • adds Content-Type: application/json header automatically
│     • checks if response is ok (2xx) — throws Error with detail if not
│     • handles 204 No Content (DELETE returns no body → returns null)
│     • calls response.json() and returns parsed data
│
├── showToast(message, type)         ← Bootstrap 5 toast notification helper
│     • type = "success" (green) | "danger" (red) | "warning" (yellow) | "info" (blue)
│     • auto-disappears after 3.5 seconds
│     • creates the container <div> automatically — no HTML needed in templates
│
├── ─── USERS ───────────────────────────────────────────────────────────────
├── getUsers(userId = null)          ← GET  /api/users
│     • getUsers()       → all users
│     • getUsers(3)      → single user id=3 (still returns array)
│
├── createUser(data)                 ← POST /api/users/create
│     • data must match UserCreate schema (all fields required)
│
├── patchUser(userId, data)          ← PATCH /api/users/{user_id}
│     • data must match UserPatch (password + confirmed_password required)
│
├── deleteUser(userId)               ← DELETE /api/users/delete/{user_id}
│     • returns null (204 No Content — no body)
│
└── ─── WISHES ──────────────────────────────────────────────────────────────
    ├── getWishes({ wishId = null, userId = null })
    │     • getWishes()              → all wishes
    │     • getWishes({ wishId: 3 }) → single wish id=3
    │     • getWishes({ userId: 2 }) → all wishes for user id=2
    │
    ├── createWish(data)             ← POST /api/wish/create
    │     • data must match WishCreate (user_id required)
    │
    ├── updateWish(userId, wishId, data)  ← PUT  /api/wish/{user_id}?wish_id={wish_id}
    │     • ALL fields required (astrology_message, status, wish_list)
    │
    ├── patchWish(userId, wishId, data)   ← PATCH /api/wish/{user_id}?wish_id={wish_id}
    │     • send ONLY the fields you want to change
    │
    └── deleteWish(wishId)          ← DELETE /api/wish/{wish_id}
          • returns null (204 No Content)
```

---

## 🧠 PART 11 — Core Concept: How `fetch()` Works

```
                    YOUR PAGE (browser)
                          │
              User clicks "Create User" button
                          │
               Bootstrap modal opens (popup)
               User fills form fields
                          │
         form submit event fires → e.preventDefault()
         (stops browser from doing a page reload)
                          │
                JS builds a JSON object from form values:
                {username: "john", firstname: "John", ...}
                          │
             fetch("/api/users/create", {
                 method: "POST",
                 headers: {"Content-Type": "application/json"},
                 body: JSON.stringify(data)   ← object → JSON string
             })
                          │
                HTTP POST request sent to server
                          │
               FastAPI (main.py) receives request
               → routes to routers/users.py @router.post('/create')
               → JSON body parsed into UserCreate by Pydantic
               → validated (passwords match, bio not empty, etc.)
               → SQLAlchemy saves User to fastpi.db
               → returns UserResponse JSON with 201 status
                          │
             fetch() gets the response back
             apiFetch() checks response.ok → true
             apiFetch() calls response.json() → parsed object
                          │
           showToast("✅ User created!", "success")   ← green toast
           modal.hide()
           setTimeout(() => location.reload(), 1500)  ← reload after 1.5s
                          │
             GET /homepage fires → Jinja2 re-runs the query
             → new user appears in the table ✅
```

---

## 👤 PART 12 — USER CRUD Step by Step

### ✅ Create User — `POST /api/users/create`

**Schema fields (from `schemas.py` → `UserCreate`):**
```
{
  "username":           "johndoe",      // required, max 25 chars, must be unique in DB
  "firstname":          "John",         // required
  "lastname":           "Doe",          // required
  "password":           "secret123",    // required (SecretStr — stored securely)
  "confirmed_password": "secret123",    // required, must match password exactly
  "bio":                "Hello world!", // required IF isactive = true
  "isactive":           true            // optional, default: true
}
```

**Model validator rules** (checked by Pydantic in `schemas.py`):
- `password != confirmed_password` → `422 Validation Error`
- `username == firstname` → `422 Validation Error`
- `isactive = true` AND `bio` is empty → `422 Validation Error`

**JavaScript call:**
```javascript
const data = {
    username:           "johndoe",
    firstname:          "John",
    lastname:           "Doe",
    password:           "secret123",
    confirmed_password: "secret123",
    bio:                "Hello world!",
    isactive:           true
};
const newUser = await createUser(data);
// newUser = { id: 1, username: "johndoe", firstname: "John", ... }
```

**Step-by-step modal flow:**
```
1. "Create User" button (id="createUserBtn") clicked
      ↓
2. JS resets the form and opens #createUserModal via bootstrap.Modal().show()
      ↓
3. User fills in all fields → clicks "Create User" inside modal
      ↓
4. form#createUserForm "submit" event fires
      ↓
5. e.preventDefault() — browser does NOT reload the page
      ↓
6. JS reads each input:
   document.getElementById("newUsername").value   → "johndoe"
   document.getElementById("newPassword").value   → "secret123"
   document.getElementById("newIsactive").checked → true
      ↓
7. Calls createUser(data)  [defined in api.js]
      ↓
8. apiFetch("POST", "/api/users/create", body=JSON string)
      ↓
9. FastAPI → routers/users.py → @router.post('/create')
   prefix="/api/users" + "/create" = /api/users/create ✅
   → UserCreate validates → saves to DB → returns UserResponse
      ↓
10. showToast("✅ User created!", "success")  modal closes  page reloads after 1.5s
```

---

### ✏️ Update User (PATCH) — `PATCH /api/users/{user_id}`

> ⚠️ **PATCH vs PUT:**
> - **PATCH** = partial update — only send the fields you want to change
> - **PUT** = full update — you must send ALL fields, even unchanged ones
>
> ⚠️ **UserPatch special note:** Even though this is a PATCH endpoint, `password` and `confirmed_password` are declared as `Field(...)` (required) in `UserPatch`. **You must always send both password fields** even if you only want to update the bio. Only `bio` and `isactive` have defaults.

**JavaScript call:**
```javascript
const userId = 3;   // comes from data-user-id on the button
const data = {
    password:           "newpassword",    // required by schema
    confirmed_password: "newpassword",    // required, must match
    bio:                "Updated bio",    // optional
    isactive:           true              // optional
};
const updated = await patchUser(userId, data);
// → PATCH /api/users/3
```

**Step-by-step modal flow:**
```
1. "Update" button clicked (class="update-user-btn")
      ↓
2. Event delegation reads data-* attributes from the button:
   btn.dataset.userId   → "3"         ← came from {{ user.id }} in Jinja2
   btn.dataset.bio      → "Old bio"   ← came from {{ user.bio | e }}
   btn.dataset.isactive → "true"      ← came from {{ 'true' if user.isactive else 'false' }}
      ↓
3. Pre-fills the update modal:
   document.getElementById("updateUserId").value     = "3"
   document.getElementById("updateBio").value        = "Old bio"
   document.getElementById("updateIsactive").checked = true
      ↓
4. #updateUserModal opens with current values already filled in
      ↓
5. User changes password + anything else → submits
      ↓
6. Calls patchUser(3, data) → PATCH /api/users/3
      ↓
7. routers/users.py → @router.patch('/{user_id}')
   → finds user id=3 → updates only the sent fields → returns UserResponse
```

---

### 🗑️ Delete User — `DELETE /api/users/delete/{user_id}`

**JavaScript call:**
```javascript
await deleteUser(3);
// → DELETE /api/users/delete/3
// returns null — 204 No Content (server deleted it, sends no body back)
```

**Step-by-step modal flow:**
```
1. "Delete" button clicked (class="delete-user-btn")
      ↓
2. JS reads btn.dataset.userId ("3") and btn.dataset.username ("johndoe")
      ↓
3. #deleteUserModal opens: "Delete user johndoe? This cannot be undone."
      ↓
4. "Yes, Delete" button (id="confirmDeleteUserBtn") clicked
      ↓
5. deleteUser(3) → DELETE /api/users/delete/3
      ↓
6. routers/users.py → @router.delete('delete/{user_id}')
   → finds user → deletes from DB → returns 204 No Content
      ↓
7. apiFetch sees status 204 → returns null (no body to parse)
   showToast("✅ User deleted!", "success")   page reloads
```

---

## ⭐ PART 13 — WISH CRUD Step by Step

### ✅ Create Wish — `POST /api/wish/create`

```javascript
const data = {
    user_id:           1,                   // required — user MUST exist in DB first
    astrology_message: "Great day ahead!",  // required
    status:            "pending",           // "pending" | "completed" | "cancelled"
    wish_list: {                            // optional — can send {} or omit
        "Personal": { item1: "Book", item2: "Pen",    item3: "Laptop" },
        "Fitness":  { item1: "Mat",  item2: "Bottle", item3: "Gloves" }
        //  ^name        ^wishlist model — item1, item2, item3 all required
    }
};
const newWish = await createWish(data);
```

### ✏️ Patch Wish — `PATCH /api/wish/{user_id}?wish_id={wish_id}`

URL has **two** identifiers — `user_id` in the path AND `wish_id` as a query param:

```javascript
// Example 1 — change ONLY the status
const data = { status: "completed" };
const results = await patchWish(userId, wishId, data);

// Example 2 — change ONLY the message
const data2 = { astrology_message: "Updated message" };
const results2 = await patchWish(userId, wishId, data2);

// Example 3 — change both
const data3 = { astrology_message: "New message", status: "cancelled" };
const results3 = await patchWish(userId, wishId, data3);
```

**How `patchWish` builds the URL** (in `api.js`):
```javascript
async function patchWish(userId, wishId, data) {
    return apiFetch(`/api/wish/${userId}?wish_id=${wishId}`, {
        method: "PATCH",
        body:   JSON.stringify(data),
    });
    // patchWish(2, 5, data) → PATCH /api/wish/2?wish_id=5
    //                                ─────────── ──────────
    //                                path param  query param
}
```

### 🔄 Full Update (PUT) — `PUT /api/wish/{user_id}?wish_id={wish_id}`

```javascript
// PUT requires ALL fields — unlike PATCH which only needs changed fields
const data = {
    astrology_message: "Full update message",   // required
    status:            "completed",             // required
    wish_list: {                                // required (can be {})
        "Personal": { item1: "Book", item2: "Pen", item3: "Laptop" }
    }
};
const results = await updateWish(userId, wishId, data);
```

### 🗑️ Delete Wish — `DELETE /api/wish/{wish_id}`

```javascript
await deleteWish(5);   // → DELETE /api/wish/5  → returns null (204)
```

---

## 🧩 PART 14 — The Modal Pattern in Detail

```
HTML button (home.html)                     JavaScript (home.html <script> block)
──────────────────────────────────          ─────────────────────────────────────────────
<button                                     // ONE listener handles ALL button clicks
  class="update-user-btn"    ◄──────────── document.addEventListener("click", e => {
  data-user-id="3"                              const btn = e.target.closest(".update-user-btn");
  data-bio="Hello"                              //  ↑ .closest() finds the button even when
  data-isactive="true">                         //    you clicked the <i> icon inside it
  <i class="fa-solid fa-pen"></i>Update         if (btn) {
</button>                                           const id  = btn.dataset.userId;   // "3"
                                                    const bio = btn.dataset.bio;      // "Hello"
                                                    document.getElementById("updateUserId").value = id;
                                                    document.getElementById("updateBio").value   = bio;
                                                    new bootstrap.Modal(
                                                        document.getElementById("updateUserModal")
                                                    ).show();
                                                }
                                            });

HTML modal (home.html)                      JavaScript form submit handler
──────────────────────────────────          ─────────────────────────────────────────────
<div id="updateUserModal"                   document.getElementById("updateUserForm")
  class="modal fade">         ◄──────────── .addEventListener("submit", async e => {
  <form id="updateUserForm">                    e.preventDefault();    // no page reload
    <input type="hidden"                        const userId = document.getElementById("updateUserId").value;
           id="updateUserId"> ← has "3"         const data = {
    <textarea id="updateBio"> ← has "Hello"         password:           document.getElementById("updatePassword").value,
    <input id="updateIsactive">                      confirmed_password: document.getElementById("updateConfirmedPassword").value,
    <button type="submit">                           bio:                document.getElementById("updateBio").value,
  </form>                                            isactive:           document.getElementById("updateIsactive").checked,
</div>                                          };
                                                try {
                                                    await patchUser(userId, data);  // api.js
                                                    showToast("✅ Updated!", "success");
                                                    bootstrap.Modal.getInstance(
                                                        document.getElementById("updateUserModal")
                                                    ).hide();
                                                    setTimeout(() => location.reload(), 1500);
                                                } catch (err) {
                                                    showToast("❌ " + err.message, "danger");
                                                }
                                            });
```

---

## 🔔 PART 15 — Toast Notification System

`showToast(message, type)` (defined in `api.js`) creates Bootstrap 5 toasts:

```javascript
showToast("✅ User created!", "success");   // green — bottom-right corner
showToast("❌ Username taken", "danger");   // red
showToast("⚠️ No changes", "warning");     // yellow
showToast("ℹ️ Loading...", "info");         // blue
```

- Auto-disappears after **3.5 seconds**
- No HTML needed in templates — `showToast()` creates `<div id="toast-container">` automatically
- Multiple toasts stack vertically

---

## 📊 PART 16 — All API Endpoints at a Glance

| Method | Full URL | Router file | Function name | Request schema | Response schema |
|--------|----------|-------------|---------------|----------------|-----------------|
| GET | `/api/users` | `users.py` | `get_users` | — | `list[UserResponse]` |
| GET | `/api/users?user_id=1` | `users.py` | `get_users` | — | `list[UserResponse]` |
| **POST** | `/api/users/create` | `users.py` | `create_user` | `UserCreate` | `UserResponse` |
| **PATCH** | `/api/users/{user_id}` | `users.py` | `patch_user` | `UserPatch` | `UserResponse` |
| **DELETE** | `/api/users/delete/{user_id}` | `users.py` | `delete_user` | — | 204 No Content |
| GET | `/api/wish` | `wish.py` | `get_wish` | — | `list[WishResponse]` |
| GET | `/api/wish?wish_id=1` | `wish.py` | `get_wish` | — | `list[WishResponse]` |
| GET | `/api/wish?user_id=1` | `wish.py` | `get_wish` | — | `list[WishResponse]` |
| **POST** | `/api/wish/create` | `wish.py` | `create_wish` | `WishCreate` | `WishResponse` |
| **PUT** | `/api/wish/{user_id}?wish_id={wish_id}` | `wish.py` | `wish_update` | `WishUpdate` | `list[WishResponse]` |
| **PATCH** | `/api/wish/{user_id}?wish_id={wish_id}` | `wish.py` | `wish_patch` | `WishPatch` | `list[WishResponse]` |
| **DELETE** | `/api/wish/{wish_id}` | `wish.py` | `delete_wish` | — | 204 No Content |

---

## 🐛 PART 17 — Bugs Fixed in `routers/wish.py`

### Bug 1: `wish_data.user_id` in PUT and PATCH endpoints

```text
# BEFORE (broken) — WishUpdate and WishPatch schemas have NO user_id field
# accessing wish_data.user_id raises AttributeError at runtime
existing_user = await db.execute(
    select(models.User).where(models.User.id == wish_data.user_id)  # ❌
)

# AFTER (fixed) — user_id is the PATH PARAMETER injected directly by FastAPI
existing_user = await db.execute(
    select(models.User).where(models.User.id == user_id)            # ✅
)
```

Why `create_wish` did NOT have this bug:
`WishCreate` DOES have a `user_id` field (you send it in the request body).
`WishUpdate` and `WishPatch` do NOT — their `user_id` comes from the URL path instead.

### Bug 2: `.scalars().all()` chained on unawaited coroutine

```text
# BEFORE (broken)
# Python grammar parses this as: await (db.execute(q).scalars().all())
# .scalars() is called on the coroutine OBJECT before it is awaited → AttributeError
wishes = await db.execute(select(...).where(...)).scalars().all()   # ❌

# AFTER (fixed)
# Step 1: await db.execute() → get back a CursorResult object
# Step 2: THEN call .scalars().all() on the CursorResult
_q    = await db.execute(select(...).where(...))   # ✅ get CursorResult
wishes = _q.scalars().all()                        # ✅ now call scalars on it
```

---

## 🛠️ PART 18 — How to Add Your Own Endpoint (end-to-end)

Follow these steps every time you want to add a new CRUD feature:

**Step 1 — Add the Pydantic schema** (`schemas.py`)
```text
class MyThingCreate(BaseModel):
    name:  str = Field(..., description="Name of the thing")
    value: int = Field(..., description="Some value")
```

**Step 2 — Add the SQLAlchemy model** (`models.py`)
```text
class MyThing(Base):
    __tablename__ = "mything"
    id    = Column(Integer, primary_key=True, index=True)
    name  = Column(String)
    value = Column(Integer)
```

**Step 3 — Add the router** (new file `routers/mything.py`)
```text
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated
from database import get_db
import models
from schemas import MyThingCreate

router = APIRouter()

@router.post("/create", status_code=status.HTTP_201_CREATED)
async def create_thing(data: MyThingCreate, db: Annotated[AsyncSession, Depends(get_db)]):
    new_thing = models.MyThing(name=data.name, value=data.value)
    db.add(new_thing)
    await db.commit()
    await db.refresh(new_thing)
    return new_thing
```

**Step 4 — Register in `main.py`**
```text
from routers import mything
app.include_router(mything.router, prefix="/api/mything", tags=["mything"])
# → POST /api/mything/create is now live
```

**Step 5 — Add JS function** (`static/js/api.js`)
```javascript
async function createMyThing(data) {
    return apiFetch("/api/mything/create", {
        method: "POST",
        body: JSON.stringify(data),
    });
}
```

**Step 6 — Wire to a button** (in any template `<script>` block)
```javascript
document.getElementById("createThingBtn").addEventListener("click", async () => {
    const data = { name: "My thing", value: 42 };
    try {
        await createMyThing(data);
        showToast("✅ Created!", "success");
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
    }
});
```

---

## 🔧 PART 19 — Troubleshooting

| Problem | Likely cause | Fix |
|---------|-------------|-----|
| Red toast shows `"detail": [...]` array | Pydantic validation failed | Check required fields; match schema exactly |
| `404 Not Found` | Wrong URL or ID doesn't exist | Check URL matches your router; confirm ID is in DB |
| `400 Bad Request — already exists` | Username is taken | Try a different username |
| Table doesn't update after success | `location.reload()` blocked | Check DevTools console for JS errors |
| Modal doesn't open at all | Bootstrap JS not loaded | Check script order in `base.html` — Bootstrap must come before `api.js` |
| `bootstrap is not defined` | `api.js` loaded before Bootstrap | Move Bootstrap `<script>` above `api.js` in `base.html` |
| Button click does nothing | `.closest()` class name mismatch | Confirm the `class=` on the button matches what JS uses in `.closest()` |
| Password error even with matching passwords | `password != confirmed_password` validator | Both values must match exactly, including spaces |
| Bio error when creating user | `isactive=True` but `bio` is empty | Add a bio value, or uncheck "Account is Active" |
| `500 Internal Server Error` | Unhandled Python exception | Check the terminal where `python main.py` is running for the traceback |

---

## ❓ PART 20 — FAQ for JS Beginners

**Q: What is `async/await`?**
A: `async` marks a function as asynchronous (it will do things that take time, like network calls). `await` pauses execution INSIDE that function until the operation finishes — but without freezing the page. Without `await`, `fetch()` returns a Promise (a "pending result"), not the actual data.

```javascript
// Without await — wrong
const result = fetch("/api/users");    // result = Promise{pending} ← not actual data!

// With await — correct
const response = await fetch("/api/users");  // response = Response object ✅
const data     = await response.json();      // data = [{id:1,...}, {id:2,...}] ✅
```

**Q: What is `JSON.stringify(data)`?**
A: Converts a JS object `{name: "John"}` into a JSON string `'{"name":"John"}'`. `fetch()` can only send strings in the body — `JSON.stringify` does that conversion. FastAPI parses it back automatically.

**Q: What is `e.preventDefault()`?**
A: When a `<form>` submits, the browser reloads the page by default. `e.preventDefault()` cancels that so our `fetch()` call can run instead. Without it, the page reloads before the fetch completes.

**Q: What is `e.target.closest('.class')`?**
A: When you click a button that has a `<i>` icon inside it, `e.target` points to the `<i>` element — not the button. `.closest('.update-user-btn')` walks UP the DOM tree (`<i>` → `<button>`) until it finds the button with that class. This makes click handlers reliable regardless of which child element was actually clicked.

**Q: Why `data-*` attributes on buttons instead of `onclick="fn(id, bio)"`?**
A: `data-*` attributes are safer. If `bio` contains an apostrophe, `onclick="fn('It's broken')"` breaks the HTML. `data-bio="It's fine"` handles any character safely. JavaScript reads them via `element.dataset.bio` and gets the correct decoded value.

**Q: Why does the page reload after success?**
A: The users table in `home.html` is rendered by Jinja2 from DB data when the page loads. After create/update/delete, the DB changed but the HTML on screen is stale. `location.reload()` sends a new `GET /homepage` → FastAPI queries the DB again → Jinja2 re-renders → the table shows fresh data.

**Q: Can I test these functions from the browser console?**
A: Yes! Open the page, press `F12` → Console tab, then run:
```javascript
await getUsers()                    // see all users
await getWishes()                   // see all wishes
await getWishes({ userId: 1 })      // wishes for user id=1
await deleteUser(5)                 // delete user id=5 instantly
```



