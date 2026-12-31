from Composites.DataGenerator import DataGenerator
from pathlib import Path
import json
import os
from Constants.constants import SRC_DIR
import glob

from Validation.Error import error
from Validation.Validation import Content


class FileDataGenerator(DataGenerator):
    def __init__(self, text: str, language: str, path: str | Path, _id: str) -> None:
        self.path = Path(os.path.join(SRC_DIR, path))
        self._id = _id
        super().__init__(text, language)

    def generate_data(self) -> None:
        try:
            _uuid = None
            if not os.path.exists(self.path):
                os.makedirs(self.path)
            content = self.get_content()
            Content.model_validate_json(json.dumps(content))
            _uuid = content["id"]
            with open(os.path.join(self.path, f"{_uuid}-{self.language}_{self._id}.tmp"), "w", encoding="utf-8") as file:
                json.dump(content, file, indent=4, ensure_ascii=False)

            os.rename(
                os.path.join(self.path, f"{_uuid}-{self.language}_{self._id}.tmp"),
                os.path.join(self.path, f"{_uuid}-{self.language}_{self._id}.json")
            )

        except Exception as e:
            params = {}
            if _uuid:
                file_convention = f"{_uuid}*"
                target_files = glob.glob(os.path.join(self.path, file_convention))
                for file in target_files:
                    print(f"An error occured while trying to process the file with id {_uuid}.")
                    print(f"Deleting {file} from target directory...")
                    os.remove(file)

            error(type(e).__name__, str(e), __file__, **params)