from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.category import (
    CategoryCreate,
    CategoryResponse
)

from app.schemas.book import BookResponse

from app.utils.dependencies import get_db

from app.crud.category import (
    create_category,
    get_all_categories,
    get_category_by_id,
    update_category,
    delete_category,
    get_books_by_category
)

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post(
    "/",
    response_model=CategoryResponse
)
def add_category(
        category: CategoryCreate,
        db: Session = Depends(get_db)
):
    return create_category(db, category)


@router.get(
    "/",
    response_model=list[CategoryResponse]
)
def read_categories(
        db: Session = Depends(get_db)
):
    return get_all_categories(db)


@router.get(
    "/{category_id}",
    response_model=CategoryResponse
)
def read_category(
        category_id: int,
        db: Session = Depends(get_db)
):
    category = get_category_by_id(
        db,
        category_id
    )

    if not category:
        raise HTTPException(
            404,
            "Category not found"
        )

    return category


@router.put(
    "/{category_id}",
    response_model=CategoryResponse
)
def edit_category(
        category_id: int,
        category: CategoryCreate,
        db: Session = Depends(get_db)
):
    updated = update_category(
        db,
        category_id,
        category
    )

    if not updated:
        raise HTTPException(
            404,
            "Category not found"
        )

    return updated


@router.delete(
    "/{category_id}"
)
def remove_category(
        category_id: int,
        db: Session = Depends(get_db)
):
    deleted = delete_category(
        db,
        category_id
    )

    if not deleted:
        raise HTTPException(
            404,
            "Category not found"
        )

    return {
        "message": "Category deleted"
    }


@router.get(
    "/{category_id}/books",
    response_model=list[BookResponse]
)
def category_books(
        category_id: int,
        db: Session = Depends(get_db)
):
    books = get_books_by_category(
        db,
        category_id
    )

    if books is None:
        raise HTTPException(
            404,
            "Category not found"
        )

    return books