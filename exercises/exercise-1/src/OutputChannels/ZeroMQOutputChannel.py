import zmq
import json
from pydantic import ValidationError
from Validation.Validation import Validation
from Constants.constants import INPUT_DIR
from Validation.Validation import Content
from Validation.Error import error
import glob
import os


class ZeroMQOutputChannel:
    def __init__(self, target: str, timeout_value: int=5):
        self.target = target
        self.timeout_value = timeout_value * 1000

    def cleanup(self, **parameters) -> None:
        file_convention = f"{parameters["_uuid"]}*"
        source_files = glob.glob(os.path.join(INPUT_DIR, "**", file_convention), recursive=True)
        for file in source_files:
            print(f"An error occured while trying to process file with id {parameters["_uuid"]}.")
            print(f"Deleting {file} from source directory...")
            os.remove(file)

    def post_content(self, content: dict) -> None:
        try:
            current_attr = "language"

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

            context = zmq.Context()
            push = context.socket(zmq.PUSH)
            push.setsockopt(zmq.SNDTIMEO, self.timeout_value)
            push.bind(self.target)
            push.send_json(content)
            print("Sent data successfully!")
            print("="*20)
            print(json.dumps(content, indent=4, ensure_ascii=False))
            print("="*20)
            push.close()

        except Exception as e:
            params = {}

            if type(e) != ValidationError:

                if type(e) == zmq.error.Again:
                    params["timeout"] = self.timeout_value / 1000
                    params["content"] = content

                self.cleanup(_uuid=content["id"])

            error(type(e).__name__, str(e), __file__, **params)