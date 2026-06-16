from sqlalchemy.orm import Session
from app.models.author import Author
from app.schemas.author import AuthorCreate


def create_author(db: Session, author: AuthorCreate):
    db_author = Author(
        full_name=author.full_name,
        birth_year=author.birth_year
    )

    db.add(db_author)
    db.commit()
    db.refresh(db_author)

    return db_author


def get_all_authors(db: Session):
    return db.query(Author).all()


def get_author_by_id(db: Session, author_id: int):
    return db.query(Author).filter(
        Author.id == author_id
    ).first()


def update_author(
        db: Session,
        author_id: int,
        updated_author: AuthorCreate
):

    author = db.query(Author).filter(
        Author.id == author_id
    ).first()

    if not author:
        return None

    author.full_name = updated_author.full_name
    author.birth_year = updated_author.birth_year

    db.commit()
    db.refresh(author)

    return author


def delete_author(
        db: Session,
        author_id: int
):

    author = db.query(Author).filter(
        Author.id == author_id
    ).first()

    if not author:
        return None

    db.delete(author)
    db.commit()

    return author


def get_books_by_author(
        db: Session,
        author_id: int
):

    author = db.query(Author).filter(
        Author.id == author_id
    ).first()

    if not author:
        return None

    return author.books