from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.author import (
    AuthorCreate,
    AuthorResponse
)

from app.schemas.book import BookResponse

from app.utils.dependencies import get_db

from app.crud.author import (
    create_author,
    get_all_authors,
    get_author_by_id,
    update_author,
    delete_author,
    get_books_by_author
)

router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)


@router.post(
    "/",
    response_model=AuthorResponse,
    summary="Create new author"
)
def add_author(
        author: AuthorCreate,
        db: Session = Depends(get_db)
):
    return create_author(db, author)


@router.get(
    "/",
    response_model=list[AuthorResponse],
    summary="Get all authors"
)
def read_authors(
        db: Session = Depends(get_db)
):
    return get_all_authors(db)


@router.get(
    "/{author_id}",
    response_model=AuthorResponse,
    summary="Get author by id"
)
def read_author(
        author_id: int,
        db: Session = Depends(get_db)
):
    author = get_author_by_id(db, author_id)

    if not author:
        raise HTTPException(404, "Author not found")

    return author


@router.put(
    "/{author_id}",
    response_model=AuthorResponse,
    summary="Update author"
)
def edit_author(
        author_id: int,
        author: AuthorCreate,
        db: Session = Depends(get_db)
):
    updated = update_author(
        db,
        author_id,
        author
    )

    if not updated:
        raise HTTPException(404, "Author not found")

    return updated


@router.delete(
    "/{author_id}",
    summary="Delete author"
)
def remove_author(
        author_id: int,
        db: Session = Depends(get_db)
):
    deleted = delete_author(
        db,
        author_id
    )

    if not deleted:
        raise HTTPException(404, "Author not found")

    return {"message": "Author deleted"}


@router.get(
    "/{author_id}/books",
    response_model=list[BookResponse],
    summary="Get all books by author"
)
def author_books(
        author_id: int,
        db: Session = Depends(get_db)
):
    books = get_books_by_author(
        db,
        author_id
    )

    if books is None:
        raise HTTPException(404, "Author not found")

    return books