# Contributing

Thank you for considering a contribution. The project welcomes work along three tracks:

## 🛠 Engineering
- New nodes (e.g., richer planners, hierarchical sati)
- New modalities (vision, audio, robotics)
- Memory backends (Neo4j, Qdrant, Weaviate)
- Performance / cost optimizations

## 🔬 Research
- Benchmark suites — HarmBench, TruthfulQA, ContinualQA
- Ablation studies (sati on/off, vedanā precision)
- Theoretical extensions (linking to Active Inference, GWT)

## ☸️ Dhamma
- Refining the Pāli → component mapping
- Adding scholarly references
- Translating documentation

## Workflow

1. Open an issue first for non-trivial changes
2. Fork → branch → PR against `dev`
3. `pip install -e ".[dev]"`
4. `ruff check src tests && pytest`
5. Add tests for new behavior
6. Be kind in reviews — sammā-vācā

## Code Standards

- Type hints everywhere (PEP 604 unions ok)
- Public functions have docstrings
- Never hardcode credentials — always env vars
- No silent failures — log via `structlog`

## License

By contributing you agree your work is licensed under the MIT license (see LICENSE).
