from ollama import Client
import os

class OllamaProxy:
    def __init__(
        self,
        target_language: str,
        model: str = "llama3.1:8b",
        endpoint: str = "http://localhost:11434/",
        temperature: float = 0.0,
        api_key: str | None = os.getenv("OLLAMA_KEY", None),
    ) -> None:
        self.target_language = target_language
        self.model = model
        self.endpoint = endpoint
        self.temperature = temperature
        self.api_key = api_key

    def get_instance(self) -> Client:
        if self.api_key is not None:
            client = Client(host=self.endpoint, headers={"Authorization": f"Bearer {self.api_key}"})
        else:
            client = Client(host=self.endpoint)

        return client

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
        response = client.chat(
            model=self.model,
            messages=messages,
            stream=False,
            options={"temperature": self.temperature}
        )

        response_object = {
            "id": content["id"],
            "language": self.target_language,
            "text": response["message"]["content"],
        }

        return response_object


