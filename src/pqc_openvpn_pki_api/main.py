from fastapi import FastAPI

from pqc_openvpn_pki_api import __version__
from pqc_openvpn_pki_api.config import Settings
from pqc_openvpn_pki_api.interfaces.rest.router import (
    router as rest_router,
)
from pqc_openvpn_pki_api.interfaces.web.router import (
    router as web_router,
)


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings if settings is not None else Settings()

    development = settings.environment != "production"

    app = FastAPI(
        title=settings.app_name,
        version=__version__,
        debug=settings.debug and development,
        docs_url="/docs" if development else None,
        redoc_url="/redoc" if development else None,
        openapi_url="/openapi.json" if development else None,
    )

    app.state.settings = settings

    app.include_router(rest_router)

    if development:
        app.include_router(web_router)

    return app
