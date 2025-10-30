import inspect
import logging


def get_logger(name: str):
    return logging.getLogger(name)


class AutoLogger:
    def info(self, message):
        caller = self._get_caller_info()
        logger = get_logger(caller)
        logger.info(message)

    def error(self, message):
        caller = self._get_caller_info()
        logger = get_logger(caller)
        logger.error(message)

    def debug(self, message):
        caller = self._get_caller_info()
        logger = get_logger(caller)
        logger.debug(message)

    def warning(self, message):
        caller = self._get_caller_info()
        logger = get_logger(caller)
        logger.warning(message)

    def critical(self, message):
        caller = self._get_caller_info()
        logger = get_logger(caller)
        logger.critical(message)

    def _get_caller_info(self):
        frame = inspect.currentframe().f_back.f_back

        class_name = (
            frame.f_locals.get("self", {}).__class__.__name__
            if "self" in frame.f_locals
            else None
        )
        function_name = frame.f_code.co_name

        if class_name:
            return f"{class_name}.{function_name}"
        else:
            return function_name
