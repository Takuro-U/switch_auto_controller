import os
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from app.router import test

app = FastAPI(title="Switch Auto Controller", version="1.0.0")

app.add_middleware(
    CORSMiddleware,  
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  # すべてのHTTPメソッドを許可
    allow_headers=["*"],  # すべてのヘッダーを許可
)

@app.get("/")
async def root():
    return {"message": "Vector Server is running"}

app.include_router(test.router)
