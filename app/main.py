from app.db.db import SessionLocal
from app.db import crud

def main():
    db = SessionLocal()
    try:
        categories = crud.get_categories(db)
        print("=== Категории ===")
        for cat in categories:
            print(f"ID: {cat.id}, Название: {cat.title}")
            books = crud.get_books(db, category_id=cat.id)
            if books:
                print("  Книги в этой категории:")
                for book in books:
                    print(f"    - {book.title} (Цена: {book.price}, Описание: {book.description or 'нет'})")
            else:
                print("  (нет книг)")
            print()
    finally:
        db.close()

if __name__ == "__main__":
    main()