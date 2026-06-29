import argparse

from src.lexer import HybridLexer


def run_demo(text: str) -> None:
    lexer = HybridLexer()
    tokens, total_time, workers = lexer.analyze(text)

    print("\\n=== TOKENS ===")
    for token in tokens:
        print(token.pretty())

    print("\\n=== METRICAS ===")
    print(f"Hilos concurrentes maximos: {workers}")
    print(f"Tiempo total lexico (s): {total_time:.4f}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Lexer hibrido AFD + LLM (Contexto 4)")
    parser.add_argument(
        "--text",
        type=str,
        default="agregar un par de tazas de harina y mezclar por 5 minutos",
        help="Texto de entrada para el lexer",
    )
    args = parser.parse_args()
    run_demo(args.text)


if __name__ == "__main__":
    main()
