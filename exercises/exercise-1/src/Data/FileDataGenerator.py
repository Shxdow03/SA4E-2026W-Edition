from Composites.DataGenerator import DataGenerator
from pathlib import Path
import json
import os
from Constants.constants import SRC_DIR


class FileDataGenerator(DataGenerator):
    def __init__(self, text: str, language: str, path: str | Path, _id: str) -> None:
        self.path = Path(os.path.join(SRC_DIR, path))
        self._id = _id
        super().__init__(text, language)

    def generate_data(self) -> None:
        if not os.path.exists(self.path):
            os.makedirs(self.path)
        content = self.get_content()
        with open(os.path.join(self.path, f"{content["id"]}-{self.language}_{self._id}.tmp"), "w", encoding="utf-8") as file:
            json.dump(content, file, indent=2, ensure_ascii=False)

        os.rename(
            os.path.join(self.path, f"{content["id"]}-{self.language}_{self._id}.tmp"),
            os.path.join(self.path, f"{content["id"]}-{self.language}_{self._id}.json")
        )