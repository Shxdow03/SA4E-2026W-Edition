from abc import ABC, abstractmethod
from Validation.validate_langcode import validate_langcode
import uuid

class DataGenerator(ABC):
    def __init__(self, text: str, language: str) -> None:
        self.text = text
        self.language = language

    def get_content(self) -> dict:
        valid_tag = validate_langcode(self.language)
        if valid_tag:
            _id = uuid.uuid4()
            content = {
                "id": str(_id),
                "language": self.language,
                "text": self.text,
            }
            return content
        else:
            raise ValueError("Provided Language tag is not valid.")

    @abstractmethod
    def generate_data(self) -> None:
        """Generates data for various input channels"""