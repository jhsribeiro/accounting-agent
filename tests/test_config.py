"""Testes unitários determinísticos para configuração inicial."""

import pytest

from accounting_agent.config import load_settings


def test_load_settings_reads_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-123")
    monkeypatch.setenv("OPENAI_MODEL", "gpt-4o-mini")
    monkeypatch.setenv("OPENAI_MAX_TOKENS", "500")
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)

    settings = load_settings()

    assert settings.openai_api_key == "sk-test-123"
    assert settings.openai_model == "gpt-4o-mini"
    assert settings.openai_max_tokens == 500
    assert settings.openai_base_url is None


def test_load_settings_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "")

    with pytest.raises(ValueError, match="OPENAI_API_KEY"):
        load_settings()
