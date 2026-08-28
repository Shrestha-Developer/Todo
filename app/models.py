from datetime import datetime, date

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Date, ForeignKey
from app.database import Base


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    slug = Column(String, unique=True, nullable=False, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    category = Column(String, nullable=False)
    is_public = Column(Boolean, default=False)
    image_url = Column(String, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )


class TodoCompletion(Base):
    __tablename__ = "todo_completions"

    id = Column(Integer, primary_key=True, index=True)
    todo_id = Column(Integer, ForeignKey("todos.id"), nullable=False)
    completion_date = Column(Date, default=date.today, nullable=False)