from langchain_openai import ChatOpenAI

from app.llm.base import BaseLLM


class OpenAIProvider(BaseLLM):

    @classmethod
    def from_config(cls, api_key: str, model: str = "gpt-4o", **kwargs) -> "BaseLLM":
        chat_model = ChatOpenAI(
            api_key=api_key,
            model=model,
            **kwargs
        )
        return cls(chat_model=chat_model)