import importlib
import multiprocessing
import sys
from pathlib import Path
from dotenv import load_dotenv
from Composites.DataGenerator import DataGenerator
from Composites.LLMProxy import LLMProxy
from Composites.InputChannel import InputChannel
from Composites.OutputChannel import OutputChannel
import json
import os
from typing import Optional
from Constants.constants import SRC_DIR
from Validation.Error import error
import inspect
from Validation.Validation import Validation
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

            valid_text = Validation.validate_content(response_object["text"])
            if not valid_text:
                raise ValueError(
                    f"""Given Text doesn't contain valid text: {response_object["text"]}"""
                )

            return response_object

        except Exception as e:
            params = {}
            if type(e) == ValueError:
                params["attribute"] = "text"
            error(type(e).__name__, str(e), inspect.getfile(self.llm_proxy.__class__), **params)

    def run(self, endless: bool):
        if self.data_generator:
            proc = multiprocessing.Process(target=self.data_generator.generate_data)
            proc.start()
        if endless:
            while True:
                try:
                    content = self.input_channel.get_content()
                    response = self.process(content)
                    self.output_channel.post_content(response)
                except SystemExit:
                    self.input_channel.cleanup()
        else:
            try:
                content = self.input_channel.get_content()
                response = self.process(content)
                self.output_channel.post_content(response)
            except SystemExit:
                self.input_channel.cleanup()
                raise


def composition(config_path: str | Path | None=None) -> tuple[LLMProxy, InputChannel, OutputChannel, str, bool, Optional[DataGenerator]]:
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

        current_entity = "Target Language"
        valid_tag = Validation.validate_langcode(config["targetLanguage"])
        if not valid_tag:
            raise ValueError("Provided target language is not valid according to BCP 47.", flush=True)

        endless = config.get("endless", False)

        data_channel = None
        current_entity = "Data Channel"
        if config.get("data", {}).get("generate_data", False): # Defaulting to no data generation
            current_component = config["data"]["component"]
            data_module = importlib.import_module(f"Data.{current_component}")
            data_class = getattr(data_module, current_component)
            current_class = data_class
            data_channel = current_class(**config["data"]["parameters"])

        return llm_proxy, input_channel, output_channel, config["targetLanguage"], endless, data_channel

    except Exception as e:
        params = {}
        if type(e) == ModuleNotFoundError:
            params["component"] = current_component
        if type(e) == TypeError:
            params["signature"] = current_class.__init__
        if type(e) == ValueError:
            params["attribute"] = "targetLanguage"

        params["entity"] = current_entity

        error(type(e).__name__, str(e), __file__, **params)


def run_service():
    try:
        llm_proxy, input_channel, output_channel, target_language, endless, data_channel = composition()
        translation_service = TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
        translation_service.run(endless)
    except KeyboardInterrupt:
        print("Finished with Keyboard Interrupt.", flush=True)
        sys.exit(1)


if __name__ == "__main__":
    run_service()