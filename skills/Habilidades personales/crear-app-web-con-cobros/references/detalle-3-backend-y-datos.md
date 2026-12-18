# Fases 4–6: preparar el back end, registro de usuarios y base de datos

Citas: minuto del video (capítulos 6, 7 y 8; episodios 5, 6 y 7).

## 1. Preparar el back end (episodio 5) [2:40:03–3:20:56]

**El back end manda.** Sin back end, el asistente trabaja dentro del límite del front end y «arregla» errores con parches que luego dan más errores. Si ves un error que reaparece o aparecen dos nuevos al arreglar uno, es hora de pasar al back end: ponerle un yeso, no una curita.

**Orden de carga de datos (para que la interfaz no parezca rota):** primero `localStorage` (texto simple; milisegundos), luego `IndexedDB` (archivos grandes como imágenes), y por último el back end como **fuente de verdad**. Pega en el chat: «¿qué diferencia hay entre localStorage e IndexedDB?». Se ven en el navegador: Inspeccionar → Aplicación → Almacenamiento.
- Si hay una «infestación de errores» y aún no está en producción: **elimina toda la lógica de caché local de esa página, hazla funcionar directo con el back end y después añade la caché**. El autor dice que lo hizo con varios componentes.
- La interfaz **nunca** debe mostrar datos que no existan en el back end (ejemplo: saldo de «hay bells»).

**Cableado (esquema de datos).**
1. Crea una carpeta `docs/` y dentro `architecture/` con un archivo `.md` (Markdown; es referencia para el desarrollador y la IA, no código de producción). Para verlo bonito: `Cmd+Shift+V` (macOS).
2. Prompt (en modo preguntar o plan, con un modelo potente): «Mi back end es Firebase y GCP. Crea el esquema completo de Firestore para todos los datos de mi plataforma y guárdalo en docs/architecture como .md. Todo debe ir bajo la ruta `users/{UID}` (importante). Hazme preguntas antes.» Pide también rutas de **Storage**.
3. Reglas de diseño:
   - Raíz global `users` → documento por usuario con **UID** único (lo genera Firebase al crear el usuario; nadie repite UID).
   - **Todo lo que pueda cambiar en tu plataforma necesita un dato**: cada preferencia, rol, nombre de proyecto, carpeta movida, plan, uso de almacenamiento… Los textos fijos (títulos) no.
   - Tras `UID` la estructura es igual para todos los usuarios (`settings/preferences`, `billing`, `achievements`…).
   - Firestore: texto y metadatos (incluidas las URLs de archivos); Storage: archivos grandes (miniaturas, PDF, videos).
   - Datos analíticos propios (por ejemplo, cuántas veces usa cada modo) en un documento global `analytics`; sirven para decisiones de producto.
4. **Revisa con «bisturí»:** abre la app y el esquema lado a lado, camina por cada pantalla y comprueba que cada dato variable existe en el esquema y que no hay datos irrelevantes (ejemplo: un «logo de marca» que no se usa). Muestra «agency plan» en pantalla pero guarda `agency` (formato interno vs. presentación).
5. El asistente te dará ~90 %; corrige el resto.

**Limpieza antes del back end** (modelo fuerte y **por carpetas/subcarpetas**, no el repo entero):
- **Registros (logs) granulares:** archivo de configuración con banderas de depuración por componente (booleanos activados/desactivados) para que, al depurar el chat, solo veas los logs del chat. Un solo interruptor global es insuficiente: pídelo *por componente*.
- **Código muerto:** nunca usado; empeora las respuestas de la IA por contexto inútil. Prompt: «busca código muerto en `@carpeta` y dame un plan; luego elimínalo».
- **Código heredado (*legacy*):** tuvo uso en una versión anterior. Antes de la v1 en línea, bórralo (ejemplo: la función de espacios de trabajo, que se retiró de la v1 aunque se dejó la ruta de datos).
- **Compatibilidad hacia atrás:** el asistente a menudo la añade sin pedirla; si no hay usuarios en producción, **elimínala**.
- **Archivo de funciones pendientes (`feature.md`)** (backlog): captura del formato del curso → «crea una hoja de ruta de funciones en docs/». Campos: estado (construida/planeada), estimación (el autor se ríe: la IA subestima la rapidez), por qué no está en la v1, estado actual, funciones, pasos de integración, dependencias, notas. Agrupa por plazo: **ahora (<1 mes), 1–3 meses, 3–6, 6+**. Ejemplo: cambiar la emoción de una cara. Recomendación: v1 sin funciones que no sean esenciales (por ejemplo, sin espacios de trabajo ni logros).

## 2. Registro de usuarios (episodio 6) [3:20:56–4:04:09]
Meta local: iniciar sesión, crear el perfil inicial y entrar a una pantalla única del usuario, sobre emuladores locales.

1. **Proyecto de Firebase (el usuario lo hace):** nombre claro con sufijo de entorno (ej. `thumbo-prod`; luego `-qa` si hace falta). Analítica de Google (nuevo). Opcional: programa de créditos para startups de IA de Google. Plan de alojamiento: web app (no iOS/Android en la v1); registro de la app → copiar el **SDK de Firebase** (variables sensibles) y guardarlo; no lo compartas.
2. **Entorno local:** la skill instala la CLI de Firebase; el agente crea `firebase.json`, `.firebaserc`, un archivo de configuración en `services/` y pide variables en `.env.local` (el usuario pega los valores). Verifica en `.firebaserc` el ID de proyecto por defecto.
3. **Flujo diario de Firebase (apúntalo):** `firebase logout` → `firebase login` (rechazar Gemini en CLI, aceptar recopilación si quieres; elegir la cuenta del proyecto) → `firebase use <id>` (con varios proyectos; `firebase projects:list`). Hace falta cada día de trabajo.
4. **Checkpoints:** `git add`, `git commit -m "firebase installed"`, `git push origin <rama>`; rama de trabajo `auth`.
5. **Consola de Firebase:** *Authentication* (Google activado con nombre público y correo de soporte; **correo por enlace sin contraseña**: así obliga a un correo real y evita cuentas fantasma), *Firestore* (edición estándar, ID `default`, ubicación NAM5, modo producción), *Functions* (requiere **plan Blaze**: pago por uso sin cuota fija; enlazar facturación).
6. **Inicialización local:** `firebase init` → seleccionar Firestore (reglas e índices, aceptar nombres por defecto), luego Functions: **TypeScript**, ESLint sí, instalar dependencias sí (obligatorio). Se crea `functions/`. Lo hace el usuario para evitar errores en la primera vez.
7. **Prompt grande (modelo con buen razonamiento):** «Tengo Firestore, Functions (TypeScript, Node.js) y Auth. Actualiza mis archivos para iniciar sesión con Google y correo; lee mi esquema en docs/architecture; escribe una **función `onCreate` de segunda generación** que cree los datos iniciales; prepara los emuladores locales; si no hay sesión, no se puede entrar al studio; **mantén mi diseño de login actual**; hazme preguntas y plan.» Respuestas: usar puertos estándar, redirigir a login desde rutas protegidas, destino del enlace de correo = el estudio único del usuario, incluir un **estudio por defecto con ID único** (documento con ID automático: sirve para compartir estudios entre usuarios en el futuro).
8. **Emuladores:** `npm run dev` (front, puerto 3000) y los emuladores de Firebase (interfaz en 4000; autenticación, Firestore, funciones, almacenamiento, hosting). En local los datos arrancan vacíos.
9. **Prueba:** iniciar sesión con «autogenerar usuario» del emulador. Revisa que se creó el usuario, que Firestore tiene `users/{uid}` y qué datos se guardaron; en la primera ejecución se guardaron solo tres campos, lejos del esquema.
10. **Simplifica la creación inicial:** cargar todo el esquema de golpe dio código flojo. En la versión final de `onUserCreate` se inicializan solo **correo y ID de estudio único** (con `.doc()` para el ID automático y pantalla de carga «cargando tu estudio»), y se van añadiendo campos poco a poco al conectar cada función. Usa el archivo de esquema como referencia.
11. **Depuración:** pide «añade muchos logs»; usa los logs del emulador (pestaña Logs de 4000) **y** la consola del navegador. Dale al asistente ambos.
12. **Reglas de Firestore:** si ves errores de «permiso/privacidad», las reglas por defecto bloquean tu ruta; pide al asistente actualizarlas para que `onCreate` funcione (se afinarán más adelante).
13. Arreglos de pantalla de inicio: si el usuario ya tiene sesión, `/login` y `/signup` redirigen al estudio; al probar en el navegador del editor puede verse tema oscuro y fallar el popup de Google (usa inicio con **redirección** o abre Chrome).

## 3. Base de datos (episodio 7) [4:04:09–4:37:17]
- **Todo en TypeScript:** el autor cambia el plan (Python → TypeScript en back) por simplicidad. Móvil (Flutter o React Native) queda para otra serie.
- **Cómo ver los datos:** inicia el front (`npm run dev`) y los emuladores; abre Firestore y Storage en 4000. Rutas: `users/{uid}/studios/{studioId}/projects/{projectId}`; en Storage la misma ruta con la imagen real; **Firestore guarda la URL** del archivo en `versions/v0`.
- **Limpiar datos de emulador:** botones «Eliminar todos los archivos» (Storage), «Borrar todos los datos» (Firestore), «Eliminar todos los usuarios» (Auth); o reiniciar emuladores.
- **Seguridad básica:** nadie puede ver los datos de otro porque necesita su UID; además hay reglas de seguridad. Reglas de Firestore **y** de Storage deben alinearse con tus rutas; si falta, `firebase init` y marca Storage; error típico «sin permiso».
- **Mensajes de chat = documentos, no matriz (array):** cada mensaje (usuario o bot) es un documento con sello de tiempo, tipo, rama y versión; permite chats infinitos; el coste es mínimo. **Array** solo para datos fijos y acotados (por ejemplo, información de facturación: monto, moneda, intento, método).
- **No dupliques datos** que ya están en otro lugar (en especial facturación).
- **Rutas locales con UID:** si guardas datos en `localStorage`/`IndexedDB`, incluye el UID en la ruta o, al iniciar otro usuario en el mismo navegador, verá los datos del anterior.
- **Datos «calientes» y «fríos»:** frío = miniaturas, historial (carga con caché, escucha `onSnapshot` de cambios); caliente = datos que siempre deben ser exactos (saldo, facturación, uso): siempre del back end, aunque cueste un poco más.
- **Antes de funciones:** la edición pide validar saldo y descontar en el servidor; evita saldos negativos.
- **Orden y disciplina:** rutas organizadas (billing, settings, account, editor, favorites, privacy); la IA tiende a tirar datos sin orden; hazlo bien. El back end es «francotirador»: un agente hiperfocalizado; el front end es «ametralladora».
- **Scripts útiles (en `package.json`):** `npm run kill` (libera puertos, reconstruye funciones del back end, relanza front y emuladores; soluciona «puertos ocupados» cuando el agente dejó oculto el emulador) y `npm run init` (función solo local que crea documentos globales de configuración, como `config/maintenance`, porque los datos del emulador arrancan vacíos).
- **Qué es un puerto y un nodo:** cada proceso (front, emuladores, Stripe local) es un «nodo»: código ejecutándose en tu equipo.
- **Limpieza de UI de sesión:** si el usuario ya inició sesión y va a login, redirige.
- **Migraciones:** el autor sufrió tres migraciones grandes en otro producto; cuida la base desde el inicio.
