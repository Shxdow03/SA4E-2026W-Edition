from Services import TranslationService
from dotenv import load_dotenv
import os
from Data.generate_data import generate_data
from Constants.constants import SRC_DIR
load_dotenv(os.path.join(SRC_DIR, ".env"))

def main():
    generate_data("Wer zuletzt lacht, lacht am besten.", "de")
    TranslationService.test()

if __name__ == '__main__':
    main()