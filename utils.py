# ============================================================
# ❌ OLD / DEPRECATED — Password Hashing using `passlib`
# ============================================================
# These functions were the ORIGINAL way of hashing and verifying
# passwords in this project. They used the `passlib` library with
# the `bcrypt` scheme, which was the standard approach in early
# FastAPI tutorials and documentation.
#
# WHY IT WAS REPLACED:
#   - The project was later refactored to centralize ALL authentication
#     logic (hashing, token creation, token verification, user lookup)
#     inside `auth.py`.
#   - `auth.py` now uses the `pwdlib` library (`PasswordHash.recommended()`)
#     which is a more modern, actively maintained alternative to `passlib`.
#     (`passlib` has been largely unmaintained since 2020.)
#
# ✅ NEW WAY — See `auth.py`:
#   from auth import hash_password, verify_password
#   - `hash_password(password: str) -> str`
#       uses: pwdlib.PasswordHash.recommended().hash(password)
#   - `verify_password(plain_password: str, hashed_password: str) -> bool`
#       uses: pwdlib.PasswordHash.recommended().verify(plain, hashed)
#
# ⚠️  WARNING: Passwords hashed with passlib/bcrypt (below) are NOT
#     compatible with passwords hashed via pwdlib. Do NOT mix them.
#     All active code in this project imports from `auth.py` only.
#
# These functions below are kept here purely for historical reference
# and are NOT imported or used anywhere in the project.
# ============================================================

# from passlib.context import CryptContext
#
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
# def hash_password(password: str) -> str:
#     return pwd_context.hash(password)
#
# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     return pwd_context.verify(plain_password, hashed_password)
