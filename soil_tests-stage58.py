# === Stage 58: Тесты запросов ===
# Project: SoilTests
from dataclasses import dataclass
from typing import List, Optional, Callable


@dataclass(frozen=True)
class SoilSample:
    id: str
    plot_id: str
    ph: float
    nitrogen: float
    phosphorus: float
    potassium: float

    def matches(self, predicate: Callable[["SoilSample"], bool]) -> bool:
        return predicate(self)


def filter_samples(samples: List[SoilSample], predicate: Callable[["SoilSample"], bool]) -> List[SoilSample]:
    return [sample for sample in samples if sample.matches(predicate)]


def filter_by_ph_range(samples: List[SoilSample], min_ph: Optional[float] = None,
                       max_ph: Optional[float] = None) -> List[SoilSample]:
    filtered = samples
    if min_ph is not None:
        filtered = filter(lambda s: s.ph >= min_ph, filtered)
    if max_ph is not None:
        filtered = filter(lambda s: s.ph <= max_ph, filtered)
    return list(filtered)


def sort_samples(samples: List[SoilSample], key: Callable[["SoilSample"], object],
                 reverse: bool = False) -> List[SoilSample]:
    return sorted(samples, key=key, reverse=reverse)


def sort_by_ph(samples: List[SoilSample], reverse: bool = False) -> List[SoilSample]:
    return sort_samples(samples, key=lambda s: s.ph, reverse=reverse)


def search_samples(samples: List[SoilSample], plot_id: str) -> List[SoilSample]:
    return filter_samples(samples, lambda s: s.plot_id == plot_id)


def search_by_min_nutrient(samples: List[SoilSample], nitrogen: float,
                           phosphorus: Optional[float] = None,
                           potassium: Optional[float] = None) -> List[SoilSample]:
    filtered = samples
    if nitrogen is not None:
        filtered = filter(lambda s: s.nitrogen >= nitrogen, filtered)
    if phosphorus is not None:
        filtered = filter(lambda s: s.phosphorus >= phosphorus, filtered)
    if potassium is not None:
        filtered = filter(lambda s: s.potassium >= potassium, filtered)
    return list(filtered)


def analyze_plot_samples(samples: List[SoilSample], plot_id: str) -> dict:
    plot_samples = search_samples(samples, plot_id)
    if not plot_samples:
        return {
            "plot_id": plot_id,
            "count": 0,
            "average_ph": 0.0,
            "min_ph": 0.0,
            "max_ph": 0.0,
        }
    ph_values = [s.ph for s in plot_samples]
    return {
        "plot_id": plot_id,
        "count": len(plot_samples),
        "average_ph": sum(ph_values) / len(ph_values),
        "min_ph": min(ph_values),
        "max_ph": max(ph_values),
    }
