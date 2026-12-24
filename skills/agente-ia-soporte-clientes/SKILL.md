---
name: agente-ia-soporte-clientes
description: "Construye y publica un agente de IA que atiende consultas de clientes de un negocio: lee los mensajes (el curso lo muestra con correo de Gmail, y el mismo diseño sirve para otros canales), clasifica cada consulta, responde lo seguro y pasa a una persona lo dudoso, con base de datos, pruebas automáticas, servidor y panel de administración. Hace el trabajo técnico por ti y se detiene solo para lo que debes hacer tú: crear cuentas, poner claves, pagar el servidor y dar permisos. Úsala cuando el usuario diga «automatiza el soporte con IA», «quiero que la IA responda a mis clientes», «responde mis correos o mensajes automáticamente», «construye un agente de atención al cliente», «despliega esto en un servidor», «agrega pruebas a mi agente» o «panel para editar las respuestas»."
---

# Agente de soporte al cliente con IA (de punta a punta)

Método del curso «AI engineering full stack» (ver `references/fuentes.md`). Resultado: un sistema que lee correos, clasifica, responde con una base de conocimiento, escala a una persona cuando algo no es seguro, se mide con evals, corre en un servidor propio y tiene un panel de administración. Ejemplo del curso: una vendedora de Amazon ficticia; se generaliza a cualquier negocio con soporte manual.

## Cómo trabaja esta skill
**Ejecuta ella** (con permisos normales de archivos y terminal): crear el proyecto y el código, instalar dependencias, escribir migraciones, probar con scripts, repetir los evals, preparar Docker, desplegar por SSH y arrancar el panel. Va fase a fase y comprueba cada fase antes de pasar a la siguiente.

**Se detiene y pide al usuario** (nunca lo hace sola, aunque tenga el dato):
- Crear cuentas (Google, Supabase, proveedor de modelos, hosting) y aceptar términos o permisos, incluida la pantalla de consentimiento de Google.
- Escribir contraseñas, claves de API, tokens o datos de tarjeta; pagar el servidor o la verificación de Google Cloud.
- Pegar secretos en `.env`: indica el archivo y la variable; el usuario pone el valor. No repitas secretos en el chat.
- Enviar correos de prueba reales desde su Gmail, abrir el acceso del servidor a su IP, o cualquier acción en un servicio externo: pedir un «sí» explícito antes.
- Recomendar siempre una **cuenta de Gmail de prueba**, no el buzón real.

**Alcance y otros canales.** El curso construye el agente sobre correo de Gmail. Solo las fases 2 a 4 (acceso a Gmail, cliente y poller) dependen del canal; de la fase 5 en adelante (base de datos, guardas, base de conocimiento, canalización de IA, evals, servidor, panel) el diseño es el mismo. `[complemento, no está en el curso]` Para otro canal (chat web, formulario, mensajería, redes) cambia solo el conector de entrada y salida, mantén los tickets, las guardas anti-bucle, la escalada a persona y los evals, y repite la comprobación de esas fases con el canal nuevo. Verifica en la documentación vigente de cada canal sus permisos y límites antes de construir; no los inventes.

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

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y pregunta al usuario cuál seguir; no elijas por tu cuenta.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill (ver «Ampliar esta skill con información nueva»).
