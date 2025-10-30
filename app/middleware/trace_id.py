from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from app.logs.trace_id import set_trace_id, clear_trace_id


class TraceIdMiddleware(BaseHTTPMiddleware):
    """
    Middleware to extract and manage trace IDs for request tracking.

    This middleware extracts the trace_id from query params, headers, or body,
    adds it to the request state, and manages its lifecycle for logging.
    """

    async def dispatch(self, request: Request, call_next):
        """
        Process incoming request and add trace ID tracking.

        Args:
            request: FastAPI request object
            call_next: Next middleware or endpoint handler

        Returns:
            Response object

        Raises:
            Exception: Any exception raised by downstream middleware or handlers
        """
        trace_id_value = None
        if "trace_id" in request.query_params:
            trace_id_value = request.query_params["trace_id"]
        elif "trace_id" in request.headers:
            trace_id_value = request.headers["trace_id"]
        elif request.method in (
            "POST",
            "PUT",
            "PATCH",
            "DELETE",
            "GET",
            "HEAD",
            "OPTIONS",
        ):
            try:
                body = await request.json()
                if isinstance(body, dict) and "trace_id" in body:
                    trace_id_value = body["trace_id"]
            except Exception:
                pass
        set_trace_id(trace_id_value)
        request.state.trace_id = trace_id_value
        try:
            response = await call_next(request)
            return response
        finally:
            clear_trace_id()
