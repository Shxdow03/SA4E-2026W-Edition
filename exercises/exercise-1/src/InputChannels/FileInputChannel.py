import os
import json
from Constants.constants import SRC_DIR

class FileInputChannel:
    def __init__(self, source: str):
        self.source = os.path.join(SRC_DIR, source)

    def get_content(self) -> dict:
        input_directory = os.listdir(self.source)
        with open(os.path.join(self.source, input_directory[0]), "r", encoding="utf-8") as f:
            content = json.load(f)
        for file in input_directory:
            os.remove(os.path.join(self.source, file))
        return content

