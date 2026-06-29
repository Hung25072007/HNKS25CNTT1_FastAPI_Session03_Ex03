from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "status": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "status": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "status": False
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "status": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "status": True
    },
]

@app.get("/books/statistics")
def get_statistics():
    available_books = 0
    borrowed_books = 0
    for item in books:
        if item["status"] is True:
            available_books += 1
        else:
            borrowed_books += 1

    return {
        "total_books" : len(books),
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories():
    list = []
    for item in books:
        if item["category"] not in list:
            list.append(item["category"])
    return list

@app.get("/books/latest")
def get_year_max():
    if not books:
        return {
            "message": "No books available"
        }   
    max = books[0]
    for item in books:
        if max["year"] < item["year"]:
            max = item

    return {
        "message": max
    }
