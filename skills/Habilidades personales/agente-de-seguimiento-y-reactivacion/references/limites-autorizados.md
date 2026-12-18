# Límites autorizados del agente de seguimiento (plantilla)

`[complemento]`. Se aprueban **una vez** por el usuario. Dentro de estos límites el agente actúa sin preguntar; fuera de ellos se detiene, registra el caso y sigue con otro.

| Tema | Qué se autoriza | Por defecto si no se llena |
|---|---|---|
| Canales | Voz, SMS, correo, chat que puede usar y para qué (recordatorio, valor, reoferta) | Ninguno (solo borradores) |
| Permiso de contacto | Quiénes pueden ser contactados y hasta cuándo (60 días por defecto en pipeline) | Solo quien escribió primero |
| Frecuencia | Máx. de mensajes por día y por semana; semana 1 / semana 2 | 1 por día, menos en semana 2 |
| Horarios | Franjas y zona horaria | Horario laboral del lead |
| Adelantar citas | ¿Puede proponer hacerla ahora? ¿con qué agente o persona? | No |
| Cancelar y reagendar | ¿Puede cancelar no confirmadas y ofrecer dos horarios? | No: escalar |
| Escasez real | Qué hechos permiten decir «alguien pide ese horario» o «se abrió un cupo» | Nunca decirlo |
| Pruebas | Testimonios y casos reales anonimizados que puede enviar | Ninguno |
| Escalera de valor | Cuántos peldaños y en qué plazos | Hasta 2 y solo con permiso |
| Referidos | Pedir sí/no; contactar solo con permiso del introductor | Pedir, no contactar |
| Identidad | Aviso de IA y de grabación | Siempre |
| Datos | Qué guarda y cuánto tiempo | Mínimos |
| Bajas | Respetar al instante todo «no me contactes» | Siempre |
| Escalamiento | Descuentos, reembolsos, quejas, temas legales o de salud, pagos | Todos |
| Registro | Dónde queda cada contacto y cada barrido de pipeline | Un archivo por agente |

**Nunca**: pedir o recibir datos de tarjeta o contraseñas, aceptar términos por el cliente, falsear remitente, ni inventar urgencia, escasez o pruebas.
