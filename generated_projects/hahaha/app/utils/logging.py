import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime

LOG_DIR = "logs"
Path(LOG_DIR).mkdir(exist_ok=True)

LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FORMATTER = logging.Formatter(LOG_FORMAT)

def setup_logger(name: str, log_level: int = logging.INFO) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(log_level)

    # Console Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(LOG_FORMATTER)
    logger.addHandler(console_handler)

    # File Handler
    log_file = f"{LOG_DIR}/{datetime.now().strftime('%Y-%m-%d')}_{name}.log"
    file_handler = RotatingFileHandler(log_file, maxBytes=1024 * 1024, backupCount=5)
    file_handler.setFormatter(LOG_FORMATTER)
    logger.addHandler(file_handler)

    return logger

# Default logger for the application
logger = setup_logger("hahaha")