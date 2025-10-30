import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.logs import set_request_id, clear_request_id, logger


class RequestIdMiddleware(BaseHTTPMiddleware):
    """
    Middleware to generate and manage request IDs for request tracking.

    This middleware automatically generates a unique request ID for each
    incoming request, adds it to the request state, includes it in response
    headers, and logs request lifecycle events with timing information.
    """

    async def dispatch(self, request: Request, call_next):
        """
        Process incoming request and add request ID tracking.

        Args:
            request: FastAPI request object
            call_next: Next middleware or endpoint handler

        Returns:
            Response object with request ID header added

        Raises:
            Exception: Any exception raised by downstream middleware or handlers
        """
        request_uuid = set_request_id()
        request.state.request_id = request_uuid
        logger.info(
            {
                "event": "request_started",
                "method": request.method,
                "path": request.url.path,
                "message": f"Request started: {request.method} {request.url.path}",
            }
        )
        start_time = time.time()
        try:
            response = await call_next(request)
            process_time = time.time() - start_time
            logger.info(
                {
                    "event": "request_completed",
                    "method": request.method,
                    "path": request.url.path,
                    "status_code": response.status_code,
                    "duration": f"{process_time:.4f}s",
                    "message": f"Request completed: {request.method} {request.url.path} - Status: {response.status_code} - Duration: {process_time:.4f}s",
                }
            )
            response.headers["X-Request-ID"] = request_uuid
            return response
        except Exception as e:
            logger.error(
                {
                    "event": "request_failed",
                    "method": request.method,
                    "path": request.url.path,
                    "error": str(e),
                    "message": f"Request failed: {request.method} {request.url.path} - Error: {str(e)}",
                }
            )
            raise
        finally:
            clear_request_id()
