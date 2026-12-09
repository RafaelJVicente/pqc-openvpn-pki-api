from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()

TEMPLATES_DIR = Path(__file__).parent / "templates"

INDEX_HTML = (TEMPLATES_DIR / "index.html").read_text(encoding="utf-8")


@router.get(
    "/",
    response_class=HTMLResponse,
    include_in_schema=False,
)
def index() -> HTMLResponse:
    return HTMLResponse(content=INDEX_HTML)
