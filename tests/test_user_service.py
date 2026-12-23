"""Unit tests for UserService — 100% of business logic covered."""
from uuid import uuid4

import pytest

from app.models.user import UserCreate, UserUpdate
from app.services.user_service import UserService


@pytest.fixture
def service() -> UserService:
    return UserService()


@pytest.fixture
def sample_payload() -> UserCreate:
    return UserCreate(
        email="alice@example.com",
        full_name="Alice Martin",
        password="securepass123",
        is_active=True,
    )


def test_create_user(service: UserService, sample_payload: UserCreate):
    user = service.create(sample_payload)
    assert user.email == sample_payload.email
    assert user.full_name == sample_payload.full_name
    assert user.is_active is True
    assert user.id is not None
    assert user.created_at is not None


def test_get_by_id_found(service: UserService, sample_payload: UserCreate):
    created = service.create(sample_payload)
    fetched = service.get_by_id(created.id)
    assert fetched is not None
    assert fetched.id == created.id
    assert fetched.email == created.email


def test_get_by_id_not_found(service: UserService):
    assert service.get_by_id(uuid4()) is None


def test_list_all_and_filter(service: UserService):
    service.create(UserCreate(email="a@example.com", full_name="A", password="password1"))
    service.create(UserCreate(email="b@example.com", full_name="B", password="password1", is_active=False))
    all_users = service.list_all()
    active = service.list_all(active_only=True)
    assert len(all_users) == 2
    assert len(active) == 1
    assert active[0].email == "a@example.com"


def test_update_user(service: UserService, sample_payload: UserCreate):
    created = service.create(sample_payload)
    updated = service.update(created.id, UserUpdate(full_name="Alice Updated", is_active=False))
    assert updated is not None
    assert updated.full_name == "Alice Updated"
    assert updated.is_active is False
    assert updated.email == sample_payload.email  # unchanged


def test_update_not_found(service: UserService):
    assert service.update(uuid4(), UserUpdate(full_name="X")) is None


def test_delete_user(service: UserService, sample_payload: UserCreate):
    created = service.create(sample_payload)
    assert service.delete(created.id) is True
    assert service.get_by_id(created.id) is None
    assert service.delete(created.id) is False  # already gone


def test_extra_fields_rejected():
    """Pydantic extra='forbid' must reject unknown fields."""
    with pytest.raises(Exception):  # ValidationError
        UserCreate(email="x@example.com", full_name="X", password="password1", unknown="nope")
