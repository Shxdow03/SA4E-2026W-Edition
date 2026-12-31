import zmq
from Validation.Error import error
from Validation.Validation import Content, Validation
import json

class ZeroMQInputChannel:
    def __init__(self, source: str):
        self.source = source

    def get_content(self) -> dict:
        try:
            current_attr = "language"
            context = zmq.Context()
            pull = context.socket(zmq.PULL)
            pull.connect(self.source)
            content = pull.recv_json()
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

            pull.close()
            return content

        except Exception as e:
            params = {}
            if type(e) == ValueError:
                params["attribute"] = current_attr

            error(type(e).__name__, str(e), __file__, **params)