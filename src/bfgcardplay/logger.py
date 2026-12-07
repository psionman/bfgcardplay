import logging
from pathlib import Path

logging.basicConfig(
    level=logging.DEBUG,  # root level
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("bfg.cardplay")
# logger.debug("CARDPLAY DEBUG TEST")
# logger.info("CARDPLAY INFO TEST")
# logger.warning("CARDPLAY WARNING TEST")


def log(frame, obj):
    """Create log message and return the object."""
    path = Path(frame[0][1])
    module = path.stem
    line = frame[0][2]
    message_text = f"{obj} <{module}> {line}"
    logger.debug(message_text)
    return obj


# import logging
# import os
# from pathlib import Path

# # Create a custom logger
# logger = logging.getLogger(__name__)
# logger.propagate = False
# logging.basicConfig(level=logging.DEBUG)

# LOG_FILE_NAME = "cardplay.log"


# def _log_file() -> Path:
#     """Return the path to the application log file.

#     Priority:
#     1. BFG_LOG_DIR env var, if set
#     2. A `logs/` directory next to the installed package
#     """
#     override = os.environ.get("BFG_LOG_DIR")
#     if override:
#         log_dir = Path(override)
#     else:
#         log_dir = Path(__file__).resolve().parent.parent.parent / "logs"
#     log_dir.mkdir(parents=True, exist_ok=True)
#     return Path(log_dir, LOG_FILE_NAME)


# # Create handlers
# c_handler = logging.StreamHandler()
# f_handler = logging.FileHandler(str(_log_file()))
# c_handler.setLevel(logging.DEBUG)
# f_handler.setLevel(logging.DEBUG)

# # Create formatters and add it to handlers
# c_format = logging.Formatter("bfgcp: %(message)s")
# f_format = logging.Formatter(
#     "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
# )
# c_handler.setFormatter(c_format)
# f_handler.setFormatter(f_format)

# # Add handlers to the logger
# logger.addHandler(c_handler)
# logger.addHandler(f_handler)


# def log(frame, obj):
#     """Create log message and return the object."""
#     path = Path(frame[0][1])
#     module = path.stem
#     line = frame[0][2]
#     message_text = f"{obj} <{module}> {line}"
#     logger.debug(message_text)
#     return obj
