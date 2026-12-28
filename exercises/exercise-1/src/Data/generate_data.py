from Validation.validate_langcode import validate_langcode
import uuid
from pathlib import Path
import os
import json

def generate_data(text: str, language: str) -> None:
    valid_tag = validate_langcode(language)
    if valid_tag:
        _id = uuid.uuid4()
        content = {
            "id": str(_id),
            "language": language,
            "text": text,
        }
        base_dir = Path(__file__).parent
        with open(os.path.join(base_dir, "Input", f"{_id}-{language}.json"), "w", encoding="utf-8") as file:
            json.dump(content, file, indent=4, ensure_ascii=False)