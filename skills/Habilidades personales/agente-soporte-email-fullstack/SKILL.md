---
name: agente-soporte-email-fullstack
description: "Construye y despliega de punta a punta un agente de soporte por correo con IA: Gmail API con FastAPI, base en Supabase, clasificador y agente con Pydantic AI, guardarraíles, evals, servidor con Docker y panel React de administración, según el curso «AI engineering full stack» de Datalumina. La skill ejecuta el trabajo (código, pruebas, despliegue) y se detiene solo para lo que debe hacer el usuario: cuentas, claves, tarjeta y consentimientos. Úsala cuando el usuario diga «automatiza el soporte por email con IA», «construye un agente que responda correos», «hazme el proyecto del curso», «despliega esto en un VPS con Docker», «agrega evals a mi agente» o «panel para editar la base de conocimiento»."
---

# Agente de soporte por correo con IA (de punta a punta)

Método del curso «AI engineering full stack» (ver `references/fuentes.md`). Resultado: un sistema que lee correos, clasifica, responde con una base de conocimiento, escala a una persona cuando algo no es seguro, se mide con evals, corre en un servidor propio y tiene un panel de administración. Ejemplo del curso: una vendedora de Amazon ficticia; se generaliza a cualquier negocio con soporte manual.

## Cómo trabaja esta skill
**Ejecuta ella** (con permisos normales de archivos y terminal): crear el proyecto y el código, instalar dependencias, escribir migraciones, probar con scripts, repetir los evals, preparar Docker, desplegar por SSH y arrancar el panel. Va fase a fase y comprueba cada fase antes de pasar a la siguiente.

**Se detiene y pide al usuario** (nunca lo hace sola, aunque tenga el dato):
- Crear cuentas (Google, Supabase, proveedor de modelos, hosting) y aceptar términos o permisos, incluida la pantalla de consentimiento de Google.
- Escribir contraseñas, claves de API, tokens o datos de tarjeta; pagar el servidor o la verificación de Google Cloud.
- Pegar secretos en `.env`: indica el archivo y la variable; el usuario pone el valor. No repitas secretos en el chat.
- Enviar correos de prueba reales desde su Gmail, abrir el acceso del servidor a su IP, o cualquier acción en un servicio externo: pedir un «sí» explícito antes.
- Recomendar siempre una **cuenta de Gmail de prueba**, no el buzón real.

## Antes de empezar
Pregunta solo lo que falte: sistema operativo (Windows/macOS/Linux, cambia algunos comandos), si ya tiene Python 3.13, Node 22+, Git, uv y la CLI de Supabase, proveedor de modelos elegido, y si usará el negocio de ejemplo o el suyo (productos, tipos de problema, reglas de escalado). Si el usuario tiene ya un sistema de tickets, el conector de Gmail se cambiaría por el suyo (nota del curso).

## Fases y comprobaciones
| Fase | Resultado | Cómo se verifica | Detalle |
|---|---|---|---|
| 0–1. Base | Proyecto Python, config y FastAPI | `/health` devuelve `status: ok` | `detalle-1` |
| 2. Gmail API | Credenciales y refresh token | Valores en `.env`; script de token funcionó | `detalle-1` |
| 3. Cliente Gmail | Clase `Gmail` y script de comprobación | Llega el correo de respuesta de prueba | `detalle-1` |
| 4. Poller | Bucle que revisa el buzón | Los correos reciben la etiqueta de procesado | `detalle-2` |
| 5. Base de datos | Supabase con migraciones y `db.py` | Ticket con dos mensajes, eventos registrados | `detalle-2` |
| 6. Guardas y acuse | Respuesta automática sin bucles | Externo recibe acuse; propio se omite | `detalle-2` |
| 7. Base de conocimiento | Markdown por tema y carga | Filas en la tabla | `detalle-3` |
| 8. Canalización de IA | Esquemas, clasificador, agente, reglas, decisión | Pregunta de prueba responde; caso de riesgo escala | `detalle-3` |
| 9. Evals | Conjunto dorado y runner | 100 % sin sobreajustar; sin errores de conexión | `detalle-3` |
| 10. Servidor | VPS seguro con llave SSH y cortafuegos | Acceso solo con llave e IP | `detalle-4` |
| 11. Despliegue | Docker Compose, llave de despliegue, `.env` del servidor | `docker ps` muestra API y poller; correo real respondido | `detalle-4` |
| 12. Panel | API con autenticación y React | Login, ver eventos y editar la base | `detalle-4` |

Lee el archivo de detalle de cada fase cuando llegues a ella, no todos a la vez.

## Principios (el porqué)
- **Estructura antes que prompt:** salida estructurada con Pydantic, reglas de negocio en código y una decisión final determinista; así se puede rastrear y probar.
- **Guardarraíles físicos:** guardas anti-bucle, escalar con adjuntos o enojo o petición de reembolso, y nunca aceptar una respuesta que prometa acciones que el sistema no puede hacer.
- **Dividir en pasos y ramificar** en lugar de un solo modelo con todo el contexto; ante errores, ramificar antes que cambiar de modelo.
- **Salir en vivo por fases:** empezar con pocos casos y escalar el resto a personas.
- **Probar sin enviar:** un playground que ejecuta la canalización sin correo real.
- **Evals con reglas generales:** nunca meter ejemplos literales de los casos en el prompt.
- **Seguridad en capas:** llave SSH + IP, llave de despliegue de solo lectura, `.env` con permisos 600, restricción de IP en la base, panel por túnel SSH.

## Errores a evitar
- Subir `.env` o `credentials.json` a Git (están en `.gitignore`).
- Dejar el servidor y el poller local corriendo a la vez (se procesa doble).
- Ignorar que el token de Gmail en modo de prueba caduca a los 7 días.
- Copiar nombres de modelos del curso sin confirmar su vigencia.
- Publicar el panel en Internet sin dominio, HTTPS y autenticación mejor.
- Pegar la misma contraseña en varios sitios (el curso lo hizo solo para la demostración).

## Verificación antes de entregar
- [ ] Cada fase pasó su comprobación y se dejó constancia.
- [ ] Ningún secreto en el repositorio ni repetido en el chat.
- [ ] Evals al 100 % (dos ejecuciones) con reglas generales.
- [ ] El sistema escala correctamente casos de riesgo (adjuntos, enojo, reembolso, promesas).
- [ ] Servidor accesible solo con llave e IP autorizada; `docker ps` correcto.
- [ ] Se explicó qué falta para producción real (dominio, HTTPS, autenticación, renovación del token).

## Formato de salida
Estado por fase (hecho / pendiente del usuario / bloqueado) → resultados de cada comprobación → lo que el usuario debe hacer a continuación → riesgos conocidos.

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia y matriz de cobertura.
- `references/detalle-1-base-y-gmail.md` · `detalle-2-poller-base-guardas.md` · `detalle-3-ia-y-evals.md` · `detalle-4-servidor-despliegue-panel.md`.
