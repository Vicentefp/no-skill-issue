# Detalle 3 · Techos de escala, reglas de escalado y estructura de campaña (video «guía de anuncios en Meta», caps. 10–11)

Citas `[A mm:ss]`. Del autor salvo `[complemento]`. Las cifras de resultados son suyas y sin verificar. `scripts/reglas_de_escala.py` implementa las reglas de §2.

## 1. Techos de escala [A 27:04–30:34]
- **Por qué «10×» no escala a millones:** los **techos de escala**. El **3 % «en el momento»** del mercado se agota; cuando tu ángulo habla solo a un nicho, **al subir el gasto el costo sube** porque Meta **no tiene suficientes personas convencidas** a quienes servirlo [A 27:08–27:47].
- **Ejemplo del autor** [A 27:47–28:40]: un anuncio hiperespecífico (con el nombre de un proveedor concreto) a un público ya impactado: ~**2 000** de gasto → **20 000–30 000** de retorno en **un seminario web**. Al **forzar el gasto** con la estructura manual, el **CPL** pasó de ~20 a **35–40** y el CPM se disparó: **no había mercado total suficiente**.
- **Qué hacer** [A 28:40–29:20]:
  1. **Mantener el anuncio ganador** en un nivel de gasto **todavía rentable**; **no** pasarse hasta perder dinero.
  2. **Crear más anuncios** con **mensajes de un nivel de conciencia más amplio**.
  3. **Hacer iteraciones del mismo mensaje** en **otros formatos** (otra cubeta de personas).
  4. **Optimizar por otro evento estándar** (llamada, compra o lead): atrae **otra cubeta** con el mismo mensaje.
- **«Whirlwind» (torbellino)** [A 29:20–30:34]: con una oferta nueva, **empieza en la parte baja del embudo y en el momento de compra**, y **sal en espiral** hacia el medio y la parte alta al topar. Los anuncios de **oportunidad** y de **parte alta** **no hacen falta** hasta tener **al menos varios cientos de miles al mes de ingresos** (no necesariamente de gasto). Algunas ofertas, por naturaleza, **necesitan ser amplias**, pero el autor **siempre ha tenido mejores resultados empezando bajo y en el momento**.
- **No juzgues un anuncio de parte alta por sí solo:** hay **atribución multitoque** (un anuncio de parte alta empieza y uno de parte baja termina). **El tamaño de tu mercado total decide cuán rápido ensanchas el mensaje**; un mercado muy estrecho agota su parte baja rápido.

## 2. Reglas de escalado [A 30:34–32:09]
- **Escalar si el retorno en la parte frontal es mayor de 3×** para coaching o servicios de alto precio [A 30:34–30:51].
- **Juzga solo con retorno pagado**: **nunca reportes el retorno combinado** (mezcla tráfico cálido y de reorientación) [A 30:51–30:59].
- **Donde algo gana, no lo muevas:** **no lo reinicies a la fase de aprendizaje** ni **añadas anuncios** a ese conjunto [A 30:59–31:14].
- **Escala ~20 % por día** (o por campaña, en seminarios web) [A 31:07–31:23].
- **Escala por iteraciones y formatos nuevos** (otra ropa, otro formato, otro gancho dicho distinto): **nueve de diez veces** también ganan y **fatigan menos** [A 31:14–31:40].
- `[complemento]` **Equilibrio:** «3×» es un umbral del autor para su negocio; la skill lo compara con el **retorno de equilibrio** del usuario (1 ÷ margen bruto) y **escala solo si lo supera**. Límite de gasto diario siempre **dentro del tope autorizado**.

## 3. Estructura de campaña: automática vs. manual [A 31:40–33:04]
- **CBO** (presupuesto a nivel de campaña): Meta decide qué conjuntos y anuncios reciben gasto. **Control manual (ABO)**: pones un anuncio en un conjunto y **fuerzas el gasto**.
- **Regla del autor:** al **lanzar y buscar ángulos ganadores**, **CBO** («el algoritmo de Meta es una maravilla»). Para **escalar un ganador** o **probar un presupuesto**, **control manual**: pasas ganadores a conjuntos propios y haces iteraciones; así escaló seminarios web **5–6×** (no siempre de forma consistente).
- **Después de Andromeda**, la **configuración** pesa **menos** para ser rentable que **crear creativos increíbles**, **hallar mensajes ganadores y ganchos mayoritarios**, y tener una **oferta y un embudo sólidos**.
- (Lo que el autor ofrece de **servicios, habilidades gratuitas y consultoría** es promoción: **excluido**.)

## 4. Procedimiento del agente `[complemento]`
1. **Lanzamiento:** 15–30 ángulos con CBO, un evento por embudo y mínimo de 50 eventos por semana por conjunto.
2. **Cada día:** lee **retorno pagado**, eventos de la semana, costo por resultado vs. el previo y gasto; aplica `scripts/reglas_de_escala.py`.
3. **Si gana y hay margen:** sube ~20 % dentro del tope; **no toca** el conjunto; **iteraciones** en conjuntos aparte.
4. **Si topa** (costo ≥ 1,5× el previo tras subir): **mantiene** el gasto y crea **iteraciones y ángulos más amplios**.
5. **Si cae bajo el equilibrio:** **pausa o itera**, no «arregla» el mismo conjunto.
6. **Registro:** cada decisión con su regla, el dato y el estado.
