from Services import TranslationService

def main():
    llm_proxy, input_channel, output_channel, target_language, data_channel = TranslationService.composition(True)
    translation_service = TranslationService.TranslationService(llm_proxy, input_channel, output_channel, data_channel, target_language)
    translation_service.run()

if __name__ == '__main__':
    main()