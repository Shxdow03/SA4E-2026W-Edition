from openrouter import OpenRouter
import os

class OpenRouterProxy:
    def __init__(
        self,
        model: str = "meta-llama/llama-3.1-8b-instruct",
        temperature: float = 0.0,
        api_key: str | None = os.getenv("OPEN_ROUTER_KEY", None),
    ) -> None:
        self.model = model
        self.temperature = temperature
        self.api_key = api_key

    def get_instance(self) -> OpenRouter:
        return OpenRouter(api_key=self.api_key)

    def send_request(self, messages: list[dict]) -> str:
        client = self.get_instance()

        with client as open_router:
            response = open_router.chat.send(
                model=self.model,
                messages=messages,
                stream=False,
                temperature=self.temperature
            )
        return str(response.choices[0].message.content)


