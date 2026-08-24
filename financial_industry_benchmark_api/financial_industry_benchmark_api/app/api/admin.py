from typing import Annotated

from fastapi import APIRouter, UploadFile, File, Form

from app.config import ADMIN_UPLOAD_DIR
from app.services.upload_service import UploadService
from app.services.admin_service import AdminService


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.post("/upload-industry-data")
async def upload_industry_data(
    industry_name: Annotated[str, Form(...)],
    files: Annotated[list[UploadFile], File(...)],
    requested_year: Annotated[str | None, Form()] = None,
):
    uploader = UploadService()
    paths = []

    for uploaded_file in files:
        path = uploader.save_upload(
            uploaded_file,
            ADMIN_UPLOAD_DIR
        )
        paths.append(path)

    result = AdminService().process_industry_files(
        industry_name=industry_name,
        file_paths=paths,
        requested_year=requested_year
    )

    return {
        "success": True,
        "data": result
    }