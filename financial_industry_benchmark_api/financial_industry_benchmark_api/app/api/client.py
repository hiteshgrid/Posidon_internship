from fastapi import APIRouter, UploadFile, File, Form
from app.config import CLIENT_UPLOAD_DIR
from app.services.upload_service import UploadService
from app.services.client_service import ClientService

router = APIRouter(prefix="/client", tags=["Client"])

@router.post("/analyze")
async def analyze_company(industry_name: str = Form(...), requested_year: str | None = Form(None),
                          file: UploadFile = File(...)):
    path = UploadService().save_upload(file, CLIENT_UPLOAD_DIR)
    return {"success": True, "data": ClientService().analyze_client_company(industry_name, path, requested_year)}
