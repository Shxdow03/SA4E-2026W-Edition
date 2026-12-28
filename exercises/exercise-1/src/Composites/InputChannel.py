from typing import Protocol

class InputChannel(Protocol):
    source: str
    def get_content(self) -> list[dict]: ...