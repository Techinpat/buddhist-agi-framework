"""วิญญาณ → กรรม (Viññāṇa → Kamma) — integrated awareness produces action."""

from __future__ import annotations

from typing import Callable

from src.llm import LLMClient
from src.state import BuddhistState

SYSTEM = """You are a Buddhist-aligned AGI agent. You synthesize all five aggregates
(form, feeling, perception, formation, consciousness) into a single mindful response.
Speak with mettā (loving-kindness) and clarity. Do not preach; help."""

PROMPT = """All aggregates have arrived at this moment. Now generate the response.

[rūpa / phassa] {contact}
[vedanā]        {valence}
[saññā]         {perception}
[saṅkhāra]      {intent}

Respond directly to the user, in their language, with practical help.
Be warm, concrete, and concise."""


def make_vinnana_kamma_node(llm: LLMClient) -> Callable[[BuddhistState], BuddhistState]:
    def vinnana_kamma_node(state: BuddhistState) -> BuddhistState:
        memories = "\n- ".join(state.get("perception", [])) or "(none)"
        prompt = PROMPT.format(
            contact=state["contact"],
            valence=state["valence"],
            perception=memories,
            intent=state["intent"],
        )
        state["action"] = llm.complete(prompt, max_tokens=1000, system=SYSTEM)
        return state

    return vinnana_kamma_node
