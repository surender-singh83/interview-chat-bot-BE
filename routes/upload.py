from fastapi import APIRouter, UploadFile, File
from services.resume_parser import parse_resume

router = APIRouter()

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    content = await file.read()
    text = parse_resume(content)

    return {"resume_text": text}

