from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    title: str = Field(min_length=2)

    description: str

    publish_year: int = Field(
        gt=1900,
        lt=2030
    )

    pages: int = Field(gt=0)

    author_id: int
    category_id: int


class BookResponse(BaseModel):
    id: int
    title: str
    description: str
    publish_year: int
    pages: int
    author_id: int
    category_id: int

    class Config:
        from_attributes = True