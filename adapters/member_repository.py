from abc import ABC, abstractmethod
from typing import Optional

from domain.member import Member


class MemberRepository(ABC):

    @abstractmethod
    def get_by_id(self, member_id: str) -> Optional[Member]:
        pass

    @abstractmethod
    def save(self, member: Member) -> None:
        pass
