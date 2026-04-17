from fastapi import FastAPI
from app.api import books, categories

app = FastAPI(title="Bookstore API", version="1.0")

app.include_router(books.router)
app.include_router(categories.router)

@app.get("/")

@app.get("/health", status_code=200)
def health_check():
    return {"status": "ok", "message": "Service is alive"}