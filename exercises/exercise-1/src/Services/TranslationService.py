import importlib
from pathlib import Path
from dotenv import load_dotenv
from threading import Thread
from Composites.DataGenerator import DataGenerator
from Composites.LLMProxy import LLMProxy
from Composites.InputChannel import InputChannel
from Composites.OutputChannel import OutputChannel
import json
import os
from typing import Optional
from Constants.constants import SRC_DIR
load_dotenv(os.path.join(SRC_DIR, ".env"))

class TranslationService:
    def __init__(
        self,
        llm_proxy: LLMProxy,
        input_channel: InputChannel,
        output_channel: OutputChannel,
        data_generator: DataGenerator | None,
        target_language: str
    ) -> None:
        self.llm_proxy = llm_proxy
        self.input_channel = input_channel
        self.output_channel = output_channel
        self.data_generator = data_generator
        self.target_language = target_language

    def process(self, content: dict) -> dict:
        messages = [
            {
                "role": "user",
                "content": f"""Your task is to translate the following text as precisely as possible from the source language into the target language. Provide only the translated text as output, no formatting or explanations!:
        {content["language"]} => {content["text"]}
        {self.target_language} => """
            }
        ]

        response_object = {
            "id": content["id"],
            "language": self.target_language,
            "text": self.llm_proxy.send_request(messages),
        }
        return response_object

    def run(self):
        if self.data_generator:
            thread = Thread(target=self.data_generator.generate_data)
            thread.start()

        content = self.input_channel.get_content()
        response = self.process(content)
        self.output_channel.post_content(response)


def composition(config_path: str | Path | None=None) -> tuple[LLMProxy, InputChannel, OutputChannel, str, Optional[DataGenerator]]:
    if not config_path:
        config_path = os.getenv("CONFIG_PATH", os.path.join(SRC_DIR, "Configuration", "configuration.json"))

    with open(config_path, "r") as f:
        config = json.load(f)

    llm_module = importlib.import_module(f"Proxies.{config["llm"]["component"]}")
    llm_class = getattr(llm_module, config["llm"]["component"])
    llm_proxy = llm_class(**config["llm"]["parameters"])

    input_module = importlib.import_module(f"InputChannels.{config["input"]["component"]}")
    input_class = getattr(input_module, config["input"]["component"])
    input_channel = input_class(**config["input"]["parameters"])

    output_module = importlib.import_module(f"OutputChannels.{config["output"]["component"]}")
    output_class = getattr(output_module, config["output"]["component"])
    output_channel = output_class(**config["output"]["parameters"])

    data_channel = None
    if config["data"]["generate_data"]:
        data_module = importlib.import_module(f"Data.{config["data"]["component"]}")
        data_class = getattr(data_module, config["data"]["component"])
        data_channel = data_class(**config["data"]["parameters"])

    return llm_proxy, input_channel, output_channel, config["targetLanguage"], data_channel


def test():
    llm_proxy, input_channel, output_channel, target_language, data_channel = composition()
    translation_service = TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
    translation_service.run()

if __name__ == "__main__":
    test()