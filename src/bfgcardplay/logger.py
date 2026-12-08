import logging
from pathlib import Path

logging.basicConfig(
    level=logging.DEBUG,  # root level
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)

logger = logging.getLogger("bfg.cardplay")


def log(frame, obj):
    """Create log message and return the object."""
    path = Path(frame[0][1])
    module = path.stem
    line = frame[0][2]
    message_text = f"{obj} <{module}> {line}"
    logger.debug(message_text)
    return obj
