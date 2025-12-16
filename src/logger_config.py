import logging
from pathlib import Path


def setup_logger(name: str, log_file: str = "logs/pipeline.log") -> logging.Logger:
    logger = logging.getLogger(name)

    # avoid duplicate handlers if you run multiple times in VS Code
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # ensure logs folder exists
    Path(log_file).parent.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # log to file
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)

    # log to console
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
