# === Stage 26: Что требует внимания ===
# Project: SoilTests
from datetime import date


def _is_expired(sample):
    return sample["date"] < date.today()


def _is_stuck(sample):
    return sample["date"] >= date.today() and sample["status"] == "collected"


def _is_incomplete(sample):
    return not all(
        sample.get(key) is not None and sample.get(key) != ""
        for key in ("ph", "nitrogen", "potassium")
    )


def find_attention_samples(samples):
    expired = [s for s in samples if _is_expired(s)]
    stuck = [s for s in samples if _is_stuck(s)]
    incomplete = [s for s in samples if _is_incomplete(s)]
    return {"expired": expired, "stuck": stuck, "incomplete": incomplete}


def needs_attention(samples):
    attention = find_attention_samples(samples)
    return any(attention.values())


def summarize_attention(samples):
    attention = find_attention_samples(samples)
    total = len(samples)
    flagged = len(attention["expired"]) + len(attention["stuck"]) + len(
        attention["incomplete"]
    )
    return {
        "total": total,
        "flagged": flagged,
        "expired": len(attention["expired"]),
        "stuck": len(attention["stuck"]),
        "incomplete": len(attention["incomplete"]),
        "has_attention": needs_attention(samples),
    }
