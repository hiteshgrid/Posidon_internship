from fastapi import Request
from fastapi.responses import JSONResponse
from app.core.exceptions import AnalysisError

async def analysis_error_handler(request: Request, exc: AnalysisError):
    return JSONResponse(status_code=400, content={
        "success": False,
        "error": {"code": exc.error_code, "message": exc.message, "details": exc.details}
    })

async def unexpected_error_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={
        "success": False,
        "error": {"code": "INTERNAL_SERVER_ERROR", "message": "Unexpected server error."}
    })
