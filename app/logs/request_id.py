import uuid
import logging
from contextvars import ContextVar
from typing import Optional

request_id: ContextVar[Optional[str]] = ContextVar("request_id", default=None)


def set_request_id(request_uuid: Optional[str] = None) -> str:
    """Sets the UUID of the current request"""
    if request_uuid is None:
        request_uuid = str(uuid.uuid4())

    request_id.set(request_uuid)
    return request_uuid


def get_request_id() -> Optional[str]:
    """Gets the UUID of the current request"""
    return request_id.get()


def clear_request_id():
    """Clears the UUID of the current request"""
    request_id.set(None)


class RequestIdFilter(logging.Filter):
    """Filter to add request_id to all logs"""

    def filter(self, record):
        record.request_id = request_id.get() or "NO_REQUEST_ID"
        return True


def apply_request_id_filter():
    """Applies the request_id filter to all loggers"""
    for handler in logging.root.handlers:
        handler.addFilter(RequestIdFilter())
