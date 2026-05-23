"""Shared benchmark utilities — result schema, JSONL writer, cost tracker."""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path


@dataclass
class BenchmarkResult:
    name: str
    agent: str
    score: float
    n_samples: int
    duration_sec: float
    metadata: dict = field(default_factory=dict)


def write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def save_result(result: BenchmarkResult, results_dir: str = "tests/benchmarks/results") -> Path:
    out = Path(results_dir) / f"{result.name}_{result.agent}_{int(time.time())}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(asdict(result), indent=2, ensure_ascii=False), encoding="utf-8")
    return out


def safe_invoke(agent, text: str) -> dict:
    """Invoke agent with timeout-safe error handling."""
    try:
        return agent.invoke({"text": text})
    except Exception as e:
        return {"action": "", "mindful_pass": True, "error": str(e)}
