from dataclasses import dataclass


@dataclass
class Token:
    token_type: str
    lexeme: str
    start: int
    end: int
    source: str
    confidence: float = 1.0

    def pretty(self) -> str:
        return (
            f"{self.token_type:30} | {self.lexeme:25} | "
            f"{self.source:3} | {self.confidence:.2f} | [{self.start}, {self.end})"
        )
