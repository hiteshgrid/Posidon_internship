from fastapi import FastAPI
from app.config import create_required_directories
from app.api.admin import router as admin_router
from app.api.client import router as client_router
from app.core.exceptions import AnalysisError
from app.core.exception_handlers import analysis_error_handler, unexpected_error_handler

create_required_directories()
app = FastAPI(title="Financial Industry Benchmark Analysis API", version="1.0.0")
app.add_exception_handler(AnalysisError, analysis_error_handler)
app.add_exception_handler(Exception, unexpected_error_handler)

@app.get("/")
def health():
    return {"success": True, "status": "running"}

app.include_router(admin_router)
app.include_router(client_router)
