from dataclasses import dataclass, field
from typing import List


@dataclass
class Member:
    member_id: str
    name: str
    email: str
    checked_out_isbns: List[str] = field(default_factory=list)

    def borrow(self, isbn: str) -> None:
        self.checked_out_isbns.append(isbn)

    def return_book(self, isbn: str) -> None:
        self.checked_out_isbns.remove(isbn)
