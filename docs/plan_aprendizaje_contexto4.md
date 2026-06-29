Plan de aprendizaje rapido para Contexto 4

Semana corta de 1 practica:

1. Entender el problema
- Objetivo: separar tokens formales (AFD) de lenguaje natural (LLM).
- Frase base: "agregar un par de tazas de harina y mezclar por 5 minutos".

2. Definir tokens oficiales
- Crea una lista minima oficial de 6 a 10 tokens.
- Ejemplo de tipos: VERBO_ACCION, CANTIDAD_NUMERICA, UNIDAD_TIEMPO, INGREDIENTE, CONECTOR, CANTIDAD_2_UNIDAD_TAZA, INSTRUCCION_MEZCLAR_TIEMPO.

3. Tu parte principal: regex
- Edita src/strategies/automata_strategy.py
- Empieza con patrones estrictos y luego amplia cobertura.

4. Probar LLM en Insomnia
- Usa docs/insomnia_ollama.md
- Ajusta el prompt hasta obtener JSON estable.

5. Integrar concurrencia
- Ejecuta python -m src.main
- Verifica que el tiempo total no crece linealmente con 2 fragmentos LLM.

6. Evidencia para tu informe
- Captura 3 pruebas con tokens AFD, tokens LLM, hilos y tiempo total.

Regla de oro
- Si un token no esta en tu lista oficial, se reporta como error controlado y no se envia al parser final.
