import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Tuple

from src.config import MAX_LLM_WORKERS
from src.strategies.automata_strategy import AutomataStrategy
from src.strategies.llm_strategy import LLMStrategy
from src.tokens import Token


class HybridLexer:
    def __init__(self) -> None:
        self.automata = AutomataStrategy()
        self.llm = LLMStrategy()

    def analyze(self, text: str) -> Tuple[List[Token], float, int]:
        start_time = time.perf_counter()

        afd_tokens = self.automata.execute(text)
        llm_candidates = self.automata.extract_llm_candidates(text)

        llm_tokens: List[Token] = []
        max_workers = max(1, min(MAX_LLM_WORKERS, len(llm_candidates) or 1))

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(self.llm.classify_fragment, candidate): candidate
                for candidate in llm_candidates
            }
            for future in as_completed(futures):
                llm_tokens.append(future.result())

        total_time = time.perf_counter() - start_time
        all_tokens = sorted(afd_tokens + llm_tokens, key=lambda t: (t.start, t.end))

        return all_tokens, total_time, max_workers
