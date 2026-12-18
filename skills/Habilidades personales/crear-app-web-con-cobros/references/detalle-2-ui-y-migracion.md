# Fases 2–3: pantallas, paso al editor propio, GitHub y arquitectura del front end

Citas: minuto del video (capítulos 4 y 5, episodios 3 y 4).

## 1. Pantallas y extras de valor (episodio 3) [58:40–1:41:00]
- Consejo previo: copia cada petición antes de enviarla; si el constructor falla, abre otro chat y repite. Los detalles pequeños (por ejemplo, un nombre mal escrito) se corrigen después en el editor, no vale una petición.
- **Extras de producto probados:** análisis de la imagen con visión y sugerencias contextuales (volver a analizar); modo **«Preguntar»** (chat de consejos afinado para el nicho) además del modo **«Editar»**; repetir una petición; edición por **región** (hacer clic en la cara o el monitor); quitar fondo; exportar PNG o JPEG; plantillas precargadas (estilos) con un clic; **carpetas** para organizar proyectos (arrastrar y soltar tarjetas); botón de **«compartir feedback»** (tipo de usuario, categoría de petición, texto), pensado para que el usuario te diga qué construir después y para analizarlo con un script. Mientras la IA trabaja: pantalla de carga con una animación o un juego.
- **Por qué importa la organización:** carpetas y proyectos enganchan al usuario al sistema y aportan valor con poco trabajo.

## 2. Pasar al editor propio [1:07:34–1:21:30]
1. En el constructor: **Descargar app** (zip); descomprime en una carpeta del equipo (por ejemplo, Documentos) y ábrela como proyecto en Cursor u otro editor.
2. **Clave de API:** en el constructor, «Obtener clave de API» → «Crear clave», asociar a un proyecto de Google Cloud; copiar la clave a `.env.local` (empieza con «AI…»). El autor sugiere nombrar la clave «burner» y usar una de producción después.
3. **Ejecutar:** pedir al agente «ejecuta la app». Se instalan las dependencias (React, etc.). `package.json` → `scripts` contiene el comando `npm run dev` (compilador Vite). Si la vista previa falla: captura de pantalla del error al chat; añade la herramienta de navegador y la de consola del navegador del editor y pide **«no pares de programar hasta que funcione»**; la herramienta de navegador le permite ver la interfaz y autocorregirse.
4. **Archivos ocultos:** el editor puede ignorar `.env` (archivo de ignorados); pide al agente que permita leerlo.
5. **Error 429 de cuota (ejemplo):** la clave necesita **facturación**: «Configurar facturación» → enlazar cuenta de facturación al proyecto. Prueba cada función (chat, edición, visión) hasta que todo funcione igual que en el constructor.
6. **Cambiar de modelo si se atasca:** si un modelo se bloquea, abre un chat nuevo, elige otro y di «continúa la tarea».

## 4. GitHub y ramas (episodio 3 final) [1:18:28–1:23:41]
- Crear repositorio (**privado** si es un proyecto de negocio; público solo si es código abierto). Prompt: «conecta este repo por SSH, rama `main`, primer commit con tal mensaje». Si Git no está, el agente lo instala; si no sube, pídele «súbelo» (a veces pide autorización).
- **Rama de trabajo:** «crea una rama llamada `front end`» → ya hay punto de retorno (si todo se rompe, vuelves a `main`). La barra inferior muestra la rama.
- **Pull request (PR):** capturas de pantalla en el PR para recordar cómo se veía (útil meses después).

## 5. Arquitectura del front end [1:22:00–1:40:20]
- **Reorganizar** (prompt): «mira mi carpeta de componentes y reorganiza para escalabilidad con carpetas; crea una carpeta de páginas». Resultado: `pages/` (landing, studio, login, signup…), `components/`, rutas en `App.tsx` (`/` landing, `/studio` editor, `/login`, `/signup`, `/settings`); los botones de llamada a la acción llevan a `/studio`. Es una tarea larga (5–10 min): normal.
- **Errores en consola:** pueden aparecer avisos (403, etc.); aparecen incluso en sitios grandes; solo importa si rompen la app.
- **Marca:** usar «lee todo el repositorio y reemplaza X por Y en toda la aplicación» (la ventana de contexto grande lo permite).
- **`index.html` y SEO:** pide cambiar título y metadescripción para que coincidan con el producto («el mejor editor de miniaturas con IA para YouTube»); eso es lo que ven Google y los chatbots.
- **Landing:** sección superior + demo de 20–30 s grabada (no hace falta ser profesional), mejora conversión; enlaces relevantes. Mejor texto: pide al asistente que lea el repo y escriba un copy más específico.
- **Registro/Inicio de sesión (diseño):** captura de pantalla de una página que te guste → «hazla igual» (la IA reproduce incluso el logo de Google); luego sustituye la marca. Comportamiento: el botón de Google lleva a `/studio` con datos de ejemplo por ahora; `/login` y `/signup`; el código de Google es el mismo para ambos.
- **Ajustes:** captura del boceto (pizarra) + captura de dónde se hace clic en el avatar → «lleva a `/settings`, hazla profesional según mi repo y añade funciones que veas necesarias». El agente fue más allá (marca, preferencias de exportación, análisis activado/desactivado).
- **Modelos y tareas largas:** cuando un asistente se queda dando vueltas 10 minutos, cambia de modelo; el autor menciona modelos concretos de su momento (cámbialos por los vigentes).

## 6. Episodio 4: ideas extra de ingeniería [1:41:08–2:40:03]
- **Contexto de tiempo:** una página de ajustes que un equipo de junior tardaba 2–3 semanas (sprints de dos semanas con gestor de tareas) se hizo en ~30 minutos. La habilidad que queda es **saber qué tarea pedir a continuación** (el «ingeniero sénior que distribuye trabajo»); el autor dice que esto se aprende construyendo. *(Cifras y plazos: del autor.)*
- **Construye el front end completo desde el principio** (no un MVP mínimo): evita migrar usuarios heredados (*legacy*). Ejemplo de decisión de arquitectura: si el producto podrá tener **equipos o espacios de trabajo** (invitar asientos), diseña desde el inicio las rutas de datos con un identificador de espacio, aunque hoy solo haya usuarios individuales. Migrar luego rompe front, back y requiere un script.
- **Iconos:** pide bibliotecas de iconos de código abierto y gratuitas (ejemplo: Lucide). **Reinicia el servidor de desarrollo** después de instalar paquetes (`Ctrl+C` y `npm run dev`).
- **Precios (adelanto):** entiende tu coste unitario por acción; hay un capítulo propio.
- **Marcadores y datos de ejemplo:** pide siempre que, si falta una imagen o texto, use marcadores; luego añade tus imágenes a `assets/images` y dile qué imagen va en cada marco.
- **Componentes temporales:** el código no tiene que entrar en el producto final: puedes crear un componente solo para elegir (por ejemplo cinco variantes de un disfraz) y borrarlo; lo mismo con paletas de color («dame cinco paletas», «prueba la tema 3», «si no te gusta, revierte»).
- **Refactorizar:** si un archivo (p. ej. la landing) tiene ~900 líneas, pide al agente «refactoriza en componentes con una carpeta `components`»; con un modelo potente tarda 15–20 minutos. Ventajas: ediciones más rápidas y menos errores, componentes reutilizables (el pie en cinco páginas), y puedes decir «añade el componente X a la página de precios». Si no sabes qué archivo es un trozo de interfaz, captúralo y pregunta.
- **Términos, privacidad y cookies:** son obligatorios; el autor invirtió en un abogado para otra empresa. **No es asesoría legal**; consulta a un profesional. Añade consentimientos en ajustes («¿consientes que analicemos tus peticiones para mejorar el modelo?»); la privacidad de datos es seria sobre todo en Europa.
- **Ajustes copiados de otra interfaz:** capturas de cada pestaña de una app que te guste (nueve imágenes) → «cópialo exacto»; luego elimina lo que no sirva. La interfaz de «mejora de plan» se hizo igual.
- **Ruta 404:** pide «para cualquier página que no exista, ve a una página 404».
- **Varios agentes en paralelo (flujo del autor):**
  - Regla para principiantes: **no ejecutes dos agentes en la misma página**; cada agente, una tarea o página distinta (login, página principal, ajustes…).
  - Mientras corren, lanza más tareas que ya sabes que necesitas. Se revisan y se aceptan o se deshacen («Undo all»).
  - Si el agente dice que hizo algo y no se ve, pregunta con captura: a veces creó el recurso pero no lo conectó a la pantalla.
- **Tarea enorme:** primero modo preguntar: «lee todo el repo y entiéndelo»; después modo agente con el cambio grande. Ventana de contexto: es lo que cabe del repo (ejemplo del autor: 272 mil en su modelo).
- **Pide «revisa si todo el repo es escalable»** y conversa sobre qué significa para tu app.
- **Productos de IA:** cuando decidas qué construir, prioriza funciones, no los pequeños defectos del modelo (los modelos mejoran y se abaratan); cambiar de modelo puede mejorar el producto con una línea.
- **PR grande:** al terminar, fusiona (*merge*) con `main`, borra la rama y haz `git checkout main` / `git pull origin main`; si hay cambios locales sin fusionar, descártalos (restablecimiento).
