# Límites autorizados (plantilla para agentes autónomos)

Se aprueban **una vez** por el usuario. Dentro de estos límites el agente actúa sin preguntar; fuera de ellos se detiene, deja el caso registrado y sigue con otra tarea. Esta plantilla es un `[complemento]`: no viene de los videos.

| Tema | Qué se autoriza | Por defecto si el usuario no lo llena |
|---|---|---|
| Canales | Cuáles puede usar el agente para contactar o responder | Ninguno (solo preparar borradores) |
| Gasto | Tope diario y mensual por categoría (herramientas / implementación / pruebas) | 0 |
| Precios y descuentos | Rango de precio y descuento máximo | El precio vigente, sin descuento |
| Afirmaciones | Qué se puede afirmar; resultados, ingresos y salud **no** se prometen | Solo hechos verificables de la base de conocimiento |
| Identidad | Aviso de que es una IA al conversar con personas | Siempre avisar si se le pregunta o si la ley lo exige |
| Datos de personas | Qué datos puede guardar y por cuánto tiempo | Mínimos necesarios |
| Bajas | Respetar de inmediato cualquier pedido de no contacto | Siempre |
| Escalamiento | Cuándo detenerse: pedidos fuera del catálogo, quejas, temas legales o de salud, pagos, reembolsos, amenazas | Todo lo anterior |
| Registro | Dónde queda cada acción (fecha, qué, por qué) y cómo se revierte | Un archivo de registro por agente |

Lo que **nunca** está en estos límites: contraseñas, claves, datos de pago, aceptar términos o crear cuentas en nombre del usuario. Eso lo hace siempre el usuario.
