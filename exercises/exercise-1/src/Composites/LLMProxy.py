from typing import Protocol

class LLMProxy(Protocol):
    model: str
    temperature: float
    endpoint: str | None
    target_language: str
    api_key: str | None
    def send_request(self, content: dict) -> dict: ...
    def get_instance(self): ...