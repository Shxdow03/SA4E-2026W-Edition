import os
import json
from Constants.constants import SRC_DIR, OUTPUT_DIR, INPUT_DIR, INPUT_EXPERIMENT_DIR, OUTPUT_EXPERIMENT_DIR
import time
import shutil
from pathlib import Path
import glob

class FileInputChannel:
    def __init__(self, source: str, _id: str):
        self.source = Path(os.path.join(SRC_DIR, source))#
        self._id = _id

    def get_content(self) -> dict:
        dir_exists = os.path.exists(self.source)
        while not dir_exists:
            time.sleep(1)
            dir_exists = os.path.exists(self.source)

        run_file = None
        file_convention = f"*_{self._id}.json"
        while not run_file:
            files = glob.glob(os.path.join(self.source, file_convention))
            if files:
                run_file = files[0]
        print(run_file)
        with open(run_file, "r", encoding="utf-8") as f:
            content = json.load(f)

        if self.source not in [INPUT_DIR, OUTPUT_DIR, INPUT_EXPERIMENT_DIR, OUTPUT_EXPERIMENT_DIR]:
            shutil.rmtree(self.source)

        return content

