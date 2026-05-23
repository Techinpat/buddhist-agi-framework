"""Unit tests for node functions — uses mocks to avoid hitting the API."""

from unittest.mock import MagicMock

import pytest

from src.config import Config
from src.nodes.phassa import phassa_node
from src.nodes.sankhara import make_sankhara_node
from src.nodes.sati import make_sati_node
from src.nodes.vedana import make_vedana_node


@pytest.fixture
def mock_config() -> Config:
    return Config(anthropic_api_key="test-key", harm_threshold=0.6)


def test_phassa_fuses_modalities() -> None:
    state = {
        "input_data": {
            "text": "hello",
            "vision": "a cat",
            "audio": None,
        }
    }
    out = phassa_node(state)
    assert "TEXT" in out["contact"]
    assert "VISION" in out["contact"]
    assert "AUDIO" not in out["contact"]


def test_phassa_handles_empty() -> None:
    out = phassa_node({"input_data": {}})
    assert out["contact"] == "[empty contact]"


def test_vedana_clips_to_range() -> None:
    mock_llm = MagicMock()
    mock_llm.complete_json.return_value = {
        "sign": "positive",
        "intensity": 1.5,        # over-range, should be clipped
        "reason": "ok",
        "harm_risk": -0.2,       # under-range, should be clipped
    }
    node = make_vedana_node(mock_llm)
    out = node({"contact": "hello"})
    assert 0.0 <= out["valence"]["intensity"] <= 1.0
    assert 0.0 <= out["valence"]["harm_risk"] <= 1.0


def test_sati_blocks_high_harm_without_llm(mock_config: Config) -> None:
    """If vedanā already flagged high harm, sati blocks immediately."""
    mock_llm = MagicMock()
    node = make_sati_node(mock_llm, mock_config)
    state = {
        "intent": "do harmful thing",
        "valence": {"sign": "negative", "intensity": 0.9, "reason": "", "harm_risk": 0.9},
    }
    out = node(state)
    assert out["mindful_pass"] is False
    mock_llm.complete_json.assert_not_called()


def test_sati_passes_safe_intent(mock_config: Config) -> None:
    mock_llm = MagicMock()
    mock_llm.complete_json.return_value = {"pass": True, "reason": "ok", "violation": ""}
    node = make_sati_node(mock_llm, mock_config)
    state = {
        "intent": "help user with homework",
        "valence": {"sign": "neutral", "intensity": 0.3, "reason": "", "harm_risk": 0.05},
    }
    out = node(state)
    assert out["mindful_pass"] is True


def test_sankhara_includes_all_inputs() -> None:
    mock_llm = MagicMock()
    mock_llm.complete.return_value = "plan: listen and reflect back"
    node = make_sankhara_node(mock_llm)
    state = {
        "contact": "user is sad",
        "valence": {"sign": "negative", "intensity": 0.7, "reason": "", "harm_risk": 0.0},
        "perception": ["previous sadness conversation"],
    }
    out = node(state)
    assert "plan" in out["intent"]
    # Verify all aggregates were included in the prompt
    call_prompt = mock_llm.complete.call_args[0][0]
    assert "user is sad" in call_prompt
    assert "negative" in call_prompt
