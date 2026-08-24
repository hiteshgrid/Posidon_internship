from pathlib import Path
import shutil, uuid
from app.core.constants import SUPPORTED_EXTENSIONS, MAX_UPLOAD_SIZE_BYTES
from app.core.exceptions import FileValidationError

class UploadService:
    def save_upload(self, upload_file, destination_directory):
        if not upload_file.filename: raise FileValidationError("Uploaded file has no filename.")
        suffix = Path(upload_file.filename).suffix.lower()
        if suffix not in SUPPORTED_EXTENSIONS: raise FileValidationError("Unsupported file type.")
        destination = Path(destination_directory)
        destination.mkdir(parents=True, exist_ok=True)
        path = destination / f"{uuid.uuid4()}{suffix}"
        with open(path, "wb") as buffer:
            shutil.copyfileobj(upload_file.file, buffer)
        if path.stat().st_size == 0:
            path.unlink(missing_ok=True); raise FileValidationError("Uploaded file is empty.")
        if path.stat().st_size > MAX_UPLOAD_SIZE_BYTES:
            path.unlink(missing_ok=True); raise FileValidationError("Uploaded file exceeds maximum size.")
        return str(path)
