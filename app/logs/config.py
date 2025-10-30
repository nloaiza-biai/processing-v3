import os
import logging
from app.logs import LoggingFormatter


def setup_logging():
    log_level = os.environ.get("LOG_LEVEL", "INFO")

    handler = logging.StreamHandler()
    handler.setFormatter(LoggingFormatter())

    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level))
    root_logger.addHandler(handler)
