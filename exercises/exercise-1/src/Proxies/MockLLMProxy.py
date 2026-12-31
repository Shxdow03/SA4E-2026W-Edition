import os
import json
import glob
from Constants.constants import INPUT_DIR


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

    def cleanup(self, **parameters) -> None:
        file_convention = f"{parameters["_uuid"]}*"
        source_files = glob.glob(os.path.join(INPUT_DIR, "**", file_convention), recursive=True)
        for file in source_files:
            print(f"An error occured while trying to process the file with id {parameters["_uuid"]}.")
            print(f"Deleting {file} from source directory...")
            os.remove(file)

    def get_instance(self) -> str:
        return "MockLLMProxy"

    def send_request(self, messages: list[dict]) -> str:
        client = self.get_instance()
        print("Used Client: ", client)
        print("Chosen attributes:")
        print(json.dumps(self.__dict__, indent=4, ensure_ascii=False))
        return f"[MOCK TRANSLATION]: {messages[0]['content']}"