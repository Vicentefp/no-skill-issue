# Matriz de cobertura por capítulo

| Cap. | Tema | Dónde está |
|---|---|---|
| 1 Introducción | Visión, requisitos, ejemplo, alcance | detalle-1 §0 |
| 2 Proyecto base | uv, carpetas, dependencias, config, FastAPI, /health | detalle-1 §1 |
| 3 Gmail API | Google Cloud, consentimiento, scope, cliente, refresh token | detalle-1 §2 |
| 4 Cliente Gmail | Clase, script de comprobación, exploración | detalle-1 §3 |
| 5 Poller | Polling vs webhooks, bucle, intervalo | detalle-2 §3 |
| 6 Base de datos | Supabase, CLI, migraciones, conexión, db.py, modelo de datos | detalle-2 §4 |
| 7 Primera respuesta | Guardas, acuse, pruebas | detalle-2 §5 |
| 8 Base de conocimiento | Markdown, seed, por qué secciones | detalle-3 §6 |
| 9 Canalización de IA | Esquemas, clasificador, agente, reglas, decisión, ramificación, playground | detalle-3 §7 |
| 10 Evals | Conjunto dorado, runner, ciclo, sobreajuste | detalle-3 §8 |
| 11 Servidor | SSH, VPS, cortafuegos, usuario deploy | detalle-4 §9 |
| 12 Docker | Archivos, deploy key, .env, compose, restricción de IP, operación | detalle-4 §10 |
| 13 Panel | API, React, shadcn, túnel SSH, Docker | detalle-4 §11 |
| 14 Cierre | Siguientes pasos | detalle-4 §12 |

## Regla vs opinión
Reglas: guardas contra bucles, escalar ante promesas de acción, no sobreajustar evals, no subir secretos. Opiniones: VPS frente a servicios gestionados, Supabase para casi todo, polling antes que webhooks para empezar. HUECO: código literal de los archivos (la guía escrita) y costos reales.
