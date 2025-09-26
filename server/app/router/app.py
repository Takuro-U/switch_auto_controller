from fastapi import APIRouter
from fastapi.responses import FileResponse
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent.parent.parent
dist_path = project_root / "client" / "dist"

router = APIRouter(prefix="/app", tags=["app"])

@router.get("/{full_path:path}")
@router.get("/")
async def serve_react(full_path: str = ""):
    return FileResponse(dist_path / "index.html")
