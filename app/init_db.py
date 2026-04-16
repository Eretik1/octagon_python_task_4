from app.db.db import engine, SessionLocal
from app.db import models, crud

def init_db() -> None:
    models.Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        categories_data = [
            {"title": "Фантастика"},
            {"title": "Детективы"}
        ]

        created_categories = []
        for cat_data in categories_data:
            existing = crud.get_category_by_title(db, cat_data["title"])
            if existing:
                created_categories.append(existing)
            else:
                new_cat = crud.create_category(db, cat_data["title"])
                created_categories.append(new_cat)

        books_data = [
            (created_categories[0], [
                ("Дюна", "Эпическая сага о пустынной планете", 15.99, "https://octagon-students.ru/"),
                ("1984", "Антиутопия Джорджа Оруэлла", 12.50, "https://octagon-students.ru/"),
                ("Автостопом по галактике", "Юмористическая фантастика", 10.75, "https://octagon-students.ru/"),
            ]),
            (created_categories[1], [
                ("Убийство в Восточном экспрессе", "Классический детектив Агаты Кристи", 11.20, "https://octagon-students.ru/"),
                ("Шерлок Холмс", "Сборник рассказов о великом сыщике", 14.30, "https://octagon-students.ru/"),
                ("Девушка с татуировкой дракона", "Скандинавский детектив", 13.90, "https://octagon-students.ru/"),
            ]),
        ]

        for category, books in books_data:
            for title, desc, price, url in books:
                existing_books = crud.get_books(db, category_id=category.id)
                if any(b.title == title for b in existing_books):
                    continue
                crud.create_book(db, title=title, price=price, category_id=category.id,
                                 description=desc, url=url)
    finally:
        db.close()

if __name__ == "__main__":
    init_db()