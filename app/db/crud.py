from sqlalchemy.orm import Session
from typing import List, Optional
from app.db import models
from app.db.models import Book, Category

def create_category(db: Session, title: str) -> Category:
    db_category = Category(title=title)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_category(db: Session, category_id: int) -> Optional[Category]:
    return db.query(Category).filter(Category.id == category_id).first()

def get_category_by_title(db: Session, title: str) -> Optional[Category]:
    return db.query(Category).filter(Category.title == title).first()

def get_categories(db: Session, skip: int = 0, limit: int = 100) -> List[Category]:
    return db.query(Category).offset(skip).limit(limit).all()

def update_category(db: Session, category_id: int, title: str) -> Optional[Category]:
    category = get_category(db, category_id)
    if category:
        category.title = title
        db.commit()
        db.refresh(category)
    return category

def delete_category(db: Session, category_id: int) -> bool:
    category = get_category(db, category_id)
    if category:
        db.delete(category)
        db.commit()
        return True
    return False

def create_book(
    db: Session,
    title: str,
    price: float,
    category_id: int,
    description: Optional[str] = None,
    url: str = ""
) -> Book:
    db_book = Book(
        title=title,
        description=description,
        price=price,
        url=url,
        category_id=category_id
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def get_book(db: Session, book_id: int) -> Optional[Book]:
    return db.query(Book).filter(Book.id == book_id).first()

def get_books(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = None
) -> List[Book]:
    query = db.query(Book)
    if category_id is not None:
        query = query.filter(Book.category_id == category_id)
    return query.offset(skip).limit(limit).all()

def update_book(
    db: Session,
    book_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    price: Optional[float] = None,
    url: Optional[str] = None,
    category_id: Optional[int] = None
) -> Optional[Book]:
    book = get_book(db, book_id)
    if not book:
        return None
    if title is not None:
        book.title = title
    if description is not None:
        book.description = description
    if price is not None:
        book.price = price
    if url is not None:
        book.url = url
    if category_id is not None:
        book.category_id = category_id
    db.commit()
    db.refresh(book)
    return book

def delete_book(db: Session, book_id: int) -> bool:
    book = get_book(db, book_id)
    if book:
        db.delete(book)
        db.commit()
        return True
    return False