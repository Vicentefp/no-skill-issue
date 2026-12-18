# Fases 6–8: base de conocimiento, canalización de IA y evals

Citas: minuto del curso (capítulos 8 a 10). Los nombres de modelos del curso son del autor (Haiku para clasificar y Sonnet para el agente); confirma los identificadores vigentes en la documentación del proveedor antes de usarlos.

## 6. Base de conocimiento [1:18:15–1:23:22]
- La IA necesita datos propios de la empresa para saber qué hacer en cada caso.
- **Archivos markdown por tema** (carpeta `knowledge_base/`): tono y marca, reglas de escalado, tablas de remo, devoluciones y garantía, estanterías, envíos. Se puede pedir al agente que los cree desde la guía (indicando «no ejecutes nada todavía»).
- Añadir a `db.py` la función que lee los archivos y `scripts/seed_knowledge_base.py` que los inserta por secciones (título, contenido) en la tabla; es una carga única, solo se repite al cambiar la base.
- Ejecutar el script y verificar las filas en Supabase.
- **Por qué dividir en secciones:** con una base pequeña podría ir todo en un archivo, pero así el agente hace búsqueda agéntica (consulta solo las secciones necesarias) y ahorra tokens al crecer. El tono de marca va siempre en el prompt del sistema; la información de tablas solo se carga si la pregunta es de tablas. RAG con vectores e híbrida es otro tema (el autor remite a su programa).

## 7. Canalización de IA [1:23:22–1:55:27]
**Arquitectura:** clasificar con un modelo pequeño → agente con herramientas con un modelo más potente → **código determinista toma la decisión final**.

**Preparación:** clave de API del proveedor (el autor usa una clave desechable que caduca al día siguiente) en `.env`; carpeta `app/ai/`.

1. **`schemas.py` (Pydantic, lo más importante).** Modelos estrictos:
   - *Clasificación:* sección (literal: paddleboards, shelving, returns_warranty, shipping, other; igual a la base), idioma, `needs_human` (bool), motivo, acuse.
   - *Extracción:* producto, tipo de problema (faltante de accesorio, fuga lenta, costura rota, herrajes faltantes, paneles dañados…), número de pedido, días desde la entrega. Depende del dominio del cliente.
   - *Respuesta del agente:* ¿información suficiente?, **¿promete una acción?**, tipo de problema, acción (responder/escalar), razonamiento, respuesta.
   - *Por qué:* salida estructurada es lo que distingue un flujo robusto de uno chapucero; el autor dice que aquí está la mayor parte del trabajo tras el prototipo (modelado de datos y flujos programáticos).
2. **`classifier.py`:** `Agent` de Pydantic AI con tres cosas: **modelo** (notación `anthropic:<modelo>`; se define en settings, cambiable por otro proveedor con su clave), **instrucciones** (prompt del sistema: «triage de correos de la empresa») y **`output_type`** (el modelo de clasificación). Reglas del prompt: `needs_human = true` si el cliente está enojado, pide reembolso, pide a una persona o gerente, o pregunta por el estado de algo.
3. **`agent.py`:** otro `Agent` (modelo potente), `output_type` = respuesta del agente, instrucciones de soporte y **herramientas** registradas con decorador: listar secciones de la base y leer una sección (consultan la base de datos).
4. **`rules.py`:** lógica de negocio codificada: dadas combinación de problema y producto, cuál es el siguiente paso permitido (tabla: faltante de accesorio en una tabla → enviar la pieza; herrajes faltantes en estantería → enviar kit; acabado equivocado → cambio; ciertos casos de paneles → escalar). *Por qué en código y no en el prompt:* se puede rastrear qué pasó y qué podía hacer el agente; «la mayoría lo mete todo en el prompt cuando bastarían unos if».
5. **`decide.py`:** reúne metadatos, clasifica y decide **escalar** si: hay adjunto (el sistema aún no analiza adjuntos; modelado de un proyecto real), `needs_human` es verdadero, la acción es escalar, no hay información suficiente, el tipo de problema está en la lista de escalado, o la respuesta **promete una acción** (reembolso, envío, reemplazo, fecha o llamada). El agente nunca envía directamente: el script comprueba objetos estructurados. Esto es la **guardarraíl**.
   - Experiencia del autor: en el primer lanzamiento, agentes decían «consultaré con el equipo» o «te hago el reembolso» (alucinaciones de promesas incluso en modelos potentes); como es difícil evitarlo con prompts, tiene un campo dedicado y una segunda pasada de autorreflexión.
6. **`pipeline.py` final:** etiquetas (procesado, necesita humano…), máximo de intentos, guardar mensaje e hilo, ejecutar `decide`; la salida vuelve a la respuesta final tras otra ronda de guardarraíles. Si se escala, se envía el mensaje por defecto indicando que una persona responderá más tarde.
7. **Por qué no un solo LLM:** (a) imposible rastrear por qué decidió; (b) ineficiente en tokens; (c) con más marca, productos y clientes el contexto se satura y alucina. **Ante errores o un cliente descontento, la solución casi nunca es un modelo mejor: es ramificar** (clasificar y enviar a un agente dedicado a tablas y otro a estanterías).
8. **Salida a producción por fases:** empezar con una sola pregunta o una respuesta por defecto y escalar todo lo demás; así el equipo humano gana confianza. El autor hizo unos seis proyectos de este tipo y salió en vivo en 2–3 semanas.
9. **Prueba:** arrancar el poller, enviar «¿qué tabla me conviene? peso 90 kg»; en los logs aparecen dos llamadas al proveedor (clasificador y agente), las llamadas a herramientas (tono de marca, reglas de escalado, sección de tablas) y la respuesta; la base muestra un ticket nuevo con dos mensajes (cliente y respuesta) y más eventos.
10. **Playground (extra del autor, fuera de la guía):** carpeta `playground/` con un archivo Python que toma una pregunta, ejecuta toda la canalización **sin enviar correos** y devuelve los modelos de datos (decisión: acción, sección, respuesta, motivo interno). Usa `nest_asyncio` (dependencia de desarrollo) para ejecutar procesos asíncronos en modo interactivo y `model_dump_json` para ver el JSON; sirve para depurar, e.g. caso «mi tabla pierde aire de noche» y caso de paneles que escala por regla.

## 8. Evals [1:55:27–2:08:37]
- **Conjunto dorado** (`evals/golden_emails.py`): cada caso tiene nombre, correo, sección esperada y acción esperada (responder o escalar). Se amplía con más ejemplos; cualquier cambio en un prompt debe seguir pasando todos.
- **Runner** (`evals/run_evals.py`) con la biblioteca **pydantic-evals**: evaluador, `Dataset` de casos, `evaluate_sync`, ejecución de la canalización y concurrencia (el curso usa 4 casos en paralelo). Se puede hacer prueba unitaria porque la salida es estructurada.
- Ejecutar: `uv run python evals/run_evals.py` (ruta tal como la deje el agente). Resultados: aserciones por caso y errores.
- **Problemas vistos:** (1) errores de conexión con el proveedor → reducir concurrencia y **reintentar con espera** en el runner (el agente lo arregló); (2) caso «acabado equivocado» clasificado como devoluciones en vez de estanterías → el fallo ocurre en la clasificación.
- **Ciclo de mejora:** abrir un caso fallido, leer el motivo en la salida (indica qué regla siguió), cambiar **una sola cosa** (instrucciones del clasificador, del agente o una entrada de la base) y volver a ejecutar todo.
- **Con ayuda de un agente:** hacer commit antes para ver los cambios; pedirle que (a) diagnostique los errores de conexión y (b) ajuste el prompt de forma mínima para obtener 100 % **sin sobreajustar**: reglas generales, sin citar el ejemplo literal del caso (si no, el modelo «se pone perezoso» y mete el ejemplo en el prompt). En la práctica añadió una explicación general de cuándo un problema de producto pertenece a la sección del producto y no a devoluciones.
- Las salidas de los modelos varían entre ejecuciones: puede hacer falta correr dos veces. Con datos de producción reales (cientos de tickets) se puede armar un conjunto mayor y optimizar con un modelo más potente. Evaluar es un proceso, incluso un rol propio: este ciclo es la base.
- Criterio de fin de fase: todas las comprobaciones pasan, sin errores de conexión.
