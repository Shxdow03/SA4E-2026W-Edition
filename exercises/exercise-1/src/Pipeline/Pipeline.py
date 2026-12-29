from Constants.constants import SRC_DIR
import os
from threading import Thread
from Services import TranslationService

class Pipeline:
    def __init__(self, *langs):
        self.languages = [*langs]

    def process(self, ind, lang):
        if ind < len(self.languages) - 1:
            print(f"{lang} -> {self.languages[ind+1]}")
            config_file = os.path.join(SRC_DIR, "Configuration", f"configuration_{lang}-{self.languages[ind + 1]}.json")
            llm_proxy, input_channel, output_channel, target_language, data_channel = TranslationService.composition(False, config_file)
            translation_service = TranslationService.TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
            translation_service.run()

    def run(self):
        for ind, lang in enumerate(self.languages):
            thread = Thread(target=self.process, args=(ind, lang))
            thread.start()

def main():
    languages = ["en", "ja", "fr", "en"]
    pipeline = Pipeline(*languages)
    pipeline.run()

if __name__ == "__main__":
    main()
