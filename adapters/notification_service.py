from abc import ABC, abstractmethod


class NotificationService(ABC):

    @abstractmethod
    def send(self, recipient_email: str, subject: str, body: str) -> None:
        pass
