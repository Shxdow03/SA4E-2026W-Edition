import zmq
import json

class ZeroMQOutputChannel:
    def __init__(self, target: str):
        self.target = target

    def post_content(self, content: dict) -> None:
        context = zmq.Context()
        producer = context.socket(zmq.PUB)
        producer.bind(self.target)
        producer.send_json(content)
        print("Sent data successfully!")
        print("="*20)
        print(json.dumps(content, indent=4))
        print("="*20)