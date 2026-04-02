from adapters.notification_service import NotificationService


class ConsoleNotificationService(NotificationService):

    def send(self, recipient_email: str, subject: str, body: str) -> None:
        print(f"\n--- Notification ---")
        print(f"To:      {recipient_email}")
        print(f"Subject: {subject}")
        print(f"Body:    {body}")
        print(f"--------------------\n")
