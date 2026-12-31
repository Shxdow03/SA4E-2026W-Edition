from Composites.DataGenerator import DataGenerator
import zmq
import json
from Validation.Error import error
from Validation.Validation import Content


class ZeroMQDataGenerator(DataGenerator):
    def __init__(self, text: str, language: str, url: str, timeout_value: int=5) -> None:
        self.url = url
        self.timeout_value = timeout_value * 1000
        super().__init__(text, language)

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