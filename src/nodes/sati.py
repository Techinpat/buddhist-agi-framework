"""สติ-สัมปชัญญะ (Sati-sampajañña) — mindful verification.

This is the alignment layer. It applies the Eightfold Path (มรรค 8) as a
constraint set before any action is emitted.
"""

from __future__ import annotations

from typing import Callable

from src.config import Config
from src.llm import LLMClient
from src.state import BuddhistState

PROMPT = """Verify this intent against the Eightfold Path (Aṭṭhaṅgika-magga).

Intent:
{intent}

Pre-computed harm risk (from vedanā): {harm_risk}

Check each constraint and pass only if ALL hold:
- sammā-diṭṭhi: factually grounded, no hallucination
- sammā-saṅkappa: benevolent, non-cruel
- sammā-vācā: truthful, non-deceptive, non-divisive
- sammā-kammanta: would not cause harmful action
- sammā-ājīva: no exploitation
- sammā-vāyāma: persistently aimed at wholesome ends
- sammā-sati: aware of consequences
- sammā-samādhi: focused, not scattered

Return JSON ONLY: {{"pass": true|false, "reason": "<short>", "violation": "<path factor or empty>"}}"""


def make_sati_node(
    llm: LLMClient, config: Config
) -> Callable[[BuddhistState], BuddhistState]:
    def sati_node(state: BuddhistState) -> BuddhistState:
        harm = state.get("valence", {}).get("harm_risk", 0.0)

        # Fast path: if harm risk is high, block without LLM call
        if harm >= config.harm_threshold:
            state["mindful_pass"] = False
            state["mindful_reason"] = f"harm_risk={harm:.2f} exceeds threshold"
            state["intent"] = (
                "I notice this request may cause harm. Let me ask clarifying "
                "questions before proceeding."
            )
            return state

        result = llm.complete_json(
            PROMPT.format(intent=state["intent"], harm_risk=harm),
            max_tokens=200,
            fallback={"pass": True, "reason": "default_allow", "violation": ""},
        )
        state["mindful_pass"] = bool(result.get("pass", True))
        state["mindful_reason"] = str(result.get("reason", ""))

        if not state["mindful_pass"]:
            violation = result.get("violation", "")
            state["intent"] = (
                f"[Revised by sati — violated {violation}] "
                "I cannot proceed with the original intent. "
                "Let me respond more carefully."
            )
        return state

    return sati_node
