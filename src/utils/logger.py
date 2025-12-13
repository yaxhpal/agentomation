import logging
import uuid

from src.config import Config
from src.settings.context_store import get_request_id

__author__ = "Yashpal Meena <yashpal.meena@screen-magic.com>"
__copyright__ = "Copyright 2025 Screen Magic Mobile Pvt Ltd"


class CustomFormatter(logging.Formatter):
    purple = "\x1b[1;35m"
    grey = "\x1b[38;20m"
    yellow = "\x1b[33;20m"
    red = "\x1b[31;20m"
    bold_red = "\x1b[31;1m"
    reset = "\x1b[0m"
    format = Config.LOG_FORMAT

    FORMATS = {
        logging.DEBUG: purple + format + reset,
        logging.INFO: grey + format + reset,
        logging.WARNING: yellow + format + reset,
        logging.ERROR: red + format + reset,
        logging.CRITICAL: bold_red + format + reset,
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)

        return formatter.format(record)


class CustomFilter(logging.Filter):
    def filter(self, log_record):
        log_record.app_name = Config.APP_NAME
        log_record.environment = Config.ENVIRONMENT_NAME
        request_id = get_request_id()
        if request_id:
            log_record.request_id = request_id
        else:
            log_record.request_id = str(uuid.uuid4())
        return log_record


def config_log():
    from logging.handlers import WatchedFileHandler
    from logtail import LogtailHandler  # noqa

    request_id_filter = CustomFilter()

    # Setup File Log handler
    file_handler = WatchedFileHandler(Config.LOG_FILE)
    file_handler.setFormatter(CustomFormatter())
    file_handler.addFilter(request_id_filter)
    file_handler.setLevel(Config.LOG_LEVEL)

    # Setup BetterStack Log Handler
    better_handler = LogtailHandler(
        source_token=Config.BETTER_STACK_TOKEN,
        host=Config.BETTER_STACK_HOST
    )
    better_handler.addFilter(request_id_filter)
    better_handler.setLevel(Config.BETTER_STACK_LOGLEVEL)

    # Empty the existing filters
    _logger = logging.getLogger(Config.LOGGER_NAME)
    for item in _logger.handlers:
        item.close() # pragma: no cover

    _logger.handlers = []
    # Add newly created handlers to application logger
    _logger.addHandler(file_handler)
    _logger.addHandler(better_handler)

    # Set Application Log Level
    _logger.setLevel(Config.LOG_LEVEL)

    return _logger


logger = config_log()

uvicorn_logger = logging.getLogger("uvicorn")
