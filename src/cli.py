"""CLI: `buddhist-agent` — interactive chat with the BCA loop."""

from __future__ import annotations

import sys

from src.agent import BuddhistAgent


def main() -> None:
    print("🪷 Buddhist AGI Framework — interactive shell")
    print("   Type 'exit' to quit, 'trace' to see last state.\n")
    agent = BuddhistAgent()
    last_state = None

    while True:
        try:
            text = input("you > ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if not text:
            continue
        if text.lower() in {"exit", "quit"}:
            break
        if text.lower() == "trace":
            print(last_state)
            continue

        state = agent.invoke({"text": text})
        last_state = state
        print(f"\n🪷 > {state['action']}\n")
        if not state.get("mindful_pass", True):
            print(f"   [sati] {state.get('mindful_reason', '')}\n")


if __name__ == "__main__":
    sys.exit(main())
