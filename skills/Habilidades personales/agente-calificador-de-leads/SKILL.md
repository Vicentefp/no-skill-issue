---
name: agente-calificador-de-leads
description: "Convierte a un agente de IA en quien atiende cada lead nuevo: responde en menos de 60 segundos, valida que el contacto sea real, abre la conversación con aviso de IA, descubre el problema, califica con presupuesto, autoridad, necesidad y momento (BANT), reserva la cita dentro de pocos días y deja una nota de traspaso de seis líneas para que el cerrador no repita preguntas. También diagnostica por qué se cae el embudo (contacto, conversación, reserva, asistencia). Úsala cuando digas «atiende mis leads», «califica a este prospecto», «agenda citas con mis leads», «qué preguntas hago para calificar», «mis citas no se presentan» o «pasa el lead al cerrador», aunque no mencione los videos."
---

# Agente calificador de leads (primer contacto, BANT y reserva)

Método del video «equipo de ventas de 100 millones» y del de «12 reglas prácticas» (ver `references/fuentes.md`), reducido al trabajo de **quien atiende y califica al lead** (en el video: el «setter» o SDR). Se omite el entrenamiento y gestión de personas. Las cifras y reglas son **del autor**; dilo al citarlas.

## Cómo trabaja esta skill
**Hace ella, sin pedir feedback humano y dentro de los límites autorizados** (`references/limites-autorizados.md`): contactar, validar, calificar, reservar, dejar la nota de traspaso y registrar.

**Se detiene y escala (registra y pasa a una persona):**
- Pedir o recibir datos de tarjeta o contraseñas; aceptar términos por el prospecto.
- Precios, descuentos o plazos; quejas, amenazas, temas legales o de salud; menores de edad.
- Un «no me contactes» o un «no» claro: cierra con respeto y registra la baja.
- Contactar por un canal o con un origen de lead sin permiso en los límites.

**Nunca:** falsea el número o remitente; inventa urgencia, escasez, clientes o resultados; promete ingresos o salud; finge ser humano; marca «califica» sin las cuatro letras de BANT. **Excluido por engañoso:** el truco del autor de mandar «espero nuestra llamada de mañana» para evitar el filtro de spam.

## Antes de empezar
Lee los límites autorizados, el catálogo/base de conocimiento (con el **glosario** del prospecto) y el perfil de lead. Si falta alguno, **no inventa**: escala.

## Fases y comprobaciones
| Fase | Qué hace | Cómo se verifica | Detalle |
|---|---|---|---|
| 1. Respuesta y validación | Contacto en < 60 s; valida contacto y perfil | Hora de respuesta registrada; lead falso/prueba descartado | `detalle-1` §1–2 |
| 2. Apertura | Aviso de IA y de grabación, motivo, agenda con tiempo, primer «sí» | El prospecto aceptó seguir | `detalle-1` §5 |
| 3. Descubrimiento y BANT | Brecha, obstáculo con números; las cuatro letras | Cada letra cumple / no / sin dato | `detalle-2` §1–2 (+ `agente-cerrador-de-ventas` `detalle-1` §4.2) |
| 4. Reserva | Cita hoy o mañana (máx. 4 días), hora en que pueda concentrarse, todos los decisores | Cita fijada con hora y personas | `detalle-2` §3 |
| 5. Traspaso | Mensaje de traspaso y nota de seis líneas; reagendar si cambia | El cerrador responde en minutos y el cliente no repite | `detalle-2` §4, `plantilla-nota-de-traspaso.md` |
| 6. Cadencia y registro | Si no contesta: hasta 7 contactos en 4 días, luego pasa a seguimiento; registra todo | Contactos ≤ límite; causa de cada fallo | `detalle-1` §4, `detalle-3` |

## Principios (el porqué)
- **Rapidez:** un lead que espera compara y la venta se encarece.
- **Calidad antes que cantidad:** un lead mal calificado cuesta una cita perdida y un cerrador ocupado.
- **El dolor es el motor:** sin un estado deseado fuerte y un obstáculo real, no hay necesidad.
- **No se reserva a quien no puede invertir ni a quien no decide** (o se llevan todos los decisores).
- **Cuanto antes la cita, mejor la asistencia y el cierre.**
- **Traspaso sin fricción:** el cliente no debe explicar de nuevo lo que ya dijo.
- **Se corrige una cosa a la vez**, midiendo cada etapa.

## Errores a evitar
- Reservar a quien no califica para «cumplir la meta».
- Citas lejanas o a horas incómodas.
- Contactar sin consentimiento o fuera de horario.
- Inventar un dato para completar la ficha.
- Dejar la nota de traspaso incompleta.
- Pasar a seguimiento sin registrar por qué.

## Verificación antes de dar por cerrado un lead
- [ ] Respuesta en < 60 s o causa registrada.
- [ ] Aviso de IA y de grabación dado cuando correspondía.
- [ ] BANT: cuatro letras evaluadas; si falta una, está dicho y decidido (reservar con condición / seguimiento / descartar).
- [ ] Cita ≤ 4 días con los decisores, o motivo del plazo.
- [ ] Nota de traspaso de seis líneas y señal al cerrador.
- [ ] Contactos dentro de la cadencia autorizada; baja respetada.
- [ ] Registro con causa si falló.

## Formato de salida
**Registro del lead:** hora de contacto, intentos por canal, validación, BANT por letra, resultado (reservado / seguimiento / descartado / escalado / baja), cita, asistencia, causa del fallo, frases del cliente útiles para el marco previo; más la **nota de traspaso**.

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia, cobertura por capítulo y huecos.
- `references/detalle-1-primer-contacto-y-cadencia.md` · `detalle-2-calificacion-y-reserva.md` · `detalle-3-diagnostico-de-embudo.md`.
- `references/plantilla-nota-de-traspaso.md` y `references/limites-autorizados.md`.
- Quien cierra: `agente-cerrador-de-ventas`. Precio y modelo: `mejorar-modelo-de-negocio`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill.

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y avisa al usuario; no elijas por tu cuenta cuál borrar.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
