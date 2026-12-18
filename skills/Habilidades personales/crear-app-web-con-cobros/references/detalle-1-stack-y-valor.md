# Fases 0–1: elegir el stack y construir el valor del producto

Citas: minuto del video (formato h:mm:ss; capítulos 2 y 3, episodios 1 y 2). El ejemplo del curso es «Thumbo», un editor de miniaturas de YouTube con IA; se generaliza a cualquier aplicación web con valor basado en IA.

## 0. Qué se construye y premisa del método [0:00–4:00]
- Meta: una aplicación web real, desplegada en una dirección segura, con usuarios, base de datos, funciones en la nube y cobro, construida con peticiones en lenguaje natural a un asistente de IA.
- Premisa del autor: el cuello de botella dejó de ser escribir código; hace falta **conocer el vocabulario y los fundamentos** (qué es una base de datos, una función, control de versiones) para pedir lo correcto y detectar cuándo el asistente se equivoca. Por eso el curso mezcla «vibe coding» con conocimiento de ingeniería.
- Orden de episodios: stack → valor y pantallas → registro de usuarios → base de datos → funciones → cobro → salida en vivo. Se entregan guías aparte para GitHub.
- Los términos «app», «sitio web» y «software» se usan como equivalentes.

## 1. Stack (episodio 1) [4:00–22:00]
**Analogía:** el stack son los materiales para construir una casa.
- **Quién construye:** Google AI Studio (constructor en la nube) y Cursor (editor local con IA). *Por qué los dos:* en el constructor se hace el valor y las pantallas; en el editor se descarga el código y se integran registro, base de datos, funciones y pagos.
- **GitHub = «seguro» del proyecto (control de versiones):** v1, v2…; si una versión rompe todo, se vuelve a la anterior. Es obligatorio. El autor recomienda ver un tutorial largo previo de GitHub, incluido **configurar una llave SSH** («tu Google Drive para código»); no se repite en el curso.
- **Parte visible (front end):** lo que ve el usuario (interfaz). **React + TypeScript** (código abierto, probado por una comunidad grande).
- **Parte oculta (back end):** lo que ocurre en la nube. El curso empieza hablando de **Python** (nativo para integrar IA) y más adelante **cambia a TypeScript también en el back end**; el autor explica que, al usar solo un proveedor de modelos por API, conviene tener un único lenguaje en todo el proyecto (más simple para principiantes). Si el producto fuera un videojuego o un proceso pesado de IA propio, el stack sería otro.
- **Servicios de Google:** Firebase (registro, alojamiento, almacenamiento de datos) y Google Cloud (GCP). Todo lo de Firebase se podría hacer en GCP, pero Firebase es más fácil; GCP se usa para administración (permisos IAM, seguridad, arquitectura). Se eligen por integrarse con el constructor.
- **Código abierto:** código gratis, sin condiciones (por ejemplo bibliotecas de React). Es normal en software y puede tener valor enorme.
- **Costes:** pago por uso; el software tiene márgenes muy altos (~90 % no es raro). El coste real se explica en las fases de cobro.
- **Cobro:** Stripe (el curso lo usa), PayPal o Lemon Squeezy como alternativas fuera de EE. UU. (el autor duda de su estado actual). Comisión típica de Stripe: **2,9 % + 30 centavos** por transacción (golpea los precios muy bajos). Alternativa: anuncios con opción de pagar para quitarlos.
- **Aclaración:** el valor del producto puede usar muchas APIs de Google (YouTube, etc.).

## 2. Construir el valor en el constructor (episodio 2) [24:09–58:40]
**Idea:** el valor del producto es lo que la gente paga. Hazlo primero, bien, con datos de ejemplo.
1. **Primer prompt:** describe el producto, el formato de salida (en el ejemplo, miniaturas 16:9 para YouTube), la interacción (chat de ida y vuelta: «quita el fondo», «ponme en el espacio») y la API de IA (ejemplo: modelo de imágenes y un modelo de chat de Google). No hace falta gramática perfecta: la IA entiende el contexto.
2. **Qué es una página de aterrizaje y sus partes:** sección superior visible sin desplazarse (*above the fold*), contenido principal, preguntas frecuentes y pie. La sección superior importa para (a) lo que Google rastrea para SEO y (b) bajar la tasa de rebote. Pie con términos de servicio, política de privacidad y cookies (si estás en la UE se exige banner de cookies; no es asesoría legal).
3. **Reglas de trabajo con el constructor:**
   - Para todo lo que requiera datos reales (correo del usuario, etc.), **pide «usa datos de ejemplo/marcadores»**. Después se sustituyen en el editor; así todo queda listo para enchufar.
   - Prueba mientras construyes (vista previa en la nube); revisa móvil y tablet (los dispositivos se previsualizan).
   - Empieza una conversación nueva cuando el chat se complique: reiniciar evita bucles; a veces un chat largo da mejor código por tener más contexto, a veces peor.
   - Usa las **sugerencias** del constructor (construir, sugerir, construir).
4. **Funciones del ejemplo (iteradas con prompts cortos):** subir una miniatura arrastrando, chat a la derecha incluso sin imagen, deshacer y rehacer, guardar y exportar, **nombre de archivo = usuario-thumbnail-número aleatorio** (el número evita pedir «reemplazar» cuando se descargan muchos; en el futuro será un contador desde la base de datos), historial llamado «Proyectos» con fecha y nombres editables (almacenado en el navegador), proyecto nuevo, miniatura del proyecto = último resultado, bordes redondeados, imagen siempre 16:9, anchura máxima de la ventana (≈ 12 000 px para evitar espacio muerto en pantallas grandes) y diseño que se apila en móvil.
5. **Concepto de componente:** cada pieza (cargador de imagen, chat, proyectos) es una pieza reutilizable del puzzle.
6. **Depuración sin leer código:** clic derecho → Inspeccionar → **Consola**, copiar todo el error y pegarlo en el chat. Si el asistente no logra arreglarlo con una descripción, pega el error de la consola.
7. **Anotar la pantalla:** la herramienta de anotación permite dibujar en la vista previa («quita estas barras negras», «aquí no se borra la miniatura») y añadirlo al chat.
8. **Mega prompt:** una lista grande de cambios a la vez («tema oscuro estilo producto Apple, barra superior con logo y marca a la izquierda, avatar a la derecha con menú a ajustes…»).
9. **Guardar y descargar el código** antes de cambios grandes.

## 3. Límites del constructor (anotados por el autor, pueden cambiar) [54:40–57:40]
- No maneja bien **variables de entorno/secretos** de APIs (las oculta o falla).
- No integra bien **otras APIs** (ejemplo: Mailchimp).
- **Sin control de versiones útil** (la integración con GitHub no funcionaba entonces).
- **Varias páginas** con rutas: rompe el entorno (al añadir una landing y navegar a `/studio` aparecieron errores). Se resuelve en el editor local.
- Mensaje clave: si te falla, probablemente es la plataforma, no tú. Lo más fuerte del constructor es el **valor** (la parte con la IA); el resto lo harás en el editor.
- Recomendación: dedica el máximo tiempo a mejorar el valor en esta fase; luego «ya es un pastel y solo añades glaseado».

## Pausas obligatorias (cuentas y claves)
Cuenta de Google y constructor, claves de API, cualquier pago. La skill no las crea ni las escribe.
