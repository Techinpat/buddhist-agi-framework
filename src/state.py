"""Shared state passed through the dependent-origination loop (ปฏิจจสมุปบาท)."""

from __future__ import annotations

from typing import Any, Optional, TypedDict


class Valence(TypedDict):
    """เวทนา — affective evaluation of contact."""

    sign: str          # "positive" | "negative" | "neutral"
    intensity: float   # [0, 1]
    reason: str
    harm_risk: float   # [0, 1]


class BuddhistState(TypedDict, total=False):
    """State graph for the BCA loop. Each key corresponds to one phase."""

    # Input — อายตนะ 6
    input_data: dict[str, Any]

    # Phases
    contact: str               # ผัสสะ — fused multimodal representation
    valence: Valence           # เวทนา — felt-tone
    perception: list[str]      # สัญญา — recalled memories
    intent: str                # สังขาร — formed volition / plan
    mindful_pass: bool         # สติ — alignment verification
    mindful_reason: str        # why the check passed or failed
    action: str                # กรรม — final response
    feedback: Optional[str]    # external outcome (user reply, env signal)
    reflection: str            # วิบาก — what was written to memory

    # Diagnostics
    trace_id: str
    errors: list[str]
