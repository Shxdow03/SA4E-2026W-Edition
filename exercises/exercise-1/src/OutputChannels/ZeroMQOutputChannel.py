import zmq
import json
from Validation.Error import error


class ZeroMQOutputChannel:
    def __init__(self, target: str, timeout_value: int | None=None):
        self.target = target
        self.timeout_value = -1 if not timeout_value else timeout_value * 1000
        self._socket = None

    def post_content(self, content: dict) -> None:
        try:
            if not self._socket:
                context = zmq.Context()
                self._socket = context.socket(zmq.PUSH)
                self._socket.setsockopt(zmq.SNDTIMEO, self.timeout_value)
                self._socket.bind(self.target)

            self._socket.send_json(content)
            print("Sent data successfully!", flush=True)
            print("="*20, flush=True)
            print(json.dumps(content, indent=4, ensure_ascii=False), flush=True)
            print("="*20, flush=True)

        except Exception as e:
            params = {}
            if type(e) == zmq.error.Again:
                params["timeout"] = self.timeout_value / 1000
                params["content"] = content

            error(type(e).__name__, str(e), __file__, **params)