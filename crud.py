from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Book
from schemas import BookCreate


def create_book(db: Session, book: BookCreate):
    nw_book = Book(
        title=book.title,
        author=book.author,
        year=book.year,
        page=book.page
    )

    db.add(nw_book)
    db.commit()
    db.refresh(nw_book)

    return nw_book


def get_books(db: Session):
    books = db.scalars(select(Book)).all()
    return books


def get_book(db: Session, book_id: int):
    book = db.scalars(select(Book).where(Book.id == book_id)).first()

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


def update_book(db: Session, book_id: int, prod: BookCreate):
    book = db.scalars(select(Book).where(Book.id == book_id)).first()

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    book.title = prod.title
    book.author = prod.author
    book.year = prod.year
    book.page = prod.page

    db.commit()
    db.refresh(book)

    return book


def delete_book(db: Session, book_id: int):
    book = db.scalars(select(Book).where(Book.id == book_id)).first()

    if book is None:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    db.delete(book)
    db.commit()

    return {
        "message": "Book deleted successfully"
    }