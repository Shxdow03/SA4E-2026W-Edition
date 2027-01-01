import zmq
import json
from Validation.Error import error
from Validation.Validation import Content, Validation
import uuid
import argparse
import os
from Constants.constants import SRC_DIR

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
        parser.add_argument('-u', '--url', required=False, help="Socket to connect to")
        parser.add_argument('-l', '--language', required=False, help="BCP 47 language tag")
        parser.add_argument('-t', '--text', required=False, help="Text to translate")
        parser.add_argument('-f', '--file', required=False, help="File with config")
        args = parser.parse_args()

        if not args.file:
            if not args.url or not args.language or not args.text:
                parser.error("If no file is provided, every other argument except 'timeout' must be provided.")
            else:
                text = args.text
                language = args.language
                url = args.url
                timeout = args.timeout
        else:
            with open(os.path.join(SRC_DIR, "Examples", args.file), "r", encoding="utf-8") as file:
                content = json.load(file)
            text = content["text"]
            language = content["language"]
            url = content["url"]
            timeout = content.get("timeout", None)

        if not text.strip():
            parser.error("Text cannot be empty.")
        if not Validation.validate_langcode(language):
            parser.error("Language code must be in BCP 47 language tag")

        if timeout:
            int_timeout = int(timeout)
            zeromq_data_generator = ZeroMQDataGenerator(text, language, url, int_timeout)
        else:
            zeromq_data_generator = ZeroMQDataGenerator(text, language, url)
        zeromq_data_generator.generate_data()

    except Exception as e:
        error(type(e).__name__, str(e), __file__)


if __name__ == "__main__":
    main()