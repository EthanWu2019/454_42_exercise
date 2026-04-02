from dataclasses import dataclass
from typing import Optional


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    available: bool = True
    checked_out_by: Optional[str] = None  # member_id

    def is_available(self) -> bool:
        return self.available

    def check_out(self, member_id: str) -> None:
        self.available = False
        self.checked_out_by = member_id

    def return_book(self) -> None:
        self.available = True
        self.checked_out_by = None
