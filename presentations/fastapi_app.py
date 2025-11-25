from fastapi import FastAPI, Path, Response, HTTPException, status
from fastapi.responses import RedirectResponse
from fastapi import Request
from pydantic import BaseModel, field_validator
import time
import logging
from h.project_1.services.link_service import LinkService
from urllib.parse import urlparse
from h.project_1.utils.strings import rand_string
logging.basicConfig(level=logging.ERROR, format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class LinkRequest(BaseModel):
    link:str
    @field_validator('link')
    @classmethod
    def validate_link(cls, v):
        if not v.startswith(('http://', 'https://')):
            v = 'https://' + v
        # тут будет проверка валидности URL: scheme, netloc, path
        try:
            result = urlparse(v)
            if not all([result.scheme, result.netloc]):
                raise ValueError('Invalid URL format')
        except Exception: #вообще не урл
            raise ValueError('Invalid URL')
        return v

class LinkResponse(BaseModel):
    short_link: str
class LinkUsageResponse(BaseModel):
    id: int
    link_id: int
    ip_address: str
    user_agent: str
    accessed_at: str
def create_app() -> FastAPI:
    app = FastAPI()
    link_service = LinkService()
    # Мидлварь для добавляения хедера - ромежуточный обработчик, вызывается для каждого http-запроса
    @app.middleware('http')
    async def add_latency_header (request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = (time.time() - start_time) * 1000
        response.headers['X-Latency'] = f"{process_time:.2f} ms"
        return response

    # Этот декоратор говорит: "Любое исключение в приложении обрабатывай этой функцией"
    @app.exception_handler(Exception)
    async def global_exception_handler(request:Request, exc:Exception):
        logger.error(f"Exception occured: {str(exc)}",
                     extra = {
                         "request_method": request.method,
                         "request_url": str(request.url),
                         "request_headers": dict(request.headers),
                         "exception_type": type(exc).__name__,
                         "exception_message": str(exc),
                     },
                     exc_info = True
                     )
        return Response(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                        content = "Internal Server Error")


    # links: dict[str,str] = {}
    @app.post("/link")
    async def create_link(payload: LinkRequest) -> LinkResponse:
        short_link = await link_service.create_link(payload.link)
        return LinkResponse(short_link=f'http://localhost:8000/{short_link}')

    @app.get("/{link}")
    async def redirect_link(link: str, request: Request) -> Response:
        long_link = await link_service.get_link(link)
        if long_link is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")

        ip_address = request.client.host if request.client else "unknown"
        user_agent = request.headers.get("user-agent", "unknown")
        await link_service.record_link_usage(link, ip_address, user_agent)

        return Response(
            status_code=status.HTTP_308_PERMANENT_REDIRECT,
            headers={"Location": long_link}
        )

    @app.get("/link/{short_link}/statistics")
    async def get_link_statistics(short_link: str) -> list[LinkUsageResponse]:
        statistics = await link_service.get_link_statistics(short_link)
        return statistics

    return app

"""
SQLite

CREATE TABLE links(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    real_link TEXT NOT NULL,
    short_link TEXT UNIQUE NOT NULL,
    is_active BOOLEAN DEFAULT FALSE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    )
CREATE TABLE link_usage(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    link_id INTEGER NOT NULL,
    ip_address TEXT,
    user_agent TEXT,
    accessed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    )
"""