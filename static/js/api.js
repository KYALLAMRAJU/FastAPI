// ╔══════════════════════════════════════════════════════════════════════════════╗
// ║  api.js — FastAPI CRUD helper                                              ║
// ║                                                                            ║
// ║  KEY CONCEPT — Why JavaScript instead of HTML forms?                      ║
// ║  ─────────────────────────────────────────────────────                     ║
// ║  Django uses HTML <form method="POST"> because Django itself renders the   ║
// ║  pages AND handles the form data on the server. FastAPI is an API-first    ║
// ║  framework — its endpoints speak JSON, not form-encoded data. So instead   ║
// ║  of a form submit (which sends text/form-data), we use JavaScript's        ║
// ║  fetch() to send JSON directly to the API. This is the modern, correct     ║
// ║  approach for ANY API-backed frontend (React, Vue, plain HTML — all use    ║
// ║  fetch() or axios to talk to APIs).                                        ║
// ║                                                                            ║
// ║  HOW fetch() WORKS IN ONE LINE                                             ║
// ║  ─────────────────────────────                                             ║
// ║  fetch(url, options) → sends an HTTP request → returns a Promise           ║
// ║  await fetch(...)    → wait for the response without blocking the page     ║
// ║  response.json()     → parse the JSON body of the response                 ║
// ╚═════════════════════════════════════════════════════════════════════════════

// ─────────────────────────────────────────────────────────────────────────────
// 1.  BASE FETCH WRAPPER
//     Every API call goes through this one function. It handles:
//       • Setting Content-Type: application/json header
//       • Checking if the response is OK (2xx status)
//       • Parsing the JSON error body when the API returns an error
//       • Handling 204 No Content (DELETE responses have no body)
// ─────────────────────────────────────────────────────────────────────────────
async function apiFetch(url, options = {}) {
    const response = await fetch(url, {
        credentials: "include",   // ← send HTTP-only cookie with every request (needed for browser-based auth)
        // Merge default headers with any extra headers passed in options
        headers: { "Content-Type": "application/json", ...options.headers },
        ...options,         // spread the rest (method, body, etc.)
    });

    if (!response.ok) {
        // API returned 4xx or 5xx — parse the FastAPI error body
        const err = await response.json().catch(() => ({ detail: response.statusText }));
        // FastAPI returns {"detail": "message"} or {"detail": [...]} for validation errors
        throw new Error(
            typeof err.detail === "string"
                ? err.detail
                : JSON.stringify(err.detail)   // validation errors are arrays
        );
    }

    if (response.status === 204) return null;   // DELETE → 204 No Content (no body)
    return response.json();                      // parse and return the JSON body
}


// ─────────────────────────────────────────────────────────────────────────────
// 2.  TOAST NOTIFICATION HELPER  (uses Bootstrap 5 toasts)
//     Call: showToast("message", "success" | "danger" | "warning" | "info")
// ─────────────────────────────────────────────────────────────────────────────
function showToast(message, type = "success") {
    // Create the container once if it does not exist
    let container = document.getElementById("toast-container");
    if (!container) {
        container = document.createElement("div");
        container.id = "toast-container";
        container.className = "toast-container position-fixed bottom-0 end-0 p-3";
        container.style.zIndex = 9999;
        document.body.appendChild(container);
    }
    const id = "toast-" + Date.now();
    container.insertAdjacentHTML("beforeend", `
      <div id="${id}" class="toast align-items-center text-bg-${type} border-0"
           role="alert" aria-live="assertive" aria-atomic="true">
        <div class="d-flex">
          <div class="toast-body">${message}</div>
          <button type="button" class="btn-close btn-close-white me-2 m-auto"
                  data-bs-dismiss="toast" aria-label="Close"></button>
        </div>
      </div>`);
    const el = document.getElementById(id);
    const toast = new bootstrap.Toast(el, { delay: 3500 });
    toast.show();
    el.addEventListener("hidden.bs.toast", () => el.remove());  // clean up after hide
}


// ══════════════════════════════════════════════════════════════════════════════
//  USERS  (/api/users/*)
//
//  Endpoints in routers/users.py:
//    GET    /api/users                 → list all users
//    GET    /api/users?user_id=<id>    → single user (returned inside a list)
//    POST   /api/users/create          → create a user
//    PATCH  /api/users/<userId>        → partial update (only fields you send)
//    DELETE /api/users/delete/<userId> → delete user (returns 204 No Content)
// ══════════════════════════════════════════════════════════════════════════════

// GET /api/users  OR  /api/users?user_id=<id>
async function getUsers(userId = null) {
    const url = userId ? `/api/users?user_id=${userId}` : "/api/users";
    return apiFetch(url);
    // Returns: array of UserResponse objects
    // { id, username, firstname, lastname, bio, isactive }
}

// POST /api/users/create
// data = {
//   username:           "johndoe",       ← required
//   bio:                "Hello!",        ← required
//   isadmin:           false            ← optional, default: false (true = admin)
//   password:           "secret123",     ← required
//   confirmed_password: "secret123",     ← required (must match password)
//   bio:                "Hello!",        ← required if isactive = true
//   isactive:           true             ← optional, default: true
// }
async function createUser(data) {
    return apiFetch("/api/users/create", {
        method: "POST",
        body: JSON.stringify(data),     // JSON.stringify converts JS object → JSON string
    });
    // Returns: UserResponse  { id, username, firstname, lastname, bio, isactive }
}

// PATCH /api/users/<userId>
// Only send fields you want to change — fields you omit stay unchanged.
//   isadmin:           false            ← optional
//   password:           "newpassword",   ← required by schema (must be sent)
//   confirmed_password: "newpassword",   ← required by schema (must match)
//   bio:                "Updated bio",   ← optional
//   isactive:           true             ← optional
// }
async function patchUser(userId, data) {
    return apiFetch(`/api/users/${userId}`, {
        method: "PATCH",
        body: JSON.stringify(data),
    });
    // Returns: UserResponse with updated fields
}

// DELETE /api/users/delete/<userId>
// Returns: null  (API sends 204 No Content — no body)
async function deleteUser(userId) {
    return apiFetch(`/api/users/delete/${userId}`, {
        method: "DELETE",
    });
}


// ══════════════════════════════════════════════════════════════════════════════
//  WISHES  (/api/wish/*)
//
//  Endpoints in routers/wish.py:
//    GET    /api/wish                            → all wishes
//    GET    /api/wish?wish_id=<id>               → single wish
//    GET    /api/wish?user_id=<id>               → all wishes for a user
//    POST   /api/wish/create                     → create a wish
//    PUT    /api/wish/<userId>?wish_id=<id>       → full update (all fields required)
//    PATCH  /api/wish/<userId>?wish_id=<id>       → partial update (only changed fields)
//    DELETE /api/wish/<wishId>                   → delete wish (204 No Content)
// ══════════════════════════════════════════════════════════════════════════════

// GET /api/wish  OR  ?wish_id=<id>  OR  ?user_id=<id>
// Usage:
//   getWishes()                       → all wishes
//   getWishes({ wishId: 3 })          → single wish with id=3
//   getWishes({ userId: 2 })          → all wishes for user id=2
async function getWishes({ wishId = null, userId = null } = {}) {
    let url = "/api/wish";
    if (wishId)       url += `?wish_id=${wishId}`;
    else if (userId)  url += `?user_id=${userId}`;
    return apiFetch(url);
    // Returns: array of WishResponse objects
}

// POST /api/wish/create
// data = {
//   user_id:           1,              ← required — user must already exist
//   astrology_message: "Great day!",   ← required
//   status:            "pending",      ← optional: "pending"|"completed"|"cancelled"
//   wish_list: {                       ← optional — named wish lists
//     "Personal":  { item1: "Book",    item2: "Pen",    item3: "Laptop" },
//     "Fitness":   { item1: "Mat",     item2: "Bottle", item3: "Gloves" }
//   }
// }
async function createWish(data) {
    return apiFetch("/api/wish/create", {
        method: "POST",
        body: JSON.stringify(data),
    });
    // Returns: WishResponse
}

// PUT /api/wish/<userId>?wish_id=<wishId>   →  full update (ALL fields must be sent)
// data = {
//   astrology_message: "Updated message",     ← required
//   status:            "completed",           ← required
//   wish_list:         { ... }                ← required (replaces all wish items)
// }
async function updateWish(userId, wishId, data) {
    return apiFetch(`/api/wish/${userId}?wish_id=${wishId}`, {
        method: "PUT",
        body: JSON.stringify(data),
    });
    // Returns: array of WishResponse (all wishes of the user after update)
}

// PATCH /api/wish/<userId>?wish_id=<wishId>  →  partial update (only changed fields)
// data = {
//   astrology_message: "Updated message",     ← optional — only include if changing
//   status:            "completed",           ← optional — only include if changing
//   wish_list:         { ... }                ← optional — only include if changing
// }
async function patchWish(userId, wishId, data) {
    return apiFetch(`/api/wish/${userId}?wish_id=${wishId}`, {
        method: "PATCH",
        body: JSON.stringify(data),
    });
    // Returns: array of WishResponse
}

// DELETE /api/wish/<wishId>
// Returns: null  (204 No Content)
async function deleteWish(wishId) {
    return apiFetch(`/api/wish/${wishId}`, {
        method: "DELETE",
    });
}


// ══════════════════════════════════════════════════════════════════════════════
//  PROFILE PICTURE  (/api/users/<userId>/profile-pic)
//
//  POST   /api/users/<userId>/profile-pic  → upload new profile picture (multipart)
//  DELETE /api/users/<userId>/profile-pic  → reset to default (removes custom pic)
// ══════════════════════════════════════════════════════════════════════════════

// POST /api/users/<userId>/profile-pic
// formData must contain the file under the key "file"
// IMPORTANT: do NOT set Content-Type manually — the browser sets it with the boundary
async function uploadProfilePic(userId, formData) {
    const response = await fetch(`/api/users/${userId}/profile-pic`, {
        method: "POST",
        credentials: "include",   // send JWT cookie
        body: formData,            // FormData — browser sets multipart/form-data automatically
    });
    if (!response.ok) {
        const err = await response.json().catch(() => ({ detail: response.statusText }));
        throw new Error(typeof err.detail === "string" ? err.detail : JSON.stringify(err.detail));
    }
    return response.json();   // returns updated UserResponse
}

// DELETE /api/users/<userId>/profile-pic
// Returns: null  (204 No Content)
async function resetProfilePic(userId) {
    return apiFetch(`/api/users/${userId}/profile-pic`, {
        method: "DELETE",
    });
}

