import tkinter as tk
from tkinter import messagebox
from typing import Optional

from adapters.book_repository import BookRepository
from adapters.member_repository import MemberRepository
from adapters.notification_service import NotificationService
from domain.member import Member
from use_cases.check_out_book import CheckOutBookUseCase
from use_cases.return_book import ReturnBookUseCase


class LibraryApp:

    def __init__(
        self,
        root: tk.Tk,
        book_repo: BookRepository,
        member_repo: MemberRepository,
        notifier: NotificationService,
    ):
        self._book_repo = book_repo
        self._member_repo = member_repo
        self._check_out_use_case = CheckOutBookUseCase(book_repo, member_repo, notifier)
        self._return_use_case = ReturnBookUseCase(book_repo, member_repo, notifier)
        self._current_member: Optional[Member] = None
        self._selected_isbn: Optional[str] = None

        root.title("Library Checkout System")
        root.resizable(False, False)

        self._login_frame = tk.Frame(root, padx=40, pady=30)
        self._main_frame = tk.Frame(root, padx=8, pady=8)

        self._build_login_frame()
        self._build_main_frame()
        self._show_login()

    # ------------------------------------------------------------------
    # Login screen
    # ------------------------------------------------------------------

    def _build_login_frame(self):
        tk.Label(
            self._login_frame, text="Library Checkout System", font=("", 15, "bold")
        ).pack(pady=(0, 20))

        tk.Label(self._login_frame, text="Member ID:").pack()
        self._login_id_var = tk.StringVar()
        tk.Entry(self._login_frame, textvariable=self._login_id_var, width=24).pack(pady=4)

        tk.Button(self._login_frame, text="Sign In", width=12, command=self._on_sign_in).pack(pady=10)

        self._login_error_var = tk.StringVar()
        tk.Label(self._login_frame, textvariable=self._login_error_var, fg="red").pack()

    def _show_login(self):
        self._main_frame.pack_forget()
        self._login_id_var.set("")
        self._login_error_var.set("")
        self._login_frame.pack()

    def _on_sign_in(self):
        member_id = self._login_id_var.get().strip()
        if not member_id:
            self._login_error_var.set("Please enter a Member ID.")
            return
        member = self._member_repo.get_by_id(member_id)
        if member is None:
            self._login_error_var.set(f"Member '{member_id}' not found.")
            return
        self._current_member = member
        self._show_main()

    # ------------------------------------------------------------------
    # Main screen
    # ------------------------------------------------------------------

    def _build_main_frame(self):
        # Header: welcome label + sign-out button
        header = tk.Frame(self._main_frame)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 6))
        self._welcome_var = tk.StringVar()
        tk.Label(header, textvariable=self._welcome_var, font=("", 10, "bold")).pack(side=tk.LEFT)
        tk.Button(header, text="Sign Out", command=self._on_sign_out).pack(side=tk.RIGHT)

        # Book lists
        tk.Label(self._main_frame, text="Available", font=("", 10, "bold")).grid(
            row=1, column=0, padx=8, pady=(4, 2)
        )
        tk.Label(self._main_frame, text="Checked Out", font=("", 10, "bold")).grid(
            row=1, column=1, padx=8, pady=(4, 2)
        )

        self._available_list = tk.Listbox(self._main_frame, width=38, height=8, selectmode=tk.SINGLE)
        self._available_list.grid(row=2, column=0, padx=8, pady=2)
        self._available_list.bind("<<ListboxSelect>>", self._on_book_select)

        self._checked_out_list = tk.Listbox(self._main_frame, width=38, height=8, selectmode=tk.SINGLE)
        self._checked_out_list.grid(row=2, column=1, padx=8, pady=2)
        self._checked_out_list.bind("<<ListboxSelect>>", self._on_book_select)

        # Buttons
        btn_frame = tk.Frame(self._main_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=8)
        tk.Button(btn_frame, text="Check Out", width=12, command=self._on_check_out).pack(side=tk.LEFT, padx=6)
        tk.Button(btn_frame, text="Return", width=12, command=self._on_return).pack(side=tk.LEFT, padx=6)

        # Status
        self._status_var = tk.StringVar(value="Select a book to get started.")
        tk.Label(self._main_frame, textvariable=self._status_var, wraplength=420, fg="darkgreen").grid(
            row=4, column=0, columnspan=2, padx=8, pady=4
        )

    def _show_main(self):
        self._login_frame.pack_forget()
        self._welcome_var.set(f"Welcome, {self._current_member.name}")
        self._refresh_book_lists()
        self._main_frame.pack()

    def _on_sign_out(self):
        self._current_member = None
        self._selected_isbn = None
        self._show_login()

    def _refresh_book_lists(self):
        self._available_list.delete(0, tk.END)
        self._checked_out_list.delete(0, tk.END)
        self._selected_isbn = None
        for book in self._book_repo.list_all():
            label = f"{book.title}  —  {book.author}"
            if book.is_available():
                self._available_list.insert(tk.END, label)
            else:
                self._checked_out_list.insert(tk.END, label)

    def _on_book_select(self, event):
        widget = event.widget
        selection = widget.curselection()
        if not selection:
            return
        books = (
            [b for b in self._book_repo.list_all() if b.is_available()]
            if widget is self._available_list
            else [b for b in self._book_repo.list_all() if not b.is_available()]
        )
        self._selected_isbn = books[selection[0]].isbn

    def _validate_inputs(self) -> bool:
        if not self._selected_isbn:
            messagebox.showerror("Input Error", "Please select a book from the list.")
            return False
        return True

    def _on_check_out(self):
        if not self._validate_inputs():
            return
        try:
            self._check_out_use_case.execute(self._selected_isbn, self._current_member.member_id)
            self._status_var.set("Checked out successfully.")
            self._refresh_book_lists()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _on_return(self):
        if not self._validate_inputs():
            return
        try:
            self._return_use_case.execute(self._selected_isbn, self._current_member.member_id)
            self._status_var.set("Book returned successfully.")
            self._refresh_book_lists()
        except ValueError as e:
            messagebox.showerror("Error", str(e))
