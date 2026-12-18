# Fases 3–5: poller, base de datos en Supabase y primera respuesta con guardas

Citas: minuto del curso (capítulos 5 a 7).

## 3. Poller [45:27–53:47]
- **Polling vs webhooks:** polling = cada N segundos el servidor pregunta a Gmail si hay algo nuevo; es más fácil y no necesita dominio. Webhooks = Gmail avisa al instante (vía Pub/Sub), pero exige un dominio con HTTPS público; es la práctica de producción más avanzada (el autor la trata en otro programa).
- `app/pipeline.py`: función `handle_message` (primera versión: registrar log y añadir la etiqueta de «procesado por IA»).
- `app/poller.py`: `poll_once` usa la clase Gmail, lista los mensajes nuevos y para cada uno ejecuta `handle_message` (si falla, registra y sigue); en el principal, bucle `while True` con `try`, cuenta, y `time.sleep` según `POLL_INTERVAL_SECONDS` (por defecto 60 en `config.py`; la variable del `.env` lo reemplaza, el curso usa 30).
- Ejecutar con **dos terminales**: la API y el poller (`uv run python -m app.poller`). Conviene que el agente añada un script para arrancar la API.
- Verificación: enviar varios correos de prueba; el poller los procesa y Gmail muestra la etiqueta.
- Recap del autor: bucle cada 30 s → `poll_once` → lista todo lo de la bandeja → para cada mensaje `handle_message` → obtiene contenido y cabeceras → log → etiqueta.

## 4. Base de datos [53:54–1:10:30]
**Por qué:** guardar todo lo que fluye por el sistema.

**El usuario hace:** crear cuenta en Supabase (gratis), organización y proyecto («AI customer support»), generar y guardar la contraseña de la base, activar **row-level security automático** (buena práctica), elegir región cercana. Supabase = PostgreSQL con interfaz cómoda; sirve para el 99 % de los proyectos propios (también se puede autoalojar).

**La skill hace (con la CLI de Supabase instalada):**
1. `supabase login` (el usuario pega el código de verificación en el navegador).
2. Dentro del proyecto: `supabase init`, luego `supabase link --project-ref <id>` (el id es la parte de la URL del panel tras `/project/`).
3. `supabase migration new <nombre>` y pegar el SQL: tablas **events, tickets, messages, knowledge_base**. *Por qué migraciones:* el esquema queda versionado en el repositorio (los agentes de código lo leen) y los cambios se aplican en orden, como git.
4. `supabase db push` (confirmar) y comprobar en el panel que aparecieron las tablas.
5. Cadena de conexión: botón **Connect** → conexión directa vía **session pooler**; reemplazar la contraseña dentro de `DATABASE_URL` en `.env`. Es privada: da acceso a la base.
6. `app/db.py` con **psycopg**: métodos con docstring que ejecutan SQL: `start_event` (reclama un mensaje; devuelve nada si ya está manejado o en curso), `finish_event`, `fail_event`, `upsert_ticket`, `update_ticket`, `save_message`, y lectura. Todo método Python = consulta SQL.
7. Ampliar `pipeline.py`: al llegar un mensaje se inicia el evento; si no hay evento válido se etiqueta igual; en el `try` se obtienen mensaje, cabecera y remitente, se hace `upsert` del ticket y se guarda el mensaje.
8. Verificación: enviar un correo; ver en Supabase eventos, un ticket y mensajes; enviar otro del mismo hilo: **dos mensajes, un ticket**.

**Modelo de datos:** ticket = jerarquía superior (id interno propio + id de hilo de Gmail + correo del cliente); varios mensajes comparten el id del ticket; **events** es un libro mayor (ledger) de todo lo que ocurre. Patrón general de automatización: algo pasa en el sistema X → se guarda → se actúa → queda registro para consultar o rehacer; aplica a otros dominios (el autor da el ejemplo de facturas: recibida, ¿ya procesada?, ¿de quién?).
**Cómo seguir el código:** parte del punto de entrada (poller → `handle_message` → `start_event` → ticket/mensaje).

## 5. Primera respuesta y guardas [1:10:39–1:18:15]
**Guardas** (`app/guards.py`, función que devuelve el motivo para omitir o `None`): evitan que el agente responda a sus propias respuestas y entre en bucle. Condiciones del curso:
- El mensaje lleva la etiqueta de enviado por nosotros (SENT) → omitir (sigue registrándose como evento).
- Viene de nuestra propia dirección → omitir (también útil para pruebas).
- Cabeceras de respuesta automática, fuera de oficina, listas de correo o boletines (auto-submitted, bulk, list) → omitir.
- *Por qué en código y no solo en el prompt:* debe ser físicamente imposible que la IA maneje esos casos.
**Acuse de recibo por defecto:** «Hi, thanks for your email. We received your message and we will get back to you soon. Harbor and Pine support.»
**Pipeline:** si hay motivo de omisión se registra y se detiene; si no, se envía el acuse.
**Pruebas (tres):** (1) desde una cuenta externa → llega el acuse; (2) desde la propia cuenta de prueba → omitido (motivo «enviado por nosotros»); (3) revisar eventos en la base (procesado, omitido con motivo, acuse). Si algo no funciona, reiniciar el poller.
**Lección:** libro de eventos + tickets/mensajes separados es la base de casi cualquier proyecto de automatización con IA.
