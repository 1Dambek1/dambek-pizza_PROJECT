import uuid

from sqlalchemy.orm import Mapped, mapped_column

from src2.db import Base


class Message(Base):
    __tablename__ = "messages"
    id: Mapped[int] = mapped_column(primary_key=True)
    chat_id: Mapped[uuid.UUID]
    message: Mapped[str]
