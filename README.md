# Lexer-Ollama

Proyecto base para la practica de Analizador Lexico Hibrido:
- AFD con expresiones regulares para tokens formales.
- LLM con Ollama para fragmentos de lenguaje natural.
- Concurrencia con ThreadPoolExecutor.

Contexto de trabajo recomendado en este repo:
- Contexto 4: Recetas de cocina (Algoritmos DSL).

Archivos principales del proyecto

- run.py
- requirements.txt
- .env.example
- src/config.py
- src/tokens.py
- src/lexer.py
- src/main.py
- src/strategies/automata_strategy.py
- src/strategies/llm_strategy.py
- docs/insomnia_ollama.md
- docs/plan_aprendizaje_contexto4.md

Paso a paso desde cero

1. Crear entorno virtual

python -m venv .venv
source .venv/bin/activate

2. Instalar dependencias

pip install -r requirements.txt

3. Configurar variables de entorno

cp .env.example .env

4. Verificar Ollama local

ollama list

Debes tener uno de estos modelos:
- qwen2.5-coder
- llama3.2

5. Ejecutar demo del lexer

python -m src.main

o

python run.py

6. Probar con otra entrada

python -m src.main --text "agregar harina y mezclar por 10 minutos"

Donde debes trabajar tu practica

1. Definir tus regex en:
- src/strategies/automata_strategy.py

2. Ajustar prompt del LLM en:
- src/config.py

3. Probar request manual en Insomnia con:
- docs/insomnia_ollama.md

4. Registrar evidencias (tokens, hilos, tiempo) en tu informe.

Notas importantes

- Si el LLM devuelve un token fuera de tu gramatica oficial, debes marcarlo como error controlado.
- El AFD no debe ignorar texto natural si luego ese texto sera clasificado por el LLM.
- La llamada al LLM es I/O-bound, por eso la concurrencia mejora el tiempo total.
