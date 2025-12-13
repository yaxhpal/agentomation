from fastapi import FastAPI

from src.config import Config
from src.settings.cors import config_cors
from src.settings.middlewares import config_middlewares
from src.settings.urls import config_routes
from src.utils.logger import logger

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"

# Initialize FastAPI
logger.info('Initializing FastAPI...')
app: FastAPI = FastAPI(
    title="ConversiveDocsAPI",
    description="This is Document Hub for Conversive AI knowledge data",
    summary="Conversive Docs App",
    version="0.0.1",
    terms_of_service="https://www.sms-magic.com/terms-conditions",
    contact={
        "name": "Yashpal Meena",
        "url": "https://www.sms-magic.com/contact",
        "email": "care@sms-magic.com",
    },
    openapi_url=f"/api/{Config.API_VERSION}/conversive-docs/openapi.json",
    docs_url=f"/api/{Config.API_VERSION}/conversive-docs/docs",
    redoc_url=f"/api/{Config.API_VERSION}/conversive-docs/redoc"
)

# Config CORS
config_cors(app)

# Configure the app
config_middlewares(app)

# Configure Routes
config_routes(app)
