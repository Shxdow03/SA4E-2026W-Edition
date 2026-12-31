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
import glob
from typing import Optional
from Constants.constants import SRC_DIR, INPUT_DIR
from Validation.Error import error
import inspect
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
        try:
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

        except Exception as e:
            params = {}
            file_convention = f"{content["id"]}*"
            source_files = glob.glob(os.path.join(INPUT_DIR, "**", file_convention), recursive=True)
            for file in source_files:
                print(f"An error occured while trying to process the file with id {content["id"]}.")
                print(f"Deleting {file} from source directory...")
                os.remove(file)
            error(type(e).__name__, str(e), inspect.getfile(self.llm_proxy.__class__), **params)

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
    try:
        current_entity = None
        with open(config_path, "r") as f:
            config = json.load(f)

        current_entity = "LLM Proxy"
        current_component = config["llm"]["component"]
        llm_module = importlib.import_module(f"Proxies.{current_component}")
        llm_class = getattr(llm_module, current_component)
        current_class = llm_class
        llm_proxy = current_class(**config["llm"]["parameters"])

        current_entity = "Input Channel"
        current_component = config["input"]["component"]
        input_module = importlib.import_module(f"InputChannels.{current_component}")
        input_class = getattr(input_module, current_component)
        current_class = input_class
        input_channel = current_class(**config["input"]["parameters"])

        current_entity = "Output Channel"
        current_component = config["output"]["component"]
        output_module = importlib.import_module(f"OutputChannels.{current_component}")
        output_class = getattr(output_module, current_component)
        current_class = output_class
        output_channel = current_class(**config["output"]["parameters"])

        data_channel = None
        if config["data"].get("generate_data", False): # Defaulting to no data generation
            current_entity = "Data Channel"
            current_component = config["data"]["component"]
            data_module = importlib.import_module(f"Data.{current_component}")
            data_class = getattr(data_module, current_component)
            current_class = data_class
            data_channel = current_class(**config["data"]["parameters"])

        return llm_proxy, input_channel, output_channel, config["targetLanguage"], data_channel

    except Exception as e:
        params = {}
        if type(e) == ModuleNotFoundError:
            params["component"] = current_component
        if type(e) == TypeError:
            params["signature"] = current_class.__init__

        params["entity"] = current_entity

        error(type(e).__name__, str(e), __file__, **params)


def test():
    llm_proxy, input_channel, output_channel, target_language, data_channel = composition()
    translation_service = TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
    translation_service.run()


if __name__ == "__main__":
    test()