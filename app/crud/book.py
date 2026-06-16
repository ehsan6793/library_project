from sqlalchemy.orm import Session

from app.models.book import Book
from app.models.author import Author
from app.models.category import Category

from app.schemas.book import BookCreate


def create_book(
        db: Session,
        book: BookCreate
):

    # validate author exists
    author = db.query(Author).filter(
        Author.id == book.author_id
    ).first()

    if not author:
        return "author_not_found"

    # validate category exists
    category = db.query(Category).filter(
        Category.id == book.category_id
    ).first()

    if not category:
        return "category_not_found"

    db_book = Book(
        title=book.title,
        description=book.description,
        publish_year=book.publish_year,
        pages=book.pages,
        author_id=book.author_id,
        category_id=book.category_id
    )

    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    return db_book


def get_all_books(db: Session):
    return db.query(Book).all()


def get_book_by_id(
        db: Session,
        book_id: int
):

    return db.query(Book).filter(
        Book.id == book_id
    ).first()


def update_book(
        db: Session,
        book_id: int,
        updated_book: BookCreate
):

    book = db.query(Book).filter(
        Book.id == book_id
    ).first()

    if not book:
        return None

    author = db.query(Author).filter(
        Author.id == updated_book.author_id
    ).first()

    if not author:
        return "author_not_found"

    category = db.query(Category).filter(
        Category.id == updated_book.category_id
    ).first()

    if not category:
        return "category_not_found"

    book.title = updated_book.title
    book.description = updated_book.description
    book.publish_year = updated_book.publish_year
    book.pages = updated_book.pages
    book.author_id = updated_book.author_id
    book.category_id = updated_book.category_id

    db.commit()
    db.refresh(book)

    return book


def delete_book(
        db: Session,
        book_id: int
):

    book = db.query(Book).filter(
        Book.id == book_id
    ).first()

    if not book:
        return None

    db.delete(book)
    db.commit()

    return book


def search_book_by_title(
        db: Session,
        title: str
):

    return db.query(Book).filter(
        Book.title.ilike(f"%{title}%")
    ).all()


def filter_books(
        db: Session,
        author_id: int = None,
        category_id: int = None
):

    query = db.query(Book)

    if author_id:
        query = query.filter(
            Book.author_id == author_id
        )

    if category_id:
        query = query.filter(
            Book.category_id == category_id
        )

    return query.all()