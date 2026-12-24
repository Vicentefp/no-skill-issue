# Fases 9–12: servidor, despliegue con Docker, panel de administración y siguientes pasos

Citas: minuto del curso (capítulos 11 a 14). Cada acción con cuentas, pagos o claves la hace el usuario; la skill ejecuta el resto (con su permiso para acciones remotas).

## 9. Servidor (VPS) [2:08:37–2:23:35]
**Quién hace qué.** Usuario: contratar el servidor y pagarlo, elegir plan y guardar la contraseña de root. Skill: generar la llave SSH, configurar el cortafuegos con los datos que dé el usuario, conectar por SSH y preparar el servidor.

1. **Llave SSH:** `ssh-keygen` (sin frase de paso, Enter repetido); copiar la clave **pública** al portapapeles (`pbcopy` en macOS; en Windows `Get-Content … | Set-Clipboard` [complemento, no está en la fuente]). La privada no se comparte.
2. **Contratar VPS** (el curso usa Hostinger, plan KVM2 como mínimo recomendado): ubicación cercana, plantilla **Ubuntu con Docker preinstalado**, generar y guardar contraseña de root, añadir la llave SSH pública con un nombre, omitir el escáner de malware y las copias diarias en la demostración. El servidor es tuyo: se puede reutilizar para otros proyectos. (Ofertas y códigos del autor: omitidos.)
3. **Cortafuegos:** obtener la IP pública propia (con `curl` a un servicio de IP); en el panel de VPS → Seguridad → Firewall, crear regla **TCP puerto 22, origen personalizado = tu IP/32**, activarla en el VPS. Por defecto se descarta todo lo demás. Resultado: solo quien tenga la llave SSH **y** la IP puede entrar (equivale a doble factor). Atención: la IP puede ser dinámica; en producción real conviene IP fija vía VPN (el autor usa un servicio de VPN empresarial).
4. **Primer acceso:** consola web del panel con usuario `root` y la contraseña; imprimir la **huella (fingerprint)** del servidor con `ssh-keygen -lf` sobre la clave pública del host; luego desde el portátil: `ssh -i <llave> root@<IPv4 del servidor>` y **verificar que la huella coincide** antes de escribir «yes» (solo la primera vez).
5. **Docker:** ya instalado; actualizar a la última versión y comprobar la versión con los comandos de la guía.
6. **Usuario `deploy`:** crear con `adduser deploy` y los grupos/permisos de la guía (incluido el acceso a Docker; si falla con permisos, el autor reconoce haberse saltado un paso y se corrige como `root`). Contraseña distinta de la de root en la práctica real (el autor reutilizó la de root solo en la demostración, «no es buena práctica»). Opcional: atajo en `~/.ssh/config`. Comprobar con `whoami`.
7. Paso opcional omitido por el autor: desactivar el inicio de sesión SSH como root; con el cortafuegos la seguridad ya es suficiente para la mayoría de escenarios.
8. Guardar los comandos de acceso en un gestor de credenciales.
Sistema sin interfaz gráfica: todo por terminal; hacen falta pocos comandos.

## 10. Despliegue con Docker [2:23:41–2:44:48]
1. **Repositorio:** publicar el proyecto en GitHub como **privado** (hasta ahora todo estaba local).
2. **Archivos:** `Dockerfile` (Python 3.13 sobre Ubuntu, uv, carpeta `app`, instalación de dependencias, arranque con uvicorn en el puerto 8080), `.dockerignore`, `docker-compose.yaml` con servicios para la API y el **poller** (que se mantiene en ejecución). Subir todo a la rama principal.
3. **Llave de despliegue (deploy key):** en el servidor, `ssh-keygen` y `cat` de la pública; en GitHub → repositorio → Settings → Deploy keys → añadir (nombre, **sin permiso de escritura**). *Por qué:* da al servidor lectura solo de este repositorio; si un atacante entra al servidor no queda expuesta toda tu cuenta de GitHub.
4. **Clonar:** copiar la URL **SSH** (no HTTPS) del repositorio y `git clone` en el servidor (escribir `yes` la primera vez).
5. **Variables de entorno en el servidor:** `cp .env.example .env`, `chmod 600 .env` (solo lectura para el usuario deploy), editar con `nano .env` pegando los secretos y fijando `POLL_INTERVAL_SECONDS` (en producción ~600 s; el curso deja 30 para la demostración). Guardar con Ctrl+O, Enter, salir con Ctrl+X; revisar con `cat .env`. Alternativa: copiar el archivo por SSH.
6. **Arranque:** parar toda ejecución local; en el servidor `docker compose up -d --build`; `docker ps` debe mostrar la API y el poller. Revisar los logs.
7. **Prueba:** enviar un correo («¿qué tabla me conviene?») y comprobar respuesta en la bandeja y entradas en la base.
8. **Restricción de IP en Supabase:** Database → Settings → Network restrictions → añadir dos IPv4 (la propia y la del servidor). Afecta solo a la conexión por el pooler de sesión (no a las APIs de Supabase, que este proyecto no usa). Probar que todo sigue funcionando; probar el sentido inverso con VPN o quitando tu IP.
9. **Operación diaria:** cerrar la terminal no detiene el servicio; reentrar por SSH, `cd` al proyecto y `docker ps` (por ejemplo, «lleva 17 minutos corriendo»). Detener con `docker compose down`; arrancar con `docker compose up -d --build`. **Flujo de cambios:** trabajar en local → push → en el servidor `git pull` → `docker compose up -d --build`.
10. **Por qué VPS y no servicios gestionados** (opinión del autor): los servicios de un clic comparten tus datos con terceros y suelen costar ~10 veces más; los proveedores grandes también ofrecen Docker pero a ~10× el precio. Coste: algo más de mantenimiento.
11. **Caducidad del token:** en modo de prueba el token de Gmail dura 7 días; renovarlo con el script de la fase 2.

## 11. Panel de administración [2:44:59–3:05:13]
Meta: que el cliente edite reglas y base de conocimiento sin pedir un nuevo despliegue.
1. **Backend:** ampliar `app/main.py` con rutas (health, disparar un poll sin esperar el intervalo, base de conocimiento, tickets, eventos, mensajes) y autenticación **básica** (usuario `admin` y contraseña `DASHBOARD_PASSWORD`, aparece como ventana emergente del navegador). Añadir al final de `db.py` las funciones de lectura (listar mensajes, secciones, eventos…). Definir `DASHBOARD_PASSWORD` en `.env` (local y servidor); el autor reutilizó la contraseña de la base por error y lo deja como «no es una buena práctica pero útil».
2. **Frontend:** requiere Node. Con `npx shadcn@4.24.1 create` se crea la app **Vite + React + TypeScript + Tailwind + shadcn/ui** en `dashboard/` (monorepositorio: se borra su `.git`); añadir componentes de shadcn; reemplazar `vite.config.ts` para **proxificar la API** en desarrollo; crear `src/api.ts` (cliente de la API), `lib/types.ts` (tipos equivalentes a los modelos de la base), `components/status-badge.tsx`, y páginas `pages/login.tsx`, `events.tsx`, tickets y `knowledge-base.tsx`; sustituir `App.tsx` (cabecera «Harbor and Pine support», botón de salir, navegación). Comprobar con `npm run build`.
3. **Prueba local:** tres terminales (API, poller, `npm run dev`); asegurarse de que el servidor **no** esté ejecutando también (si lo está, `docker compose down`) o se procesará doble. Entrar con `admin` y la contraseña. Ver eventos de la base en vivo, el ticket y sus mensajes, y probar editar una entrada de la base de conocimiento (por ejemplo, la firma): debe actualizarse en la base. Si algo no responde, reiniciar la API.
4. **Docker:** actualizar el `Dockerfile` para instalar Node, construir el panel y servirlo; `git push`; en el servidor `git pull` y `docker compose up -d --build`; comprobar con `docker ps`.
5. **Acceso al panel de producción** por túnel SSH (no por Internet pública): `ssh -L 8080:localhost:8080 deploy@<IP>`; con ese terminal abierto, abrir `http://localhost:8080` e iniciar sesión. Muy seguro; se puede dar al cliente un único comando. Exponerlo públicamente requiere dominio y Caddy (HTTPS).
6. **Prueba final de extremo a extremo:** enviar un correo y ver respuesta y registros.
7. **Arquitectura real (nota del autor):** en producción suele haber servidor propio para el backend y otro para el frontend, y para casos serios un entorno de pruebas (staging) para cada uno: cuatro servidores y el coste multiplicado. Aquí, uno solo por simplicidad.

## 12. Siguientes pasos [3:05:19–3:10:00]
- Embellecer el panel con un solo prompt a un agente de código potente («hazlo un panel de soporte completo y bonito»).
- Dominio propio + **Caddy** para HTTPS; autenticación más fuerte (inicio de sesión con Google o Microsoft, o al menos doble factor).
- Prueba y error con la bandeja real: afinar la base de conocimiento, cómo busca el agente y el flujo; ramificar con agentes dedicados por tipo de caso (un modelo como Sonnet suele bastar para la mayoría).
- Monitoreo y registro, sistema de tickets real (cambiar el conector), RAG si la base crece.
- Venta del proyecto a empresas con soporte manual (idea comercial del autor). La promoción de sus programas se omite.
