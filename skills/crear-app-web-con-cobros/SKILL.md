---
name: crear-app-web-con-cobros
description: "Lleva una idea de aplicación web (con IA o sin ella) hasta estar en línea y cobrando suscripciones: primero el producto con datos de ejemplo, luego registro de usuarios, base de datos, funciones en el servidor, pagos con tarjeta y lanzamiento. Sirve para cualquier app web con planes o créditos, no solo la del curso. Hace el trabajo técnico por ti y se detiene solo para lo que debes hacer tú: crear cuentas, poner claves, activar la facturación y pagar con tu tarjeta. Úsala cuando el usuario diga «hazme una app con IA y suscripciones», «quiero lanzar mi propio SaaS», «cómo cobro con Stripe», «arma el registro y la base de datos», «cómo fijo precios por créditos», «prepara mi app para producción» o «no sé programar pero quiero una app», aunque no mencione el curso."
---

# App web con IA, Firebase y Stripe (de punta a punta)

Método del curso de Corbin Brown (ver `references/fuentes.md`). Resultado: una aplicación web con interfaz, registro de usuarios, datos, funciones en la nube y cobro, probada en emuladores locales y lista para producción. Ejemplo del curso: un editor de miniaturas con IA con créditos y planes; se generaliza a cualquier producto web con IA.

## Cómo trabaja esta skill
**Ejecuta ella:** escribir y reorganizar código, crear el esquema, scripts de ejecución, funciones y webhook, pruebas con emuladores y datos de prueba, ramas y commits locales.

**Se detiene y pide al usuario (nunca lo hace sola):**
- Crear cuentas (Google, Firebase, Stripe, GitHub, proveedor de modelos) y aceptar términos.
- Escribir contraseñas, claves de API, secretos de Stripe o del webhook, tarjetas. Indica el archivo y la variable; el usuario pega el valor. No repitas secretos en el chat y asegúrate de que estén en `.gitignore`.
- Activar el plan de pago de la nube (Blaze) y enlazar facturación; comprar con una tarjeta real para la prueba final.
- Desplegar a producción, abrir dominios o enviar correos reales: pide un «sí» explícito.
- Asesoría legal (términos, privacidad, cookies): recomendar a un profesional; no es asesoría legal.

**Alcance.** El ejemplo del curso es un editor de imágenes con IA, pero las fases valen para cualquier app web con cuentas de usuario y cobros: la parte de IA es opcional y el «flujo central» es el de tu producto. Firebase y Stripe son las herramientas que elige el curso. `[complemento, no está en el curso]` Si el usuario prefiere otro servidor, base de datos o proveedor de pagos, conserva las fases y sus comprobaciones y cambia solo la herramienta; consulta la documentación vigente de la que elija y avisa de lo que el curso no cubre.

## Antes de empezar
Pide solo lo que falte: la idea y el valor que la gente pagaría, sistema operativo, si ya existe código (del constructor o propio), proveedor de modelos, y si habrá equipos o solo usuarios individuales (cambia el diseño de rutas). Decide mercado y precio con el usuario.

## Fases y comprobaciones
| Fase | Resultado | Cómo se verifica | Detalle |
|---|---|---|---|
| 0–1. Stack y valor | Producto funcionando con datos de ejemplo | El flujo central de tu producto funciona (en el curso: subir → pedir a la IA → exportar) | `detalle-1` |
| 2. Pantallas y paso al editor | App local, repo privado, rama de trabajo | La app corre en local igual que en el constructor | `detalle-2` |
| 3. Arquitectura del front | Carpetas, rutas, páginas de login y ajustes, SEO | Rutas `/`, `/studio`, `/login`, `/settings` y 404 | `detalle-2` |
| 4. Preparar el back end | Esquema `.md`, limpieza, backlog | Cada dato variable aparece en el esquema | `detalle-3` |
| 5. Registro de usuarios | Auth y perfil inicial con emuladores | Usuario creado con `users/{uid}` y estudio único | `detalle-3` |
| 6. Base de datos | Firestore y Storage con rutas y reglas | Subida guarda archivo y URL; sin permisos indebidos | `detalle-3` |
| 7. Funciones | CRUD y funciones de IA con límites | Logs correctos; timeout y errores en interfaz | `detalle-4` |
| 8. Cobro | Productos, checkout y webhook | Compra de prueba con la tarjeta de prueba y renovación simulada | `detalle-4` |
| 9. Salida en vivo | Claves live, mantenimiento, prueba real | Compra real propia y página de mantenimiento | `detalle-4` |

Lee el detalle de cada fase cuando llegues a ella.

## Principios (el porqué)
- **Valor primero, datos de ejemplo:** se acelera el front y se conecta después.
- **El back end es la fuente de verdad:** el front no muestra datos que no existan en él; la caché local solo optimiza.
- **Fundamentos para pedir bien:** conoce vocabulario (esquema, ruta, función, webhook) y pide con esos términos.
- **Puntos de guardado:** ramas y commits antes de cada paso grande; un agente por página; revisa cada cambio.
- **Datos variables ⇒ un dato en el esquema;** chats como documentos, no matrices.
- **Seguridad en capas:** UID en toda ruta, reglas de Firestore y Storage, secretos solo en `.env`, desactivar (no borrar) cuentas eliminadas.
- **Control de costes:** debounce, límites por plan, timeouts cortos, memoria ajustada, funciones programadas con frecuencia baja.
- **No pegues parches:** si el asistente entra en bucle, pasa al back end o reinicia el chat con más contexto.

## Errores a evitar
- Subir `.env`, claves o secretos a GitHub.
- Dejar compatibilidad hacia atrás, código muerto o heredado antes de la v1.
- Funciones programadas cada pocos minutos.
- Mezclar front y lógica de IA en el cliente.
- Dos agentes editando la misma página.
- Lanzar sin probar renovaciones, fallos de pago y cancelación.
- Confiar en cifras, precios y planes del curso sin verificarlos con la documentación vigente.

## Verificación antes de entregar
- [ ] Cada fase pasó su comprobación y quedó anotada.
- [ ] Ningún secreto en el repositorio ni en el chat.
- [ ] Esquema de datos al día y reglas de seguridad probadas.
- [ ] Eventos del webhook probados con la CLI de Stripe y la tarjeta de prueba.
- [ ] Los casos de error tienen estado de interfaz (timeout, archivo grande, sin saldo, pago fallido).
- [ ] Se explicó qué falta antes de producción (claves live, dominio, términos legales, mantenimiento).

## Formato de salida
Estado por fase (hecho / pendiente del usuario / bloqueado) → resultados de las comprobaciones → lo que el usuario debe hacer a continuación → riesgos conocidos.

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia y matriz de cobertura por capítulo.
- `references/detalle-1-stack-y-valor.md` · `detalle-2-ui-y-migracion.md` · `detalle-3-backend-y-datos.md` · `detalle-4-funciones-cobro-lanzamiento.md`.

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y pregunta al usuario cuál seguir; no elijas por tu cuenta.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill (ver «Ampliar esta skill con información nueva»).
