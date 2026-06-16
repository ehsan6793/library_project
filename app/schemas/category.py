from pydantic import BaseModel, Field


class CategoryCreate(BaseModel):
    title: str = Field(min_length=2)


class CategoryResponse(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True