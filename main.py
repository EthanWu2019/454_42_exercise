import tkinter as tk

from domain.book import Book
from domain.member import Member
from infrastructure.in_memory_book_repository import InMemoryBookRepository
from infrastructure.in_memory_member_repository import InMemoryMemberRepository
from infrastructure.console_notification_service import ConsoleNotificationService
from infrastructure.gui import LibraryApp


def main():
    book_repo = InMemoryBookRepository()
    member_repo = InMemoryMemberRepository()
    notifier = ConsoleNotificationService()

    # Seed data
    book_repo.save(Book(isbn="978-0-13-468599-1", title="Clean Architecture", author="Robert C. Martin"))
    book_repo.save(Book(isbn="978-0-201-63361-0", title="Design Patterns", author="Gang of Four"))
    member_repo.save(Member(member_id="m1", name="Alice Chen", email="alice@library.edu"))
    member_repo.save(Member(member_id="m2", name="Bob Patel", email="bob@library.edu"))

    root = tk.Tk()
    LibraryApp(root, book_repo, member_repo, notifier)
    root.mainloop()


if __name__ == "__main__":
    main()
