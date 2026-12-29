from Composites.DataGenerator import DataGenerator
import zmq

class ZeroMQDataGenerator(DataGenerator):
    def __init__(self, text: str, language: str, url: str) -> None:
        self.url = url
        super().__init__(text, language)

    def generate_data(self) -> None:
        content = self.get_content()
        context = zmq.Context()
        push = context.socket(zmq.PUSH)
        push.setsockopt(zmq.SNDTIMEO, 5000)
        push.bind(self.url)
        push.send_json(content)
        push.close()