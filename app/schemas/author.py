from pydantic import BaseModel, Field


class AuthorCreate(BaseModel):
    full_name: str = Field(min_length=2)
    birth_year: int


class AuthorResponse(BaseModel):
    id: int
    full_name: str
    birth_year: int

    class Config:
        from_attributes = True