# 📚 Library API

A simple REST API built with **FastAPI** and **SQLAlchemy** for managing books.

## 🚀 Features

* Create a new book
* Get all books
* Get a book by ID
* Update book information
* Delete a book

## 🛠️ Technologies

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic

## 📂 Project Structure

```text
library_api/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
│
└── routers/
    └── books.py
```

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/library-api.git
```

Go to the project directory:

```bash
cd library-api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

Run the application:

```bash
uvicorn main:app --reload
```

## 📖 API Documentation

After running the server, open:

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

## 📌 Endpoints

| Method | Endpoint      | Description       |
| ------ | ------------- | ----------------- |
| GET    | `/books`      | Get all books     |
| GET    | `/books/{id}` | Get a book by ID  |
| POST   | `/books`      | Create a new book |
| PUT    | `/books/{id}` | Update a book     |
| DELETE | `/books/{id}` | Delete a book     |

## 📚 What I Learned

This project helped me practice:

* FastAPI routing
* SQLAlchemy ORM
* CRUD operations
* SQLite integration
* Pydantic schemas
* Project structure
* Dependency Injection (`Depends`)
* Git & GitHub basics
