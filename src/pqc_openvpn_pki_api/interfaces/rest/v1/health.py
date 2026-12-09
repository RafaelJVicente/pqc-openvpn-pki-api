from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"


@router.get(
    "/health/live",
    response_model=HealthResponse,
)
def liveness() -> HealthResponse:
    return HealthResponse()
