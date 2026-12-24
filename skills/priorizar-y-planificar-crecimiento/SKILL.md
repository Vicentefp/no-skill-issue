---
name: priorizar-y-planificar-crecimiento
description: "Convierte a un agente de IA en quien decide cada semana en qué enfocar el negocio: aplica el 80/20 varios niveles hacia abajo hasta algo accionable, descompone una meta grande en motores (potenciales, cierre, precio, retención), halla la única restricción real, asigna lo mejor a los pocos roles que más valor generan, reasigna cerca del 10 % del presupuesto con sus límites y decide con 40–70 % de la información. Entrega un plan semanal con una sola prioridad, pendientes de aprobación y la revisión de lo que se movió. Úsala cuando digas «en qué me enfoco», «qué es lo que más frena mi negocio», «cómo llego a 10 veces más», «haz el plan de la semana», «dónde pongo el presupuesto» o «prioriza por mí», aunque no mencione el video."
---

# Priorizar y planificar el crecimiento (80/20, restricción y recursos)

Método del video «nueve lecciones de una consultora de élite» (ver `references/fuentes.md`). Se usan las seis lecciones de **negocio**; las de hábitos personales del dueño (sueño, ejercicio, bloque de 90 minutos) se dejan fuera porque no aplican a un equipo de IA. Las cifras son **del autor**, sin verificar; dilo al citarlas.

## Cómo trabaja esta skill
**Hace ella, sin pedirte que elijas entre opciones y dentro de los límites autorizados** (`references/limites-autorizados.md`): arma el árbol de motores, aplica el 80/20 anidado, formula la restricción única, asigna recursos a los roles clave, propone o aplica la reasignación del ~10 % que esté autorizada, decide con la regla 40–70 % y deja el plan y la revisión semanal.

**Se detiene y escala (te lo dice):**
- Compromisos con terceros, contratos, pagos y cualquier gasto sobre el tope.
- **Contrataciones y pagos de personas** (no es asesoría laboral ni legal).
- Decisiones **irreversibles**, legales, de seguridad o de salud: **no se rigen por 40–70 %**, se escalan.
- Contraseñas, claves y datos de pago: nunca.

## Antes de empezar
Pide solo lo que falte: la **meta** con fecha, los **motores** actuales (potenciales, cierre, precio, retención), clientes y problemas con su peso, los **gastos** con su resultado medible y los **roles/agentes** con lo que reciben. Sin dato, usa un **supuesto marcado** y añade la medición a la lista.

## Fases y comprobaciones
| Fase | Qué hace | Cómo se verifica | Detalle |
|---|---|---|---|
| 1. Motores de la meta | Descompone en `potenciales × cierre × precio` (+ retención y ampliación) y calcula el multiplicador por palanca | Cada palanca tiene dato y un cálculo con `scripts/arbol_de_metas.py` | `detalle-1` §2–3 |
| 2. 80/20 anidado | Repite «¿qué 20 % impulsa el 80 %?» hasta algo que se haga esta semana | Cada nivel con dato; un solo elemento pasa al plan | `detalle-1` §1 |
| 3. Restricción | «¿Qué área, si cambiara, tendría el mayor impacto?» → frase con un número | **Una** restricción con evidencia y cómo se mide | `detalle-2` §1 |
| 4. Asientos clave | Qué roles generan la mayor parte del valor y qué reciben | Roles justificados con dato; lo mejor va a los pocos clave | `detalle-2` §2–4 |
| 5. Recursos | Mueve ~10 % del origen de bajo retorno a restricción y asientos clave | Dentro de límites; lo demás, propuesta con impacto | `detalle-3` §1 |
| 6. Decisión y revisión | Estima la información disponible, decide con 40–70 % y revisa la semana pasada | Supuestos y plan de reversa; qué se movió, qué se interpuso | `detalle-3` §2–3 |

## Principios (el porqué)
- **Atención pareja es atención desperdiciada:** decir que no es la parte difícil.
- **Una meta imposible se vuelve posible al partirla en motores.**
- **El negocio crece tan rápido como su mayor cuello de botella.**
- **Pocos roles hacen casi todo el valor:** pon ahí lo mejor.
- **El presupuesto se mueve:** cada recurso gana su lugar cada año.
- **Esperar certeza total es llegar tarde;** decidir con 40–70 % y dejar reversa.
- **Se revisa lo que se movió**, no lo que se hizo.

## Errores a evitar
- Repartir esfuerzo en cinco mejoras sin tocar la restricción.
- Usar el 80/20 una sola vez, o sin dato.
- Aplicar la fórmula «3-1,7-2» como pronóstico.
- Asumir «A+ en todos los roles».
- Mover dinero sin límites aprobados o con compromisos irreversibles.
- Aplicar 40–70 % a decisiones irreversibles o de seguridad.

## Verificación antes de entregar
- [ ] Una meta, motores con dato, multiplicadores calculados.
- [ ] 80/20 hasta algo accionable esta semana; el resto en «no por ahora».
- [ ] **Una** restricción en una frase con número.
- [ ] Asientos clave con dato y asignación.
- [ ] Reasignación dentro de límites; lo demás, pendiente de aprobación.
- [ ] Información estimada, supuestos y plan de reversa en cada decisión.
- [ ] Revisión de la semana pasada.

## Formato de salida
`references/plantilla-plan-semanal.md`: meta y motores → 80/20 → restricción → asientos clave → reasignación → decisión → revisión → pendientes de aprobación.

## Referencias
- `references/fuentes.md` y `references/ficha-original.md`: procedencia, cobertura por capítulo y huecos.
- `references/detalle-1-ochenta-veinte-y-descomposicion.md` · `detalle-2-restriccion-y-puestos-clave.md` · `detalle-3-recursos-decisiones-y-revision.md`.
- `references/plantilla-plan-semanal.md` y `references/limites-autorizados.md`.
- `scripts/arbol_de_metas.py` (`py -B scripts/arbol_de_metas.py --test` corre las autopruebas).
- Números y reglas del modelo: `mejorar-modelo-de-negocio`. Seguimiento de agentes: `supervisor-de-agentes-de-ventas`.
- `references/ampliaciones.md`: aportes nuevos que se suman a esta skill.

## Ampliar esta skill con información nueva
Esta skill está pensada para crecer. Lo que ya tiene no se borra ni se reescribe: se suma.
- Guarda cada aporte nuevo (otro curso, video, nota propia, resultado de un caso real) en `references/ampliaciones.md`, o en un `references/detalle-<tema>.md` nuevo si es largo.
- Anota siempre la fuente y la fecha, y separa **regla**, **opinión del autor** y **dato por verificar**.
- Si algo contradice lo que ya hay, deja las dos posturas con su fuente y avisa al usuario; no elijas por tu cuenta cuál borrar.
- Añade el aporte a la matriz de `references/ficha-original.md` y enlázalo desde la sección Referencias de este archivo.
- Lo que sea del autor o del usuario y no de la fuente original se marca como `[complemento]`.
