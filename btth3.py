from fastapi import FastAPI

app = FastAPI(title="Library API", description="API thống kê thư viện", version="1.0.0")

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "HTML & CSS",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "MySQL Database",
        "author": "Le Van C",
        "category": "database",
        "year": 2019,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Computer Network",
        "author": "Pham Van D",
        "category": "network",
        "year": 2022,
        "is_available": True,
    },
    {
        "id": 5,
        "title": "JavaScript Basic",
        "author": "Nguyen Van E",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True,
    },
]


# API 1: Thống kê sách
@app.get("/books/statistics")
def statistics():

    total_books = len(books)

    available_books = sum(1 for book in books if book["is_available"])

    borrowed_books = sum(1 for book in books if not book["is_available"])

    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books,
    }


# API 2: Danh sách thể loại
@app.get("/books/categories")
def categories():

    categories = list(set(book["category"] for book in books))

    return {"categories": categories}


# API 3: Sách mới nhất
@app.get("/books/latest")
def latest_book():

    if len(books) == 0:
        return {"message": "No books available"}

    latest = max(books, key=lambda book: book["year"])

    return latest
