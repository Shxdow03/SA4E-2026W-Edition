from typing import Protocol

class OutputChannel(Protocol):
    target: str
    def post_content(self, content: dict) -> None: ...