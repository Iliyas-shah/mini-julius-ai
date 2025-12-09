from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

@router.get("/")
async def health():
    return JSONResponse({"status":"ok","service":"mini-julius-ai-backend"})