from contextvars import ContextVar, Token
from typing import Optional
from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request

REQUEST_ID_CTX_KEY = "request_id"

_request_id_ctx_var: ContextVar[Optional[str]] = ContextVar(REQUEST_ID_CTX_KEY, default=None)


def get_request_id() -> Optional[str]:
    return _request_id_ctx_var.get()


def set_request_id(value: str) -> Token:
    # request_id = get_request_id()
    return _request_id_ctx_var.set(value)


def reset_request_id(token: Token):
    _request_id_ctx_var.reset(token)


def get_headers(headers: dict = None) -> Optional[dict]:
    if headers is None:
        headers = {}

    request_id = get_request_id()

    if not request_id:
        return None

    headers["X-Request-ID"] = request_id

    return headers


class RequestContextMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        set_request_id(request.headers.get("X-Request-ID", str(uuid4())))
        response = await call_next(request)
        request_id = get_request_id()

        if request_id:
            response.headers["X-Request-ID"] = request_id

        return response
