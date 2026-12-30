import os
import json
from Constants.constants import SRC_DIR, OUTPUT_DIR, INPUT_DIR, INPUT_EXPERIMENT_DIR, OUTPUT_EXPERIMENT_DIR
import time
import shutil
from pathlib import Path

class FileInputChannel:
    def __init__(self, source: str):
        self.source = Path(os.path.join(SRC_DIR, source))

    def get_content(self) -> dict:
        dir_exists = os.path.exists(self.source)
        while not dir_exists:
            time.sleep(1)
            dir_exists = os.path.exists(self.source)

        input_directory = os.listdir(self.source)
        while not input_directory:
            time.sleep(1)
            input_directory = os.listdir(self.source)

        latest_file = None
        for file in input_directory:
            if not latest_file:
                latest_file = file
            else:
                if os.path.getmtime(os.path.join(self.source, file)) > os.path.getmtime(os.path.join(self.source, latest_file)):
                    latest_file = file

        with open(os.path.join(self.source, latest_file), "r", encoding="utf-8") as f:
            content = json.load(f)

        if self.source not in [INPUT_DIR, OUTPUT_DIR, INPUT_EXPERIMENT_DIR, OUTPUT_EXPERIMENT_DIR]:
            shutil.rmtree(self.source)

        return content

