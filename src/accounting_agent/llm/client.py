"""Primeira interação programática com um LLM usando LangChain (Aula 1)."""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from accounting_agent.config import Settings, load_settings


def create_llm(settings: Settings) -> ChatOpenAI:
    """Instancia o cliente ChatOpenAI a partir das configurações."""
    kwargs: dict = {
        "model": settings.openai_model,
        "api_key": settings.openai_api_key,
        "max_tokens": settings.openai_max_tokens,
    }
    if settings.openai_base_url:
        kwargs["base_url"] = settings.openai_base_url
    return ChatOpenAI(**kwargs)


def classify_expense(descricao: str, settings: Settings | None = None) -> str:
    """Classifica uma despesa contábil simples via prompt | llm."""
    cfg = settings or load_settings()
    llm = create_llm(cfg)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Você é um contador."),
            ("human", "Classifique: {descricao}"),
        ]
    )
    chain = prompt | llm
    resposta = chain.invoke({"descricao": descricao})
    return str(resposta.content)


if __name__ == "__main__":
    resultado = classify_expense("papel e toner, R$ 480")
    print(resultado)
