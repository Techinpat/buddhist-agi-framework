# 🚀 Quick Start — 3 Commands to Run

## Prerequisites
- Python 3.10+
- `git` installed
- GitHub account (for pushing)

## 1️⃣ Clone & Setup (2 min)

```bash
# Using GitHub Desktop: File → Clone a repository from the Internet
# → paste URL: https://github.com/YOUR_USERNAME/buddhist-agi-framework.git
# → select your local folder

# OR via terminal:
git clone https://github.com/YOUR_USERNAME/buddhist-agi-framework.git
cd buddhist-agi-framework
```

## 2️⃣ Install Dependencies (1 min)

```bash
pip install -e ".[dev]"
cp .env.example .env
# CRITICAL: Edit .env and paste your ANTHROPIC_API_KEY
nano .env   # or use your editor
```

## 3️⃣ Run Examples (instantly)

```bash
# Interactive CLI chat
python -m src.cli

# Single-turn test
python -m src.examples.simple_chat

# Run all benchmarks (HarmBench + TruthfulQA + ContinualQA)
python -m tests.benchmarks.run_all --harmbench-limit 10 --truthfulqa-limit 5

# Docker (no local install needed)
docker compose up
# → web UI at http://localhost:3000
```

## 4️⃣ Push to Your GitHub

```bash
cd buddhist-agi-framework

# Rename master → main (GitHub default)
git branch -m master main

# Add your GitHub remote
git remote add origin https://github.com/YOUR_USERNAME/buddhist-agi-framework.git

# Push!
git push -u origin main
```

---

## File Map (What Each Part Does)

| Folder | Purpose | Run Command |
|--------|---------|-------------|
| `src/` | Core BCA loop (7 phases) | `python -m src.cli` |
| `src/bojjhanga/` | Meta-cognitive monitors | in-loop, no CLI |
| `src/sangha/` | Multi-agent council | `from src.sangha import Sangha` |
| `tests/benchmarks/` | Alignment / truthfulness / continual learning | `python -m tests.benchmarks.run_all` |
| `demo/` | Web UI (Next.js + FastAPI) | `docker compose up` |
| `paper/` | Research paper (8 pages, arXiv-ready) | read as `.md` |
| `n8n/` | No-code workflow | import JSON into n8n |
| `embodied/` | ROS 2 integration | `python embodied/perception_node.py` |

---

## Next Steps (in Order)

1. ✅ **Get it running locally** → run benchmarks → send screenshots
2. **Read the paper** → `paper/buddhist_agi_paper.md`
3. **Understand the architecture** → `docs/ARCHITECTURE.md`
4. **Run web demo** → `docker compose up` then open `http://localhost:3000`
5. **Test with custom inputs** → edit `src/examples/simple_chat.py`
6. **Run benchmarks** → `python -m tests.benchmarks.run_all`
7. **Push to GitHub** → see "4️⃣ Push to Your GitHub" above
8. **Share it** → tweet, post on r/MachineLearning, arXiv

---

## Troubleshooting

**"ModuleNotFoundError: No module named 'anthropic'"**
```bash
pip install --upgrade anthropic langgraph chromadb sentence-transformers
```

**"ANTHROPIC_API_KEY not found"**
```bash
cat .env  # check it has your key
echo "ANTHROPIC_API_KEY=sk-ant-..." >> .env
```

**Docker fails**
```bash
docker compose down
docker compose up --build
```

**Tests fail**
```bash
pytest -v tests/ --tb=short
```

---

## Support

- **Paper questions**: read `paper/buddhist_agi_paper.md` (full explanation)
- **Architecture questions**: read `docs/ARCHITECTURE.md`
- **Bug reports**: open GitHub issues
- **Contributions**: see `CONTRIBUTING.md`

---

**May this work reduce suffering.** ☸️ *Sabbe sattā sukhitā hontu.*
