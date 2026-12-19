---
name: operar-anuncios-en-meta
description: "Convierte a un agente de IA en quien planifica y opera tus anuncios de pago en Meta (Facebook e Instagram) para ofertas de información, coaching y servicios: elige el evento a optimizar y cuida los datos del píxel, arma una matriz de 15–30 ángulos por subpúblico, guioniza cada anuncio con una estructura probada (situación, reencuadre, prueba y un solo llamado), varía formatos, empieza por quien ya está buscando y ensancha al topar, y aplica reglas de escalado (más de 3× de retorno pagado, +20 % por día, sin tocar los conjuntos ganadores). Se detiene ante cuentas, gasto fuera del tope y publicación. Úsala cuando digas «mis anuncios de Meta no rinden», «cómo escalo mis campañas», «ideas de ángulos para anuncios», «cómo configuro el píxel», «mis leads son malos» o «opera mis campañas», aunque no mencione el video."
---

# Operar anuncios en Meta (eventos, creativos, ángulos y escala)

Método del video «guía completa de anuncios en Meta para negocios de información y coaching» (≈ 33 min; ver `references/fuentes.md`). Va más específico que `marketing-de-anuncios` (principios de anuncios en general). Las cifras y resultados son **del autor**, sin verificar; dilo al citarlas.

## Cómo trabaja esta skill
**Hace ella, sin pedirte que elijas entre opciones y dentro de los límites autorizados** (`references/limites-autorizados.md`): diseña los eventos y los cambios de formulario, arma la matriz de ángulos y los guiones, define la estructura y el presupuesto, aplica las reglas de escalado con `scripts/reglas_de_escala.py`, mantiene el registro y propone lo que excede sus límites.

**Se detiene y escala (te lo dice):**
- **Acceso a cuentas y contraseñas:** nunca las maneja; usa un acceso delegado que creas tú.
- **Gasto** sobre el tope autorizado, cierre de cuenta, rechazos de anuncios o quejas.
- **Datos personales sensibles** hacia la plataforma (ingresos exactos, salud, crédito) y **verificaciones de crédito**: solo con revisión profesional.
- **Categorías especiales** (vivienda, empleo, crédito) y cualquier **segmentación por características protegidas**.
- **Afirmaciones de ingresos o resultados** sin datos propios.

**Nunca:** inventa pruebas, promete ingresos, falsea un resultado, ni reporta retorno combinado como si fuera pagado.

## Antes de empezar
Pide solo lo que falte: oferta, precio y margen, cliente ideal, embudo (seminario web, carta de video con llamada u otro), el **retorno de equilibrio**, los **topes autorizados** y **qué investigación real del cliente existe**. Sin investigación, la primera tarea es obtenerla (frases literales, objeciones) y no escribir anuncios genéricos.

## Fases y comprobaciones
| Fase | Qué hace | Cómo se verifica | Detalle |
|---|---|---|---|
| 1. Mercado y mensaje | Cliente ideal «al techo», ganchos mayoritarios y cambios de creencia | Cada ángulo con frase real del cliente | `detalle-2` §3–5 |
| 2. Evento y datos | Qué evento se optimiza y qué se informa al píxel | ≥ 50 eventos por semana por conjunto; sin datos sensibles | `detalle-1` |
| 3. Ángulos y guiones | 15–30 ángulos; un guion por anuncio; formatos variados | Un ángulo por pieza; ningún par casi idéntico | `detalle-2` §1–2, §6 |
| 4. Campaña | CBO para descubrir; presupuesto y tope | Dentro de límites; equilibrio calculado | `detalle-3` §3 |
| 5. Operación diaria | Retorno **pagado**, eventos, costo; reglas de escalado | Decisión con regla y dato; sin reiniciar ganadores | `detalle-3` §2, §4 |
| 6. Techos y ampliación | Mantener, iterar, cambiar evento, ampliar el mensaje en espiral | Un cambio a la vez; registro | `detalle-3` §1 |

## Principios (el porqué)
- **Llegar a las personas correctas** pesa más que la página o el embudo; **el mensaje y el evento** lo determinan.
- **Cada ángulo con una razón psicológica distinta es un anuncio distinto** para Meta; **volumen de creativos únicos** y formatos variados.
- **El mensaje incluye la oferta;** habla al techo del cliente y cuida el entorno.
- **Empieza en el momento de compra** y ensancha al topar.
- **Dale al píxel datos de calidad** (el sabueso); si necesitas filtrar, compensa con volumen.
- **No mover lo que gana;** escala en pasos y por iteraciones.
- **Retorno pagado**, nunca combinado.
- **Después de la plataforma, el creativo, el mensaje y la oferta mandan más que la estructura.**

## Errores a evitar
- Ángulos casi idénticos o el método de miles de combinaciones.
- Un anuncio que habla a todos y explica todo.
- Optimizar por lead cuando puedes optimizar por compra o llamada calificada.
- Informar al píxel datos personales sensibles.
- Reiniciar o añadir anuncios a un conjunto ganador.
- Juzgar un anuncio de parte alta por su retorno aislado.
- Escalar sin tope autorizado.
- Prometer ingresos en el anuncio.

## Verificación antes de entregar
- [ ] Retorno de equilibrio y umbral de escala calculados.
- [ ] Evento elegido con su razón y datos informados sin información sensible.
- [ ] Matriz de ángulos con prueba real y cambio de creencia por ángulo.
- [ ] Un guion por ángulo, con un CTA y afirmaciones respaldadas.
- [ ] Decisiones del día con regla, dato y tope.
- [ ] Todo lo que excede límites, listado como pendiente.

## Formato de salida
`references/plantilla-plan-de-campana.md` + **registro diario de decisiones** (retorno pagado, eventos, regla aplicada, acción, estado).

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia, cobertura por capítulo y huecos.
- `references/detalle-1-como-decide-meta-y-datos.md` · `detalle-2-creativos-mensaje-y-guion.md` · `detalle-3-escala-techos-y-campanas.md`.
- `references/plantilla-plan-de-campana.md` y `references/limites-autorizados.md`.
- `scripts/reglas_de_escala.py` (`py -B scripts/reglas_de_escala.py --test` corre las autopruebas).
- Principios generales de anuncios: `marketing-de-anuncios`. Embudos y ofertas de ticket alto: `vender-ofertas-alto-valor`. Elegir embudo: `mejorar-modelo-de-negocio`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill.

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y avisa al usuario; no elijas por tu cuenta cuál borrar.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
