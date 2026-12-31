from abc import ABC, abstractmethod
import uuid

class DataGenerator(ABC):
    def __init__(self, text: str, language: str) -> None:
        self.text = text
        self.language = language

    def get_content(self) -> dict:
        _id = uuid.uuid4()
        content = {
            "id": str(_id),
            "language": self.language,
            "text": self.text,
        }
        return content

    @abstractmethod
    def generate_data(self) -> None:
        """Generates data for various input channels"""