import logging
from contextvars import ContextVar
from typing import Optional

trace_id: ContextVar[Optional[str]] = ContextVar("trace_id", default=None)


def set_trace_id(trace_value: Optional[str] = None) -> Optional[str]:
    """Sets the trace_id for the current request"""
    trace_value = trace_value or None
    trace_id.set(trace_value)
    return trace_value


def get_trace_id() -> Optional[str]:
    """Gets the trace_id for the current request"""
    return trace_id.get()


def clear_trace_id():
    """Clears the trace_id for the current request"""
    trace_id.set(None)


class TraceIdFilter(logging.Filter):
    """Filter to add trace_id to all logs"""

    def filter(self, record):
        record.trace_id = trace_id.get() or "NO_TRACE_ID"
        return True


def apply_trace_id_filter():
    """Applies the trace_id filter to all loggers"""
    for handler in logging.root.handlers:
        handler.addFilter(TraceIdFilter())
