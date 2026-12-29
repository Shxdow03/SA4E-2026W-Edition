import zmq

class ZeroMQInputChannel:
    def __init__(self, source: str):
        self.source = source

    def get_content(self) -> dict:
        context = zmq.Context()
        receiver = context.socket(zmq.PULL)
        receiver.connect(self.source)
        content = receiver.recv_json()
        receiver.close()
        return content
