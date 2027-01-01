import os
import json
from Constants.constants import SRC_DIR
from Validation.Error import error
import glob


class FileOutputChannel:
    def __init__(self, target: str, _id: str):
        self.target = os.path.join(SRC_DIR, target)
        self._id = _id

    def _cleanup(self, _uuid: str) -> None:
        file_convention = f"{_uuid}*"
        target_files = glob.glob(os.path.join(self.target, file_convention))
        for file in target_files:
            print(f"An error occured while trying to process the file with id {_uuid}.", flush=True)
            print(f"Deleting {file} from target directory...", flush=True)
            os.remove(file)

    def post_content(self, content: dict) -> None:
        try:
            _uuid = None
            if not os.path.exists(self.target):
                os.makedirs(self.target)

            language_tag = content["language"]
            _uuid = content["id"]

            with open(os.path.join(self.target, f"{_uuid}-{language_tag}_{self._id}.tmp"), "w", encoding="utf-8") as file:
                json.dump(content, file, indent=2, ensure_ascii=False)

            os.rename(
                os.path.join(self.target, f"{_uuid}-{language_tag}_{self._id}.tmp"),
                os.path.join(self.target, f"{_uuid}-{language_tag}_{self._id}.json")
            )
            print("Wrote data successfully!", flush=True)
            print("=" * 20, flush=True)
            print(json.dumps(content, indent=4, ensure_ascii=False), flush=True)
            print("=" * 20, flush=True)

        except Exception as e:
            params = {}
            if _uuid:
                self._cleanup(_uuid=_uuid)

            error(type(e).__name__, str(e), __file__, **params)