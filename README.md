# 📝 Todo API

A simple and scalable RESTful Todo API built with **FastAPI**.

## 🚀 Features

- ➕ Create Todo
- 📋 Get paginated Todos
- 🔎 Get Todo by ID or slug
- 🏷️ Filter Todos by category
- ✅ Mark Todo as complete for today
- 🖼️ Upload and attach an image
- 🔒 Create public or private Todos
- 📚 Interactive Swagger API documentation

## 🛠️ Tech Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **Uvicorn**
- **uv**

## 📁 Project Structure

```text
Todo/
├── app/
│   ├── routers/
│   │   └── todos.py
│   ├── services/
│   │   └── todo_service.py
│   ├── database.py
│   ├── dependencies.py
│   ├── models.py
│   └── schemas.py
├── uploads/
├── main.py
├── todo.db
├── pyproject.toml
└── README.md
⚡ Run Locally

Install dependencies:

uv sync

Start the server:

uv run fastapi dev main.py

API:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs
## 📌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/todos/` | Create Todo |
| `GET` | `/todos/` | Get paginated Todos |
| `GET` | `/todos/{todo_id}` | Get Todo by ID |
| `GET` | `/todos/slug/{slug}` | Get Todo by slug |
| `POST` | `/todos/{todo_id}/complete-today` | Complete Todo for today |
| `POST` | `/todos/{todo_id}/image` | Upload Todo image |

Category filtering is supported through:
`GET /todos/?category=Learning`
```
## 👨‍💻 Author

Made with ❤️ by [** Shrestha Mukherjee**](https://github.com/Shrestha-Developer)
```
This is the version I'd recommend submitting: **professional, short, and enough to show that you understand the project without making the README unnecessarily huge.
