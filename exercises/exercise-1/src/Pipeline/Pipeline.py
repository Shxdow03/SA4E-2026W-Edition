from Constants.constants import SRC_DIR
import os
from threading import Thread
from Services import TranslationService
from pathlib import Path
from Validation.Error import error
import multiprocessing

class Pipeline:
    def __init__(self, config_dir, *langs):
        self.languages = [*langs]
        self.config_dir = Path(config_dir)

    def process(self, ind, lang):
        if ind < len(self.languages) - 1:
            print(f"{lang} -> {self.languages[ind+1]}")
            config_file = os.path.join(self.config_dir, f"configuration_{lang}-{self.languages[ind + 1]}.json")
            llm_proxy, input_channel, output_channel, target_language, data_channel = TranslationService.composition(config_file)
            translation_service = TranslationService.TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
            translation_service.run()

    def run(self):
        try:
            procs = [multiprocessing.Process(target=self.process, args=(ind, lang)) for ind, lang in enumerate(self.languages)]
            for proc in procs:
                proc.start()
            """
            threads = [Thread(target=self.process, args=(ind, lang)) for ind, lang in enumerate(self.languages)]
            for t in threads:
                t.start()
            """
        except Exception as e:
            params = {}
            for proc in procs:
                proc.terminate()
            error(type(e).__name__, str(e), __file__, **params)


def experiment():
    languages = ["de", "en", "ja", "fr", "de"]
    config_dir = os.path.join(SRC_DIR, 'Configuration')
    pipeline = Pipeline(config_dir, *languages)
    pipeline.run()


if __name__ == "__main__":
    experiment()
