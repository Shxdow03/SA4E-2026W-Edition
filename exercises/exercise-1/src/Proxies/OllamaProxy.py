from ollama import Client
import os
import glob
from Constants.constants import INPUT_DIR


class OllamaProxy:
    def __init__(
        self,
        model: str = "llama3.1:8b",
        endpoint: str = "http://localhost:11434/",
        temperature: float = 0.0,
        api_key: str | None = os.getenv("OLLAMA_KEY", None),
    ) -> None:
        self.model = model
        self.endpoint = endpoint
        self.temperature = temperature
        self.api_key = api_key

    def cleanup(self, **parameters) -> None:
        file_convention = f"{parameters["_uuid"]}*"
        source_files = glob.glob(os.path.join(INPUT_DIR, "**", file_convention), recursive=True)
        for file in source_files:
            print(f"An error occured while trying to process the file with id {parameters["_uuid"]}.")
            print(f"Deleting {file} from source directory...")
            os.remove(file)

    def get_instance(self) -> Client:
        if self.api_key is not None:
            client = Client(host=self.endpoint, headers={"Authorization": f"Bearer {self.api_key}"})
        else:
            client = Client(host=self.endpoint)

        return client

    def send_request(self, messages: list[dict]) -> str:
        client = self.get_instance()

        response = client.chat(
            model=self.model,
            messages=messages,
            stream=False,
            options={"temperature": self.temperature}
        )

        return str(response["message"]["content"])