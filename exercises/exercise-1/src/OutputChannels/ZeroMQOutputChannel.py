import zmq
import json

class ZeroMQOutputChannel:
    def __init__(self, target: str):
        self.target = target

    def post_content(self, content: dict) -> None:
        context = zmq.Context()
        push = context.socket(zmq.PUSH)
        push.setsockopt(zmq.SNDTIMEO, 10000)
        try:
            push.bind(self.target)
            push.send_json(content)
            print("Sent data successfully!")
            print("="*20)
            print(json.dumps(content, indent=2, ensure_ascii=False))
            print("="*20)
        except zmq.error.Again as e:
            print(f"Timeout was reached: {e}")
            print("=" * 20)
            print(json.dumps(content, indent=2, ensure_ascii=False))
            print("=" * 20)

        push.close()
