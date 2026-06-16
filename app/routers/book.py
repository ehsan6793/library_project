from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.book import (
    BookCreate,
    BookResponse
)

from app.utils.dependencies import get_db

from app.crud.book import (
    create_book,
    get_all_books,
    get_book_by_id,
    update_book,
    delete_book,
    search_book_by_title,
    filter_books
)

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.post(
    "/",
    response_model=BookResponse
)
def add_book(
        book: BookCreate,
        db: Session = Depends(get_db)
):
    result = create_book(db, book)

    if result == "author_not_found":
        raise HTTPException(
            404,
            "Author does not exist"
        )

    if result == "category_not_found":
        raise HTTPException(
            404,
            "Category does not exist"
        )

    return result


@router.get(
    "/",
    response_model=list[BookResponse]
)
def read_books(
        db: Session = Depends(get_db)
):
    return get_all_books(db)


@router.get(
    "/{book_id}",
    response_model=BookResponse
)
def read_book(
        book_id: int,
        db: Session = Depends(get_db)
):
    book = get_book_by_id(
        db,
        book_id
    )

    if not book:
        raise HTTPException(
            404,
            "Book not found"
        )

    return book


@router.put(
    "/{book_id}",
    response_model=BookResponse
)
def edit_book(
        book_id: int,
        book: BookCreate,
        db: Session = Depends(get_db)
):
    result = update_book(
        db,
        book_id,
        book
    )

    if result is None:
        raise HTTPException(
            404,
            "Book not found"
        )

    if result == "author_not_found":
        raise HTTPException(
            404,
            "Author does not exist"
        )

    if result == "category_not_found":
        raise HTTPException(
            404,
            "Category does not exist"
        )

    return result


@router.delete(
    "/{book_id}"
)
def remove_book(
        book_id: int,
        db: Session = Depends(get_db)
):
    deleted = delete_book(
        db,
        book_id
    )

    if not deleted:
        raise HTTPException(
            404,
            "Book not found"
        )

    return {
        "message": "Book deleted"
    }


@router.get(
    "/search/",
    response_model=list[BookResponse]
)
def search_books(
        title: str,
        db: Session = Depends(get_db)
):
    return search_book_by_title(
        db,
        title
    )


@router.get(
    "/filter/",
    response_model=list[BookResponse]
)
def filter_book_list(
        author_id: int = None,
        category_id: int = None,
        db: Session = Depends(get_db)
):
    return filter_books(
        db,
        author_id,
        category_id
    )