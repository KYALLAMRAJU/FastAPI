// =============================================================================
//  home.js — Dashboard page logic for home.html
//  Depends on: api.js (must be loaded first — provides createUser, patchUser,
//              deleteUser, createWish, patchWish, deleteWish, getWishes,
//              showToast, and bootstrap global from Bootstrap JS CDN)
// =============================================================================

// ─────────────────────────────────────────────────────────────────────────────
//  HOW THIS WORKS (for JavaScript beginners)
//  ─────────────────────────────────────────────────────────────────────────────
//  1. User clicks a button (Update / Delete / Create)
//  2. We read data stored on the button via data-* attributes (e.g. data-user-id)
//  3. We open a Bootstrap modal (popup dialog) pre-filled with that data
//  4. When the form is submitted, we call a function from api.js (e.g. patchUser())
//  5. That function uses fetch() to send a JSON request to the FastAPI backend
//  6. On success → show green toast + reload page to reflect changes
//  7. On error   → show red toast with the error message from FastAPI
// ─────────────────────────────────────────────────────────────────────────────

// ═══════════════════════════════════════════════════════════════════════════ //
//  EVENT DELEGATION — one listener handles ALL buttons via .closest()        //
//  This is better than adding individual onclick="" attributes everywhere.   //
//  document.addEventListener('click', ...) catches ALL clicks on the page.   //
//  e.target.closest('.class') finds the nearest ancestor matching .class.   //
// ═══════════════════════════════════════════════════════════════════════════ //
document.addEventListener("click", function (e) {

    // ── UPDATE USER BUTTON ─────────────────────────────────────────────────
    const updateUserBtn = e.target.closest(".update-user-btn");
    if (updateUserBtn) {
        const isadmin  = updateUserBtn.dataset.isadmin === "true";  // string → boolean
        // Read data stored on the button as HTML data-* attributes
        const userId   = updateUserBtn.dataset.userId;
        const bio      = updateUserBtn.dataset.bio;
        const isactive = updateUserBtn.dataset.isactive === "true";  // string → boolean
        // Pre-fill the modal form
        document.getElementById("updateUserId").value              = userId;
        document.getElementById("updateIsadmin").checked           = isadmin;
        document.getElementById("updatePassword").value            = "";
        document.getElementById("updateConfirmedPassword").value   = "";
        document.getElementById("updateBio").value                 = bio;
        document.getElementById("updateIsactive").checked          = isactive;
        // Open the modal
        new bootstrap.Modal(document.getElementById("updateUserModal")).show();
    }

    // ── DELETE USER BUTTON ─────────────────────────────────────────────────
    const deleteUserBtn = e.target.closest(".delete-user-btn");
    if (deleteUserBtn) {
        document.getElementById("deleteUserId").value          = deleteUserBtn.dataset.userId;
        document.getElementById("deleteUsername").textContent  = deleteUserBtn.dataset.username;
        new bootstrap.Modal(document.getElementById("deleteUserModal")).show();
    }

    // ── PATCH WISH BUTTON ──────────────────────────────────────────────────
    const patchWishBtn = e.target.closest(".patch-wish-btn");
    if (patchWishBtn) {
        const wishId = patchWishBtn.dataset.wishId;
        const userId = patchWishBtn.dataset.userId;

        // Store IDs + pre-fill text fields instantly from data-* attributes
        document.getElementById("patchWishId").value           = wishId;
        document.getElementById("patchWishUserId").value       = userId;
        document.getElementById("patchAstrologyMessage").value = patchWishBtn.dataset.message;
        document.getElementById("patchStatus").value           = patchWishBtn.dataset.status;

        // Show loading spinner in the wish list container while we fetch
        const container = document.getElementById("patchWishListContainer");
        container.innerHTML = '<div class="text-muted py-2 small"><span class="spinner-border spinner-border-sm me-1"></span>Loading existing wish items…</div>';

        // Open the modal immediately — don't wait for the fetch
        new bootstrap.Modal(document.getElementById("patchWishModal")).show();

        // Fetch current wish data → pre-populate groups as editable rows
        getWishes({ wishId: parseInt(wishId) })
            .then(wishes => {
                container.innerHTML = "";  // clear spinner
                if (wishes && wishes.length > 0 && wishes[0].wish_list) {
                    Object.entries(wishes[0].wish_list).forEach(([name, items]) => {
                        appendWishGroup(container);
                        const row = container.lastElementChild;
                        row.querySelector(".wish-group-name").value = name;
                        row.querySelector(".wish-item1").value      = items.item1 || "";
                        row.querySelector(".wish-item2").value      = items.item2 || "";
                        row.querySelector(".wish-item3").value      = items.item3 || "";
                    });
                }
            })
            .catch(() => {
                container.innerHTML = '<div class="text-warning small"><i class="fa-solid fa-triangle-exclamation me-1"></i>Could not load existing items — add groups manually below.</div>';
            });
    }

    // ── DELETE WISH BUTTON ─────────────────────────────────────────────────
    const deleteWishBtn = e.target.closest(".delete-wish-btn");
    if (deleteWishBtn) {
        document.getElementById("deleteWishId").value              = deleteWishBtn.dataset.wishId;
        document.getElementById("deleteWishIdDisplay").textContent = deleteWishBtn.dataset.wishId;
        new bootstrap.Modal(document.getElementById("deleteWishModal")).show();
    }

    // ── REMOVE WISH LIST GROUP BUTTON ──────────────────────────────────────
    const removeGroupBtn = e.target.closest(".remove-wish-group-btn");
    if (removeGroupBtn) {
        removeGroupBtn.closest(".wish-list-group").remove();
    }
});
// ── "Create User" button opens the create modal ────────────────────────────
document.getElementById("createUserBtn").addEventListener("click", function () {
    document.getElementById("createUserForm").reset();
    document.getElementById("newIsadmin").checked = false;
    document.getElementById("newIsactive").checked = true;
    new bootstrap.Modal(document.getElementById("createUserModal")).show();
});

// ── "Create Wish" button opens the create wish modal ───────────────────────
document.getElementById("createWishBtn").addEventListener("click", function () {
    document.getElementById("createWishForm").reset();
    document.getElementById("wishListContainer").innerHTML = "";  // clear any previous groups
    new bootstrap.Modal(document.getElementById("createWishModal")).show();
});

// ── "Add Wish List Group" button (Create Wish modal) ───────────────────────
document.getElementById("addWishListGroupBtn").addEventListener("click", function () {
    appendWishGroup(document.getElementById("wishListContainer"));
});

// ── "Add Wish List Group" button (Patch Wish modal) ────────────────────────
document.getElementById("addPatchWishListGroupBtn").addEventListener("click", function () {
    appendWishGroup(document.getElementById("patchWishListContainer"));
});

// ── Shared helper — creates and appends a wish group row to any container ──
function appendWishGroup(container) {
    const groupDiv = document.createElement("div");
    groupDiv.className = "wish-list-group border rounded p-3 mb-2 bg-light";
    groupDiv.innerHTML = `
        <div class="row g-2 align-items-end">
            <div class="col-12">
                <label class="form-label fw-semibold mb-1" style="font-size:0.9rem;">Group Name <span class="text-danger">*</span></label>
                <input type="text" class="form-control form-control-sm wish-group-name"
                       placeholder="e.g. Personal, Fitness, Travel">
            </div>
            <div class="col-md-4">
                <label class="form-label mb-1" style="font-size:0.85rem;">Item 1 <span class="text-danger">*</span></label>
                <input type="text" class="form-control form-control-sm wish-item1" placeholder="e.g. Book">
            </div>
            <div class="col-md-4">
                <label class="form-label mb-1" style="font-size:0.85rem;">Item 2 <span class="text-danger">*</span></label>
                <input type="text" class="form-control form-control-sm wish-item2" placeholder="e.g. Pen">
            </div>
            <div class="col-md-4">
                <label class="form-label mb-1" style="font-size:0.85rem;">Item 3 <span class="text-danger">*</span></label>
                <input type="text" class="form-control form-control-sm wish-item3" placeholder="e.g. Laptop">
            </div>
            <div class="col-12 text-end">
                <button type="button" class="btn btn-outline-danger btn-sm remove-wish-group-btn">
                    <i class="fa-solid fa-trash me-1"></i>Remove Group
                </button>
            </div>
        </div>`;
    container.appendChild(groupDiv);
}

// =============================================================================
//  FORM SUBMIT HANDLERS
//  Each form's submit event is intercepted with e.preventDefault() so the
//  browser does NOT do a traditional page reload. Instead, we call our fetch()
//  functions from api.js, wait for the result, and show a toast notification.
// =============================================================================

// ── CREATE USER ────────────────────────────────────────────────────────────
document.getElementById("createUserForm").addEventListener("submit", async function (e) {
    e.preventDefault();   // stop the browser from doing a normal form submit
    const btn = document.getElementById("createUserSubmitBtn");
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Creating...';

    // Build the JSON body that matches the UserCreate Pydantic schema
    const data = {
        username:           document.getElementById("newUsername").value,
        firstname:          document.getElementById("newFirstname").value,
        lastname:           document.getElementById("newLastname").value,
        isadmin:            document.getElementById("newIsadmin").checked,
        password:           document.getElementById("newPassword").value,
        confirmed_password: document.getElementById("newConfirmedPassword").value,
        bio:                document.getElementById("newBio").value,
        isactive:           document.getElementById("newIsactive").checked,
    };

    try {
        const createdUser = await createUser(data);    // → POST /api/users/create  (from api.js)
        console.log("✅ Created user response:", createdUser);  // check browser Console tab
        showToast(`✅ User "${createdUser.username}" (ID: ${createdUser.id}) created!`, "success");
        bootstrap.Modal.getInstance(document.getElementById("createUserModal")).hide();
        setTimeout(() => location.reload(), 5000);  // reload to show new user in table
    } catch (err) {
        showToast("❌ " + err.message, "danger");   // FastAPI validation error message
        btn.disabled = false;
        btn.innerHTML = '<i class="fa-solid fa-floppy-disk me-1"></i>Create User';
    }
});

// ── UPDATE USER (PATCH) ─────────────────────────────────────────────────────
document.getElementById("updateUserForm").addEventListener("submit", async function (e) {
    e.preventDefault();
    const btn = document.getElementById("updateUserSubmitBtn");
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Saving...';

    const userId = document.getElementById("updateUserId").value;

    // Build the JSON body that matches the UserPatch Pydantic schema
    const data = {
        isadmin:           document.getElementById("updateIsadmin").checked,
        password:           document.getElementById("updatePassword").value,
        confirmed_password: document.getElementById("updateConfirmedPassword").value,
        bio:                document.getElementById("updateBio").value,
        isactive:           document.getElementById("updateIsactive").checked,
    };

    try {
        await patchUser(userId, data);   // → PATCH /api/users/{userId}  (from api.js)
        showToast("✅ User updated successfully!", "success");
        bootstrap.Modal.getInstance(document.getElementById("updateUserModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        btn.disabled = false;
        btn.innerHTML = '<i class="fa-solid fa-floppy-disk me-1"></i>Save Changes';
    }
});

// ── DELETE USER ─────────────────────────────────────────────────────────────
document.getElementById("confirmDeleteUserBtn").addEventListener("click", async function () {
    const userId = document.getElementById("deleteUserId").value;
    this.disabled = true;
    this.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Deleting...';

    try {
        await deleteUser(userId);    // → DELETE /api/users/delete/{userId}  (from api.js)
        showToast("✅ User deleted successfully!", "success");
        bootstrap.Modal.getInstance(document.getElementById("deleteUserModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        this.disabled = false;
        this.innerHTML = '<i class="fa-solid fa-trash me-1"></i>Yes, Delete';
    }
});

// ── DELETE WISH ─────────────────────────────────────────────────────────────
document.getElementById("confirmDeleteWishBtn").addEventListener("click", async function () {
    const wishId = document.getElementById("deleteWishId").value;
    this.disabled = true;
    this.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Deleting...';

    try {
        await deleteWish(wishId);    // → DELETE /api/wish/{wishId}  (from api.js)
        showToast("✅ Wish deleted successfully!", "success");
        bootstrap.Modal.getInstance(document.getElementById("deleteWishModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        this.disabled = false;
        this.innerHTML = '<i class="fa-solid fa-trash me-1"></i>Yes, Delete';
    }
});

// ── PATCH WISH ──────────────────────────────────────────────────────────────
document.getElementById("patchWishForm").addEventListener("submit", async function (e) {
    e.preventDefault();
    const btn = document.getElementById("patchWishSubmitBtn");
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Saving...';

    const wishId = document.getElementById("patchWishId").value;
    const userId = document.getElementById("patchWishUserId").value;

    // Only include fields the user actually changed (PATCH = partial update)
    const data = {};
    const msg    = document.getElementById("patchAstrologyMessage").value.trim();
    const status = document.getElementById("patchStatus").value;
    if (msg)    data.astrology_message = msg;
    if (status) data.status = status;

    // Build wish_list from groups — only include if at least one group was added
    const wish_list = {};
    document.querySelectorAll("#patchWishListContainer .wish-list-group").forEach(group => {
        const name  = group.querySelector(".wish-group-name").value.trim();
        const item1 = group.querySelector(".wish-item1").value.trim();
        const item2 = group.querySelector(".wish-item2").value.trim();
        const item3 = group.querySelector(".wish-item3").value.trim();
        if (name && item1 && item2 && item3) {
            wish_list[name] = { item1, item2, item3 };
        }
    });
    if (Object.keys(wish_list).length > 0) data.wish_list = wish_list;

    if (Object.keys(data).length === 0) {
        showToast("⚠️ No changes to save — fill in at least one field.", "warning");
        btn.disabled = false;
        btn.innerHTML = '<i class="fa-solid fa-floppy-disk me-1"></i>Save Changes';
        return;
    }

    try {
        await patchWish(userId, wishId, data);   // → PATCH /api/wish/{userId}?wish_id={wishId}
        showToast("✅ Wish updated successfully!", "success");
        bootstrap.Modal.getInstance(document.getElementById("patchWishModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        btn.disabled = false;
        btn.innerHTML = '<i class="fa-solid fa-floppy-disk me-1"></i>Save Changes';
    }
});

// ── CREATE WISH ─────────────────────────────────────────────────────────────
document.getElementById("createWishForm").addEventListener("submit", async function (e) {
    e.preventDefault();
    const btn = document.getElementById("createWishSubmitBtn");
    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Creating...';

    // Build wish_list dict from all group rows the user added
    const wish_list = {};
    document.querySelectorAll("#wishListContainer .wish-list-group").forEach(group => {
        const name  = group.querySelector(".wish-group-name").value.trim();
        const item1 = group.querySelector(".wish-item1").value.trim();
        const item2 = group.querySelector(".wish-item2").value.trim();
        const item3 = group.querySelector(".wish-item3").value.trim();
        if (name && item1 && item2 && item3) {
            wish_list[name] = { item1, item2, item3 };
        }
    });

    const data = {
        user_id:           parseInt(document.getElementById("newWishUserId").value),
        astrology_message: document.getElementById("newWishMessage").value,
        status:            document.getElementById("newWishStatus").value,
        wish_list,   // {} if no groups added — that's valid (optional field)
    };

    try {
        await createWish(data);   // → POST /api/wish/create  (from api.js)
        showToast("✅ Wish created successfully!", "success");
        bootstrap.Modal.getInstance(document.getElementById("createWishModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        btn.disabled = false;
        btn.innerHTML = '<i class="fa-solid fa-floppy-disk me-1"></i>Create Wish';
    }
});


// =============================================================================
//  PROFILE PICTURE
//  - #editProfilePicBtn  → open the modal
//  - #profilePicInput    → preview selected image before upload
//  - #profilePicForm     → upload via POST /api/users/{id}/profile-pic
//  - #resetProfilePicBtn → remove custom pic via DELETE endpoint
// =============================================================================

// ── Read current user ID from the profile pic modal's data attribute ──────────
const CURRENT_USER_ID = parseInt(document.getElementById("profilePicModal").dataset.userId);

// ── Reset preview when modal is opened (Bootstrap event) ─────────────────────
document.getElementById("profilePicModal").addEventListener("show.bs.modal", function () {
    document.getElementById("profilePicInput").value = "";
    // Reset preview to the currently saved image (the <img> inside the modal)
    document.getElementById("profilePicPreview").src =
        document.getElementById("profilePicPreview").dataset.original ||
        document.getElementById("profilePicPreview").src;
});

// ── Live preview when a file is chosen ───────────────────────────────────────
document.getElementById("profilePicInput").addEventListener("change", function () {
    const file = this.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = (e) => {
        document.getElementById("profilePicPreview").src = e.target.result;
    };
    reader.readAsDataURL(file);
});

// ── Upload new profile picture ────────────────────────────────────────────────
document.getElementById("profilePicForm").addEventListener("submit", async function (e) {
    e.preventDefault();
    const btn  = document.getElementById("profilePicSubmitBtn");
    const file = document.getElementById("profilePicInput").files[0];

    if (!file) {
        showToast("⚠️ Please select an image file first.", "warning");
        return;
    }

    btn.disabled = true;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Uploading...';

    const formData = new FormData();
    formData.append("file", file);   // key must match FastAPI UploadFile param name

    try {
        await uploadProfilePic(CURRENT_USER_ID, formData);
        showToast("✅ Profile picture updated!", "success");
        bootstrap.Modal.getInstance(document.getElementById("profilePicModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        btn.disabled = false;
        btn.innerHTML = '<i class="fa-solid fa-floppy-disk me-1"></i>Upload';
    }
});

// ── Reset to default ──────────────────────────────────────────────────────────
document.getElementById("resetProfilePicBtn").addEventListener("click", async function () {
    this.disabled = true;
    this.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Resetting...';

    try {
        await resetProfilePic(CURRENT_USER_ID);
        showToast("✅ Profile picture reset to default.", "success");
        bootstrap.Modal.getInstance(document.getElementById("profilePicModal")).hide();
        setTimeout(() => location.reload(), 1500);
    } catch (err) {
        showToast("❌ " + err.message, "danger");
        this.disabled = false;
        this.innerHTML = '<i class="fa-solid fa-rotate-left me-1"></i>Reset to Default';
    }
});

