from fastapi.responses import JSONResponse

def api_response(success: bool, message: str, data=None, status_code: int = 200):
    """Padroniza todas as respostas da API."""
    return JSONResponse(
        status_code=status_code,
        content={
            "success": success,
            "message": message,
            "data": data
        }
    )