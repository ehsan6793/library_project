from fastapi import FastAPI

from app.database import Base, engine

# models import (IMPORTANT)
from app.models import author
from app.models import category
from app.models import book

# routers import
from app.routers import author as author_router
from app.routers import category as category_router
from app.routers import book as book_router


# create tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Library Management API",
    description="""
    API for managing library system.

    Features:
    - Manage Authors
    - Manage Categories
    - Manage Books
    - Search Books
    - Filter Books
    """,
    version="1.0.0"
)


# include routers
app.include_router(author_router.router)
app.include_router(category_router.router)
app.include_router(book_router.router)


@app.get(
    "/",
    summary="Health Check",
    description="Check if API server is running"
)
def home():
    return {
        "message": "Library API is running successfully"
    }