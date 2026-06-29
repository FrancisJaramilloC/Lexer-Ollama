Insomnia + Ollama (Contexto 4)

1. Endpoint
- Metodo: POST
- URL: http://localhost:11434/api/chat
- Header: Content-Type: application/json

2. Request body con qwen2.5-coder

{
  "model": "qwen2.5-coder",
  "stream": false,
  "messages": [
    {
      "role": "system",
      "content": "Eres un Tokenizador Normalizador para un DSL de recetas de cocina. Tu tarea: recibir fragmentos de texto en espanol y devolver SOLO JSON valido. No expliques nada. Reglas: Si detectas 'un par de tazas de', devuelve token: CANTIDAD_2_UNIDAD_TAZA. Si detectas 'mezclar por', devuelve token: INSTRUCCION_MEZCLAR_TIEMPO. Si no hay coincidencia clara, devuelve token: DESCONOCIDO. Conserva el texto original en 'lexema'. Incluye una confianza de 0 a 1 en 'confidence'. Formato estricto: {\"token\":\"NOMBRE_TOKEN\",\"lexema\":\"texto\",\"confidence\":0.0}"
    },
    {
      "role": "user",
      "content": "un par de tazas de"
    }
  ]
}

3. Request body con llama3.2
- Cambia solo el campo model por llama3.2.

4. Casos de prueba sugeridos
- un par de tazas de
- mezclar por
- agregar lentamente

5. Resultado esperado
- El asistente debe devolver texto JSON con token, lexema y confidence.
- Si devuelve explicaciones extra, refuerza el system prompt con "SOLO JSON".
