from fastapi import APIRouter

router = APIRouter(prefix="/test", tags=["test"])

@router.get("/")
async def simple_test():
    return {"message": "受け取ったやで"}

