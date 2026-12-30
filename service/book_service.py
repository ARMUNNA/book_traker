from fastapi import HTTPException, status

from model.book_model import Book
from repository.book_repository import BookRepository
from schema import BookCreate, BookResponse, BookUpdate

SAMPLE_BOOKS = [
    ("Pather Panchali", "Bibhutibhushan Bandyopadhyay"),
    ("Gitanjali", "Rabindranath Tagore"),
    ("Agnibina", "Kazi Nazrul Islam"),
    ("Lalsalu", "Syed Waliullah"),
    ("Python Crash Course", "Eric Matthes"),
]


# নিয়মকানুন (ধার দেওয়া, ফেরত নেওয়া, ID আছে কি না)
class BookService:
    def __init__(self):
        self.repository = BookRepository()

    # table খালি থাকলে ৫টি sample বই যোগ হয়
    def add_sample_books(self):
        if not self.repository.all_books():
            for title, author in SAMPLE_BOOKS:
                self.repository.add_book(Book(title=title, author=author))

    def save_book(self, book_payload: BookCreate):
        model = Book(**book_payload.model_dump())
        db_response = self.repository.add_book(model)
        return self.make_response(db_response)

    def get_all_books(self):
        response_list = []
        for book in self.repository.all_books():
            response_list.append(self.make_response(book))
        return response_list

    def get_book(self, book_id: int):
        book = self.repository.get_book(book_id)
        if book is None:
            raise self.not_found(book_id)
        return self.make_response(book)

    def update_book(self, book_id: int, book_payload: BookUpdate):
        payload = book_payload.model_dump(exclude_unset=True, exclude_none=True)
        book = self.repository.update_book(book_id, payload)
        if book is None:
            raise self.not_found(book_id)
        return self.make_response(book)

    def borrow_book(self, book_id: int):
        return self.change_status(book_id, "Borrowed")

    def return_book(self, book_id: int):
        return self.change_status(book_id, "Available")

    def delete_book(self, book_id: int):
        if not self.repository.delete_book(book_id):
            raise self.not_found(book_id)
        return {"message": f"Book {book_id} deleted"}

    # ---------- সাহায্যকারী function ----------
    def change_status(self, book_id: int, new_status: str):
        if self.get_book(book_id).status == new_status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Book {book_id} is already {new_status.lower()}",
            )
        book = self.repository.update_book(book_id, {"status": new_status})
        return self.make_response(book)

    def make_response(self, book: Book):
        return BookResponse.model_validate(book)

    def not_found(self, book_id: int):
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No book found with ID {book_id}",
        )
