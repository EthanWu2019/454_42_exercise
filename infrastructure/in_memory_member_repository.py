from typing import Dict, Optional

from domain.member import Member
from adapters.member_repository import MemberRepository


class InMemoryMemberRepository(MemberRepository):

    def __init__(self):
        self._store: Dict[str, Member] = {}

    def get_by_id(self, member_id: str) -> Optional[Member]:
        return self._store.get(member_id)

    def save(self, member: Member) -> None:
        self._store[member.member_id] = member
