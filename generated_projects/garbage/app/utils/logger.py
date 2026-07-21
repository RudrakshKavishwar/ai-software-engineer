import logging
import logging.config
from pathlib import Path
from typing import Optional

from app.config import settings

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_DEFAULT_HANDLERS = ["console"]

LOG_LEVEL = settings.LOG_LEVEL

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": LOG_FORMAT
        },
    },
    "handlers": {
        "console": {
            "level": LOG_LEVEL,
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "loggers": {
        "": {
            "handlers": LOG_DEFAULT_HANDLERS,
            "level": LOG_LEVEL,
        },
    },
}

def setup_logging(log_file: Optional[str] = None) -> None:
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        LOGGING["handlers"]["file"] = {
            "level": LOG_LEVEL,
            "class": "logging.FileHandler",
            "filename": log_file,
            "formatter": "verbose",
        }
        LOGGING["loggers"][""]["handlers"].append("file")

    logging.config.dictConfig(LOGGING)

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)