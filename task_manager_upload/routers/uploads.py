import os
import uuid
from fastapi import APIRouter, UploadFile, File
from models.task import UploadResponse, UploadedFile, UploadError
from config import UPLOAD_DIR, MAX_UPLOAD_SIZE

router = APIRouter(prefix="/upload", tags=["upload"])

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".pdf", ".txt", ".docx"}

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload-multiple/", response_model=UploadResponse)
async def upload_multiple(files: list[UploadFile] = File(...)):
    uploaded: list[UploadedFile] = []
    errors: list[UploadError] = []

    for file in files:
    
        ext = os.path.splitext(file.filename or "")[1].lower()
        if ext not in ALLOWED_EXTENSIONS:
            errors.append(UploadError(
                filename=file.filename or "unknown",
                error=f"err. unknown file format{', '.join(sorted(ALLOWED_EXTENSIONS))}"
            ))
            continue

        contents = await file.read()
        if len(contents) > MAX_UPLOAD_SIZE:
            errors.append(UploadError(
                filename=file.filename or "unknown",
                error=f"err. Max size {MAX_UPLOAD_SIZE // (1024 * 1024)} MB"
            ))
            continue
        unique_name = f"{uuid.uuid4().hex}{ext}"
        file_path = os.path.join(UPLOAD_DIR, unique_name)
        with open(file_path, "wb") as f:
            f.write(contents)

        uploaded.append(UploadedFile(
            original_name=file.filename or "unknown",
            saved_as=unique_name,
            url=f"/uploads/{unique_name}",
            size=len(contents),
        ))

    return UploadResponse(
        uploaded=uploaded,
        errors=errors,
        total_uploaded=len(uploaded),
        total_errors=len(errors),
    )