from adapters.book_repository import BookRepository
from adapters.member_repository import MemberRepository
from adapters.notification_service import NotificationService


class ReturnBookUseCase:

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

        if book.checked_out_by != member_id:
            raise ValueError(f"Book '{book.title}' was not checked out by member '{member_id}'")

        book.return_book()
        member.return_book(isbn)

        self._book_repo.save(book)
        self._member_repo.save(member)

        self._notifier.send(
            member.email,
            "Return Confirmed",
            f"You have returned '{book.title}'. Thank you!",
        )
