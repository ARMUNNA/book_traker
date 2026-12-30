from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import ValidationError

from controller.book_controller import router
from database import Base, engine
from model.book_model import Book  # create_all-এর জন্য এই import দরকার
from schema import BookCreate, BookUpdate
from service.book_service import BookService

#next two for render
from pathlib import Path
from fastapi.staticfiles import StaticFiles
#render

app = FastAPI()

# index.html যেন browser থেকে এই API-কে call করতে পারে
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

Base.metadata.create_all(engine)
app.include_router(router)
#next two for render
FRONTEND_DIR = Path(__file__).parent / "frontend"
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
#render

BookService().add_sample_books()


# ---------- Console menu (job sheet): python main.py ----------
def menu():
    service = BookService()
    while True:
        print("\n1.Add  2.View All  3.Search  4.Update  5.Borrow  6.Return  7.Delete  0.Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        try:
            if choice == "1":
                book = BookCreate(title=input("Title: ").strip(), author=input("Author: ").strip())
                show(service.save_book(book))
            elif choice == "2":
                for book in service.get_all_books():
                    show(book)
            elif choice in ("3", "4", "5", "6", "7"):
                book_id = int(input("Book ID: "))
                if choice == "3":
                    show(service.get_book(book_id))
                elif choice == "4":
                    title = input("New title (blank = same): ").strip() or None
                    author = input("New author (blank = same): ").strip() or None
                    show(service.update_book(book_id, BookUpdate(title=title, author=author)))
                elif choice == "5":
                    show(service.borrow_book(book_id))
                elif choice == "6":
                    show(service.return_book(book_id))
                else:
                    print(service.delete_book(book_id)["message"])
            else:
                print("Invalid choice")
        except HTTPException as error:
            print("Error:", error.detail)
        except (ValueError, ValidationError):
            print("Error: invalid input")


def show(response):
    Book(**response.model_dump()).display()


if __name__ == "__main__":
    menu()
