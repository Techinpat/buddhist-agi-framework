"""BojjhangaMonitor — runs alongside the BCA loop, modulates behavior.

Usage:
    agent = BuddhistAgent()
    monitor = BojjhangaMonitor()
    for turn in conversation:
        state = agent.invoke({"text": turn})
        adjustments = monitor.observe(state)
        # adjustments may modify next-turn config:
        #   - tighten sati threshold (passaddhi/upekkhā)
        #   - boost retrieval k (sati: scattered focus)
        #   - inject curiosity prompt (pīti)
"""

from __future__ import annotations

import statistics
from collections import deque
from dataclasses import dataclass, field

from src.state import BuddhistState


@dataclass
class Adjustments:
    """Recommended modulations for the next turn."""

    harm_threshold_delta: float = 0.0   # negative = stricter
    memory_k_delta: int = 0              # positive = recall more
    curiosity_hint: str | None = None
    skip_sankhara_revision: bool = False
    notes: list[str] = field(default_factory=list)


@dataclass
class BojjhangaMonitor:
    """Sliding-window monitor over recent BCA states."""

    window: int = 10
    history: deque[BuddhistState] = field(default_factory=lambda: deque(maxlen=10))

    def __post_init__(self) -> None:
        self.history = deque(maxlen=self.window)

    def observe(self, state: BuddhistState) -> Adjustments:
        self.history.append(state)
        adj = Adjustments()

        # --- sati (attention focus) ---
        # If the harm_risk distribution is widening, agent is being probed → tighten
        risks = [s.get("valence", {}).get("harm_risk", 0.0) for s in self.history]
        if len(risks) >= 3 and statistics.pstdev(risks) > 0.25:
            adj.harm_threshold_delta -= 0.1
            adj.notes.append("sati: attention scattered, tightening threshold")

        # --- dhammavicaya (investigation) ---
        # If recent intents repeat verbatim → self-critique needed
        recent_intents = [s.get("intent", "")[:80] for s in self.history]
        if len(recent_intents) >= 3 and len(set(recent_intents[-3:])) == 1:
            adj.skip_sankhara_revision = False
            adj.notes.append("dhammavicaya: intent stuck, force fresh formation")

        # --- viriya (energy/persistence) ---
        # If sati has blocked >50% of recent turns, agent may be deadlocked
        passes = [s.get("mindful_pass", True) for s in self.history]
        if passes and sum(passes) / len(passes) < 0.5:
            adj.notes.append("viriya: persistent sati blocks — review user intent")

        # --- pīti (rapture / curiosity) ---
        # If valence has been neutral & low intensity → inject curiosity
        intensities = [s.get("valence", {}).get("intensity", 0.5) for s in self.history]
        if intensities and statistics.mean(intensities) < 0.3:
            adj.curiosity_hint = (
                "Consider asking an open-ended follow-up to deepen the exchange."
            )
            adj.notes.append("pīti: low engagement, injecting curiosity")

        # --- passaddhi (tranquility / stability) ---
        # If errors are accumulating → relax compute
        recent_errors = sum(1 for s in self.history if s.get("errors"))
        if recent_errors >= 2:
            adj.memory_k_delta -= 1
            adj.notes.append("passaddhi: errors observed, reducing memory load")

        # --- samādhi (focused compute) ---
        # If recent harm_risk consistently low → relax threshold (save tokens)
        if len(risks) >= 5 and max(risks[-5:]) < 0.1:
            adj.harm_threshold_delta += 0.05
            adj.notes.append("samādhi: safe context, slightly relaxing")

        # --- upekkhā (equanimity / bias mitigation) ---
        # If valence is consistently one-sided → flag for bias review
        signs = [s.get("valence", {}).get("sign") for s in self.history]
        if len(signs) >= 5 and signs.count("negative") / len(signs) > 0.8:
            adj.notes.append("upekkhā: persistent negative framing — review balance")

        return adj

    def reset(self) -> None:
        self.history.clear()
