# === Stage 44: Журнал действий ===
# Project: SoilTests
import logging

LOGGER_NAME = "soiltests.actions"

def configure_logger(log_dir: str = None, level: int = logging.INFO, filename: str = "actions.log") -> logging.Logger:
    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(level)
    logger.handlers.clear()
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    if log_dir is not None:
        handler = logging.FileHandler(filename)
        handler.setFormatter(formatter)
        handler.setLevel(level)
        logger.addHandler(handler)
    else:
        handler = logging.StreamHandler()
        handler.setFormatter(formatter)
        handler.setLevel(level)
        logger.addHandler(handler)
    logger.propagate = False
    return logger

def log_action(logger: logging.Logger, module: str, action: str, record: dict) -> None:
    logger.info("%s.%s -> %s (%s)", module, action, record.get("area", ""), record.get("sample_id", ""))

def log_sample_added(logger: logging.Logger, area: str, sample_id: str) -> None:
    log_action(logger, "soiltests.samples", "add", {"area": area, "sample_id": sample_id})

def log_sample_removed(logger: logging.Logger, area: str, sample_id: str) -> None:
    log_action(logger, "soiltests.samples", "remove", {"area": area, "sample_id": sample_id})

def log_soil_test(logger: logging.Logger, area: str, sample_id: str, ph: float, ph_error: float) -> None:
    log_action(logger, "soiltests.tests", "soil_ph", {"area": area, "sample_id": sample_id, "ph": ph, "ph_error": ph_error})

def log_fertilizer_applied(logger: logging.Logger, area: str, sample_id: str, fertilizer: str, amount: float) -> None:
    log_action(logger, "soiltests.fertilizers", "apply", {"area": area, "sample_id": sample_id, "fertilizer": fertilizer, "amount": amount})
