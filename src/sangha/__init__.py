"""Saṅgha — a council of Buddhist agents that deliberate before acting.

Real-world parallel: monastic communities make decisions via consensus, not
single authority. We implement three roles:

  - bhikkhu (proposer): generates candidate response
  - dhammakathika (critic): challenges from multiple angles
  - thera (elder): synthesizes the final response

Each role is a BuddhistAgent with a tuned system prompt and sati threshold.
"""

from src.sangha.council import Sangha, SanghaResponse

__all__ = ["Sangha", "SanghaResponse"]
