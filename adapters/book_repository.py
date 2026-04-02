from abc import ABC, abstractmethod
from typing import List, Optional

from domain.book import Book


class BookRepository(ABC):

    @abstractmethod
    def get_by_isbn(self, isbn: str) -> Optional[Book]:
        pass

    @abstractmethod
    def save(self, book: Book) -> None:
        pass

    @abstractmethod
    def list_all(self) -> List[Book]:
        pass
