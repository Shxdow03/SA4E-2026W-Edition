import importlib
from dotenv import load_dotenv
from Composites.LLMProxy import LLMProxy
from Composites.InputChannel import InputChannel
from Composites.OutputChannel import OutputChannel
import json
from pathlib import Path
import os
from Constants.constants import SRC_DIR
load_dotenv(os.path.join(SRC_DIR, ".env"))

class TranslationService:
    def __init__(
        self,
        llm_proxy: LLMProxy,
        input_channel: InputChannel,
        output_channel: OutputChannel
    ) -> None:
        self.llm_proxy = llm_proxy
        self.input_channel = input_channel
        self.output_channel = output_channel

    def run(self):
        contents = self.input_channel.get_content()

        for content in contents:
            response = self.llm_proxy.send_request(content)
            self.output_channel.post_content(response)

def test():
    src_dir = Path(__file__).parent.parent
    with open(os.path.join(src_dir, "Configuration", "configuration.json")) as f:
        config = json.load(f)
    print(1)
    llm_module = importlib.import_module("Proxies.OpenRouterProxy")
    llm_class = getattr(llm_module, config["llm"]["component"])
    llm_proxy = llm_class(target_language=config["targetLanguage"], **config["llm"]["parameters"])

    input_module = importlib.import_module("InputChannels.FileInputChannel")
    input_class = getattr(input_module, config["input"]["component"])
    input_channel = input_class(**config["input"]["parameters"])

    output_module = importlib.import_module("OutputChannels.FileOutputChannel")
    output_class = getattr(output_module, config["output"]["component"])
    output_channel = output_class(**config["output"]["parameters"])

    translation_service = TranslationService(llm_proxy, input_channel, output_channel)
    translation_service.run()

if __name__ == "__main__":
    test()