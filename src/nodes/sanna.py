"""สัญญา (Saññā) — recognition: retrieve relevant past experiences."""

from __future__ import annotations

from typing import Callable

from src.memory import EpisodicMemory
from src.state import BuddhistState


def make_sanna_node(memory: EpisodicMemory) -> Callable[[BuddhistState], BuddhistState]:
    def sanna_node(state: BuddhistState) -> BuddhistState:
        state["perception"] = memory.recall(state["contact"], k=3)
        return state

    return sanna_node
