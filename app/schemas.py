from datetime import datetime

from pydantic import BaseModel


class TodoCreate(BaseModel):
    title: str
    description: str | None = None
    category: str
    is_public: bool = False


class TodoResponse(BaseModel):
    id: int
    slug: str
    title: str
    description: str | None
    category: str
    is_public: bool
    image_url: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True