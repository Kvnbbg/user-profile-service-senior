"""Minimal FastAPI app entrypoint."""
from fastapi import FastAPI

from app.api.users import router as users_router

app = FastAPI(title="User Profile Service", version="1.0.0")
app.include_router(users_router)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
