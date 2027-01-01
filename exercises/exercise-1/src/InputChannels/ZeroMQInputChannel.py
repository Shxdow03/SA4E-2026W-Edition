import zmq
from Validation.Error import error
from Validation.Validation import Content, Validation
import json


class ZeroMQInputChannel:
    def __init__(self, source: str, timeout_value: int | None=None):
        self.source = source
        self.timeout_value = -1 if not timeout_value else timeout_value * 1000
        self._socket = None

    def cleanup(self) -> None:
        pass

    def get_content(self) -> dict:
        try:
            content = {}
            current_attr = "language"
            if not self._socket:
                context = zmq.Context()
                self._socket = context.socket(zmq.PULL)
                self._socket.setsockopt(zmq.RCVTIMEO, self.timeout_value)
                self._socket.connect(self.source)

            content = self._socket.recv_json()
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
                raise ValueError(f"Given ID is no UUID: {content["id"]}")

            return content

        except Exception as e:
            params = {}
            if type(e) == ValueError:
                params["attribute"] = current_attr
            if type(e) == zmq.error.Again:
                params["timeout"] = self.timeout_value / 1000
                params["content"] = content

            error(type(e).__name__, str(e), __file__, **params)