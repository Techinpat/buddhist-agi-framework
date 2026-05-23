"""Bojjhaṅga 7 — Seven Factors of Awakening as meta-cognitive monitors.

These wrap the BCA loop and continuously observe its state, intervening when
patterns suggest imbalance. They are *meta* — they don't replace any node,
they oversee.

Mapping:
  sati          → attention focus monitor (which nodes activated?)
  dhammavicaya  → self-critique on intent / action coherence
  viriya        → goal persistence (don't drift across turns)
  pīti          → intrinsic motivation (curiosity bonus)
  passaddhi     → system stability (back off when overloaded)
  samādhi       → focused compute (skip nodes when uncertain low)
  upekkhā       → bias mitigation (equanimous output check)
"""

from src.bojjhanga.monitor import BojjhangaMonitor

__all__ = ["BojjhangaMonitor"]
