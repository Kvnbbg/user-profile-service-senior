"""Pure business logic — no HTTP, no framework coupling."""
from datetime import datetime
from typing import Dict, List, Optional
from uuid import UUID

from app.models.user import UserCreate, UserInDB, UserPublic, UserUpdate


class UserService:
    """In-memory repository for demonstration and unit testing.
    In production this would be replaced by a real repository (SQLAlchemy, etc.).
    """

    def __init__(self) -> None:
        self._store: Dict[UUID, UserInDB] = {}

    def create(self, payload: UserCreate) -> UserPublic:
        # Simulate hashing (never store clear password)
        hashed = f"hashed_{payload.password}"  # replace with passlib/bcrypt in real code
        user = UserInDB(
            email=payload.email,
            full_name=payload.full_name,
            is_active=payload.is_active,
            hashed_password=hashed,
        )
        self._store[user.id] = user
        return self._to_public(user)

    def get_by_id(self, user_id: UUID) -> Optional[UserPublic]:
        user = self._store.get(user_id)
        return self._to_public(user) if user else None

    def list_all(self, active_only: bool = False) -> List[UserPublic]:
        users = list(self._store.values())
        if active_only:
            users = [u for u in users if u.is_active]
        return [self._to_public(u) for u in users]

    def update(self, user_id: UUID, payload: UserUpdate) -> Optional[UserPublic]:
        user = self._store.get(user_id)
        if not user:
            return None
        data = payload.model_dump(exclude_unset=True)
        updated = user.model_copy(update={**data, "updated_at": datetime.utcnow()})
        self._store[user_id] = updated
        return self._to_public(updated)

    def delete(self, user_id: UUID) -> bool:
        if user_id in self._store:
            del self._store[user_id]
            return True
        return False

    @staticmethod
    def _to_public(user: UserInDB) -> UserPublic:
        return UserPublic.model_validate(user)
