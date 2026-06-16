from langchain_openai import ChatOpenAI
from openai import base_url

from app.llm.base import BaseLLM


class DeepseekProvider(BaseLLM):

    @classmethod
    def from_config(cls, api_key: str, model: str = "deepseek-v4-flash", **kwargs) -> "BaseLLM":
        chat_model = ChatOpenAI(
            api_key=api_key,
            model=model,
            base_url="https://api.deepseek.com/v1",
            **kwargs
        )
        return cls(chat_model=chat_model)