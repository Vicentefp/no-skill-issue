---
name: mejorar-modelo-de-negocio
description: "Toma un modelo de negocio (lo que vendes, a quién, a qué precio, por qué canal) y lo mejora hasta convertirlo en una buena idea, sin pedirte que elijas entre opciones: prueba si tiene valor único, lo posiciona, puntúa y corrige sus cinco ventajas (retención, margen, mercado, escala, foso) y revisa los números (precio frente a cierre, LTV/CAC, margen bruto, recuperar el costo en 30 días, retención, prepago). Entrega un modelo decidido con cifras, una lista de métricas con acciones automáticas y los límites que deben aprobarse para que tus agentes operen solos. Úsala cuando digas «mejora mi modelo de negocio», «es buena idea mi negocio», «revisa mi plan», «qué le falta a mi idea», «cómo me diferencio», «cuánto debo cobrar», «mi negocio no es rentable» o «dime si los números dan», aunque no mencione los videos."
---

# Mejorar un modelo de negocio (y dejarlo listo para que lo operen agentes)

Método reunido de cinco videos de dos autores de negocio (ver `references/fuentes.md`): estrategia, posicionamiento, cinco ventajas de un negocio, 12 reglas prácticas de números y un plan de arranque. Las cifras y reglas son **del autor**: se usan como criterio, no como ley, y se dice cuando se citan.

## Cómo trabaja esta skill
**Hace ella, de principio a fin y sin pedirte que elijas:** lee el modelo, corre las pruebas, **decide** y reescribe el modelo, calcula los números, anota qué supuestos usó y qué debe medirse, y deja reglas de acción automática para los agentes. Solo te pregunta por **datos que faltan** y no cambian con otra respuesta.

**Nunca responde «bloqueado» por falta de datos:** con poca información entrega un **modelo inicial** con supuestos marcados (quién paga, oferta, precio de partida calculado con la fórmula, canal, plan de validación con criterios de parada) y pide los datos que faltan para afinarlo. Solo declara un bloqueo puntual cuando una decisión concreta depende de un dato que nadie puede suponer, y aun así entrega el resto.

**No hace (y te lo dice):**
- Cambiar precios, gastar, abrir cuentas ni contactar a nadie: produce el modelo y los límites; la ejecución es de los agentes dentro de lo que apruebes (`references/limites-autorizados.md`).
- Pedir ni guardar contraseñas, claves, datos de pago o aceptar términos.
- Dar asesoría financiera personal, de inversión ni legal. Prepagos, cuotas, financiamiento y reembolsos pueden estar regulados: lo señala y recomienda un profesional.
- Prometer resultados: lo que proyecta son **objetivos con supuestos**, no garantías.

## Antes de empezar
Pide solo lo que falte: qué vende, a quién, precio, costo de entregarlo, cómo consigue clientes y cuánto cuesta cada uno, cuánto cierra, cuánto tiempo se queda un cliente, y qué pasos hace una persona y cuáles una IA. Sin dato, usa un **supuesto marcado** y lo manda a la lista de medición.

## Fases y comprobaciones
| Fase | Qué hace | Cómo se verifica | Detalle |
|---|---|---|---|
| 1. Estrategia y valor único | Llena la jerarquía (estrategia → producto → mensaje); busca estrategias falsas; escribe el memo de 1 página | Pasa las 3 pruebas: opuestos, «¿cómo?», sin juicios de valor | `detalle-1` |
| 2. Posicionamiento | Elige **un** eje (nicho/habilidad, disponibilidad, rapidez, precio o ventaja de producto), segmento y contraposición | Se resume en un titular de 3 segundos y alguien grande no podría copiarlo sin dañarse | `detalle-2` |
| 3. Cinco ventajas | Puntúa 0–5 y rediseña para subir las más bajas, empezando por retención | Cada baja tiene un cambio concreto en el modelo | `detalle-3` |
| 4. Números | Aplica las reglas con `scripts/calcular_modelo.py` | Cada regla queda cumple / no cumple / sin dato | `detalle-4` |
| 5. Arranque y recursos | Reduce a un 1-1-1 (un producto, un avatar, un canal), **elige un embudo** y asigna presupuesto por categoría | Un solo foco, un embudo con su razón y un tope por categoría | `detalle-5`, `detalle-6` |
| 6. Rediseño y repaso | Escribe el modelo mejorado (`plantilla-modelo-mejorado.md`) y **vuelve a correr las fases 1–4 sobre él** (hasta 3 vueltas) | Pasa todo o deja el bloqueo dicho con su causa | — |

## Principios (el porqué)
- **Valor único = lo que la gente quiere y no consigue en otro lado.** Querer sin escasez es commodity; escasez sin demanda es un callejón.
- **Una meta no es una estrategia:** si la pregunta «¿cómo?» aún pide respuesta, sigues en meta.
- **«Mejor» es sinónimo de «lo mismo»:** compites por quien tiene más dinero, distribución o fama.
- **La retención va primero:** sin ella estás siempre en el negocio de las ventas.
- **El margen neto no puede superar al bruto:** el precio se fija por el valor para el cliente, no por lo que cuesta ni por tu comodidad.
- **Más personas en el proceso exigen más colchón** (LTV/CAC más alto); un paso de IA sin calidad medida cuenta como medio paso.
- **Arregla el embudo antes de bajar el precio.**
- **Recuperar el costo de adquisición en 30 días** permite crecer sin capital propio.
- **No te midas con el promedio del sector.**
- **No supongas sin medir:** todo supuesto lleva umbral y acción automática.

## Errores a evitar
- Presentar al usuario un menú de opciones en vez de decidir.
- Dar por buena una meta («ser el número uno») como estrategia.
- Valor único hecho de adjetivos («innovador», «de clase mundial»).
- Bajar el precio cuando el problema es el avatar o el proceso de ventas.
- Aplicar 3:1 de LTV/CAC a un negocio con personas en los tres pasos.
- Inventar cifras que el usuario no dio, o tratar las del autor como datos del usuario.
- Pedir al usuario contraseñas o pagos, o actuar fuera de los límites autorizados.

## Verificación antes de entregar
- [ ] Hay **una** estrategia, **un** posicionamiento y **un** modelo (con alternativas descartadas en una línea).
- [ ] Las tres pruebas están aplicadas y el modelo final las pasa.
- [ ] Cada número tiene fuente: dato del usuario, supuesto marcado o cifra del autor rotulada.
- [ ] La lista de medición tiene umbral y acción automática.
- [ ] `limites-autorizados.md` está llenado con lo que el modelo necesita o quedó como pendiente de aprobación.
- [ ] Contradicciones entre fuentes anotadas (p. ej., LTV/CAC de 3:1 frente a 6:1–12:1).
- [ ] Nada legal, de pagos o de promesas quedó sin aviso.

## Formato de salida
`references/plantilla-modelo-mejorado.md`: resumen → hoja de estrategia → posicionamiento → puntaje de ventajas → tabla de reglas → nuevo modelo → medición y acciones → supuestos y bloqueos → siguiente paso para los agentes.

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia, cobertura por capítulo, regla vs opinión y huecos.
- `references/detalle-1-estrategia-y-valor-unico.md` · `detalle-2-posicionamiento.md` · `detalle-3-ventajas-del-negocio.md` · `detalle-4-reglas-de-numeros.md` · `detalle-5-arranque-y-recursos.md`.
- `references/detalle-6-eleccion-de-embudo.md`: ampliación para elegir el embudo (seminario web, carta de video con llamada, desafío, bajo a alto precio, perfil y comunidad).
- `references/plantilla-modelo-mejorado.md` y `references/limites-autorizados.md`.
- `scripts/calcular_modelo.py`: precio mínimo por margen, LTV por retención, razón LTV/CAC objetivo y CAC máximo, múltiplo de precio por cierre y recuperación en 30 días. `py -B scripts/calcular_modelo.py --test` corre las autopruebas.
- Para el embudo y las ofertas de ticket alto usa `vender-ofertas-alto-valor`; para anuncios usa `marketing-de-anuncios`; para marca y contenido, `construir-marca-personal`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill.

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y avisa al usuario; no elijas por tu cuenta cuál borrar.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
