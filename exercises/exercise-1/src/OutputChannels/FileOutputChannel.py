import os
import json
from Constants.constants import SRC_DIR, INPUT_DIR
from Validation.Error import error
from Validation.Validation import Content, Validation
import glob


class FileOutputChannel:
    def __init__(self, target: str, _id: str):
        self.target = os.path.join(SRC_DIR, target)
        self._id = _id

    def cleanup(self, **parameters) -> None:
        file_convention = f"{parameters["_uuid"]}*"
        target_files = glob.glob(os.path.join(self.target, file_convention))
        for file in target_files:
            print(f"An error occured while trying to process the file with id {parameters["_uuid"]}.")
            print(f"Deleting {file} from target directory...")
            os.remove(file)

        source_files = glob.glob(os.path.join(INPUT_DIR, "**", file_convention), recursive=True)
        for file in source_files:
            print(f"An error occured while trying to process file with id {parameters["_uuid"]}.")
            print(f"Deleting {file} from source directory...")
            os.remove(file)

    def post_content(self, content: dict) -> None:
        try:
            current_attr = "language"
            _uuid = None

            Content.model_validate_json(json.dumps(content))

            if not os.path.exists(self.target):
                os.makedirs(self.target)

            language_tag = content["language"]
            _uuid = content["id"]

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

            with open(os.path.join(self.target, f"{_uuid}-{language_tag}_{self._id}.tmp"), "w", encoding="utf-8") as file:
                json.dump(content, file, indent=2, ensure_ascii=False)

            os.rename(
                os.path.join(self.target, f"{_uuid}-{language_tag}_{self._id}.tmp"),
                os.path.join(self.target, f"{_uuid}-{language_tag}_{self._id}.json")
            )

        except Exception as e:
            params = {}
            if _uuid:
                self.cleanup(_uuid=_uuid)

            error(type(e).__name__, str(e), __file__, **params)