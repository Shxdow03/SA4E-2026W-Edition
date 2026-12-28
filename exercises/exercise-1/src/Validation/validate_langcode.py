import langcodes

def validate_langcode(langcode: str):
    return langcodes.tag_is_valid(langcode)

def test():
    langcode = 'en'
    print(validate_langcode(langcode))

if __name__ == '__main__':
    test()