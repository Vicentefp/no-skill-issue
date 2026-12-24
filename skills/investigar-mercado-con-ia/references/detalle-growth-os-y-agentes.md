# Growth OS y trabajo de los agentes

Citas: minuto del video del episodio (capítulos 3, 4, 5, 7 y 9).

## 1. Qué es el rol y qué problema resuelve [4:30–7:15]
- Definición del autor: el marketing engineer es quien **convierte señal del mercado en pipeline usando agentes de IA, datos, código y criterio (gusto)**.
- Qué construye además de marketing: conecta datos de clientes, lee resultados, publica páginas pequeñas y calculadoras, y convierte señal bruta en contenido, prospección saliente, posicionamiento e ideas de producto.
- **Problema que ataca:** las empresas ya tienen piezas (herramientas, paneles, llamadas, calendarios de contenido, CRM) pero el aprendizaje está disperso: ventas oye una versión del mercado, soporte otra, producto ve el uso, marketing ve clics y el fundador recuerda la llamada que le impactó. Todos llegan a la reunión con una versión distinta de la realidad. El trabajo es reunir esas señales en un solo sistema y convertirlas en crecimiento.
- **Ventaja:** las empresas que ven antes el dolor del cliente, detectan antes el lenguaje ganador, prueban más ángulos (anuncios, superficies, imanes de prospectos) y saben qué funciona antes que la competencia.
- Quién lo construye: un fundador (a menudo él mismo) o alguien contratado. Pregunta clave para un fundador: ¿quién construirá el sistema de crecimiento?
- Un sistema de marketing que sigue aprendiendo es posible ahora gracias a los agentes.

## 2. Estructura del Growth OS [7:24–10:17]
Empieza por un repositorio (GitHub) o, si no eres técnico, una carpeta estructurada llamada, por ejemplo, `growth-os`: ahí vive la **memoria de marketing** de la empresa.

**Problema que resuelve:** se usa la IA en chats aislados (pedir 10 publicaciones, copiar una en un documento) y el trabajo desaparece; la semana siguiente empieza de cero, sin datos de rendimiento, voz del fundador, objeciones de llamadas ni el lenguaje que consiguió respuestas.

| Carpeta | Contenido |
|---|---|
| Verdad del cliente | Notas de llamadas de venta, tickets de soporte, notas de bajas, entrevistas, feedback del producto en vivo |
| Motor de contenido | Guía de la voz del fundador, ganchos ganadores, guiones, notas de lo que funcionó |
| Motor de prospección saliente | Perfil de cliente ideal (ICP), investigación de cuentas, eventos desencadenantes, ángulos aprobados y **lenguaje prohibido** |
| Pruebas creativas | Ángulos de anuncios, pruebas de página, ganchos, ofertas y resultados |
| Agentes | Definición de los trabajos de cada trabajador de IA |
| (versión mínima) | Cinco archivos: verdad del cliente, voz del fundador, experimentos, trabajos de agentes y (opcional) lenguaje prohibido |

- *Por qué lenguaje prohibido:* la prospección con IA «se vuelve rara rápido» si hablas como un vendedor sobreexcitado que acaba de descubrir la personalización.
- La diferencia entre «la IA me ayudó a hacer algo» y «la IA ayuda a toda la empresa a aprender» es este repositorio.

**Un prompt mejor con memoria.** En lugar de «escribe 10 publicaciones de LinkedIn», pide: «lee el archivo de verdad del cliente, la voz del fundador y las últimas cinco publicaciones que trajeron respuestas calificadas, y redacta cinco nuevas sobre dolores de compradores mencionados esta semana». El agente tiene contexto real y la salida cambia de nivel.

## 3. Ficha de trabajo de un agente [14:32–16:42]
Escríbela como si contrataras a una persona:
1. **Fuente de datos.**
2. **Cuándo corre.**
3. **Qué filtra o descarta.**
4. **Qué salida esperas** y cómo es lo «bueno».
5. **Qué requiere aprobación humana.**
6. **Métrica que importa.**
7. **Dónde escribe el resultado** para que el sistema aprenda la próxima vez.

**Ejemplo del autor, agente que observa a competidores:** cada mañana de día laboral revisa 20 cuentas de LinkedIn, extrae a quienes comentaron publicaciones nuevas, los enriquece con datos, descarta los de mal ajuste, redacta 10 mensajes atados a una publicación concreta con la que interactuaron, y escribe el resultado en un archivo para aprobación. **Métrica:** respuestas positivas de cuentas calificadas (no mensajes enviados). *Por qué:* a un marketing engineer le importan resultados de negocio, y las respuestas calificadas son la señal; los mensajes enviados son actividad.

## 4. Entrenar un agente como a un empleado nuevo [15:47–16:42]
- Empieza con tareas pequeñas, míralo trabajar, corrige errores, **añade la corrección a la memoria** y amplía el alcance a medida que crece tu confianza.
- Correcciones típicas: si el agente de prospección escribe una primera línea falsa, añade la regla al repositorio; si el de contenido escribe introducciones genéricas de IA, dale tres ejemplos buenos y tres malos; si el de verdad del cliente afirma algo sin evidencia, añade la regla «toda perspectiva necesita cita, enlace o fuente».
- Cada corrección pasa a formar parte del sistema: así se acumula el valor.

## 5. Primer memo «qué nos dice el mercado» [18:31–20:21]
- Salida: un archivo markdown (`what-the-market-is-telling-us.md`) que se actualiza cada mañana o semana según el volumen de señal.
- Lee: llamadas de venta, tickets de soporte, notas de bajas, movimientos de pagos, notas del CRM y, si el producto es de consumo, datos sociales.
- Su trabajo: **mostrar qué cambió** (por ejemplo, los compradores usan una frase distinta que hace un mes, o los usuarios de prueba se atascan antes de invitar a un compañero).
- Exige fragmentos de citas, enlaces a tickets y conteo de eventos. No quieres un resumen vago («los clientes quieren mejor colaboración»); quieres algo que haga al negocio «más difícil de engañar».
- Ejemplo del autor (empresa de software para contratistas de climatización): «cinco llamadas de esta semana mencionaron el despacho de emergencias, pero las llamadas que convirtieron hablaron de seguimientos perdidos después de que el técnico se fue».

## Entregable
Estructura de carpetas con contenido real, primer memo con evidencia, ficha del primer agente y regla de correcciones.
