import logging
import sys

from logging.handlers import RotatingFileHandler

from .logger_config import LoggerConfig


class Logger:
    LoggerConfig.LOGS_FILE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    _logger = logging.getLogger(LoggerConfig.LOGGER_NAME)
    _logger.setLevel(LoggerConfig.LOG_LVL)

    _file_handler = RotatingFileHandler(
        filename=LoggerConfig.LOGS_FILE_PATH,
        maxBytes=LoggerConfig.MAX_BYTES,
        backupCount=LoggerConfig.BACKUP_COUNT,
        encoding="utf-8"
    )
    _console_handler = logging.StreamHandler(sys.stdout)

    _formatter = logging.Formatter(
        fmt=LoggerConfig.LOG_FORMAT,
        datefmt=LoggerConfig.DATETIME_FORMAT,
    )

    _file_handler.setFormatter(_formatter)
    _console_handler.setFormatter(_formatter)

    _logger.addHandler(_file_handler)
    _logger.addHandler(_console_handler)

    @staticmethod
    def info(message: str) -> None:
        Logger._logger.info(message)

    @staticmethod
    def warning(message: str) -> None:
        Logger._logger.warning(message)

    @staticmethod
    def error(message: str) -> None:
        Logger._logger.error(message)

    @staticmethod
    def debug(message: str) -> None:
        Logger._logger.debug(message)
