from fastapi import FastAPI

from app.database import Base, engine
from app.models import Todo, TodoCompletion
from app.routers.todos import router as todo_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Todo API",
    description="Backend API for managing todos",
    version="1.0.0"
)


app.include_router(todo_router)


@app.get("/")
def home():
    return {
        "message": "Todo API is running"
    }