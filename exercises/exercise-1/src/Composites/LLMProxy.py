from typing import Protocol

class LLMProxy(Protocol):
    model: str
    api_key: str | None
    def send_request(self, messages: list[dict]) -> str: ...
    def get_instance(self): ...