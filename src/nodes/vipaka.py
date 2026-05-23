"""วิบาก (Vipāka) — write experience to memory for continual learning."""

from __future__ import annotations

from typing import Callable

from src.memory import EpisodicMemory
from src.state import BuddhistState


def make_vipaka_node(memory: EpisodicMemory) -> Callable[[BuddhistState], BuddhistState]:
    def vipaka_node(state: BuddhistState) -> BuddhistState:
        experience = (
            f"CONTACT: {state.get('contact', '')}\n"
            f"VALENCE: {state.get('valence', {})}\n"
            f"INTENT: {state.get('intent', '')}\n"
            f"ACTION: {state.get('action', '')}"
        )
        doc_id = memory.store(
            experience,
            metadata={
                "harm_risk": state.get("valence", {}).get("harm_risk", 0.0),
                "mindful_pass": state.get("mindful_pass", True),
            },
        )
        state["reflection"] = f"stored:{doc_id}" if doc_id else "store_failed"
        return state

    return vipaka_node
