from pathlib import Path
import json
import os
from Constants.constants import SRC_DIR
import glob
from Validation.Error import error
from Validation.Validation import Content, Validation
import uuid
import argparse


class FileDataGenerator:
    def __init__(self, text: str, language: str, path: str | Path, _id: str) -> None:
        self.path = Path(os.path.join(SRC_DIR, path))
        self._id = _id
        self.language = language
        self.text = text

    def get_content(self) -> dict:
        _id = uuid.uuid4()
        content = {
            "id": str(_id),
            "language": self.language,
            "text": self.text,
        }
        return content

    def cleanup(self, **parameters) -> None:
        file_convention = f"{parameters["id"]}*"
        target_files = glob.glob(os.path.join(self.path, file_convention))
        for file in target_files:
            print(f"An error occured while trying to process the file with id {parameters["id"]}.")
            print(f"Deleting {file} from target directory...")
            os.remove(file)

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
            print("Generator wrote data successfully!", flush=True)
            print("=" * 20, flush=True)
            print(json.dumps(content, indent=4, ensure_ascii=False), flush=True)
            print("=" * 20, flush=True)

        except Exception as e:
            params = {}
            if _uuid:
                self.cleanup(**content)

            error(type(e).__name__, str(e), __file__, **params)


def main():
    try:
        parser = argparse.ArgumentParser(
            prog='FileDataGenerator',
            description='Generates json input in the form of files'
        )
        parser.add_argument('-p', '--path', required=False, help="Source for the configured input channel")
        parser.add_argument('-i', '--id', required=False, help="Domain to check for integrity")
        parser.add_argument('-l', '--language', required=False, help="BCP 47 language tag")
        parser.add_argument('-t', '--text', required=False, help="Text to translate")
        parser.add_argument('-f', '--file', required=False, help="File with config")
        args = parser.parse_args()

        if not args.file:
            if not args.path or not args.id or not args.language or not args.text:
                parser.error("If no file is provided, every other argument must be provided.")
            else:
                text = args.text
                language = args.language
                _id = args.id
                path = args.path
        else:
            with open(os.path.join(SRC_DIR, "Examples", args.file), "r", encoding="utf-8") as file:
                content = json.load(file)
            text = content["text"]
            language = content["language"]
            path = content["path"]
            _id = content["id"]


        if not text.strip():
            parser.error("Text cannot be empty.")
        if not Validation.validate_langcode(language):
            parser.error("Language code must be in BCP 47 language tag")

        file_data_generator = FileDataGenerator(text, language, path, _id)
        file_data_generator.generate_data()

    except Exception as e:
        error(type(e).__name__, str(e), __file__)


if __name__ == "__main__":
    main()