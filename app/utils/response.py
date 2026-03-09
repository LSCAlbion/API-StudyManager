from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

def api_response(success: bool, message: str, data=None, status_code: int = 200):
    """Padroniza todas as respostas da API resolvendo datas e objetos complexos."""
    return JSONResponse(
        status_code=status_code,
        content={
            "success": success,
            "message": message,
            "data": jsonable_encoder(data) # Aqui está a mágica!
        }
    )