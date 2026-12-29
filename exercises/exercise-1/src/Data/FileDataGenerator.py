from Composites.DataGenerator import DataGenerator
from pathlib import Path
import json
import os

class FileDataGenerator(DataGenerator):
    def __init__(self, text: str, language: str) -> None:
        super().__init__(text, language)

    def generate_data(self) -> None:
        content = self.get_content()
        base_dir = Path(__file__).parent
        with open(os.path.join(base_dir, "Input", f"{content["id"]}-{self.language}.json"), "w", encoding="utf-8") as file:
            json.dump(content, file, indent=4, ensure_ascii=False)
