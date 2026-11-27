"""Configurações de ambiente do AccountingAgent."""

from dataclasses import dataclass
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    """Configurações carregadas das variáveis de ambiente."""

    openai_api_key: str
    openai_model: str = "gpt-4o-mini"
    openai_max_tokens: int = 300
    openai_base_url: str | None = None


def load_settings() -> Settings:
    """Carrega variáveis de ambiente do arquivo `.env` e retorna `Settings`."""
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "Variável de ambiente OPENAI_API_KEY não configurada. "
            "Copie `.env.example` para `.env` e preencha sua chave."
        )

    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip() or "gpt-4o-mini"
    max_tokens = int(os.getenv("OPENAI_MAX_TOKENS", "300"))
    base_url = os.getenv("OPENAI_BASE_URL", "").strip() or None

    return Settings(
        openai_api_key=api_key,
        openai_model=model,
        openai_max_tokens=max_tokens,
        openai_base_url=base_url,
    )
