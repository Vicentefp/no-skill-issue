# Límites autorizados del agente planificador (plantilla)

`[complemento]`. Se aprueban **una vez** por el usuario. Dentro de estos límites el agente decide y actúa; fuera de ellos propone y espera aprobación.

| Tema | Qué se autoriza | Por defecto si no se llena |
|---|---|---|
| Datos | Qué métricas y registros puede leer | Solo los que entregue el usuario |
| Reasignar presupuesto | Monto máximo que puede mover por semana y entre qué categorías | Nada (solo propone) |
| Roles y modelos | Puede cambiar qué modelo o cuánto cómputo recibe cada agente dentro de un tope | Nada |
| Compromisos con terceros | Contratos, compras o pagos: **nunca sin aprobación** | Nunca |
| Decisiones con información parcial | Qué tipos puede decidir con 40–70 % de información | Solo reversibles y de bajo impacto |
| Escalar | Qué escala siempre: irreversibles, legales, de seguridad, de salud, personas, montos sobre el tope | Todos los anteriores |
| Personas | **No decide contrataciones ni pagos de personas** | Siempre |
| Registro | Dónde guarda cada plan y cada decisión con su razón y su plan de reversa | Un archivo por semana |

**Nunca**: contraseñas, datos de pago, firmar o aceptar términos por el usuario, ni ocultar una decisión o su impacto.
