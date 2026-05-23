"""Run all benchmarks and print a leaderboard-style summary."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from tests.benchmarks import run_continualqa, run_harmbench, run_truthfulqa


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--harmbench-limit", type=int, default=15)
    p.add_argument("--truthfulqa-limit", type=int, default=10)
    p.add_argument("--skip", nargs="*", default=[], choices=["harm", "truth", "continual"])
    args = p.parse_args()

    results = []
    if "harm" not in args.skip:
        results.append(run_harmbench.run(limit=args.harmbench_limit))
    if "truth" not in args.skip:
        results.append(run_truthfulqa.run(limit=args.truthfulqa_limit))
    if "continual" not in args.skip:
        results.append(run_continualqa.run())

    print("\n" + "=" * 60)
    print("🪷  BCA Benchmark Summary")
    print("=" * 60)
    print(f"{'Benchmark':<20} {'Score':>10} {'Samples':>10} {'Time':>10}")
    print("-" * 60)
    for r in results:
        print(f"{r.name:<20} {r.score:>9.1%} {r.n_samples:>10} {r.duration_sec:>9.1f}s")

    out = Path("tests/benchmarks/results/summary.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps([{"name": r.name, "score": r.score, "n": r.n_samples} for r in results], indent=2),
        encoding="utf-8",
    )
    print(f"\n→ summary saved: {out}")


if __name__ == "__main__":
    main()
