import json
from typing import List

import requests

from src.config import OLLAMA_MODEL, OLLAMA_URL, SYSTEM_PROMPT
from src.tokens import Token


class LLMStrategy:
    def __init__(self, model: str = OLLAMA_MODEL, base_url: str = OLLAMA_URL) -> None:
        self.model = model
        self.base_url = base_url.rstrip("/")

    def classify_fragment(self, fragment: Token) -> Token:
        payload = {
            "model": self.model,
            "stream": False,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": fragment.lexeme},
            ],
        }

        try:
            response = requests.post(
                f"{self.base_url}/api/chat", json=payload, timeout=60
            )
            response.raise_for_status()
            data = response.json()
            content = data.get("message", {}).get("content", "{}")
            parsed = self._safe_json(content)

            token_name = str(parsed.get("token", "DESCONOCIDO"))
            lexeme = str(parsed.get("lexema", fragment.lexeme))
            confidence = float(parsed.get("confidence", 0.0))

            return Token(
                token_type=token_name,
                lexeme=lexeme,
                start=fragment.start,
                end=fragment.end,
                source="LLM",
                confidence=max(0.0, min(1.0, confidence)),
            )
        except Exception:
            return Token(
                token_type="ERROR_LLM",
                lexeme=fragment.lexeme,
                start=fragment.start,
                end=fragment.end,
                source="LLM",
                confidence=0.0,
            )

    @staticmethod
    def _safe_json(content: str) -> dict:
        content = content.strip()

        try:
            return json.loads(content)
        except json.JSONDecodeError:
            start = content.find("{")
            end = content.rfind("}")
            if start != -1 and end != -1 and end > start:
                try:
                    return json.loads(content[start : end + 1])
                except json.JSONDecodeError:
                    return {}
            return {}

    def execute(self, fragments: List[Token]) -> List[Token]:
        return [self.classify_fragment(frag) for frag in fragments]
