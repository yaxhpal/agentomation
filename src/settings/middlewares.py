import time

from fastapi import FastAPI, Request
from src.settings.context_store import RequestContextMiddleware, get_request_id

from src.utils.logger import logger
from src.constants.constants import HEALTHCHECK_ROUTE

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"


def config_middlewares(app: FastAPI = None):
    @app.middleware("http")
    async def add_process_time_header(request: Request, call_next):
        start_time = time.perf_counter()
        response = await call_next(request)
        process_time = time.perf_counter() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        if request.url.path != HEALTHCHECK_ROUTE:
            logger.info(f'Request: Time taken {process_time:2.4f}s, '
                        f'Path: {request.method} {request.url.path}, '
                        f'Status - {response.status_code}',
                        extra={'total_response_time': process_time})
        response.headers["X-Request-Id"] = get_request_id()
        return response

    app.add_middleware(RequestContextMiddleware)  # noqa
