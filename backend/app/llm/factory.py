from app.llm.base import BaseLLM
from app.llm.deepseek_provider import DeepseekProvider
from app.llm.openai_provider import OpenAIProvider
from app.llm.qwen_provider import QwenAIProvider
from app.schemas.response import BusinessException

_PROVIDERS = {
    "openai": OpenAIProvider,
    "qwen": QwenAIProvider,
    "deepseek": DeepseekProvider
}

def create_llm(provider: str, api_key: str, model: str = None, **kwargs) -> BaseLLM:
    cls = _PROVIDERS.get(provider)
    if not cls:
        raise BusinessException(f'不支持的LLM提供商：{provider}')
    return cls.from_config(api_key=api_key, model=model, **kwargs)