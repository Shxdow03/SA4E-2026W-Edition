import zmq
import json
from Validation.Error import error
from Validation.Validation import Content, Validation
import uuid
import argparse


class ZeroMQDataGenerator:
    def __init__(self, text: str, language: str, url: str, timeout_value: int | None=None) -> None:
        self.url = url
        self.timeout_value = -1 if not timeout_value else timeout_value * 1000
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
            print("Generator sent data successfully!", flush=True)
            print("=" * 20, flush=True)
            print(json.dumps(content, indent=4, ensure_ascii=False), flush=True)
            print("=" * 20, flush=True)
        except Exception as e:
            params = {}
            if type(e) == zmq.error.Again:
                params["timeout"] = self.timeout_value / 1000
                params["content"] = content
            error(type(e).__name__, str(e), __file__, **params)


def main():
    try:
        parser = argparse.ArgumentParser(
            prog='ZeroMQDataGenerator',
            description='Generates json input in the form of zeromq messages'
        )
        parser.add_argument('-T', '--timeout', required=False, help="Source for the configured input channel")
        parser.add_argument('-u', '--url', required=True, help="Socket to connect to")
        parser.add_argument('-l', '--language', required=True, help="BCP 47 language tag")
        parser.add_argument('-t', '--text', required=True, help="Text to translate")
        args = parser.parse_args()

        if not args.text.strip():
            parser.error("Text cannot be empty.")
        if not Validation.validate_langcode(args.language):
            parser.error("Language code must be in BCP 47 language tag")

        if args.timeout:
            timeout = int(args.timeout)
            zeromq_data_generator = ZeroMQDataGenerator(args.text, args.language, args.url, timeout)
        else:
            zeromq_data_generator = ZeroMQDataGenerator(args.text, args.language, args.url)
        zeromq_data_generator.generate_data()

    except Exception as e:
        error(type(e).__name__, str(e), __file__)


if __name__ == "__main__":
    main()