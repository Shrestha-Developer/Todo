import os
import uuid
from math import ceil

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas import TodoCreate, TodoResponse
from app.services import todo_service


router = APIRouter(
    prefix="/todos",
    tags=["Todos"]
)


UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


def create_slug(title: str):
    return title.lower().replace(" ", "-")


@router.post("/", response_model=TodoResponse, status_code=201)
def create_todo(
    todo: TodoCreate,
    db: Session = Depends(get_db)
):
    slug = create_slug(todo.title)

    existing = todo_service.get_todo_by_slug(db, slug)

    if existing:
        slug = f"{slug}-{uuid.uuid4().hex[:6]}"

    return todo_service.create_todo(
        db=db,
        title=todo.title,
        description=todo.description,
        category=todo.category,
        is_public=todo.is_public,
        slug=slug
    )


@router.get("/", response_model=dict)
def get_todos(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    category: str | None = None,
    db: Session = Depends(get_db)
):
    todos, total = todo_service.get_todos(
        db=db,
        page=page,
        limit=limit,
        category=category
    )

    total_pages = ceil(total / limit) if total > 0 else 0

    return {
        "items": todos,
        "page": page,
        "limit": limit,
        "total": total,
        "total_pages": total_pages
    }


@router.get("/slug/{slug}", response_model=TodoResponse)
def get_todo_by_slug(
    slug: str,
    db: Session = Depends(get_db)
):
    todo = todo_service.get_todo_by_slug(db, slug)

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todo


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo_by_id(
    todo_id: int,
    db: Session = Depends(get_db)
):
    todo = todo_service.get_todo_by_id(db, todo_id)

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return todo


@router.post("/{todo_id}/complete-today")
def complete_todo_today(
    todo_id: int,
    db: Session = Depends(get_db)
):
    todo = todo_service.get_todo_by_id(db, todo_id)

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    completion = todo_service.complete_today(
        db=db,
        todo_id=todo_id
    )

    return {
        "message": "Todo marked as complete for today",
        "todo_id": todo_id,
        "date": completion.completion_date,
        "status": "completed"
    }


@router.post("/{todo_id}/image")
def upload_image(
    todo_id: int,
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    todo = todo_service.get_todo_by_id(db, todo_id)

    if not todo:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    if not image.content_type or not image.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Only image files are allowed"
        )

    file_extension = os.path.splitext(image.filename)[1]

    filename = f"{uuid.uuid4()}{file_extension}"

    file_path = os.path.join(
        UPLOAD_DIR,
        filename
    )

    with open(file_path, "wb") as file:
        file.write(image.file.read())

    todo.image_url = f"/uploads/istockphoto-2027278927-2048x2048.jpg"

    db.commit()
    db.refresh(todo)

    return {
        "message": "Image uploaded successfully",
        "image_url": todo.image_url
    }