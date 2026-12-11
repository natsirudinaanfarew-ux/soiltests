# === Stage 43: Настройки из окружения ===
# Project: SoilTests
import os
from typing import Optional


PROJECT_PREFIX = "SOILTESTS"


def _normalize(key: str) -> str:
    return f"{PROJECT_PREFIX}_{key.upper()}"


def load_env_config() -> dict:
    """Load project configuration values from environment variables."""
    config = {}
    for raw_key, raw_value in os.environ.items():
        normalized_key = _normalize(raw_key)
        if normalized_key.startswith(_normalize(PROJECT_PREFIX)):
            config[normalized_key] = _coerce(raw_value)
    return config


def _coerce(raw_value: str):
    if raw_value.lower() in ("true", "false"):
        return raw_value.strip().lower() == "true"
    try:
        return int(raw_value)
    except ValueError:
        pass
    try:
        return float(raw_value)
    except ValueError:
        pass
    return raw_value


def get_int(key: str, default: int = 0) -> int:
    value = os.environ.get(_normalize(key))
    if value is None or value == "":
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_float(key: str, default: float = 0.0) -> float:
    value = os.environ.get(_normalize(key))
    if value is None or value == "":
        return default
    try:
        return float(value)
    except ValueError:
        return default


def get_bool(key: str, default: bool = False) -> bool:
    value = os.environ.get(_normalize(key))
    if value is None or value == "":
        return default
    return value.strip().lower() in ("true", "1", "yes", "on")


def get_string(key: str, default: Optional[str] = None) -> Optional[str]:
    value = os.environ.get(_normalize(key))
    if value is None:
        return default
    return value


def get_area_hectares(default: float = 0.0) -> float:
    return get_float("AREA_HECTARES", default)


def get_default_ph(default: float = 7.0) -> float:
    return get_float("DEFAULT_PH", default)


def get_enabled(default: bool = False) -> bool:
    return get_bool("ENABLED", default)
