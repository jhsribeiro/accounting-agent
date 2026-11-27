# AccountingAgent (`MeuAssistenteContábil`)

Projeto prático desenvolvido ao longo do curso **Engenharia de Agentes de IA em Produção** (**I2A2 Brasil — Série IA para Experts**).

## Estrutura do Projeto

```text
accounting-agent/
├── LICENSE
├── .gitignore
├── .env.example
├── pyproject.toml
├── README.md
├── src/
│   └── accounting_agent/
│       ├── __init__.py
│       ├── config.py
│       ├── llm/
│       │   ├── __init__.py
│       │   └── client.py
│       ├── agents/
│       ├── tools/
│       └── skills/
├── tests/
└── docs/
    └── experimentos.md
```

## Como Configurar e Executar (com `uv`)

1. **Instale as dependências e crie o ambiente virtual:**
   ```bash
   uv sync
   ```

2. **Configure as variáveis de ambiente:**
   ```bash
   cp .env.example .env
   ```
   Edite `.env` e informe sua `OPENAI_API_KEY` (ou configure `OPENAI_BASE_URL` para usar Groq, OpenRouter ou LM Studio local).

3. **Execute a primeira chamada ao LLM (Aula 1):**
   ```bash
   uv run python -m accounting_agent.llm.client
   ```

4. **Execute os testes:**
   ```bash
   uv run pytest
   ```

## Evolução por Ciclos

- **Ciclo 1 (Aulas 1–4):** Fundamentos de Agentes, *agent loop*, *tools* e *planning* (`v0.4`)
- **Ciclo 2 (Aulas 5–8):** Tools, Skills e Engenharia de Contexto
- **Ciclo 3 (Aulas 9–12):** Memória persistente e RAG
- **Ciclo 4 (Aulas 13–16):** Orquestração Multiagente
- **Ciclo 5 (Aulas 17–20):** Harness, Segurança e Avaliação
- **Ciclo 6 (Aulas 21–24):** API, Docker, *Human-in-the-Loop* e Demo Day

## Licença

Este projeto é distribuído sob a [Licença MIT](LICENSE).
