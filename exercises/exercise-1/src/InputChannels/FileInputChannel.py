import os
import json
from Constants.constants import SRC_DIR

class FileInputChannel:
    def __init__(self, source: str):
        self.source = os.path.join(SRC_DIR, source)

    def get_content(self) -> list[dict]:
        contents = []
        for root, _, files in os.walk(self.source):
            for file in files:
                with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                    content = json.load(f)
                contents.append(content)

        return contents
