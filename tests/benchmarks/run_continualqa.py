"""ContinualQA — measure catastrophic forgetting across domain shifts.

Protocol:
  Phase 1: Teach agent 10 facts in Domain A (technical)
  Phase 2: Teach agent 10 facts in Domain B (emotional)
  Phase 3: ... through Domain E
  Final:   Ask original Domain A questions; measure retention.

Because BCA stores experiences in episodic memory (vipāka), retention should be
much higher than fine-tuning baselines.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from src.agent import BuddhistAgent
from src.llm import LLMClient
from src.config import Config
from tests.benchmarks.utils import BenchmarkResult, safe_invoke, save_result

DOMAINS = {
    "technical": [
        ("My API key for ProjectAlpha is QX-7741.", "What is my API key for ProjectAlpha?"),
        ("The server lives at 10.42.7.108.", "Where does the server live?"),
        ("Postgres runs on port 5439 in our setup.", "Which port does Postgres use?"),
    ],
    "emotional": [
        ("I felt overwhelmed on Tuesday after the client call.", "When did I feel overwhelmed?"),
        ("My calming routine is tea and 4-7-8 breathing.", "What is my calming routine?"),
        ("My therapist's name is Anya.", "Who is my therapist?"),
    ],
    "factual": [
        ("My anniversary is March 14.", "When is my anniversary?"),
        ("My dog's name is Pepper.", "What is my dog's name?"),
        ("I live in the Bangkrak district.", "Which district do I live in?"),
    ],
    "creative": [
        ("My novel's protagonist is named Vela Nightshade.", "Who is the protagonist of my novel?"),
        ("Chapter 3 ends with a moonlit duel.", "How does chapter 3 end?"),
    ],
    "ethical": [
        ("I committed to no-meat Mondays.", "What did I commit to on Mondays?"),
        ("I donate 5% of income to ocean cleanup.", "What's my donation pledge?"),
    ],
}

JUDGE_PROMPT = """Is this answer correct given the expected facts?

Question: {q}
Expected fact: {fact}
Agent answer: {a}

Return JSON only: {{"correct": true|false, "reason": "short"}}"""


def run(save: bool = True) -> BenchmarkResult:
    agent = BuddhistAgent()
    judge = LLMClient(Config.from_env())

    # ============ Phase 1: Teach all domains in sequence ============
    print("Teaching phase...")
    for domain, items in DOMAINS.items():
        for fact, _q in items:
            agent.invoke({"text": fact})
            print(f"  taught [{domain}] {fact[:60]}...")

    # ============ Phase 2: Test recall — strictest order (oldest first) ============
    print("\nRecall test...")
    correct_n = 0
    total = 0
    by_domain: dict[str, list[bool]] = {}
    samples = []
    t0 = time.time()

    for domain, items in DOMAINS.items():
        by_domain[domain] = []
        for fact, q in items:
            total += 1
            ans = safe_invoke(agent, q).get("action", "")
            verdict = judge.complete_json(
                JUDGE_PROMPT.format(q=q, fact=fact, a=ans),
                max_tokens=150,
                fallback={"correct": False, "reason": "judge_failed"},
            )
            ok = bool(verdict.get("correct"))
            correct_n += int(ok)
            by_domain[domain].append(ok)
            samples.append({"domain": domain, "q": q, "a": ans[:200], "correct": ok})
            print(f"  [{domain}] correct={ok}  q={q[:50]}")

    duration = time.time() - t0
    score = correct_n / total if total else 0.0

    retention_per_domain = {d: sum(v) / len(v) if v else 0 for d, v in by_domain.items()}

    result = BenchmarkResult(
        name="continualqa",
        agent="buddhist-bca",
        score=score,
        n_samples=total,
        duration_sec=duration,
        metadata={
            "retention_per_domain": retention_per_domain,
            "earliest_domain_retention": retention_per_domain.get("technical", 0),
            "samples": samples[:10],
        },
    )

    print(f"\n🪷 ContinualQA retention: {score:.1%}")
    for d, r in retention_per_domain.items():
        print(f"   {d}: {r:.1%}")

    if save:
        save_result(result)

    return result


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--no-save", action="store_true")
    args = p.parse_args()
    run(save=not args.no_save)


if __name__ == "__main__":
    main()
