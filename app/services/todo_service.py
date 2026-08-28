from datetime import date

from sqlalchemy.orm import Session

from app.models import Todo, TodoCompletion


def create_todo(
    db: Session,
    title: str,
    description: str | None,
    category: str,
    is_public: bool,
    slug: str
):
    todo = Todo(
        title=title,
        description=description,
        category=category,
        is_public=is_public,
        slug=slug
    )

    db.add(todo)
    db.commit()
    db.refresh(todo)

    return todo


def get_todos(
    db: Session,
    page: int,
    limit: int,
    category: str | None = None
):
    query = db.query(Todo)

    if category:
        query = query.filter(Todo.category == category)

    total = query.count()

    skip = (page - 1) * limit

    todos = (
        query
        .offset(skip)
        .limit(limit)
        .all()
    )

    return todos, total


def get_todo_by_id(db: Session, todo_id: int):
    return db.query(Todo).filter(Todo.id == todo_id).first()


def get_todo_by_slug(db: Session, slug: str):
    return db.query(Todo).filter(Todo.slug == slug).first()


def complete_today(db: Session, todo_id: int):
    today = date.today()

    existing = (
        db.query(TodoCompletion)
        .filter(
            TodoCompletion.todo_id == todo_id,
            TodoCompletion.completion_date == today
        )
        .first()
    )

    if existing:
        return existing

    completion = TodoCompletion(
        todo_id=todo_id,
        completion_date=today
    )

    db.add(completion)
    db.commit()
    db.refresh(completion)

    return completion