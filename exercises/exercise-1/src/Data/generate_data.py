from Validation.validate_langcode import validate_langcode
import uuid
from pathlib import Path
import os
import json
import zmq

def generate_data(text: str, language: str, channel: str, url: str | None=None) -> None:
    valid_tag = validate_langcode(language)
    if valid_tag:
        _id = uuid.uuid4()
        content = {
            "id": str(_id),
            "language": language,
            "text": text,
        }
        if channel == "ZeroMQInputChannel":
            if not url:
                raise ValueError("URL parameter is required for posting json data to socket with ZeroMQ")
            context = zmq.Context()
            producer = context.socket(zmq.PUSH)
            producer.bind(url)
            producer.send_json(content)

        elif channel == "FileInputChannel":
            base_dir = Path(__file__).parent
            with open(os.path.join(base_dir, "Input", f"{_id}-{language}.json"), "w", encoding="utf-8") as file:
                json.dump(content, file, indent=4, ensure_ascii=False)

        else:
            raise ValueError("Invalid channel parameter")