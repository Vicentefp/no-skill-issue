# Detalle 4 · Reglas prácticas de números (video «12 reglas», 12 capítulos)

Citas: `[R mm:ss]`. Son **reglas prácticas del autor**, no leyes: dependen de cada negocio. El autor las usa para saber con un sí/no «¿lo estoy haciendo bien?» y dónde poner el tiempo. Las cifras históricas del autor (por ejemplo, un LTV/CAC de 100:1 el primer año de uno de sus negocios) son **afirmaciones suyas sin verificar**. La calculadora `scripts/calcular_modelo.py` implementa las fórmulas.

La lógica común: casi todas son **relaciones entre dos números pareados** (velocidad y calidad, tickets resueltos y calificación) [R 4:58–5:34].

## Regla 1 · Tasa de cierre frente a precio [R 0:44–4:50]
(Para quien vende con vendedor o llamada.)
| Cierre | Diagnóstico del autor |
|---|---|
| ≥ 80 % | Probablemente **subvalorado 3–4×** |
| 60–80 % | 2–3× |
| 50–60 % | 1,5–2× |
| 40–50 % | 1,25–1,5× |
| 30–40 % | **Bien valorado**, siempre que existan mecanismos para educar al cliente antes (la llamada es personalización, no discurso) |
| < 30 % | Problema de **avatar** (vendes a la persona equivocada) o de **proceso de ventas**: arregla eso **antes** de bajar el precio |
- Con 35 % pero sin mecanismos de educación previa, aún se puede duplicar o triplicar el precio al montar el proceso correcto.
- La tentación de bajar precios suele venir de una cultura de ventas débil o de un dueño con miedo. En **servicios** (80 % de los negocios, no escalables) la dirección es casi siempre **subir** precio: mejores márgenes, reputación y talento → ciclo virtuoso frente al ciclo vicioso de servir a más gente por menos.
- **Excepción: software con escala ilimitada**: el precio equilibra margen y crecimiento (bajar precio sube crecimiento; subirlo sube margen) y se busca maximizar ambos.
- En la skill: multiplicar el precio actual por el rango y proponer **un** precio objetivo (el punto bajo si hay poca evidencia, el medio si hay evidencia clara).

## Regla 2 · LTV/CAC según cuántos pasos dependen de personas [R 4:58–15:25]
- LTV = **utilidad bruta** de toda la vida del cliente; CAC = costo de adquirirlo.
- Tres etapas: **atracción**, **conversión**, **entrega**. Cada una vale 0 si es automática/escalable (anuncios a una página de pago; software que entrega) o 1 si requiere persona (vendedor, entrega de servicio).
- **Razón mínima:** 0 pasos con persona → **3:1**; 1 → **6:1**; 2 → **9:1**; 3 → **12:1**.
- Por qué más: una persona en el circuito trae **irregularidad** (se llena el calendario del vendedor, se contrata a otro peor que el primero) y hace falta **colchón** para absorber el costo de entrenar y los errores. Frase: «primero ajusta el modelo y luego escala»; la gente se adelanta por ego.
- Dos formas de mejorar la razón: llevar el **CAC cerca de 0** (marca grande o producto viral, como Facebook) o tener un **LTV enorme** (como Salesforce con clientes empresariales).
- **El autor dice que el 3:1 repetido en internet solo vale para ~5 % de los negocios.** Los grandes tienen razones absurdas; con 6:1 se puede vivir bien con un negocio de unos pocos millones al año.
- **Contradicción con otra skill:** `marketing-de-anuncios` guarda **3:1 mínimo** (y 7–10:1 para ticket alto) de otro autor. Las dos posturas coexisten: este detalle da una **regla más fina por número de personas** y esa otra una regla más simple. La skill aplica la de este detalle y cita ambas.
- `[complemento]` **Pasos hechos por agentes de IA:** la lógica de la «irregularidad» viene de personas, pero un agente también puede variar (versiones, volumen). Por eso la skill cuenta cada paso así: persona = 1; agente de IA con calidad estable y medida = 0; agente de IA sin medición de calidad o recién lanzado = 0,5. El autor mismo usa medios pasos (0,5) en su ejemplo. La razón objetivo para fracciones es lineal: 3 × (1 + pasos).

## Regla 3 · Regla de 100 [R 15:32–21:58]
- **100 acciones durante 100 días** en tu primer canal de adquisición (10 000 acciones en una dirección). También aplica a **cada canal nuevo** (otra plataforma, anuncios de otro tipo, etc.).
- «Fiebre o hambruna» (una venta, luego nada) **no es flujo inconsistente: es volumen insuficiente** en un horizonte demasiado corto. Ejemplo: si logras 3 clientes al mes, hay publicidad suficiente para 1 venta cada 10 días; haz **deliberadamente en un día lo que haces de forma azarosa en 10**, para tener 1 venta diaria.
- Las empresas que hacen 30× más ventas hacen 30× más publicidad. El autor compara su volumen de contenido (decenas de miles al año) con el de un negocio de uno o dos millones (365 al año) y concluye que el volumen explica casi toda la diferencia.
- **Rendimientos decrecientes siguen siendo rendimientos**: no pares porque cada acción rinde menos; no se puede optimizar al máximo y maximizar el resultado a la vez.
- En la skill: define para cada canal una meta de 100 acciones por día durante 100 días **solo si el agente puede ejecutarlas dentro de sus límites autorizados**; si no, lo marca.

## Regla 4 · Respuesta a leads en 60 segundos [R 21:58–25:04]
Llama/responde al lead **en menos de 60 segundos**. Esperar «que se enfríe» multiplica el costo de adquisición (el autor dice ~4×), baja el cierre y el margen porque el lead compara con otros. Si «no puedo pagar a alguien para eso»: ¿lo pagarías con 4× más ingresos? El LTV/CAC y el tiempo de respuesta son para él los dos termómetros de excelencia. **Para agentes de IA** este requisito es trivial de cumplir.

## Regla 5 · Utilización del calendario de ventas [R 25:04–29:08]
- **~70 % (rango 60–85 %).** Muy lleno: baja la conversión (los leads se agendan lejos o a horas incómodas → baja la asistencia) y no queda tiempo para hacer seguimientos. Muy vacío: moral baja y «aliento a comisión». Añadir ventas «rara vez reduce el dinero». Con sobreganancia, la gente se acomoda: añade capacidad en vez de cambiar comisiones.
- `[complemento]` Un agente de IA no se cansa, pero **la capacidad de pasos con humanos** (llamadas con un experto, entrega) sí es un límite: la skill señala si algún paso humano pasa de 85 %.

## Regla 6 · Periodo de recuperación (payback) [R 29:08–33:19]
- Recuperar el CAC **en 30 días**. Motivo: casi cualquier dueño accede a una tarjeta con 30 días sin interés; así crece **sin dinero propio** y de forma ilimitada.
- Aunque hoy sea 90 días, busca un modelo de dinero que **adelante caja** (cuotas de inicio, onboarding, programa frontal definido, paquete con producto físico, venta de un periodo largo, «compra 1 y lleva 2», último mes por adelantado).
- Con inversores, mostrar payback de 30 días atrae capital y reduce la necesidad de él; con negocio propio es la ventaja más fuerte que da el autor.

## Regla 7 · Margen bruto [R 33:19–41:43]
- Margen bruto = precio menos costo de entrega. **El margen neto no puede superar al bruto.** Con 80 % bruto y la meta de 50 % neto, solo 30 % queda para alquiler, administración, seguros, marketing y ventas.
- **Mínimo 80 % para servicios** (y no entra a un negocio con menos). Ejemplo: costo de 100 → 80 % exige precio de 500; 70 % → 333; 90 % → 1 000. Pasar de 70 a 90 % **duplica** el margen real y a veces más.
- Por qué se cobra poco: venta «desde la propia billetera» (me da pena cobrar porque yo no tengo mucho, o «lo sé hacer y me parece fácil»). Se cobra por el **valor de la vida del cliente con el problema resuelto**.
- Si no se logra: es un commodity (dos cosas que el cliente no distingue). Solución: **descomoditizar** (marca, mecanismo único, empaquetado distinto, como la sal rosa del Himalaya frente a la sal común). Si el margen es bajo, la causa suele ser precio o proceso de ventas.
- Manufactura: el autor prefiere 80 % también, y cita un conocido con maquinaria compleja con 70 % de margen **neto** (venta de 400 000 por una máquina de 17 000 de costo; sin verificar).

## Regla 8 · Caja cobrada en 30 días [R 41:43–43:33]
**Utilidad bruta cobrada en los primeros 30 días > costo de bienes vendidos + costo de adquirir al cliente.** Cuando se cumple, el cliente se paga a sí mismo y el dinero sirve para adquirir al siguiente. La calculadora devuelve `recupera_en_30d`.

## Regla 9 · Los promedios de la industria son una mala vara [R 58:06–1:02:17]
No uses el promedio de tu sector como meta: medirse con la misma vara que la competencia es una buena forma de ser promedio. El único límite real es la física. Un negocio es una caja negra que convierte insumos en algo de mayor valor.

## Regla 10 · Retención [R 43:33–47:59]
- Cuesta mucho adquirir clientes; llenar un cubo con fugas agota. **B2B: >80 % de retención anual** como referencia.
- Mide **la cohorte**, no los totales: si empiezas con 100 y terminas el año con 160, no «retuviste 100»; cuenta cuántos de los 100 originales siguen.
- **LTV = utilidad bruta anual por cliente ÷ (1 − retención anual).** Con 100 al año: 50 % → 200; 80 % → 500 (el autor lo da como «unos 5 turnos»).
- El CAC en una industria es casi un commodity; **quien retiene más puede pagar más por adquirir** (arbitraje).

## Regla 11 · Prepago y financiamiento [R 47:59–55:53]
- Ofrece **mínimo 10 % de descuento por pago completo**: el dinero hoy vale al menos un 10 % más que en un año.
- «Paga 10 meses y lleva 2 gratis» → **15–20 %** lo toma. Con un descuento moderado **más** un beneficio que acelere, reduzca riesgo o facilite (saltar la fila, atención dedicada, garantía ampliada), se espera que **30–40 %** prepague.
- Un socio de **financiamiento de terceros**: una firma del sector afirma **+35 % en ventas** (dato de oídas del autor). No salva un mal negocio: solo hace que se descubra más rápido.
- Estructura de cobro: vende **duraciones**, pide prepago con beneficios; si no, **mitad ahora, mitad en 30 días**; luego tres pagos; alinea los pagos con el día de cobro del cliente (asalariado) o cuando recibe más depósitos (negocio). No hace falta coordinar los pagos con la entrega.
- **Layaway** (apartado): el cliente paga y recibe el producto **al terminar**; incentiva a pagar rápido, facilita cobranza y no arriesga entrega. (Ejemplo: onboarding de software de 25 000 que se agenda un año después si pagan en cuotas de 2 000; ellos eligieron pagar en un mes.)
- `[complemento]` **Aviso legal:** prepagos, financiamiento, apartados, cuotas y reembolsos pueden estar regulados (crédito al consumidor, protección de anticipos, derecho de retracto). La skill lo señala y **no es asesoría legal**.

## Regla 12 · Conversiones de referencia [R 55:53–58:06]
Referencias del autor (varían mucho): leads de anuncios en Meta para servicio presencial: **~10 %** a venta; leads fríos de seminario web: **2–3 %** (nicho hasta 5 %); vendedor presencial con proceso adecuado: **~35 %** (si es más alto sube el precio; si es más bajo, arregla el proceso antes de bajarlo); páginas web: **1–2 %**; una plataforma con confianza: ~4 %; una página de libro en un gran minorista: ~25 % pero con ~1/3 de la utilidad bruta (intercambio de plataforma: más conversión, menos margen).

## Cómo se aplica en la skill
1. Recoge los números disponibles.
2. Los pasa por la calculadora.
3. Para cada regla clasifica **cumple / no cumple / sin dato** y qué cambio del modelo corrige cada incumplimiento.
4. Los «sin dato» van a la **lista de medición** con umbral y acción automática (si X < Y durante N observaciones → hacer Z).
