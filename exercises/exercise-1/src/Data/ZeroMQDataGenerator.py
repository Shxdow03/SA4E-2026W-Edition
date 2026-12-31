import zmq
import json
from Validation.Error import error
from Validation.Validation import Content
import uuid


class ZeroMQDataGenerator:
    def __init__(self, text: str, language: str, url: str, timeout_value: int=5) -> None:
        self.url = url
        self.timeout_value = timeout_value * 1000
        self.language = language
        self.text = text

    def cleanup(self, **parameters) -> None:
        pass

    def get_content(self) -> dict:
        _id = uuid.uuid4()
        content = {
            "id": str(_id),
            "language": self.language,
            "text": self.text,
        }
        return content

    def generate_data(self) -> None:
        try:
            content = self.get_content()
            Content.model_validate_json(json.dumps(content))
            context = zmq.Context()
            push = context.socket(zmq.PUSH)
            push.setsockopt(zmq.SNDTIMEO, self.timeout_value)
            push.bind(self.url)
            push.send_json(content)
            push.close()

        except Exception as e:
            params = {}
            if type(e) == zmq.error.Again:
                params["timeout"] = self.timeout_value / 1000
                params["content"] = content
            error(type(e).__name__, str(e), __file__, **params)