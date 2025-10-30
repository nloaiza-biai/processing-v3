from app import setup
from app.logs import logger


app = setup._create_app()


@app.get("/")
def read_root():

    logger.info(
        {
            "event": "request_processed",
            "status": "success",
            "message": "Hello log info",
        }
    )

    logger.error(
        {
            "event": "error_demo",
            "error_type": "demo_error",
            "message": "Hello log error",
        }
    )

    logger.debug({"event": "debug_info", "debug_data": "Hello log debug"})

    logger.warning(
        {
            "event": "warning_demo",
            "warning_type": "demo_warning",
            "message": "Hello log warning",
        }
    )

    logger.critical(
        {
            "event": "critical_demo",
            "critical_type": "demo_critical",
            "message": "Hello log critical",
        }
    )

    logger.info("Hello log info")

    return {"message": "Hello from FastAPI!"}
