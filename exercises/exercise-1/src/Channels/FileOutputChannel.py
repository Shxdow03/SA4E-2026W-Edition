import os
from pathlib import Path
import json
import uuid

class FileOutputChannel:
    def __init__(self, target: str):
        self.target = Path(target)

    def post_content(self, content: dict) -> None:
        _id = uuid.uuid4()
        with open(os.path.join(self.target, f"{_id}.json"), "w", encoding="utf-8") as file:
            json.dump(content, file, indent=4, ensure_ascii=False)