import ast
import json
import logging
from datetime import datetime, timezone, timedelta


class LoggingFormatter(logging.Formatter):
    """Custom formatter that generates logs compatible with Google Cloud Logging format"""

    def format(self, record):
        """Format log record into JSON string compatible with Google Cloud Logging.

        Args:
            record (LogRecord): The log record to format

        Returns:
            str: JSON formatted log entry string

        Raises:
            None
        """
        tz = timezone(timedelta(hours=-5))
        log_entry = {
            "timestamp": datetime.now(tz).isoformat(),
            "severity": record.levelname,
            "request_id": getattr(record, "request_id", "NO_REQUEST_ID"),
            "trace_id": getattr(record, "trace_id", "NO_TRACE_ID"),
            "logger": record.name,
            "function": record.funcName,
            "line": record.lineno,
        }

        str_message = record.getMessage()

        try:
            message_dict = ast.literal_eval(str_message)
            if isinstance(message_dict, dict):
                log_entry.update(message_dict)
            else:
                log_entry["message"] = str_message
        except (ValueError, SyntaxError):
            log_entry["message"] = str_message

        return json.dumps(log_entry)
