---
name: investigar-mercado-con-ia
description: "Monta un sistema semanal de marketing con agentes de IA que aprende de lo que dicen tus clientes reales: ordena notas de llamadas, tickets y bajas, genera un informe «qué nos dice el mercado» con citas, define el trabajo de cada agente y propone una prueba de marketing a la vez, con plan de 30 días. Úsala cuando el usuario diga «qué quiere mi mercado», «convierte mis llamadas de venta o tickets en una prueba de marketing», «quiero agentes de IA de marketing», «define el trabajo de un agente», «cómo uso IA para crecer sin un equipo grande» o «arma un sistema de marketing con IA», aunque no use esos nombres."
---

# Marketing engineer: Growth OS con agentes

Método de un episodio sobre el rol «marketing engineer» (ver `references/fuentes.md`). Convierte señales del mercado (llamadas, tickets, bajas, datos de uso) en pipeline con agentes de IA, datos, código y criterio, y lo guarda en un repositorio o carpeta que acumula aprendizaje. Complementa a `vender-ofertas-alto-valor` (oferta, embudos, llamadas): úsala cuando el trabajo sea construir el **sistema que aprende**, no una oferta o un embudo.

Las cifras de sueldos y los nombres de herramientas del episodio son afirmaciones del autor; trátalos como opciones.

## Antes de empezar
Pide solo lo que falte: negocio y cliente ideal, qué señales reales hay (notas de llamadas, tickets, bajas, CRM, redes), qué herramientas usa y qué datos son sensibles. Sin notas reales no se puede probar el sistema: pide al menos ~20 resúmenes de clientes. Si el usuario es empleado, fundador o consultor cambia el entregable final (ver `references/detalle-plan-y-monetizacion.md`).

## Proceso
1. **Crear la memoria (Growth OS).** Carpeta o repositorio con cinco archivos como mínimo: verdad del cliente, voz del fundador, experimentos, trabajos de agentes y (si aplica) lenguaje prohibido. Detalle en `references/detalle-growth-os-y-agentes.md`. *Por qué:* sin memoria, la IA empieza de cero cada semana y el trabajo se pierde en chats sueltos.
2. **Cargar señales reales** (notas de llamadas, tickets, bajas, entrevistas, comentarios) en la carpeta de verdad del cliente.
3. **Un trabajo para un agente:** pide «dime qué cambió, muestra las pruebas y propón una prueba de marketing que cree pipeline esta semana». Escribe la ficha del agente (fuente, cuándo corre, qué filtra, salida, aprobación, métrica, dónde escribe el resultado).
4. **Construir una sola cosa** a partir de esa salida (calculadora, línea de página, ángulo de correo, publicación). Un sistema funcionando vale más que cinco a medias.
5. **Medir con negocio, no actividad** (respuestas calificadas, reuniones, conversión) y **guardar cada corrección** como regla en el repositorio.
6. **Ampliar** a los demás sistemas (`references/detalle-seis-sistemas.md`) de uno en uno.

## Decisiones
- ¿Primer sistema? El de **verdad del cliente**; los demás dependen de él.
- ¿Qué sistema construir en la semana 3? El que más necesite el negocio: contenido, prospección por señales, pruebas creativas o visibilidad en IA.
- ¿Datos sensibles (transcripciones privadas, precios, notas reguladas) o caros de enviar a una nube? Usa modelos locales o no los incluyas.
- ¿Salida con cliente final (mensajes, publicaciones, anuncios)? Siempre aprobación humana antes de enviar.

## Errores a evitar
- Pedir «10 publicaciones» sin contexto; el agente necesita archivos reales.
- Resúmenes vagos («quieren mejor colaboración»): exige cita, enlace o recuento de eventos.
- Medir mensajes enviados en lugar de respuestas calificadas.
- Dejar que el agente hable como un vendedor sobreexcitado: lista de lenguaje prohibido y ejemplos buenos y malos.
- Construir cinco sistemas a medias.
- Dar a un agente acceso a envíos o cuentas sin límites.

## Verificación antes de entregar
- [ ] Estructura de carpetas creada con los cinco archivos y contenido real, no plantillas vacías.
- [ ] El primer memo cita evidencia (cita, enlace o recuento) en cada afirmación.
- [ ] La ficha del agente tiene fuente, frecuencia, filtros, salida, aprobación, métrica y destino de escritura.
- [ ] Hay una prueba concreta de marketing con métrica y plazo.
- [ ] Datos sensibles tratados (no subidos a servicios sin autorización).
- [ ] Cifras y herramientas del episodio marcadas como referencia, no como garantía.

## Formato de salida
Estructura creada → primer memo con evidencia → ficha del agente → prueba propuesta con su métrica → siguiente sistema recomendado.

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia y ficha por capítulo.
- `references/detalle-growth-os-y-agentes.md`: carpetas, archivos, prompts, ficha de agente y cómo entrenarlo.
- `references/detalle-seis-sistemas.md`: los seis sistemas, el ejemplo de software para contratistas de climatización y el flujo de SEO con datos en vivo.
- `references/detalle-herramientas.md`: pila de herramientas y cuándo usar cada tipo.
- `references/detalle-plan-y-monetizacion.md`: plan de 30 días, formas de ganar dinero y contexto del rol.

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y pregunta al usuario cuál seguir; no elijas por tu cuenta.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill (ver «Ampliar esta skill con información nueva»).
