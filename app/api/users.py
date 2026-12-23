"""FastAPI router — thin HTTP layer only."""
from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status

from app.models.user import UserCreate, UserPublic, UserUpdate
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


def get_user_service() -> UserService:
    """Dependency. In a real app this would be a singleton or request-scoped repository."""
    # For demo we use a module-level instance; tests override this.
    return _service


_service = UserService()


@router.post("/", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, service: UserService = Depends(get_user_service)) -> UserPublic:
    return service.create(payload)


@router.get("/{user_id}", response_model=UserPublic)
def get_user(user_id: UUID, service: UserService = Depends(get_user_service)) -> UserPublic:
    user = service.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.get("/", response_model=List[UserPublic])
def list_users(
    active_only: bool = False,
    service: UserService = Depends(get_user_service),
) -> List[UserPublic]:
    return service.list_all(active_only=active_only)


@router.patch("/{user_id}", response_model=UserPublic)
def update_user(
    user_id: UUID,
    payload: UserUpdate,
    service: UserService = Depends(get_user_service),
) -> UserPublic:
    user = service.update(user_id, payload)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: UUID, service: UserService = Depends(get_user_service)) -> None:
    if not service.delete(user_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
