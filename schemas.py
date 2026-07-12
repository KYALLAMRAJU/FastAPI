from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, computed_field

# ── HOW * WORKS IN SWAGGER ────────────────────────────────────────────────────
# Field(...)              → required  → Swagger shows red * beside the field name
# Field("default_value")  → optional  → Swagger shows NO * (has a fallback value)
# The ... (Ellipsis) is Python's way of saying "this field is required, no default"
# ──────────────────────────────────────────────────────────────────────────────

# ── Request-side user schema ──────────────────────────────────────────────────
class UserCreate(BaseModel):
    username:           str            = Field(min_length=1,max_length=25,  title="username *",           description="Unique username for the user")
    firstname:          str            = Field(...,  title="firstname *",           description="First name of the user")
    lastname:           str            = Field(...,  title="lastname *",            description="Last name of the user")
    password:           str            = Field(min_length=8,  title="password *",            description="Password (min 8 characters recommended)")
    confirmed_password: str            = Field(...,  title="confirmed_password *",  description="Must match the password field exactly")
    email               : EmailStr       = Field(...,  title="email *",               description="Email address of the user")
    bio:                str | None  = Field("",   title="bio",                   description="Short bio about the user (optional)")
    isadmin:            bool | None = Field(False, title="isadmin",              description="Whether the user has admin privileges (optional, default: false)")
    isactive:           bool | None = Field(True,  title="isactive",             description="Whether the user account is active (optional, default: true)")

    from pydantic import model_validator
    @model_validator(mode="after")
    def check_user_fields(self):
        if self.password != self.confirmed_password:
            raise ValueError("Passwords do not match")
        # Username and firstname must not be the same
        if self.username == self.firstname:
            raise ValueError("Username and firstname cannot be the same")
        # If isadmin is True, bio must not be empty
        if self.isadmin and not self.bio:
            raise ValueError("Bio cannot be empty if user is admin")
        return self

    @computed_field
    @property
    def display_name(self) -> str:
        if self.firstname and self.lastname:
            return f"{self.firstname} {self.lastname}"
        return self.username

class UserPatch(BaseModel):
    password:           str | None  = Field(None,  title="password",           description="Password (min 8 characters recommended)")
    confirmed_password: str | None  = Field(None,  title="confirmed_password", description="Must match the password field exactly")
    bio:                str | None  = Field(None,  title="bio",                description="Short bio about the user (optional)")
    email:              EmailStr | None = Field(None,  title="email",              description="Email address of the user (optional)")
    isadmin:            bool | None = Field(None,  description="Whether the user has admin privileges (optional, default: false)")
    isactive:           bool | None = Field(None,  description="Whether the user account is active")


    from pydantic import model_validator
    @model_validator(mode="after")
    def check_user_fields(self):
        if self.password != self.confirmed_password:
            raise ValueError("Passwords do not match")
        return self


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True) #
    # the from_attribute here means that the model can be created from an ORM object (like a SQLAlchemy model) and will automatically map the attributes to the fields in the Pydantic model.

    id:                 int            = Field(description="Auto-generated user ID (server assigned)")
    username:           str            = Field(description="Unique username for the user")
    firstname:          str            = Field(description="First name of the user")
    lastname:           str            = Field(description="Last name of the user")
    email:              EmailStr       = Field(description="Email address of the user")
    bio:                str | None  = Field("",    description="Short bio about the user")
    isadmin:            bool | None = Field(False, description="Whether the user has admin privileges")
    isactive:           bool | None = Field(True,  description="Whether the user account is active")
    image_file:         str | None  = Field(None,  description="Profile picture filename (None = using default picture)")


# ── Pagination metadata — must be defined BEFORE PaginatedUsersResponse ───────
class Pagination(BaseModel):
    total_items:  int  = Field(description="Total number of items across all pages")
    total_pages:  int  = Field(description="Total number of pages available")
    current_page: int  = Field(description="Current page number")
    page_size:    int  = Field(description="Number of items per page")
    skip:         int  = Field(description="Number of rows skipped = (page-1) * page_size")
    limit:        int  = Field(description="Maximum number of items fetched (same as page_size)")
    has_more:     bool = Field(description="Whether there are more pages available after the current page")


# ── Paginated response — wraps any list of users + pagination metadata ────────
class PaginatedUsersResponse(BaseModel):
    data:       list[UserResponse] = Field(description="List of users for the current page")
    pagination: Pagination         = Field(description="Pagination metadata (totals, current page, etc.)")



#-----TOKEN SCHEMAS-------------

class Token(BaseModel):
    access_token: str = Field(description="Access token")
    token_type: str = Field(description="Token type")


# ── Response schema — login token ────────────────────────────────────────────
class TokenResponse(BaseModel):
    access_token: str          = Field(description="JWT access token to use as Bearer token in Authorization header")
    token_type:   str          = Field(default="bearer", description="Token type — always 'bearer'")
    expires_at:   int          = Field(description="Unix timestamp when the token expires")
    user:         UserResponse = Field(description="Logged-in user details")


#the below schema is for forgot password endpoint
class ForgotPasswordRequest(BaseModel):
    email: EmailStr = Field(description="Email address of the user to reset password")

#this below is for when user clicks the link and submits the new password
class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(description="New password of the user")

#this below for logged in user who want to change password
class ChangePasswordRequest(BaseModel):
    current_password: str = Field(description="Current password of the user")
    new_password: str = Field(description="New password of the user")


#---------------------------------------------------------------------------------------------------------------------------------------------------

# -- Wishlist item schema (moved from validations.py) -------------------------
class wishlist(BaseModel):
    # name is NOT a field here � it becomes the dictionary KEY in wish_list
    # e.g. wish_list: { "Birthday Gifts": { "item1": "...", ... } }
    item1: str
    item2: str
    item3: str


class WishCreate(BaseModel):
    user_id:            int                                    = Field(...,                description="ID of an existing user (create user first via POST /api/createuser/)", title="user_id *")
    astrology_message:  str                                    = Field(...,                description="Astrological message for this wish",                  title="astrology_message *")
    status:             Literal["pending","completed","cancelled"] = Field("pending",      description="Status of the wish (optional, default: pending)",     title="status")
    wish_list:          dict[str, wishlist]                    = Field(default_factory=dict, description="Named wish lists e.g. {'Personal': {item1,item2,item3}} (optional)", title="wish_list")


class WishUpdate(BaseModel):

    astrology_message: str = Field(..., description="Astrological message for this wish", title="astrology_message *")
    status: Literal["pending", "completed", "cancelled"] = Field("pending",description="Status of the wish (optional, default: pending)",title="status")
    wish_list: dict[str, wishlist] = Field(default_factory=dict,description="Named wish lists e.g. {'Personal': {item1,item2,item3}} (optional)",title="wish_list")


class WishPatch(BaseModel):
    astrology_message: str | None                                        = None  # send only this to update just the message
    status:            Literal["pending", "completed", "cancelled"] | None = None  # send only this to update just the status
    wish_list:         dict[str, wishlist] | None                  = None  # send only this to replace wish items


# ── Response schema — single wish ─────────────────────────────────────────────
class WishResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:                 int                                        = Field(description="Auto-generated wish ID (server assigned)")
    userinfo:           UserResponse                               = Field(description="Full user details")
    astrology_message:  str                                        = Field(description="Astrological message for this wish")
    status:             Literal["pending","completed","cancelled"] = Field("pending", description="Status of the wish")
    wish_list:          dict[str, wishlist]                        = Field(default_factory=dict, description="Named wish lists")


# ── Paginated response — wraps any list of users + pagination metadata ────────
class PaginatedWishResponse(BaseModel):
    data:       list[WishResponse] = Field(description="List of WishResponse for the current page")
    pagination: Pagination         = Field(description="Pagination metadata (totals, current page, etc.)")

# ── Wish detail — wish WITHOUT userinfo (used inside UserWishesResponse) ──────
class WishDetail(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:                 int                                        = Field(description="Auto-generated wish ID")
    astrology_message:  str                                        = Field(description="Astrological message for this wish")
    status:             Literal["pending","completed","cancelled"] = Field("pending", description="Status of the wish")
    wish_list:          dict[str, wishlist]                        = Field(default_factory=dict, description="Named wish lists")


# ── Response schema — all wishes for ONE user ─────────────────────────────────
class UserWishesResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    userinfo:           UserResponse                               = Field(description="User details — shown ONCE, not repeated per wish")
    total_wishes:       int                                        = Field(description="Total number of wishes this user has")
    wishes:             list[WishDetail]                           = Field(description="All wishes for this user without repeating userinfo")





