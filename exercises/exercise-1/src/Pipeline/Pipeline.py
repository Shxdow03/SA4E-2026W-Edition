import multiprocessing
from Constants.constants import SRC_DIR
import os
from Services import TranslationService
from pathlib import Path
from Validation.Error import error
import sys


class Pipeline:
    def __init__(self, config_dir, *langs):
        self.languages = [*langs]
        self.config_dir = Path(config_dir)

    def process(self, ind, lang):
        if ind < len(self.languages) - 1:
            print(f"{lang} -> {self.languages[ind+1]}")
            config_file = os.path.join(self.config_dir, f"configuration_{lang}-{self.languages[ind + 1]}.json")
            llm_proxy, input_channel, output_channel, target_language, endless, data_channel = TranslationService.composition(config_file)
            translation_service = TranslationService.TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
            translation_service.run(endless)

    def run(self):
        try:
            procs = [multiprocessing.Process(target=self.process, args=(ind, lang)) for ind, lang in enumerate(self.languages)]
            for proc in procs:
                proc.start()

        except Exception as e:
            params = {}
            error(type(e).__name__, str(e), __file__, **params)


def experiment():
    try:
        languages = ["de", "en", "ja", "fr", "de"]
        config_dir = os.path.join(SRC_DIR, 'Configuration')
        pipeline = Pipeline(config_dir, *languages)
        pipeline.run()
    except KeyboardInterrupt:
        print("Finished with Keyboard Interrupt.", flush=True)
        sys.exit(1)


if __name__ == "__main__":
    experiment()
