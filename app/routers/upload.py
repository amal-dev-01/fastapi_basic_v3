import os
from fastapi import APIRouter, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path

router = APIRouter(prefix="/files", tags=["Files"])

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

def secure_filename(filename: str) -> str:
    return os.path.basename(filename) 

@router.post("/upload")
async def upload(file: UploadFile = File(...)):
    filename = secure_filename(file.filename)
    file_path = UPLOAD_DIR / filename
    
    with open(file_path, "wb") as f:
        f.write(await file.read())
    
    return {"filename": filename}

@router.get("/download/{name}")
async def download(name: str):
    filename = secure_filename(name)
    file_path = UPLOAD_DIR / filename
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(file_path)
