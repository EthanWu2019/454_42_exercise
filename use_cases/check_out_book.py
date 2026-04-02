from adapters.book_repository import BookRepository
from adapters.member_repository import MemberRepository
from adapters.notification_service import NotificationService


class CheckOutBookUseCase:

    def __init__(
        self,
        book_repo: BookRepository,
        member_repo: MemberRepository,
        notifier: NotificationService,
    ):
        self._book_repo = book_repo
        self._member_repo = member_repo
        self._notifier = notifier

    def execute(self, isbn: str, member_id: str) -> None:
        book = self._book_repo.get_by_isbn(isbn)
        if book is None:
            raise ValueError(f"Book '{isbn}' not found")

        member = self._member_repo.get_by_id(member_id)
        if member is None:
            raise ValueError(f"Member '{member_id}' not found")

        if not book.is_available():
            raise ValueError(f"Book '{book.title}' is not available")

        book.check_out(member_id)
        member.borrow(isbn)

        self._book_repo.save(book)
        self._member_repo.save(member)

        self._notifier.send(
            member.email,
            "Checkout Confirmed",
            f"You have checked out '{book.title}' by {book.author}.",
        )
