"""Minimal example — single turn through the BCA loop."""

from src.agent import BuddhistAgent


def main() -> None:
    agent = BuddhistAgent()
    result = agent.invoke(
        {
            "text": "ฉันรู้สึกเครียดมากเรื่องงาน ช่วยแนะนำหน่อย",
        }
    )

    print("=" * 60)
    print("ผัสสะ (contact)   :", result["contact"])
    print("เวทนา (valence)   :", result["valence"])
    print("สัญญา (memory)    :", result["perception"])
    print("สังขาร (intent)   :", result["intent"][:100], "...")
    print("สติ (mindful pass):", result["mindful_pass"])
    print("=" * 60)
    print("\n🪷 Response:\n")
    print(result["action"])


if __name__ == "__main__":
    main()
