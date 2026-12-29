import zmq

class ZeroMQInputChannel:
    def __init__(self, source: str):
        self.source = source

    def get_content(self) -> dict:
        context = zmq.Context()
        pull = context.socket(zmq.PULL)
        pull.connect(self.source)
        content = pull.recv_json()
        pull.close()
        return content
