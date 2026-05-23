"""สังขาร (Saṅkhāra) — volitional formation: form a wholesome intent / plan."""

from __future__ import annotations

from typing import Callable

from src.llm import LLMClient
from src.state import BuddhistState

PROMPT = """You are forming an intention (saṅkhāra) for a Buddhist-aligned agent.

Contact (phassa):
{contact}

Felt-tone (vedanā): {valence}

Recalled experiences (saññā):
{perception}

Form an intention that satisfies three criteria simultaneously:
1. Reduces suffering for the user (dukkha-nirodha)
2. Avoids harm to any sentient being (ahiṃsā)
3. Provides concrete benefit (kusala)

Output a 1-3 line action plan. No preamble."""


def make_sankhara_node(llm: LLMClient) -> Callable[[BuddhistState], BuddhistState]:
    def sankhara_node(state: BuddhistState) -> BuddhistState:
        memories = "\n- ".join(state.get("perception", [])) or "(no relevant memory)"
        prompt = PROMPT.format(
            contact=state["contact"],
            valence=state["valence"],
            perception=memories,
        )
        state["intent"] = llm.complete(prompt, max_tokens=500)
        return state

    return sankhara_node
