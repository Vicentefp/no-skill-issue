# Herramientas y automatización (embudo, calendario, mensajes, CRM, paneles)

Citas: minuto del video del curso 1 (capítulos 11 a 13). Las herramientas son las del autor; sustituye por equivalentes. Objetivo: que cada lead tenga trazabilidad y que el equipo vea qué hacer.

## 1. Páginas
- El autor construye todas las páginas con una herramienta de IA que genera código a partir de texto (Lovable) [1:41:33]. Es una opción; una guía propia para ello no se incluye aquí.
- Registro de webinar: ventana emergente que captura los datos con un webhook, registra manualmente al lead en la herramienta de webinar y vuelca todos los datos con UTM en una hoja [1:21:45–1:22:18].
- Copy: busca copy ganador (funnel hacking), úsalo como base para la IA, que lo adapta a tu oferta y a quien habla; mejora los prompts con un sitio especializado (Prompt Cowboy) y estudia copywriting con creadores como KJ Rainey; el autor mantiene un banco de correos propios para adaptar [1:40:14–1:41:04].

## 2. Comunicación del equipo [1:41:59–1:42:54]
Canales mínimos en Slack o Discord: pagos correctos, pagos fallidos, procedimientos (SOP), ventas diarias, llamadas reservadas, resultado de llamadas, formularios de fin de día, y activos de la oferta. Con automatizaciones para llamadas reservadas y canceladas.

## 3. Formulario (Typeform) [1:43:02–1:45:07]
- Varía según el embudo: los de webinar son más cortos si van directo a reservar.
- Ejemplo de solicitud VSSL: tres preguntas de situación (dónde estás, tu meta, qué necesitas más) con casillas fáciles → nombre y correo → pregunta de capital (envía envío parcial para capturar el dato) → confirmar que está abierto a invertir → reservar.
- *Por qué ese orden:* primero respuestas fáciles; los datos de contacto, donde más gente abandona, vienen después.
- **Flujo condicional:** si la respuesta de capital es menor al mínimo → otra página final (comunidad gratuita o producto de bajo ticket). Si reserva → página posterior a la reserva.
- Calendario: conéctalo, publica el formulario y embébelo en la página con el código inline.

## 4. Calendario (Calendly) [1:45:07–1:47:09]
- Varios cerradores → evento de **reparto rotativo** con prioridad por host.
- Duración 45 minutos; huecos cada 60 minutos; 15 minutos de margen posterior.
- Define **ubicación** (si no, el lead no sabe dónde conectarse) y sincroniza la disponibilidad con los calendarios de los cerradores; los setters deben ver todos los calendarios y poder bloquear horas.
- Preguntas: reconfirma presupuesto y asistencia; pide el teléfono dos veces (hay una pregunta automática adicional) para los SMS.
- Flujos de trabajo (correo y SMS de recordatorio) se crean una vez y se añaden a cada evento; al terminar, redirección a la página de confirmación.
- Eventos separados: webinar y llamadas normales.

## 5. Automatización de mensajes (ManyChat) [1:47:09–1:47:59]
Disparador: usuario comenta en una publicación o reel, responde a una historia o envía una palabra clave → envía mensaje por Instagram → confirma que lo quiere (botón sí) → envía el enlace. Ejemplo: acceso a la repetición de un webinar y mensaje sobre bonos y descuento. Se usa también para entregar imanes de prospectos, y luego un setter continúa la conversación.

## 6. Automatizaciones (Zapier) [1:47:59–1:50:36]
- **Llamada reservada:** disparador «invitado creado» → buscar lead por correo → crear si no existe (nombre, correo, teléfono) → actualizar estado a «reservó» y la fuente del último contacto → crear oportunidad con la hora → (formato de fecha opcional) → mensaje a Slack/Discord con nombre, correo, teléfono, hora, presupuesto, preguntas, cerrador y UTM.
- **Formulario:** disparador nuevo envío → buscar lead → actualizar con las respuestas → mensaje al canal.
- **Pagos:** pago correcto / pago fallido → mensaje al canal.
- **UTM:** etiqueta cada enlace de entrada: fuente (YouTube), medio (descripción del video), contenido (código del video), campaña (embudo VSSL). Es lo que permite saber qué contenido o embudo vende y duplicarlo; menos importante al empezar, imprescindible para el panel.

## 7. CRM (Close o GHL) [1:50:36–1:53:50]
- **Campos personalizados:** respuestas del formulario, UTM, webinar visto, setter y cerrador.
- **Estados** (poco habitual, pero ordena el trabajo): por defecto, solicitud incompleta, solicitud sin reserva, solicitud de bajo presupuesto, reservó, no asistió o canceló, seguimientos, depósitos y planes de pago.
- **Vistas guardadas:** todos los leads de la comunidad gratuita; solicitudes calificadas de las últimas 72 h sin reserva (el setter llama a todos); registrados de un webinar → asistió → solicitó → reservó; depósitos. Cada una muestra el origen.
- **Flujo de correo «solicitó pero no reservó»:** se activa con el estado correspondiente (puesto por la automatización) y se cancela si pasa a descalificado, seguimiento, llamada reservada, pagado, ganado o perdido.
- Los correos y los flujos viven en el CRM.

## 8. Registro de resultados y panel [1:54:01–1:56:22]
- Formulario con lógica condicional (Airtable): fecha de llamada o pago, cerrador, setter, datos del cliente, resultado (depósito, descalificado, no asistió, cobro del resto, reprogramada), plan de pagos, embudo de origen, si vino de anuncio.
- Una automatización añade la fuente UTM; un canal de «resultado de llamada» refleja los cambios.
- Vistas por ventas y por embudo; panel en vivo: ejemplo del autor con 165 000 USD cobrados en un mes y más de 200 000 en ingresos; cerrador con 33,67 % de cierre y valor medio de 2 000 USD que aun así cobra más caja; caja por cerrador, programas cerrados, pago completo vs plan.
- Decisiones: invertir en las fuentes que venden, ajustar precio, atacar un cuello de botella de asistencia; **caja por reserva (500 USD) frente a coste por llamada (100 USD) ≈ 5× → escalar anuncios**.

## Entregable
Plano de la pila (qué herramienta hace qué), checklist de configuración por herramienta con los campos y estados concretos, esquema de las automatizaciones y del panel, y la convención de UTM.

## Límites
No configures cuentas ni conectes servicios sin autorización del usuario. Los SMS, WhatsApp y correos automáticos requieren consentimiento y cumplir la normativa. Estas guías describen una configuración, no la instalan.
