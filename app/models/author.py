from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


class Author(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    birth_year = Column(Integer)

    books = relationship(
        "Book",
        back_populates="author",
        cascade="all, delete"
    )