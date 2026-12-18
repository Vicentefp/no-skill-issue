---
name: app-web-ia-firebase-stripe
description: "Lleva una idea de aplicación web con valor basado en IA hasta estar en línea y cobrando: valor y pantallas en un constructor de IA, paso a un editor local con GitHub, esquema de datos, registro de usuarios con Firebase, base de datos, funciones en la nube, cobro con Stripe y salida en vivo, según el curso «How to build a real app with AI in 6 hours». La skill ejecuta el trabajo (código, pruebas, scripts) y se detiene solo para lo que debe hacer el usuario: cuentas, claves, facturación y tarjeta. Úsala cuando el usuario diga «hazme una app con IA y suscripciones», «quiero lanzar un SaaS», «conecta Firebase y Stripe», «arma el registro y la base de datos», «cómo fijo precios por créditos», «prepara mi app para producción» o «vibe coding de una app completa»."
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

## Antes de empezar
Pide solo lo que falte: la idea y el valor que la gente pagaría, sistema operativo, si ya existe código (del constructor o propio), proveedor de modelos, y si habrá equipos o solo usuarios individuales (cambia el diseño de rutas). Decide mercado y precio con el usuario.

## Fases y comprobaciones
| Fase | Resultado | Cómo se verifica | Detalle |
|---|---|---|---|
| 0–1. Stack y valor | Producto funcionando con datos de ejemplo | Flujo principal (subir → pedir a la IA → exportar) funciona | `detalle-1` |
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
