import os
from dotenv import load_dotenv


load_dotenv()


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5-coder")
MAX_LLM_WORKERS = int(os.getenv("MAX_LLM_WORKERS", "4"))


SYSTEM_PROMPT = """Eres un Tokenizador Normalizador para un DSL de recetas de cocina.
Tu tarea: recibir fragmentos de texto en espanol y devolver SOLO JSON valido.
No expliques nada.

Reglas:
- Si detectas \"un par de tazas de\", devuelve token: CANTIDAD_2_UNIDAD_TAZA
- Si detectas \"mezclar por\", devuelve token: INSTRUCCION_MEZCLAR_TIEMPO
- Si no hay coincidencia clara, devuelve token: DESCONOCIDO
- Conserva el texto original en \"lexema\"
- Incluye una confianza de 0 a 1 en \"confidence\"

Formato estricto de salida:
{
  \"token\": \"NOMBRE_TOKEN\",
  \"lexema\": \"texto original\",
  \"confidence\": 0.0
}
"""
