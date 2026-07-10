from pydantic import BaseModel, Field

class BookCreate(BaseModel):
    title: str = Field(min_length=2)
    author: str = Field(min_length=2, max_length=30)
    year: int = Field(gt=0, le=2026)
    page: int = Field(gt=0)

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    year: int
    page: int

    model_config = {
        "form_attributes": True
    }

