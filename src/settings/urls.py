from fastapi import FastAPI

from src.config import Config
from src.routers.api.v1 import healthcheck, agent

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"


API_PREFIX = f"/api/{Config.API_VERSION}"


def config_routes(app: FastAPI = None):
    # Healthcheck Routes
    app.include_router(healthcheck.router, prefix=API_PREFIX)

    # Agent Routes
    app.include_router(healthcheck.router, prefix=API_PREFIX)

