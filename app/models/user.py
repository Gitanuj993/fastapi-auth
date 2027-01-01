import uuid

from sqlalchemy import String,Text,Boolean,DateTime,CheckConstraint,func,text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class User(Base) :
    __tablename__ = "users"
    __tableargs__ = ( CheckConstraint(
        "role IN ('user','admin')",
        name = "valid_user_role"
    ) )

    id : Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default= uuid.UUID
    )

    username : Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    hashed_password : Mapped[str] = mapped_column(
        TEXT,
        nullable=False
    )

    email : Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )


    is_active : Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
        server_default=text(True)
    )

    role : Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="user",
        server_default=text("'user'") #?
    )

    created_at : Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    