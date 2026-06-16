from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate


def create_category(
        db: Session,
        category: CategoryCreate
):

    db_category = Category(
        title=category.title
    )

    db.add(db_category)
    db.commit()
    db.refresh(db_category)

    return db_category


def get_all_categories(db: Session):
    return db.query(Category).all()


def get_category_by_id(
        db: Session,
        category_id: int
):

    return db.query(Category).filter(
        Category.id == category_id
    ).first()


def update_category(
        db: Session,
        category_id: int,
        updated_category: CategoryCreate
):

    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if not category:
        return None

    category.title = updated_category.title

    db.commit()
    db.refresh(category)

    return category


def delete_category(
        db: Session,
        category_id: int
):

    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if not category:
        return None

    db.delete(category)
    db.commit()

    return category


def get_books_by_category(
        db: Session,
        category_id: int
):

    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if not category:
        return None

    return category.books