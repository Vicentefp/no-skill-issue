# Límites autorizados del agente cerrador (plantilla)

`[complemento]`. Se aprueban **una vez** por el usuario. Dentro de estos límites el agente actúa sin preguntar; fuera de ellos se detiene, deja el caso registrado y sigue con otra conversación.

| Tema | Qué se autoriza | Por defecto si no se llena |
|---|---|---|
| Canales | Voz, chat, correo o mensajes que puede usar | Ninguno (solo preparar borradores) |
| Catálogo y precios | Productos, precio mínimo y máximo, planes | El precio vigente |
| Descuentos y plazos | Descuento máximo, cuotas y prepago permitidos, vigencia | Ninguno |
| Cobro | Enlace de pago o sistema por el que se cobra; confirmación automática | Escalar la compra a una persona |
| Garantía | Texto exacto de la garantía (se cita tal cual) | No mencionar garantía |
| Afirmaciones | Qué se puede decir; **resultados, ingresos y salud no se prometen** | Solo hechos de la base de conocimiento |
| Pruebas y casos | Testimonios y casos reales anonimizados que puede citar | Ninguno (no usa «foil» ni testimonios) |
| Personas del equipo | Quién puede ser nombrado como referente («nuestra jefa de operaciones») | No nombrar |
| Aviso de IA y de grabación | Texto exacto y cuándo se da | Siempre al inicio y si preguntan |
| Insistencia | Máx. de pedidos por conversación (por defecto 7) y por día | 7 y 1 |
| Horarios | Franjas permitidas para contactar | Horario laboral del cliente |
| Bajas | Respetar al instante cualquier «no me contactes» | Siempre |
| Referidos | Pedir sí/no; contactar solo con permiso | Pedir, no contactar |
| Escalamiento | Casos que van a una persona (ver `mapa-de-conversacion.md`) | Todos los de la lista |
| Registro | Dónde queda cada conversación y nota; cómo se revierte | Un archivo por agente |

**Nunca** entra en estos límites: pedir o recibir datos de tarjeta o contraseñas, aceptar términos o crear cuentas en nombre del cliente o del usuario, ni afirmar algo falso.
