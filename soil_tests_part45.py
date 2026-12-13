# === Stage 45: План удобрений ===
# Project: SoilTests
"""SoilTests - Fertilizer recommendation module (Stage 45).

Standalone module: builds a fertilizer plan from soil sample analyses.
Standard library only.
"""

from typing import Dict, List, Optional, Tuple


class Fertilizer:
    """A single fertilizer product with nutrient content and price."""

    def __init__(self, name: str, ph_range: Tuple[float, float],
                 ph_sensitivity: float, price_per_ton: float) -> None:
        self.name = name
        self.ph_range = ph_range
        self.ph_sensitivity = ph_sensitivity
        self.price_per_ton = price_per_ton

    def optimal_for(self, ph: float) -> float:
        """Return efficiency factor in [0, 1] for a given soil pH."""
        low, high = self.ph_range
        if ph <= low:
            return 0.0
        if ph >= high:
            return 1.0
        return (ph - low) / (high - low)


class FertilizerPlan:
    """Aggregated recommendation for one soil sample."""

    def __init__(self, sample_id: str, samples: Dict[str, dict],
                 catalog: List[Fertilizer]) -> None:
        self.sample_id = sample_id
        self.samples = samples
        self.catalog = catalog
        self.recommendations: List[Tuple[Fertilizer, float]] = []

    def build(self, target_ph: float) -> None:
        """Score every fertilizer against the sample pH and keep the best."""
        best = None
        for fert in self.catalog:
            score = fert.optimal_for(target_ph)
            self.recommendations.append((fert, score))
            if best is None or score > best[1]:
                best = (fert, score)
        self.best = best

    @property
    def best_fertilizer(self) -> Optional[Fertilizer]:
        return self.best[0] if self.best else None

    @property
    def best_score(self) -> float:
        return self.best[1] if self.best else 0.0


def plan_fertilizer(sample_id: str, samples: Dict[str, dict],
                    catalog: List[Fertilizer], target_ph: float) -> FertilizerPlan:
    """Create and populate a fertilizer plan for a given sample."""
    plan = FertilizerPlan(sample_id, samples, catalog)
    plan.build(target_ph)
    return plan


def summarize_plan(plan: FertilizerPlan) -> str:
    """Human-readable summary line of the recommendation."""
    fert = plan.best_fertilizer
    if not fert:
        return "No fertilizer recommended."
    return (f"Sample {plan.sample_id}: use '{fert.name}' "
            f"(pH match {plan.best_score:.0%}, "
            f"optimal pH {fert.ph_range[0]}-{fert.ph_range[1]}).")
