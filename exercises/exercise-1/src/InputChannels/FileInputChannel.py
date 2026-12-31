import os
import json
from Validation.Validation import Content, Validation
from Constants.constants import SRC_DIR, OUTPUT_DIR, INPUT_DIR, INPUT_EXPERIMENT_DIR, OUTPUT_EXPERIMENT_DIR
import time
import shutil
from pathlib import Path
import glob
from Validation.Error import error


class FileInputChannel:
    def __init__(self, source: str, _id: str, timeout_value: int=20):
        self.source = Path(os.path.join(SRC_DIR, source))
        self._id = _id
        self.timeout_value = timeout_value
        self._current_file = None

    def cleanup(self) -> None:
        if self._current_file and os.path.exists(self._current_file):
            print(f"An error occured while trying to process the file {self._current_file}")
            print("Removing file...")
            os.remove(self._current_file)
            self._current_file = None

    def get_content(self) -> dict:
        try:
            run_file = None
            start_time = time.time()
            current_attr = "language"

            dir_exists = os.path.exists(self.source)
            while not dir_exists:
                time.sleep(1)
                dir_exists = os.path.exists(self.source)

                if (time.time()-start_time) > self.timeout_value:
                    raise TimeoutError(f"Wait exceeded {self.timeout_value} seconds.")

            file_convention = f"*_{self._id}.json"
            while not run_file:
                time.sleep(1)
                files = glob.glob(os.path.join(self.source, file_convention))
                if files:
                    run_file = files[0]
                    self._current_file = run_file

                if (time.time()-start_time) > self.timeout_value:
                    raise TimeoutError(f"Wait exceeded {self.timeout_value} seconds.")

            with open(run_file, "r", encoding="utf-8") as f:
                content = json.load(f)

            Content.model_validate_json(json.dumps(content))

            valid_tag = Validation.validate_langcode(content[current_attr])
            if not valid_tag:
                raise ValueError(f"Given Tag doesn't adhere to the BCP47 specification: {content["language"]}")

            current_attr = "text"
            valid_text = Validation.validate_content(content[current_attr])
            if not valid_text:
                raise ValueError(
                    f"""Given Text doesn't contain valid text: {content["text"]}"""
                )

            current_attr = "id"
            valid_id = Validation.validate_uuid(content[current_attr])
            if not valid_id:
                raise ValueError(f"Given ID is no UUID of version4: {content["id"]}")

            if self.source not in [INPUT_DIR, OUTPUT_DIR, INPUT_EXPERIMENT_DIR, OUTPUT_EXPERIMENT_DIR]:
                shutil.rmtree(self.source)

            return content

        except Exception as e:
            params = {}
            if type(e) == ValueError:
                params["attribute"] = current_attr

            if run_file:
                self.cleanup()

            error(type(e).__name__, str(e), __file__, **params)

