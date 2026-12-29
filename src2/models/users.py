from sqlalchemy.orm import Mapped, mapped_column, relationship

from src2.db import Base

# from .basket import Basket
from .pizza import Pizza


class User(Base):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)

    username: Mapped[str]

    name: Mapped[str]
    surname: Mapped[str]
    address: Mapped[str]

    password: Mapped[str]

    # basket: Mapped[list["Pizza"]] = relationship(
    #     secondary=Basket.__table__, overlaps="pizza"
    # )
