import langcodes
from pydantic import BaseModel
import uuid


class Content(BaseModel):
    id: str
    text: str
    language: str


class Validation:
    @staticmethod
    def validate_langcode(langcode: str):
        return langcodes.tag_is_valid(langcode)

    @staticmethod
    def validate_content(text: str):
        if text.strip() == "" or text.strip() == "None":
            return False
        if text.isdigit():
            return False

        return True
        #bool(re.match(r'[a-zA-ZäöüÄÖÜß,;:!?&()\-\s\.\"\'\/]+$', text.strip()))

    @staticmethod
    def validate_uuid(_uuid: str):
        try:
            validated_uuid = uuid.UUID(_uuid, version=4)
            return True
        except ValueError:
            return False


def test():
    langcode = 'en'
    print(Validation.validate_langcode(langcode))
    _uuid = "awdawd"
    print(Validation.validate_uuid(str(_uuid)))
    text = "Da wird ja der Hund in der Pfanne verrückt."
    print(Validation.validate_content(text))


if __name__ == '__main__':
    test()