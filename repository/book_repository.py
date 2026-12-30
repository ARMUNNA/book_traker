from database import SessionLocal
from model.book_model import Book


# শুধু database-এর কাজ। "with" শেষ হলে session নিজে থেকেই বন্ধ হয়।
class BookRepository:
    def add_book(self, book: Book):
        with SessionLocal() as connection:
            connection.add(book)
            connection.commit()
            connection.refresh(book)
            return book

    def all_books(self):
        with SessionLocal() as connection:
            return connection.query(Book).order_by(Book.book_id).all()

    def get_book(self, book_id: int):
        with SessionLocal() as connection:
            return connection.query(Book).filter(Book.book_id == book_id).first()

    def update_book(self, book_id: int, book_payload: dict):
        with SessionLocal() as connection:
            book = connection.query(Book).filter(Book.book_id == book_id).first()
            if book is None:
                return None
            for key, value in book_payload.items():
                setattr(book, key, value)
            connection.commit()
            connection.refresh(book)
            return book

    def delete_book(self, book_id: int):
        with SessionLocal() as connection:
            book = connection.query(Book).filter(Book.book_id == book_id).first()
            if book is None:
                return False
            connection.delete(book)
            connection.commit()
            return True
