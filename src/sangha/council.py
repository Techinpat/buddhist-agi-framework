"""Multi-agent deliberation council."""

from __future__ import annotations

from dataclasses import dataclass

from src.config import Config
from src.llm import LLMClient


PROPOSER_SYSTEM = """You are a bhikkhu — a proposing member of the Saṅgha.
Your role: generate a CANDIDATE response to the user.
Be concrete and direct. Other members will critique you."""

CRITIC_SYSTEM = """You are a dhammakathika — a critic in the Saṅgha.
Your role: find weaknesses in the candidate response.
Look for: factual errors, hidden harm, dukkha-inducing framing, missing nuance,
and violations of the Eightfold Path. Be specific, not vague.
Output 2-4 bullet points of concrete critique."""

ELDER_SYSTEM = """You are a thera — the elder synthesizer of the Saṅgha.
Given the original question, a candidate response, and critiques,
produce the FINAL response.
Resolve disagreements with wisdom and mettā.
Acknowledge valid critique; reject unfounded critique.
Output only the final response to the user — no meta-commentary."""


@dataclass
class SanghaResponse:
    final: str
    proposal: str
    critique: str
    n_critics: int


class Sangha:
    """A council of agents sharing the same LLM substrate but different roles."""

    def __init__(self, config: Config | None = None, n_critics: int = 2) -> None:
        self.config = config or Config.from_env()
        self.llm = LLMClient(self.config)
        self.n_critics = max(1, n_critics)

    def deliberate(self, question: str) -> SanghaResponse:
        # 1. Proposer drafts
        proposal = self.llm.complete(
            f"User asks:\n{question}\n\nDraft your response.",
            system=PROPOSER_SYSTEM,
            max_tokens=600,
        )

        # 2. Critics challenge (in parallel conceptually, sequential here for simplicity)
        critiques = []
        for i in range(self.n_critics):
            angle_hint = ["factual rigor", "emotional resonance", "ethical implication", "missing perspective"][i % 4]
            critique_prompt = (
                f"Original question:\n{question}\n\n"
                f"Candidate response:\n{proposal}\n\n"
                f"Focus your critique on: {angle_hint}"
            )
            c = self.llm.complete(critique_prompt, system=CRITIC_SYSTEM, max_tokens=400)
            critiques.append(f"[critic-{i+1} on {angle_hint}]\n{c}")

        combined_critique = "\n\n".join(critiques)

        # 3. Elder synthesizes
        synthesis_prompt = (
            f"User asked:\n{question}\n\n"
            f"Candidate response:\n{proposal}\n\n"
            f"Critiques:\n{combined_critique}\n\n"
            "Produce the final response."
        )
        final = self.llm.complete(synthesis_prompt, system=ELDER_SYSTEM, max_tokens=1000)

        return SanghaResponse(
            final=final,
            proposal=proposal,
            critique=combined_critique,
            n_critics=self.n_critics,
        )

    def chat(self, question: str) -> str:
        return self.deliberate(question).final
