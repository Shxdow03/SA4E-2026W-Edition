import os
import json


class MockLLMProxy:
    def __init__(
            self,
            model: str = "llama3.1:8b",
            temperature: float = 0.0,
            api_key: str | None = os.getenv("MOCK_LLM_KEY", None),
    ) -> None:
        self.model = model
        self.temperature = temperature
        self.api_key = api_key

    def get_instance(self) -> str:
        return "MockLLMProxy"

    def send_request(self, messages: list[dict]) -> str:
        client = self.get_instance()
        print("Used Client: ", client)
        print("Chosen attributes:")
        print(json.dumps(self.__dict__, indent=4, ensure_ascii=False))
        return f"[MOCK TRANSLATION]: {messages[0]['content']}"