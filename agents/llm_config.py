import os
from crewai import LLM
from dotenv import load_dotenv


load_dotenv()


def _clean_env(value: str | None) -> str:
    if not value:
        return ""
    return value.strip().strip('"').strip("'")


def _normalize_gemini_model(value: str | None) -> str:
    model = _clean_env(value)
    if model.startswith("gemini/"):
        model = model.split("gemini/", 1)[1]

    # Backward-compat aliases for removed/legacy names.
    aliases = {
        "gemini-1.5-flash": "gemini-flash-latest",
        "gemini-1.5-pro": "gemini-pro-latest",
    }
    return aliases.get(model, model)


def get_llm() -> LLM:
    gemini_api_key = _clean_env(os.getenv("GEMINI_API_KEY"))
    if gemini_api_key:
        model = _normalize_gemini_model(os.getenv("GEMINI_MODEL") or os.getenv("MODEL") or "gemini-2.0-flash")
        return LLM(
            model=model,
            api_key=gemini_api_key,
        )

    # openrouter_api_key = _clean_env(os.getenv("OPENROUTER_API_KEY"))
    # if openrouter_api_key:
    #     model = _clean_env(os.getenv("OPENROUTER_MODEL") or os.getenv("MODEL"))
    #     if not model:
    #         raise ValueError("OPENROUTER_MODEL (or MODEL) is not set")

    #     return LLM(
    #         model=model,
    #         api_key=openrouter_api_key,
    #         base_url="https://openrouter.ai/api/v1",
    #     )

    # xai_api_key = _clean_env(os.getenv("GROK_API_KEY") or os.getenv("XAI_API_KEY"))
    # if not xai_api_key:
    #     raise ValueError("GEMINI_API_KEY, OPENROUTER_API_KEY, or GROK_API_KEY (XAI_API_KEY) is not set")

    # model = _clean_env(os.getenv("GROK_MODEL") or os.getenv("XAI_MODEL"))
    # if not model:
    #     raise ValueError("For xAI, GROK_MODEL (or XAI_MODEL) is not set")

    # return LLM(
    #     model=model,
    #     api_key=xai_api_key,
    #     base_url="https://api.x.ai/v1",
    # )
