from Services import TranslationService
from dotenv import load_dotenv
import os
import json
from Data.generate_data import generate_data
from Constants.constants import SRC_DIR
from threading import Thread
load_dotenv(os.path.join(SRC_DIR, ".env"))

def main():
    config_path = os.path.join(SRC_DIR, "Configuration", "configuration.json")
    with open(config_path, "r") as f:
        config = json.load(f)
    llm_proxy, input_channel, output_channel = TranslationService.composition(config_path)
    translation_service = TranslationService.TranslationService(llm_proxy, input_channel, output_channel)
    t = Thread(target=generate_data, args=("Den letzen fressen die Hunde.", "de", config["input"]["component"], config["input"]["parameters"]["source"]))
    t.start()
    translation_service.run()
    t.join()

if __name__ == '__main__':
    main()