from abc import ABC, abstractmethod
from typing import List

from src.tokens import Token


class LexerStrategy(ABC):
    @abstractmethod
    def execute(self, text: str) -> List[Token]:
        raise NotImplementedError
