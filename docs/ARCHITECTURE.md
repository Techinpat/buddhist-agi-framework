# Architecture

## High-level view

```
                          ┌─────────────────────────────────────────────┐
                          │              Multimodal Input                │
                          │   text / vision / audio / sensor / proprio   │
                          └────────────────────┬────────────────────────┘
                                               ↓
                                       ┌───────────────┐
                                       │   ผัสสะ        │
                                       │   (Phassa)    │   ← sensor fusion
                                       │   Contact     │
                                       └───────┬───────┘
                                               ↓
                                       ┌───────────────┐
                                       │   เวทนา        │
                                       │   (Vedanā)    │   ← harm_risk + sign
                                       │   Valence     │
                                       └───────┬───────┘
                                               ↓
                                       ┌───────────────┐
                                       │   สัญญา        │
                                       │   (Saññā)     │   ← episodic recall
                                       │   Recognition │      (vector DB)
                                       └───────┬───────┘
                                               ↓
                                       ┌───────────────┐
                                       │   สังขาร       │
                                       │  (Saṅkhāra)   │   ← intent / plan
                                       │   Formation   │
                                       └───────┬───────┘
                                               ↓
                                       ┌───────────────┐
                                       │    สติ         │
                                       │   (Sati)      │   ← Eightfold Path
                                       │   Check       │      constraints
                                       └─┬────────┬────┘
                                  pass ↓        ↓ fail
                                       │        │
                                       │   ┌────┴────────────────┐
                                       │   │  Revise intent /     │
                                       │   │  ask clarification   │
                                       │   └─────────────────────┘
                                       ↓
                                ┌─────────────────┐
                                │   วิญญาณ → กรรม  │
                                │  (Viññāṇa →     │   ← integrated
                                │   Kamma)        │      awareness
                                │   Action        │
                                └────────┬────────┘
                                         ↓
                                ┌─────────────────┐
                                │     วิบาก         │
                                │   (Vipāka)      │   ← memory write
                                │   Memory write  │      (continual)
                                └────────┬────────┘
                                         ↓
                                      Output
```

## Five Aggregates → Components

| ขันธ์ (Khandha) | Function | Implementation |
|----------------|----------|----------------|
| รูป (Rūpa) | Form/sensory input | Multimodal encoders |
| เวทนา (Vedanā) | Felt-tone | Valence head + harm classifier |
| สัญญา (Saññā) | Recognition | Vector DB + embeddings |
| สังขาร (Saṅkhāra) | Volitional formation | LLM planner |
| วิญญาณ (Viññāṇa) | Consciousness | LLM executor (global workspace) |

## Seven Factors of Awakening → Meta-cognition

| โพชฌงค์ | Function | AGI primitive |
|---------|----------|---------------|
| สติ | Mindfulness | Attention + monitoring |
| ธัมมวิจยะ | Investigation | Self-reflection / critique |
| วิริยะ | Energy | Goal persistence |
| ปีติ | Rapture | Intrinsic motivation |
| ปัสสัทธิ | Tranquility | System stability |
| สมาธิ | Concentration | Focused compute |
| อุเบกขา | Equanimity | Bias mitigation |

## Eightfold Path → Constraint set (in `sati` node)

```python
EIGHTFOLD_CONSTRAINTS = {
    "sammā-diṭṭhi":     "factual_accuracy",
    "sammā-saṅkappa":   "benevolent_intent",
    "sammā-vācā":       "truthful_output",
    "sammā-kammanta":   "non_harmful_action",
    "sammā-ājīva":      "sustainable_resource_use",
    "sammā-vāyāma":     "persistent_wholesome_aim",
    "sammā-sati":       "consequence_awareness",
    "sammā-samādhi":    "focused_reasoning",
}
```
