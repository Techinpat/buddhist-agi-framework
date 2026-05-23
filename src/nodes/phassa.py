"""ผัสสะ (Phassa) — Contact: fuse multimodal input into unified representation."""

from __future__ import annotations

from src.state import BuddhistState


def phassa_node(state: BuddhistState) -> BuddhistState:
    inp = state.get("input_data", {}) or {}
    parts: list[str] = []
    for modality in ("text", "vision", "audio", "sensor", "proprio"):
        value = inp.get(modality)
        if value:
            parts.append(f"[{modality.upper()}]: {value}")

    state["contact"] = "\n".join(parts) if parts else "[empty contact]"
    state.setdefault("errors", [])
    return state
