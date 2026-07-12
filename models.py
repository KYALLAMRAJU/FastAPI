from datetime import UTC, datetime

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base


class User(Base):
    __tablename__ = "users"

    id                 : Mapped[int]            = mapped_column(Integer, primary_key=True, autoincrement=True,nullable=False)
    username           : Mapped[str]            = mapped_column(String(100), unique=True, index=True)
    firstname          : Mapped[str]            = mapped_column(String(100))
    lastname           : Mapped[str]            = mapped_column(String(100))
    password           : Mapped[str]            = mapped_column(String(255))
    confirmed_password : Mapped[str]            = mapped_column(String(255))
    email              : Mapped[str]            = mapped_column(String(255), unique=True, nullable=False)
    bio                : Mapped[str | None]     = mapped_column(Text, default="")
    isadmin            : Mapped[bool]           = mapped_column(Boolean, default=False, nullable=False)
    isactive           : Mapped[bool]           = mapped_column(Boolean, default=True, nullable=False)
    image_file         : Mapped[str | None]     = mapped_column(String(255), nullable=True,default=None)

    wishes             : Mapped[list["Wish"]]   = relationship("Wish", back_populates="userinfo", cascade="all, delete-orphan")
    reset_tokens       : Mapped[list["PasswordResetToken"]] = relationship("PasswordResetToken", back_populates="user", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User id={self.id} username={self.username}>"


class WishItem(Base):
    __tablename__ = "wish_items"

    id      : Mapped[int]        = mapped_column(Integer, primary_key=True, autoincrement=True)
    name    : Mapped[str]        = mapped_column(String(255))
    item1   : Mapped[str]        = mapped_column(String(255))
    item2   : Mapped[str]        = mapped_column(String(255))
    item3   : Mapped[str]        = mapped_column(String(255))
    wish_id : Mapped[int]        = mapped_column(Integer, ForeignKey("wishes.id", ondelete="CASCADE"))

    wish    : Mapped["Wish"]     = relationship("Wish", back_populates="wish_list")

    def __repr__(self):
        return f"<WishItem id={self.id} name={self.name} item1={self.item1}>"


class Wish(Base):
    __tablename__ = "wishes"

    id                : Mapped[int]              = mapped_column(Integer, primary_key=True, autoincrement=True)
    astrology_message : Mapped[str]              = mapped_column(Text)
    status            : Mapped[str]              = mapped_column(Enum("pending", "completed", "cancelled", name="wish_status"), default="pending")
    user_id           : Mapped[int]              = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"),index=True)

    userinfo          : Mapped["User"]           = relationship("User", back_populates="wishes")
    #here wishes.userinfo gives you the User object associated with that wish, and user.wishes gives you a list of Wish objects associated with that user.
    wish_list         : Mapped[list["WishItem"]] = relationship("WishItem", back_populates="wish", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Wish id={self.id} status={self.status} user_id={self.user_id}>"
# cleanup_orphaned_wishes_and_items()

class PasswordResetToken(Base):
    __tablename__ = "password_reset_token"

    id          : Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    user_id     : Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    token_hash  : Mapped[str] = mapped_column(String(64), unique=True, nullable=False)
    expires_at  : Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False,)
    created_at  : Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(UTC),)

    user: Mapped[User] = relationship(back_populates="reset_tokens")
