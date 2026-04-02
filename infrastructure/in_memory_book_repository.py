from typing import Dict, List, Optional

from domain.book import Book
from adapters.book_repository import BookRepository


class InMemoryBookRepository(BookRepository):

    def __init__(self):
        self._store: Dict[str, Book] = {}

    def get_by_isbn(self, isbn: str) -> Optional[Book]:
        return self._store.get(isbn)

    def save(self, book: Book) -> None:
        self._store[book.isbn] = book

    def list_all(self) -> List[Book]:
        return list(self._store.values())
