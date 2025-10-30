from app.logs.formatter import LoggingFormatter
from app.logs.config import setup_logging
from app.logs.logger import AutoLogger, get_logger
from app.logs.request_id import (
    set_request_id,
    get_request_id,
    clear_request_id,
    apply_request_id_filter,
)
from app.logs.trace_id import (
    set_trace_id,
    get_trace_id,
    clear_trace_id,
    apply_trace_id_filter,
)

setup_logging()
apply_request_id_filter()
apply_trace_id_filter()

logger = AutoLogger()

__all__ = [
    "logger",
    "LoggingFormatter",
    "get_logger",
    "set_request_id",
    "get_request_id",
    "clear_request_id",
    "setup_logging",
    "set_trace_id",
    "get_trace_id",
    "clear_trace_id",
    "apply_trace_id_filter",
]
