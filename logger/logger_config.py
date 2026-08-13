import logging
from pathlib import Path


class LoggerConfig:
    LOGS_DIR_NAME = "logs"
    LOGGER_NAME = "api_logger"
    LOGS_FILE_PATH = Path(LOGS_DIR_NAME) / "api.log"

    LOG_LVL = logging.INFO

    MAX_BYTES = 1_000_000
    BACKUP_COUNT = 10

    LOG_FORMAT = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"
