from abc import ABC, abstractmethod

from langchain_core.language_models import BaseChatModel


class BaseLLM(ABC):
    def __init__(self, chat_model: BaseChatModel):
        self._chat_model = chat_model

    @property
    def chat_model(self) -> BaseChatModel:
        return self._chat_model

    @classmethod
    @abstractmethod
    def from_config(cls, api_key: str, model: str, **kwargs) -> "BaseLLM":
        pass