from sqlalchemy import Column, Integer, String

from database import Base


class Book(Base):
    __tablename__ = "books"
    book_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(150), nullable=False)
    author = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False, default="Available")

    # console-এ বইয়ের তথ্য দেখানোর জন্য
    def display(self):
        print(f"ID: {self.book_id} | {self.title} | {self.author} | {self.status}")
