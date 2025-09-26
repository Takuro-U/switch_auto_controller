from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from starlette.middleware.cors import CORSMiddleware
from app.router import app as app_router, test as test_router
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent.parent
dist_path = project_root / "client" / "dist"

app = FastAPI(title="Switch Auto Controller", version="1.0.0")

app.add_middleware(
    CORSMiddleware,  
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  # すべてのHTTPメソッドを許可
    allow_headers=["*"],  # すべてのヘッダーを許可
)

app.mount("/assets", StaticFiles(directory=dist_path / "assets"), name="assets")

@app.get("/vite.svg")
async def vite_svg():
    return FileResponse(dist_path / "vite.svg")

@app.get("/")
async def root():
    return {"message": "Vector Server is running"}

app.include_router(app_router.router)
app.include_router(test_router.router)
