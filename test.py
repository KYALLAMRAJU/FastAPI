# from typing import Optional
# from sqlalchemy import String, Boolean, Text, ForeignKey, Enum, Integer
# from sqlalchemy.orm import relationship, Mapped, mapped_column
# from database import Base
#
# # ── HOW MODELS RELATE TO PYDANTIC, SCHEMAS AND SQLALCHEMY ─────────────────────
# #
# #  Pydantic (validations.py)       Schemas (schemas.py)                  SQLAlchemy (models.py)
# #  ──────────────────────────────  ────────────────────────────────────  ──────────────────────────────
# #  user       → validation rules   UserCreate  → what client sends IN    User     → actual DB table (users)
# #               (cross-field,      WishResponse→ what server sends OUT
# #                password match,
# #                username checks)
# #
# #  wishlist   → validation rules   WishCreate  → full request body       WishItem → actual DB table (wish_items)
# #               (item1/2/3 types)               (userinfo + wish_list)
# #
# #  wish       → validation rules   WishResponse→ full response body      Wish     → actual DB table (wishes)
# #               (status, nested               (uid included in userinfo)
# #                user object)
# #
# #  ─────────────────────────────────────────────────────────────────────────────────────────────────────
# #  Schemas    = SHAPE of the data     → what fields go IN (request) and come OUT (response) of the API
# #  Pydantic   = RULES of the data     → validators, cross-field checks, password matching
# #  SQLAlchemy = STORAGE of the data   → how it is saved in the database as tables and columns
# #  ─────────────────────────────────────────────────────────────────────────────────────────────────────
# #
# #  REQUEST FLOW:
# #  Client sends JSON  →  Schema (WishCreate) validates shape
# #                     →  Pydantic (user/wishlist) validates rules
# #                     →  SQLAlchemy (User/Wish/WishItem) saves to DB
# #
# #  RESPONSE FLOW: SQLAlchemy fetches from DB  →  Schema (WishResponse) shapes the output →  FastAPI sends JSON back to client
# #
# # ── mapped_column vs Column ────────────────────────────────────────────────────
# #
# #  OLD style (SQLAlchemy 1.x)          NEW style (SQLAlchemy 2.0+) ✅
# #  ──────────────────────────          ──────────────────────────────────────────
# #  id = Column(String(36), ...)        id: Mapped[str] = mapped_column(String(36), ...)
# #
# #  Mapped[str]          → NOT NULL     (non-optional = required)
# #  Mapped[Optional[str]]→ NULL allowed (optional = not required)
# #
# #  No need to write nullable=True/False — the type annotation handles it automatically
# # ────────────────────────────────────────────────────────────────────────────────
#
#
# # ── User Table ──────────────────────────────────────────────────────────────────
# # Maps to the `user` Pydantic model in validations.py
# # One User can have many Wishes (one-to-many)
#
# """USERS table
# ───────────────────────────────────────────────────────────
#  id  │ username    │ firstname │ bio
# ─────┼─────────────┼───────────┼────────────────────────────
#   1  │ testuser1   │ John      │ A test user...
#   2  │ testuser2   │ Jane      │ Another test user...
#
#           │ ONE user
#           │ can have
#           ↓ MANY wishes
#
# WISHES table
# ───────────────────────────────────────────────────────────
#  id  │ user_id │ astrology_message          │ status
# ─────┼─────────┼────────────────────────────┼──────────
#   1  │    1    │ You will have a great day! │ pending   ← testuser1's wish 1
#   2  │    1    │ Great things are coming!   │ completed ← testuser1's wish 2
#   3  │    2    │ Success is on its way!     │ pending   ← testuser2's wish 1
#
#           │ ONE wish
#           │ can have
#           ↓ MANY items
#
# WISH_ITEMS table
# ───────────────────────────────────────────────────────────
#  id  │ wish_id │ name              │ item1    │ item2  │ item3
# ─────┼─────────┼───────────────────┼──────────┼────────┼────────
#   1  │    1    │ Birthday Gifts    │ Book     │ Pen    │ Laptop   ← belongs to wish 1
#   2  │    1    │ Sports Equipment  │ Bicycle  │ Helmet │ Gloves   ← belongs to wish 1
#   3  │    2    │ Travel            │ Bag      │ Camera │ Map      ← belongs to wish 2
#   4  │    3    │ Personal          │ Notebook │ Watch  │ Shoes    ← belongs to wish 3
#
#
# USERS                    WISHES                      WISH_ITEMS
# ─────                    ──────                      ──────────
#                      ┌── id=1  status=pending    ──► name="Birthday Gifts"  (item1,2,3)
# id=1 (testuser1) ───┤   user_id=1               └── name="Sports Equipment"(item1,2,3)
#                      │
#                      └── id=2  status=complete   ──► name="Birthday Gifts"  (item1,2,3)
#                          user_id=1               └── name="Sports Equipment"(item1,2,3)
#
# USERS table — only 1 row for testuser1
#
# id  │ username    │ firstname │ lastname │ bio                          │ isactive
# ────┼─────────────┼───────────┼──────────┼──────────────────────────────┼─────────
#  1  │ testuser1   │ John      │ Doe      │ A test user for the wish...  │ true
#
# WISHES table — 2 rows, SAME user_id=1
#
# id  │ user_id │ astrology_message                  │ status
# ────┼─────────┼────────────────────────────────────┼───────────
#  1  │    1    │ You will have a great day!         │ pending    ← wish 1 of testuser1
#  2  │    1    │ You will have another great day!   │ complete   ← wish 2 of testuser1
#
# Both rows point to user_id=1 — that is the foreign key linking back to testuser1.
# Different astrology_message, different status, same user.
#
# WISH_ITEMS table — 4 rows, 2 per wish
# id  │ wish_id │ name              │ item1    │ item2  │ item3
# ────┼─────────┼───────────────────┼──────────┼────────┼────────
#  1  │    1    │ Birthday Gifts    │ Book     │ Pen    │ Laptop    ← belongs to wish 1
#  2  │    1    │ Sports Equipment  │ Bicycle  │ Helmet │ Gloves    ← belongs to wish 1
#  3  │    2    │ Birthday Gifts    │ Book     │ Pen    │ Laptop    ← belongs to wish 2
#  4  │    2    │ Sports Equipment  │ Bicycle  │ Helmet │ Gloves    ← belongs to wish 2
#
# wish_id=1 items → belong to wish 1
# wish_id=2 items → belong to wish 2
#
# user = session.get(User, 1)
#
# user.wishes                              # [<Wish id=1>, <Wish id=2>]
# user.wishes[0].astrology_message         # "You will have a great day!"
# user.wishes[0].status                    # "pending"
# user.wishes[0].wish_list[0].name         # "Birthday Gifts"
# user.wishes[0].wish_list[0].item1        # "Book"
#
# user.wishes[1].astrology_message         # "You will have another great day!"
# user.wishes[1].status                    # "complete"
#
# """
#
# """
#                                             USER TABLE — class User(Base)
#                                             ─────────────────────────────
#
# The User table is the foundation of the entire database. It stores the identity and profile information
# of every person who creates a wish in the system. Every record in this table represents one unique
# registered user and holds their personal details such as username, firstname, lastname, password,
# confirmed_password, bio, and isactive flag. The username column is marked as unique=True and index=True
# which means the database will automatically reject any attempt to insert two users with the same
# username, and it will also build an index on this column so that lookups by username are fast. The id
# column is the primary key and is set to autoincrement=True meaning the database will automatically
# assign the next available integer (1, 2, 3, ...) every time a new user is created — you never need to
# manually provide an id for a new user. The bio and isactive columns are both marked as
# Mapped[Optional[...]] which tells SQLAlchemy that these fields are allowed to be NULL in the database,
# which matches the Optional[str] and Optional[bool] definitions in the Pydantic user model in
# validations.py.
#
# One very important design decision here is that astrology_message and status are NOT columns in the
# User table. This is intentional. A user can create multiple wishes over time, and each wish can have
# its own unique astrology message and its own status (pending, completed, cancelled). If we stored
# astrology_message and status on the User, it would mean a user can only ever have one message and one
# status at a time, which breaks the ability to track multiple wishes independently. By keeping
# astrology_message and status in the Wish table instead, each wish the user creates gets its own
# independent message and status, which is the correct and scalable design.
#
# The User table has a ONE-TO-MANY relationship with the Wish table. This means one User can have many
# Wishes, but each Wish belongs to exactly one User. This relationship is defined using the SQLAlchemy
# relationship() function — the field `wishes: Mapped[list["Wish"]]` on the User side gives us a Python
# list of all Wish objects belonging to that user, so we can write `user.wishes` to get all of a user's
# wishes without writing any SQL. The `back_populates="userinfo"` argument tells SQLAlchemy that the
# other end of this relationship is the field called `userinfo` on the Wish model, which is the matching
# relationship field on that side. The `cascade="all, delete-orphan"` argument means that if a User is
# deleted from the database, all of their associated Wishes will automatically be deleted as well —
# there will never be orphaned Wish records floating in the database with no valid user attached to them.
#
# In terms of mapping: this table maps to the `user` Pydantic model in validations.py for validation
# rules (password matching, username/firstname uniqueness etc.), to the `UserCreate` schema in
# schemas.py for what the client sends when creating a user, and to the `user` field inside
# `WishResponse` for what the server sends back in the API response. The id column here corresponds to
# the `uid` alias in the Pydantic user model (id: int = Field(alias="uid")).
# """
#
#
# class User(Base):
#     __tablename__ = "users"
#
#     id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
#     username: Mapped[str] = mapped_column(String(100), unique=True, index=True)
#     firstname: Mapped[str] = mapped_column(String(100))
#     lastname: Mapped[str] = mapped_column(String(100))
#     password: Mapped[str] = mapped_column(String(255))
#     confirmed_password: Mapped[str] = mapped_column(String(255))
#     bio: Mapped[Optional[str]] = mapped_column(Text, default="")
#     isactive: Mapped[Optional[bool]] = mapped_column(Boolean, default=True)
#
#     # astrology_message and status are NOT here — they belong to each Wish, not the User
#     # A user can have multiple wishes with different statuses and messages
#
#     # ── relationship() explained ────────────────────────────────────────────────────────────────
#     #
#     #  relationship("Wish", ...)
#     #  │
#     #  └─ "Wish" → the NAME of the OTHER SQLAlchemy model class this model is connected to.
#     #              It is written as a STRING because Python has not yet finished reading the file
#     #              when this line runs — "Wish" class is defined BELOW, so we pass it as a string
#     #              and SQLAlchemy resolves it later. If we wrote relationship(Wish, ...) without
#     #              quotes it would raise a NameError because Wish is not defined yet at this point.
#     #
#     #  Mapped[list["Wish"]]
#     #  │
#     #  └─ This is the PYTHON TYPE of what `user.wishes` will return when you access it.
#     #     list["Wish"] means it returns a LIST of Wish objects — because one User can have
#     #     MANY Wishes. So user.wishes gives you [<Wish id=1>, <Wish id=2>, ...] etc.
#     #     SQLAlchemy automatically runs the SQL query behind the scenes when you access this field.
#     #     Without this, you would have to write: SELECT * FROM wishes WHERE user_id = 1 manually.
#     #
#     #  back_populates="userinfo"
#     #  │
#     #  └─ This LINKS the two sides of the relationship together so SQLAlchemy knows they are
#     #     the SAME relationship seen from two different angles.
#     #     "userinfo" must EXACTLY match the field name on the Wish model (wish.userinfo).
#     #     This creates a TWO-WAY link:
#     #       • From User side  → user.wishes  → gives you a list of all Wishes for that user
#     #       • From Wish side  → wish.userinfo → gives you the single User who owns that wish
#     #     If back_populates is missing, SQLAlchemy treats them as two SEPARATE unrelated
#     #     relationships and will raise a warning or error.
#     #
#     #  cascade="all, delete-orphan"
#     #  │
#     #  └─ This tells SQLAlchemy what to do with the child Wish records when a User is deleted.
#     #     "all"          → propagate ALL operations (save, update, delete) from User to its Wishes
#     #     "delete-orphan"→ if a Wish is removed from user.wishes list (i.e. it no longer has a
#     #                      parent User), delete it from the DB automatically — no orphans allowed.
#     #     PRACTICAL EFFECT: if you do session.delete(some_user), SQLAlchemy will automatically
#     #     also delete ALL Wish rows where user_id = some_user.id in the same transaction.
#     #     Without this, deleting a User would leave behind Wish rows with a broken user_id FK.
#     #
#     #  USAGE EXAMPLE (once DB is connected):
#     #     user = session.get(User, 1)
#     #     user.wishes          → [<Wish id=1>, <Wish id=2>]   (list of all wishes for user 1)
#     #     user.wishes[0].astrology_message → "You will have a great day!"
#     # ────────────────────────────────────────────────────────────────────────────────────────────
#     wishes: Mapped[list["Wish"]] = relationship("Wish", back_populates="userinfo", cascade="all, delete-orphan")
#
#     def __repr__(self):
#         return f"<User id={self.id} username={self.username}>"
#
#
# # ── WishItem Table ──────────────────────────────────────────────────────────────
# # Maps to the `wishlist` Pydantic model in validations.py
# # Each row is one wish item (item1, item2, item3) belonging to a Wish
# # One Wish can have many WishItems (one-to-many)
#
# """
#                                             WISHITEM TABLE — class WishItem(Base)
#                                             ─────────────────────────────────────
#
# The WishItem table stores the individual items inside each wish list. In our design, a wish list is
# structured as a dictionary where the key is the name of the wish list (for example "Personal",
# "Official", "Birthday Gifts", "Sports Equipment") and the value is an object containing three items
# (item1, item2, item3). Each row in the WishItem table represents one such entry in that dictionary —
# it stores the name (the dict key), and item1, item2, item3 (the dict values). For example, if a user
# has a wish list like { "Personal": {"item1": "Notebook", "item2": "Watch", "item3": "Shoes"} }, that
# becomes one row in this table with name="Personal", item1="Notebook", item2="Watch", item3="Shoes".
#
# The name column is critical because it is the dictionary key from the wish_list dict[str, wishlist]
# definition in validations.py and schemas.py. Without this column, we would have no way to reconstruct
# the dictionary structure when reading back from the database — we would lose the label associated with
# each group of items. By storing it as a column, we can rebuild the dict format on retrieval.
#
# The id column is the primary key with autoincrement=True so the database assigns unique IDs
# automatically. The item1, item2, and item3 columns are all non-optional (Mapped[str]) meaning they
# are required — every wish item must have all three items filled in, which matches the wishlist Pydantic
# model in validations.py where all three fields are required strings.
#
# The WishItem table has a MANY-TO-ONE relationship with the Wish table. This means many WishItems can
# belong to one Wish, but each WishItem belongs to exactly one Wish. This is established through the
# `wish_id` foreign key column which holds the id of the parent Wish record. The foreign key
# ForeignKey("wishes.id") tells the database to enforce referential integrity — it will reject any
# WishItem that has a wish_id pointing to a Wish that does not exist. The relationship field
# `wish: Mapped["Wish"]` gives us a Python reference back to the parent Wish object from any WishItem,
# so we can write `wish_item.wish` to get the full parent Wish without writing any SQL. The
# `back_populates="wish_list"` argument connects this back to the `wish_list` field on the Wish model,
# completing the two-way link between the two tables.
#
# Note that WishItem does NOT have its own cascade setting on this side — the cascade is defined on the
# Wish side (cascade="all, delete-orphan") which means the Wish table controls the lifetime of its
# WishItems. When a Wish is deleted, all its WishItems are automatically deleted too. A WishItem cannot
# exist without a parent Wish.
#
# In terms of mapping: this table maps to the `wishlist` Pydantic model in validations.py which defines
# the structure of each wish list entry (item1, item2, item3), and to the `wish_list: dict[str, wishlist]`
# field in both the `WishCreate` and `WishResponse` schemas in schemas.py.
# """
#
#
# class WishItem(Base):
#     __tablename__ = "wish_items"
#
#     id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
#
#     # name = the dictionary KEY from wish_list dict (e.g. "Personal", "Birthday Gifts")
#     # matches the key in wish_list: dict[str, wishlist] in validations.py
#     name: Mapped[str] = mapped_column(String(255))
#
#     # matches wishlist(item1, item2, item3) in validations.py
#     item1: Mapped[str] = mapped_column(String(255))
#     item2: Mapped[str] = mapped_column(String(255))
#     item3: Mapped[str] = mapped_column(String(255))
#
#     # foreign key → links each WishItem back to its parent Wish
#     wish_id: Mapped[int] = mapped_column(Integer, ForeignKey("wishes.id"))
#
#     # ── relationship() explained ────────────────────────────────────────────────────────────────
#     #
#     #  relationship("Wish", ...)
#     #  │
#     #  └─ "Wish" → the OTHER model class this WishItem is connected to. A WishItem belongs
#     #              to exactly ONE Wish (many WishItems → one Wish). Written as a string because
#     #              Wish is defined AFTER WishItem in this file.
#     #
#     #  Mapped["Wish"]   ← NOT a list — this is a SINGLE object, not a collection
#     #  │
#     #  └─ This is the PYTHON TYPE of what `wish_item.wish` will return when accessed.
#     #     Since MANY WishItems belong to ONE Wish, accessing wish_item.wish gives back a
#     #     SINGLE Wish object — NOT a list. Compare this to User.wishes which is Mapped[list["Wish"]]
#     #     because one User has MANY Wishes.
#     #     SQLAlchemy runs SELECT * FROM wishes WHERE id = wish_item.wish_id behind the scenes.
#     #
#     #  back_populates="wish_list"
#     #  │
#     #  └─ "wish_list" must EXACTLY match the field name on the Wish model (wish.wish_list).
#     #     This creates a TWO-WAY link:
#     #       • From WishItem side → wish_item.wish      → gives the single parent Wish
#     #       • From Wish side     → wish.wish_list      → gives a list of all WishItems
#     #     Both sides are pointing at the SAME relationship, just from opposite ends.
#     #
#     #  NO cascade here — cascade is intentionally defined on the WISH side (not here).
#     #  │
#     #  └─ Cascade is always defined on the PARENT side of the relationship (Wish is the parent,
#     #     WishItem is the child). The Wish model controls what happens to its WishItems.
#     #     If you delete a Wish, its WishItems are deleted (cascade on Wish side handles this).
#     #     A WishItem CANNOT delete its parent Wish — that would be the child controlling the parent.
#     #
#     #  wish_id FK vs relationship()  — what is the difference?
#     #  │
#     #  └─ wish_id is the ACTUAL DATABASE COLUMN that physically stores the link as an integer
#     #     (e.g. wish_id = 3 means this item belongs to the Wish with id=3).
#     #     relationship() is a PYTHON-LEVEL convenience — it lets you write wish_item.wish
#     #     to get the full Wish object instead of manually joining tables in SQL.
#     #     You need BOTH — wish_id for the DB constraint, relationship() for Python access.
#     #
#     #  USAGE EXAMPLE (once DB is connected):
#     #     item = session.get(WishItem, 1)
#     #     item.wish                    → <Wish id=3>           (the parent wish)
#     #     item.wish.astrology_message  → "You will have a great day!"
#     #     item.wish.userinfo.username  → "testuser1"           (chain through relationships)
#     # ────────────────────────────────────────────────────────────────────────────────────────────
#     wish: Mapped["Wish"] = relationship("Wish", back_populates="wish_list")
#
#     def __repr__(self):
#         return f"<WishItem id={self.id} name={self.name} item1={self.item1}>"
#
#
# # ── Wish Table ──────────────────────────────────────────────────────────────────
# # Maps to the `wish` Pydantic model in validations.py
# # and the WishCreate / WishResponse schemas in schemas.py
# # One Wish belongs to one User, and has many WishItems
#
# """
#                                             WISH TABLE — class Wish(Base)
#                                             ──────────────────────────────
#
# The Wish table is the central table of the entire application — it is the hub that connects a User to
# their WishItems and also stores the metadata of each wish such as the astrology message and current
# status. Every record in this table represents one complete wish created by a user. It holds the
# astrology_message (a motivational or astrological prediction for that specific wish), the status
# (which can only be one of three values: "pending", "completed", or "cancelled" — enforced by the
# SQLAlchemy Enum type at the database level), and the user_id foreign key which ties the wish to the
# user who created it.
#
# The astrology_message column is stored as Text type (instead of String) because its length is
# unpredictable — it could be a short sentence or a long paragraph. The status column uses SQLAlchemy's
# Enum type with the values "pending", "completed", "cancelled" and a name of "wish_status". This means
# the database itself will reject any value that is not one of these three — providing an extra layer of
# data integrity beyond the Pydantic validation layer. The default value is "pending" so that every new
# wish starts in the pending state automatically unless explicitly set otherwise.
#
# The Wish table sits at the intersection of TWO relationships. The first is a MANY-TO-ONE relationship
# with the User table — many Wishes can belong to one User, but each Wish belongs to exactly one User.
# This is enforced by the `user_id` foreign key column (ForeignKey("users.id")) and the relationship
# field `userinfo: Mapped["User"]` which gives us a Python reference to the full User object from any
# Wish, so we can write `wish.userinfo` to get the owner's full user details without any SQL. The
# `back_populates="wishes"` connects this back to the `wishes` field on the User model, completing the
# bidirectional link. Notice the field is named `userinfo` (not `user`) to match the `userinfo` field
# name used in the Pydantic wish model and the WishCreate/WishResponse schemas.
#
# The second relationship is a ONE-TO-MANY relationship with the WishItem table — one Wish can have many
# WishItems, but each WishItem belongs to exactly one Wish. This is defined by the `wish_list:
# Mapped[list["WishItem"]]` relationship field which gives us a Python list of all WishItem objects for
# that wish, so we can write `wish.wish_list` to get all items. The `back_populates="wish"` argument
# connects this to the `wish` field on the WishItem model. The `cascade="all, delete-orphan"` setting
# on this side means that the Wish table is responsible for the lifecycle of its WishItems — deleting a
# Wish will automatically delete all its associated WishItems in a single operation, ensuring no orphaned
# wish item records are left in the wish_items table.
#
# The id column is the primary key with autoincrement=True. It is also the target of the ForeignKey on
# the WishItem table (ForeignKey("wishes.id")), making it the parent in the Wish-WishItem relationship.
#
# In terms of mapping: this table maps to the `wish` Pydantic model in validations.py for validation
# rules (astrology_message, status, nested userinfo and wish_list), to the `WishCreate` schema in
# schemas.py for the full request body the client sends when creating a wish (userinfo + astrology_message
# + status + wish_list), and to the `WishResponse` schema for the full response body the server sends
# back after creating or fetching a wish (including the server-generated id).
# """
#
#
# class Wish(Base):
#     __tablename__ = "wishes"
#
#     id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
#
#     # astrology_message and status belong here — each Wish has its own message and status
#     # a user can have multiple wishes with different statuses and messages
#     astrology_message: Mapped[str] = mapped_column(Text)
#     status: Mapped[str] = mapped_column(Enum("pending", "completed", "cancelled", name="wish_status"),
#                                         default="pending")
#
#     # foreign key → links each Wish to its owner User
#     user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
#
#     # ── relationship() #1 explained — Wish → User (MANY-TO-ONE) ────────────────────────────────
#     #
#     #  relationship("User", ...)
#     #  │
#     #  └─ "User" → the OTHER model class this Wish is connected to. Each Wish belongs to
#     #              ONE User. Written as a string because Python resolves class names lazily.
#     #
#     #  Mapped["User"]   ← NOT a list — this is a SINGLE object
#     #  │
#     #  └─ wish.userinfo returns ONE User object — not a list — because each Wish has exactly
#     #     one owner. SQLAlchemy runs SELECT * FROM users WHERE id = wish.user_id behind the scenes.
#     #     Without this, you would have to manually query: session.get(User, wish.user_id)
#     #
#     #  back_populates="wishes"
#     #  │
#     #  └─ "wishes" must EXACTLY match the field name on the User model (user.wishes).
#     #     This creates a TWO-WAY link:
#     #       • From Wish side → wish.userinfo  → gives the single User who owns this Wish
#     #       • From User side → user.wishes    → gives the list of ALL Wishes for that User
#     #     Both sides point at the SAME relationship from opposite ends.
#     #
#     #  Why is the field named `userinfo` and NOT `user`?
#     #  │
#     #  └─ The Pydantic model and schemas use `userinfo` as the field name (not `user`).
#     #     By naming the SQLAlchemy relationship field `userinfo`, it matches the schema exactly,
#     #     making it easier to serialize and deserialize without field name mismatches.
#     #
#     #  NO cascade here — this side does NOT cascade to User.
#     #  │
#     #  └─ Deleting a Wish should NOT delete the User who owns it. The cascade only goes
#     #     from User → Wish (defined on the User.wishes side), NOT from Wish → User.
#     #     This is correct: deleting a wish should not wipe out the user's account.
#     #
#     #  USAGE EXAMPLE (once DB is connected):
#     #     wish = session.get(Wish, 1)
#     #     wish.userinfo            → <User id=1 username='testuser1'>
#     #     wish.userinfo.username   → "testuser1"
#     #     wish.userinfo.bio        → "A test user for the wish system."
#     # ────────────────────────────────────────────────────────────────────────────────────────────
#     userinfo: Mapped["User"] = relationship("User", back_populates="wishes")
#
#     # ── relationship() #2 explained — Wish → WishItem (ONE-TO-MANY) ────────────────────────────
#     #
#     #  relationship("WishItem", ...)
#     #  │
#     #  └─ "WishItem" → the OTHER model class. Each Wish can have MANY WishItems.
#     #
#     #  Mapped[list["WishItem"]]   ← a LIST — one Wish has MANY WishItems
#     #  │
#     #  └─ wish.wish_list returns a LIST of WishItem objects.
#     #     e.g. [<WishItem name='Personal'>, <WishItem name='Official'>]
#     #     SQLAlchemy runs SELECT * FROM wish_items WHERE wish_id = wish.id behind the scenes.
#     #     Without this, you'd manually query: session.query(WishItem).filter_by(wish_id=1).all()
#     #
#     #  back_populates="wish"
#     #  │
#     #  └─ "wish" must EXACTLY match the field name on the WishItem model (wish_item.wish).
#     #     This creates a TWO-WAY link:
#     #       • From Wish side     → wish.wish_list   → gives a list of all WishItems for this Wish
#     #       • From WishItem side → wish_item.wish   → gives the single parent Wish
#     #
#     #  Why is the field named `wish_list` and NOT `wish_items`?
#     #  │
#     #  └─ The Pydantic model and schemas use `wish_list` as the field name (dict[str, wishlist]).
#     #     By naming the SQLAlchemy relationship field `wish_list`, it matches the schema exactly.
#     #
#     #  cascade="all, delete-orphan"
#     #  │
#     #  └─ This is defined on THIS side (Wish) because Wish is the PARENT of WishItem.
#     #     "all"           → propagate ALL session operations (add, delete etc.) to WishItems
#     #     "delete-orphan" → if a WishItem is removed from wish.wish_list in Python (without
#     #                       explicitly deleting it), SQLAlchemy will automatically delete it
#     #                       from the DB — no orphaned WishItem rows with no parent Wish allowed.
#     #     PRACTICAL EFFECT: session.delete(some_wish) → automatically deletes ALL WishItems
#     #                       where wish_id = some_wish.id in the same DB transaction.
#     #
#     #  USAGE EXAMPLE (once DB is connected):
#     #     wish = session.get(Wish, 1)
#     #     wish.wish_list                    → [<WishItem name='Personal'>, <WishItem name='Official'>]
#     #     wish.wish_list[0].name            → "Personal"
#     #     wish.wish_list[0].item1           → "Notebook"
#     #     wish.userinfo.username            → "testuser1"  (chain through to User)
#     # ────────────────────────────────────────────────────────────────────────────────────────────
#     wish_list: Mapped[list["WishItem"]] = relationship("WishItem", back_populates="wish", cascade="all, delete-orphan")
#
#     def __repr__(self):
#         return f"<Wish id={self.id} status={self.status} user_id={self.user_id}>"
