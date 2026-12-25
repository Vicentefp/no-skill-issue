---
name: producir-clip-desde-brief
description: "Convierte un video largo en un clip vertical siguiendo un brief: revisa permiso y reglas, elige el momento, escribe el gancho, corta, pasa a 9:16, quema subtítulos y aplica una lista de control antes de publicar. Basada en videos, no validada. Úsala cuando digas «saca un clip de este podcast», «hazme un short de este video», «edita esto según el brief de la campaña», «busca los mejores momentos» o «revisa este clip antes de subirlo». No evalúa si la campaña paga bien, no graba contenido nuevo y no publica."
---

# Producir un clip desde un brief

> **Basado en videos, no validado.** El orden de trabajo viene de creadores que enseñan clipping. No garantiza vistas ni aprobación.

Entrega un archivo vertical, su texto de publicación y la lista de control completa. Publicar lo hace el usuario.

## Antes de empezar
- **Permiso.** Pide el brief o la autorización del dueño: qué material se puede usar, en qué redes, si se puede monetizar y cómo se atribuye. Poder descargar un video no es permiso. Sin permiso claro, entrega solo la propuesta de momentos y detente antes de cortar.
- **Reglas del brief.** Pásalas a una lista de «obligatorio» y «prohibido»: carpeta de origen, duración, música, textos exactos, etiquetas, aviso de publicidad, plazo sin borrar. Marca lo ambiguo como pregunta.
- **Material.** Video y subtítulos con tiempos (`.srt`). Si no hay, transcribe con la herramienta disponible; con videos en línea ayuda la skill `ver-video`, si está instalada.

## Proceso
1. **Lee todo antes de cortar.** Propón de 3 a 5 momentos con tiempo de inicio y fin, frase inicial, por qué interesa y qué contexto falta. Señales: una afirmación discutible, una cifra o pérdida concreta, un giro, algo gracioso, un consejo que se entiende solo.
2. **Elige uno.** Gana el que se entiende sin el resto y cumple el brief. Un corte no puede cambiar lo que la persona quiso decir; si la frase siguiente la matiza, inclúyela.
3. **Escribe el gancho.** Empieza en la frase fuerte y elimina la introducción. Propón 3 textos en pantalla que cuenten algo que el clip sí muestra. Si el brief trae textos aprobados, usa esos sin cambiarlos.
4. **Corrige los subtítulos** del tramo: nombres, cifras y negaciones primero, porque son los errores que cambian el sentido. Frases de hasta unas tres líneas en pantalla. Guarda la corrección en un archivo nuevo, sin tocar el original.
5. **Produce** con `scripts/hacer_clip.py` (necesita FFmpeg) o con el editor que use la persona:
   ```
   python scripts/hacer_clip.py largo.mp4 clip.mp4 --inicio 12:04 --fin 12:41 --srt largo.srt --titulo "Gancho elegido"
   ```
   `--titulo` muestra el gancho o la línea de contexto los primeros 4 segundos. `--encuadre recortar` llena la pantalla y `--x` mueve el recorte (0 izquierda, 1 derecha). Usa `--encuadre ajustar` cuando haya dos personas, una pantalla o un juego que no se pueda cortar. El `.srt` lleva los tiempos del video largo.
6. **Mira el resultado.** Revisa el primer segundo, la mitad y el final: cara dentro del cuadro, texto legible, nada tapado, final sin palabra cortada. Si no puedes escuchar el audio, dilo y pide que lo escuche la persona.
7. **Escribe el texto de publicación** y completa la lista de control.

## Decisiones
- El brief exige duración → manda el brief. Si no dice nada → 20 a 60 segundos, según la idea.
- El clip cita una idea que la persona rechaza → incluye el rechazo y ponlo entre comillas en los subtítulos; el gancho dura solo 4 segundos y no basta como aclaración.
- El momento depende de contexto anterior → agrega una línea en pantalla o elige otro.
- El brief autoriza el uso pero no habla de monetizar o atribuir → produce el borrador y deja la pregunta como pendiente antes de publicar.
- El brief prohíbe música → no agregues ninguna. Si la permite → solo música con licencia.
- Hay contenido pagado → incluye el aviso de publicidad exigido.
- Una herramienta con IA sugiere clips → trátalos como borradores.

## Lista de control antes de publicar
- [ ] Hay permiso y el material viene de la fuente autorizada.
- [ ] Se entiende sin ver el video largo y no cambia el sentido.
- [ ] La primera frase engancha y el clip cumple lo que promete.
- [ ] Vertical 1080×1920, con audio y sin marca de agua ajena.
- [ ] Subtítulos corregidos contra el audio.
- [ ] Texto legible en un celular, lejos de los bordes.
- [ ] Duración, música, textos, etiquetas y aviso de publicidad según el brief.
- [ ] Texto de publicación propio para esa cuenta.
- [ ] Alguien vio y escuchó el clip completo.
- [ ] En campañas: link listo para enviar apenas se publique, porque suelen contar solo las vistas posteriores al envío.

Marca cada punto como **cumple**, **no cumple**, **sin comprobar** o **no aplica**. No marques «cumple» algo que no viste. Si un punto junta varias cosas, vale el peor estado. Con un «no cumple» o un «sin comprobar», el clip todavía no está listo: un agente que no puede escuchar no lo da por listo, y eso es a propósito.

## Entrega
Archivo, tiempos usados, gancho, texto de publicación, lista de control y pendientes.

## Referencias
- [ficha-original.md](references/ficha-original.md): pasos con su cita y complementos.
- [fuentes.md](references/fuentes.md): procedencia.
