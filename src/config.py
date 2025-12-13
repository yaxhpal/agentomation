import os


class Config:
    APP_NAME = "Agentomation"
    ENVIRONMENT_NAME = os.getenv("ENVIRONMENT_NAME") or "TEST"
    API_VERSION = "v1"
    BETTER_STACK_TOKEN = os.getenv("BETTER_STACK_TOKEN")
    BETTER_STACK_HOST = os.getenv("BETTER_STACK_HOST")
    BETTER_STACK_LOGLEVEL = os.getenv("BETTER_STACK_LOGLEVEL") or "DEBUG"
    MONGO_DATABASE_URI = os.getenv("MONGODB_DATABASE_URI")
    MONGO_DATABASE = os.getenv("MONGODB_DATABASE")
    LOGGER_NAME = "AgentomationLogger"
    LOG_FILE = os.getenv("LOG_FILE")
    LOG_LEVEL = os.getenv("LOG_LEVEL") or "DEBUG"
    LOG_FORMAT = "%(request_id)s %(asctime)s [%(filename)s:%(lineno)d] [%(levelname)s]: %(message)s"
    CORS_ORIGINS = os.getenv("CORS_ORIGINS") or "http://localhost:5050,http://127.0.0.1:5050,http://localhost:8081"
