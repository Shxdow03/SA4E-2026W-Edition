import uuid
from pathlib import Path
from pydantic import BaseModel
import os

class LLMModel(BaseModel):
    id: uuid.UUID
    language: str
    text: str

def validate_llm_output(cls, llm_output: str):
    return cls.model_validate_json(llm_output)

def test():
    root = Path(__file__).parent.parent.parent.parent.parent
    path = os.path.join(root, "examples", "message.json")
    with open(path, "r") as f:
        message = f.read()

    print(validate_llm_output(LLMModel, message))

if __name__ == "__main__":
    test()