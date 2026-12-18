# Fases 0–2: visión, base del proyecto, acceso a Gmail y cliente de Gmail

Citas: minuto del curso (capítulos 1 a 4). Ejemplo del curso: empresa ficticia «Harbor and Pine», vendedora de Amazon de artículos de exterior (tablas de remo inflables y estanterías desmontables). Se generaliza a cualquier negocio con soporte manual por correo.

## 0. Visión y requisitos [0:00–6:55]

**Qué se construye.** Un cliente escribe un correo; el agente lee el hilo, busca la respuesta en la base de conocimiento y crea la respuesta; lo que no tiene claro lo escala a una persona en un panel. Piezas: API de Gmail con FastAPI, agente y herramientas con Pydantic AI, base en Supabase, evals para medirlo, panel React de administración y despliegue real en un servidor con Docker (Hostinger). El autor dice haber automatizado el soporte completo de seis empresas con este sistema.

**Principios del curso.** Construir de punta a punta (no solo llamadas a un modelo); aprender construyendo; guía escrita acompañante de la que se copian los fragmentos de código y a la que se puede apuntar al agente de código.

**Requisitos previos.**
- Comodidad básica con Python.
- Python instalado (el curso usa 3.13), Node 22 o superior, Git y cuenta de GitHub.
- Un agente de código (Codex, Claude Code o Cursor).
- Cuenta de Supabase y clave de API de un proveedor de modelos (el curso usa Anthropic; cualquier proveedor sirve). Costo de API: unos centavos.
- Gmail: usar una **cuenta de prueba** (nueva), no el correo personal, si no quieres conectar tu buzón a una IA.
- En el mundo real las empresas usan un sistema de tickets (Help Scout, Zendesk, Gorgias, etc.); cambiar el conector de Gmail por uno de ellos es sencillo.
- Pasos que exigen tarjeta (verificación de Google Cloud, servidor, costo de API): inevitables para un aprendizaje real (el autor lo dice) y **los hace el usuario**.

## 1. Base del proyecto [7:01–20:36]
Meta: proyecto Python con FastAPI y un endpoint `/health` que confirme esta fase.

1. Crear el proyecto con `uv init ai-customer-support` usando la opción de proyecto sin paquete y Python 3.13 (para que todos coincidan; funciona con otras versiones). Alternativa manual: crear la carpeta desde el editor.
2. Abrir terminal en la carpeta (en Windows: escribir `cmd` en la barra del explorador).
3. Borrar `main.py` generado. Crear las carpetas `app` y `scripts`, y `app/__init__.py` (convierte la carpeta en módulo).
4. Instalar dependencias con `uv add …` (lista en la guía del curso) y las de desarrollo con `uv add --dev …`; *por qué:* el servidor de producción no necesita las de desarrollo. Añadir `ipykernel` (opcional) para ejecutar Python en modo interactivo.
5. Seleccionar el entorno virtual en el editor; guardar el espacio de trabajo (opcional, específico del editor).
6. Ampliar `.gitignore`: archivo `.env`, credenciales de Google (`credentials.json`) y `node_modules` (habrá interfaz después).
7. Crear `.env.example` con todas las variables y copiarlo a `.env` (`cp .env.example .env`; en Windows `Copy-Item`, equivalente que el autor menciona). Ahí irán los secretos.
8. `app/config.py`: carga las variables con la biblioteca de `.env` y **pydantic-settings** (validación de configuración); lo que se lee aquí se usa en toda la aplicación.
9. `app/main.py`: FastAPI con título «AI customer support» y el endpoint `/health`. FastAPI es el motor del backend: las puertas entre la app, la base y el frontend.
10. Verificación: `uv run fastapi dev app/main.py`, abrir `http://localhost:8000/health` y ver `status: ok`.
Consejo: si algo del código no se entiende, pedir al agente que lo explique.

## 2. Acceso a la API de Gmail [20:40–36:22]
Es la fase más difícil: claves, permisos y tokens no se resuelven en un solo paso con un agente de código, y la interfaz de Google cambia.

**El usuario hace (cuentas, tarjeta, consentimientos):**
1. En un perfil de navegador limpio, crear la cuenta de Gmail de prueba (contraseña con gestor de contraseñas). Comprobar enviando un correo a sí mismo.
2. Entrar en Google Cloud Console y activar la prueba gratuita: pide verificar identidad y una tarjeta; el autor indica que no hay cargos (créditos gratuitos) y que se puede borrar la cuenta o la tarjeta después. Se usa solo para la API (el despliegue va en otro proveedor, ~5–10 veces más barato según el autor).
3. Crear el proyecto (por ejemplo «AI customer support»; sin organización).
4. Habilitar la **Gmail API** (buscar «API y servicios» → biblioteca → Gmail API → habilitar).
5. Plataforma de autenticación de Google: *Branding / Get started*: nombre de app, correo de soporte, audiencia **External** (Internal solo vale con Google Workspace de pago; External no expone tu buzón: solo acceden usuarios de prueba), correo de contacto.
6. *Audience → Add test users*: agregar la cuenta de prueba. En modo de prueba el token **dura 7 días**; para publicar la app Google exige un dominio.
7. *Data access → Add scopes*: `gmail.modify` (leer, enviar y etiquetar; es todo lo que necesita el proyecto).
8. Crear cliente OAuth tipo **Desktop app**, descargar el JSON como `credentials.json` y moverlo a la raíz del proyecto (borrarlo de Descargas). Está en `.gitignore`. Estos secretos no se comparten: dan acceso al buzón.
9. Commit local de checkpoint («project setup»); opcionalmente publicar en un repositorio privado.

**La skill hace:** crear `scripts/get_refresh_token.py` (biblioteca Google OAuth ya instalada como dependencia de desarrollo) y ejecutarlo con `uv run python scripts/get_refresh_token.py`. Se abre una URL: iniciar sesión con la cuenta de prueba; ante «Google no ha verificado esta app» el usuario pulsa **Continuar** (no «Volver a la seguridad»), acepta los permisos y el script imprime client ID, client secret y refresh token. Esos tres valores van al `.env` (válidos 7 días en modo de prueba; repetir pasado ese tiempo).
Verificación: valores presentes en `.env`; si falla, seguir los pasos de depuración de la guía y apoyarse en el agente.

## 3. Cliente de Gmail [36:29–45:17]
1. `app/gmail.py`: clase `Gmail` que lee client ID/secret/token vía settings. Métodos: etiquetas, nuevo id de mensaje (listar nuevos), obtener mensajes, obtener hilo, añadir etiqueta, está escalado, enviar respuesta. Todo lo que se quiera hacer con la API se añade a esta clase.
2. Separación: `app/` = lógica de producción que irá al servidor; `scripts/` = pruebas o tareas ocasionales, donde se puede improvisar.
3. `scripts/gmail_check.py`: lista mensajes nuevos, lee cabeceras y envía una respuesta («Thanks, we received your email»). Requiere un correo en el buzón (enviarlo desde la misma cuenta de prueba). Ejecutar con `uv run`; verificar que llegó la respuesta.
4. Problema de rutas de importación en scripts: añadir la raíz al `sys.path` en el script (o usar `uv run` desde la raíz).
5. **Exploración en modo interactivo (Jupyter):** se observa que «listar nuevos mensajes» devuelve en realidad todo lo que hay en la bandeja de entrada (la llamada es `users.messages.list` sobre INBOX con límite de resultados): al archivar un mensaje desaparece. Lección del autor: entender los modelos de datos leyendo el código, porque ahí es donde aún importa comprender, incluso con IA escribiendo el código.

## Pausas obligatorias de esta etapa
Cuenta de Gmail, Google Cloud (tarjeta), consentimiento OAuth, descarga de credenciales y cualquier clave. La skill no las escribe ni las crea sin que el usuario las haga y lo confirme.
