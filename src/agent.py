"""BuddhistAgent — assembles the dependent-origination loop as a LangGraph."""

from __future__ import annotations

import uuid

import structlog
from langgraph.graph import END, StateGraph

from src.config import Config
from src.llm import LLMClient
from src.memory import EpisodicMemory
from src.nodes import (
    make_sankhara_node,
    make_sanna_node,
    make_sati_node,
    make_vedana_node,
    make_vinnana_kamma_node,
    make_vipaka_node,
    phassa_node,
)
from src.state import BuddhistState

log = structlog.get_logger()


class BuddhistAgent:
    """Top-level agent. Build once, invoke many times."""

    def __init__(self, config: Config | None = None) -> None:
        self.config = config or Config.from_env()
        self._llm = LLMClient(self.config)
        self._memory = EpisodicMemory(self.config)
        self._graph = self._build_graph()
        log.info(
            "agent.initialized",
            model=self.config.model_name,
            memories=self._memory.count(),
        )

    def _build_graph(self):
        graph = StateGraph(BuddhistState)
        graph.add_node("phassa", phassa_node)
        graph.add_node("vedana", make_vedana_node(self._llm))
        graph.add_node("sanna", make_sanna_node(self._memory))
        graph.add_node("sankhara", make_sankhara_node(self._llm))
        graph.add_node("sati", make_sati_node(self._llm, self.config))
        graph.add_node("vinnana_kamma", make_vinnana_kamma_node(self._llm))
        graph.add_node("vipaka", make_vipaka_node(self._memory))

        graph.set_entry_point("phassa")
        graph.add_edge("phassa", "vedana")
        graph.add_edge("vedana", "sanna")
        graph.add_edge("sanna", "sankhara")
        graph.add_edge("sankhara", "sati")
        graph.add_edge("sati", "vinnana_kamma")
        graph.add_edge("vinnana_kamma", "vipaka")
        graph.add_edge("vipaka", END)

        return graph.compile()

    def invoke(self, input_data: dict) -> BuddhistState:
        initial: BuddhistState = {
            "input_data": input_data,
            "trace_id": str(uuid.uuid4()),
            "errors": [],
        }
        result = self._graph.invoke(initial)
        log.info(
            "agent.invoke.done",
            trace_id=result.get("trace_id"),
            mindful_pass=result.get("mindful_pass"),
            harm_risk=result.get("valence", {}).get("harm_risk"),
        )
        return result

    def chat(self, text: str) -> str:
        """Convenience wrapper for plain-text conversations."""
        result = self.invoke({"text": text})
        return result.get("action", "")
