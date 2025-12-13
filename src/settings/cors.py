from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.config import Config

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"


# Handle CORS
def config_cors(app: FastAPI = None):
    app.add_middleware(
        CORSMiddleware,  # noqa
        allow_origins=Config.CORS_ORIGINS.split(","),
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "DELETE", "HEAD"],
        allow_headers=["*"],
    )
