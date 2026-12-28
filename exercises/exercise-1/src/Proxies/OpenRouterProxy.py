from openrouter import OpenRouter
import os

class OpenRouterProxy:
    def __init__(
        self,
        target_language: str,
        model: str = "meta-llama/llama-3.1-8b-instruct",
        temperature: float = 0.0,
        api_key: str | None = os.getenv("OPEN_ROUTER_KEY", None),
    ) -> None:
        self.target_language = target_language
        self.model = model
        #self.endpoint = None
        self.temperature = temperature
        self.api_key = api_key

    def get_instance(self) -> OpenRouter:
        return OpenRouter(api_key=self.api_key)

    def send_request(self, content: dict) -> dict:
        client = self.get_instance()
        messages = [
            {
                "role": "user",
                "content": f"""Your task is to translate the following text as precisely as possible from the source language into the target language. Provide only the translated text as output, no formatting or explanations!:
{content["language"]} => {content["text"]}
{self.target_language} => """
            }
        ]

        with client as open_router:
            response = open_router.chat.send(
                model=self.model,
                messages=messages,
                stream=False,
                temperature=self.temperature
            )

        response_object = {
            "id": content["id"],
            "language": self.target_language,
            "text": response.choices[0].message.content,
        }
        print(response_object)
        return response_object


