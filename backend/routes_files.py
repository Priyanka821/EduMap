"""
File upload endpoints. Extracts text from PDFs, DOCX, TXT, CSV, and Excel
files so it can be used as chatbot context (see routes_chatbot.py).
"""
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File

from database import files_collection
from models import FileOut
from auth import get_current_user
from file_processor import extract_text

router = APIRouter(prefix="/files", tags=["Files"])

ALLOWED_EXTENSIONS = {"pdf", "docx", "txt", "csv", "xlsx", "xls"}
MAX_FILE_SIZE_MB = 10


@router.post("/upload", response_model=FileOut)
async def upload_file(file: UploadFile = File(...), current_user: dict = Depends(get_current_user)):
    ext = file.filename.rsplit(".", 1)[-1].lower() if "." in file.filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Unsupported file type: .{ext}")

    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"File exceeds {MAX_FILE_SIZE_MB}MB limit")

    try:
        extracted_text = extract_text(file.filename, contents)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=400, detail=f"Could not process file: {exc}")

    now = datetime.utcnow()
    result = files_collection.insert_one(
        {
            "user_id": current_user["id"],
            "filename": file.filename,
            "extracted_text": extracted_text,
            "uploaded_at": now,
        }
    )
    return FileOut(file_id=str(result.inserted_id), filename=file.filename, uploaded_at=now)


@router.get("/", response_model=list[FileOut])
def list_files(current_user: dict = Depends(get_current_user)):
    docs = files_collection.find({"user_id": current_user["id"]}).sort("uploaded_at", -1)
    return [FileOut(file_id=str(d["_id"]), filename=d["filename"], uploaded_at=d["uploaded_at"]) for d in docs]
