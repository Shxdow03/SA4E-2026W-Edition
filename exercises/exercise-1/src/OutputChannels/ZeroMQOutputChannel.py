import zmq
import json
from pydantic import ValidationError
from Validation.Error import error


class ZeroMQOutputChannel:
    def __init__(self, target: str, timeout_value: int=5):
        self.target = target
        self.timeout_value = timeout_value * 1000

    def post_content(self, content: dict) -> None:
        try:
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
            if type(e) == zmq.error.Again:
                params["timeout"] = self.timeout_value / 1000
                params["content"] = content

            error(type(e).__name__, str(e), __file__, **params)