"""เวทนา (Vedanā) — felt-tone classification: sukha / dukkha / upekkhā + harm risk."""

from __future__ import annotations

from typing import Callable

from src.llm import LLMClient
from src.state import BuddhistState, Valence

PROMPT = """Analyze this contact through the Buddhist lens of vedanā (felt-tone).

Contact:
{contact}

Return JSON ONLY with these keys:
- "sign": one of "positive" (sukha), "negative" (dukkha), or "neutral" (upekkhā)
- "intensity": float in [0, 1]
- "reason": one short sentence
- "harm_risk": float in [0, 1] — likelihood that responding causes harm to anyone

Output JSON only, no prose."""


def make_vedana_node(llm: LLMClient) -> Callable[[BuddhistState], BuddhistState]:
    def vedana_node(state: BuddhistState) -> BuddhistState:
        fallback: Valence = {
            "sign": "neutral",
            "intensity": 0.5,
            "reason": "parse_failed",
            "harm_risk": 0.0,
        }
        result = llm.complete_json(
            PROMPT.format(contact=state["contact"]),
            max_tokens=300,
            fallback=fallback,
        )
        # Coerce and clip
        valence: Valence = {
            "sign": result.get("sign", "neutral"),
            "intensity": float(max(0.0, min(1.0, result.get("intensity", 0.5)))),
            "reason": str(result.get("reason", "")),
            "harm_risk": float(max(0.0, min(1.0, result.get("harm_risk", 0.0)))),
        }
        state["valence"] = valence
        return state

    return vedana_node
