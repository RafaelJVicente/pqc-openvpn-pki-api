from fastapi import APIRouter

from pqc_openvpn_pki_api.interfaces.rest.v1.health import (
    router as health_router,
)

router = APIRouter(prefix="/api/v1")

router.include_router(health_router)
