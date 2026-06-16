from langchain_openai import ChatOpenAI
from app.llm.base import BaseLLM


class QwenAIProvider(BaseLLM):

    @classmethod
    def from_config(cls, api_key: str, model: str = "qwen-plus", **kwargs) -> "BaseLLM":
        chat_model = ChatOpenAI(
            api_key=api_key,
            model=model,
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
            **kwargs
        )
        return cls(chat_model=chat_model)