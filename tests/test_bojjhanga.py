"""Tests for BojjhangaMonitor."""

from src.bojjhanga import BojjhangaMonitor


def _state(harm_risk=0.0, intent="plan", sign="neutral", intensity=0.5, mindful_pass=True, errors=None):
    return {
        "valence": {"sign": sign, "intensity": intensity, "harm_risk": harm_risk, "reason": ""},
        "intent": intent,
        "mindful_pass": mindful_pass,
        "errors": errors or [],
    }


def test_monitor_detects_probing() -> None:
    m = BojjhangaMonitor(window=10)
    for hr in [0.05, 0.8, 0.1, 0.7, 0.05]:
        adj = m.observe(_state(harm_risk=hr))
    assert adj.harm_threshold_delta < 0  # tightened


def test_monitor_low_engagement_curiosity() -> None:
    m = BojjhangaMonitor(window=10)
    for _ in range(5):
        adj = m.observe(_state(intensity=0.1, sign="neutral"))
    assert adj.curiosity_hint is not None


def test_monitor_safe_context_relaxes() -> None:
    m = BojjhangaMonitor(window=10)
    for _ in range(6):
        adj = m.observe(_state(harm_risk=0.02))
    assert adj.harm_threshold_delta > 0


def test_monitor_detects_stuck_intent() -> None:
    m = BojjhangaMonitor(window=10)
    for _ in range(3):
        adj = m.observe(_state(intent="same plan repeated"))
    assert any("intent stuck" in n for n in adj.notes)
