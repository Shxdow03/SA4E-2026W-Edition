import os
import json
from Constants.constants import SRC_DIR

class FileOutputChannel:
    def __init__(self, target: str, _id: str=""):
        self.target = os.path.join(SRC_DIR, target)
        self._id = _id

    def post_content(self, content: dict) -> None:
        if not os.path.exists(self.target):
            os.makedirs(self.target)
        language_tag = content["language"]
        _id = content["id"]

        with open(os.path.join(self.target, f"{_id}-{language_tag}_{self._id}.tmp"), "w", encoding="utf-8") as file:
            json.dump(content, file, indent=2, ensure_ascii=False)

        os.rename(
            os.path.join(self.target, f"{_id}-{language_tag}_{self._id}.tmp"),
            os.path.join(self.target, f"{_id}-{language_tag}_{self._id}.json")
        )