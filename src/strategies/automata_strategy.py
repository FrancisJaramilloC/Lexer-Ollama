import re
from typing import List

from src.tokens import Token


class AutomataStrategy:
    """Escaner formal: aqui defines tus regex del contexto 4."""

    def __init__(self) -> None:
        # TODO: Tu defines y ajustas estos patrones.
        self.patterns = [
            ("NUMERO", re.compile(r"\\b\\d+(?:[.,]\\d+)?\\b", re.IGNORECASE)),
            (
                "UNIDAD_TIEMPO",
                re.compile(r"\\b(minuto|minutos|hora|horas|min)\\b", re.IGNORECASE),
            ),
            (
                "VERBO_ACCION",
                re.compile(r"\\b(agregar|mezclar|batir|hornear|amasar)\\b", re.IGNORECASE),
            ),
            ("CONECTOR", re.compile(r"\\b(y|luego|despues)\\b", re.IGNORECASE)),
            (
                "INGREDIENTE",
                re.compile(r"\\b(harina|azucar|sal|leche|mantequilla|huevo)\\b", re.IGNORECASE),
            ),
        ]

        # Frases que quieres delegar al LLM.
        # TODO: Puedes crear tus propias reglas para extraer fragmentos NLP.
        self.llm_fragments = [
            re.compile(r"\\bun\\s+par\\s+de\\s+tazas?\\s+de\\b", re.IGNORECASE),
            re.compile(r"\\bmezclar\\s+por\\b", re.IGNORECASE),
        ]

    def execute(self, text: str) -> List[Token]:
        tokens: List[Token] = []
        for token_type, pattern in self.patterns:
            for match in pattern.finditer(text):
                tokens.append(
                    Token(
                        token_type=token_type,
                        lexeme=match.group(0),
                        start=match.start(),
                        end=match.end(),
                        source="AFD",
                        confidence=1.0,
                    )
                )
        return tokens

    def extract_llm_candidates(self, text: str) -> List[Token]:
        candidates: List[Token] = []
        for pattern in self.llm_fragments:
            for match in pattern.finditer(text):
                candidates.append(
                    Token(
                        token_type="PENDIENTE_LLM",
                        lexeme=match.group(0),
                        start=match.start(),
                        end=match.end(),
                        source="LLM",
                        confidence=0.0,
                    )
                )
        return candidates
