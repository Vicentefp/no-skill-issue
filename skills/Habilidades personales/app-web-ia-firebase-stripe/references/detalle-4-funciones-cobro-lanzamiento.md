# Fases 7–9: funciones en la nube, cobro con Stripe y salida en vivo

Citas: minuto del video (capítulos 9, 10 y 11; episodios 8, 9 y 10). Cifras, precios y ejemplos: del autor.

## 1. Funciones en la nube (episodio 8) [4:37:25–5:15:41]
- **Qué es:** código que se ejecuta en un servidor de la nube (Google/AWS). Toda lógica pesada o secreta (IA, descuentos de saldo, cobros) va aquí, **nunca en el cliente**. Ejemplo corregido: el código de IA que el constructor dejó en el front (`gemini service`) se mueve al back.
- **CRUD:** crear, leer, actualizar y borrar. Cada acción del producto es una función: «crear proyecto», «borrar proyecto», «actualizar ajustes», «editar con IA».
- **Registros (logs):** tantos como puedas; el usuario no los ve (a diferencia de la consola del navegador) y te ayudan a entender qué falló. Pide emojis de éxito/error si te gustan.
- **Tiempo máximo (timeout):** por defecto 60 s; sube según la tarea (en el ejemplo 120–180 s para ediciones con IA que tardan 20–30 s). El máximo ronda 9 minutos; en la práctica, menos de 3 minutos y, si puedes, 60 s. Cuanto más dura, más cuesta y peor experiencia.
  - **Alinea front y back:** la animación de carga debe terminar cuando termine el timeout del back (o cuando lleguen los datos). Si falla o se agota: mostrar «reintentar», explicar que se **reembolsaron los créditos**.
  - **Pendiente en el back:** un dato `pending` en Firestore evita que, con dos dispositivos o recargando la página, se dupliquen ediciones; se combina con la caché local.
- **Memoria:** 128/256 MB por defecto; hasta 16 GB o más. Se paga tiempo **y** memoria. Ajusta la función al tamaño del trabajo (ejemplo: videos pequeños a una función de 4 GB y grandes a 16 GB) para no pagar de más.
- **Segunda generación:** usa siempre la más reciente (el asistente a veces cae en la primera). TypeScript, JavaScript o Python según el caso.
- **Tipos de función:** HTTP «callable» (la mayoría: acción del usuario, una sola vez); **programada (pub/sub)** sin entrada del usuario, a una hora fija (ejemplo: cada día 5 min antes de medianoche para renovar créditos según el ciclo de facturación; **nunca cada 5 minutos**: da cargos altos); al crear usuario (`onCreate`); escucha de cambios en un documento. Para empezar, basta con HTTP callable y programadas.
- **Redeployar en local:** al cambiar archivos del back, **reinicia emuladores y reconstruye funciones** (`npm run kill`). Si sospechas código viejo: pide un log que identifique «versión fresca» y revisa el log de funciones del emulador.
- **Errores en interfaz:** todo lo que pueda fallar necesita estado de interfaz: archivo demasiado grande (por ejemplo > 20 MB), tipo no permitido, timeout, falta de saldo. En V1 un «reintentar» genérico basta; pide «captura todos los errores y muéstralos». Maneja **valores nulos** (ejemplo: una fórmula de minutos ahorrados rompía la carga con una cuenta nueva sin datos: «si no existe el dato, usa 0»).
- **Antispam y límites:**
  - **Debounce:** en cualquier botón que cambie datos del back, espera ~300 ms antes de enviar (mayor para operaciones pesadas); evita cientos de invocaciones.
  - **Límite de tasa (rate limit) por plan:** ejemplo gratis 5 peticiones/minuto, creador 10, agencia 15; el límite del proveedor del modelo (niveles de uso) también aplica.
- **Reglas de seguridad:** al crear una ruta nueva revisa reglas de Firestore y Storage; el error es «sin permiso».
- **Eliminar cuenta (clave):** ofrécelo en ajustes (con doble confirmación): borra datos de Firestore y Storage de ese UID, pero **desactiva** (no elimines) la cuenta de autenticación, para que no vuelva a registrarse con el mismo correo y recibir créditos gratis. Evita correos de soporte y trabajo manual.
- **Coste:** invocaciones gratis hasta 2 millones al mes y 0,40 USD por millón adicional (cifras del autor; verifica en la tarifa vigente). Lo que más cuesta es la llamada al modelo de IA.
- Conectar con una API de IA es mucho más simple que construir un modelo propio.

## 2. Cobro con Stripe (episodio 9) [5:15:49–5:59:14]
**Decisión:** pago único (más fácil) o recurrente. Stripe sin sitio en línea: se puede usar el **entorno de pruebas (sandbox)**.

1. **Cuenta y sandbox (el usuario):** crea la cuenta de Stripe, un sandbox y productos.
2. **Productos por unidad, no por plan.** En vez de un producto por cada plan, crea el precio de **una unidad** (ejemplo: 1 «hay bell» = 1,20 USD/mes con 10 unidades por edición; mensual y anual). Así, cambiar precios solo toca cuatro IDs. Necesitas **cuatro precios** si tienes dos niveles con mensual y anual (creador mensual, creador anual, agencia mensual, agencia anual). Muestra conversión a otras monedas en la página (opcional). La cantidad la calcula tu función (ejemplo: 1 000 unidades = 12 USD). El anual con ~16 % de descuento. Evita cruces entre niveles: el máximo del plan bajo debe empujar al alto.
3. **Cómo fijar el precio:** averigua tu coste por acción (ejemplo: edición ~4 centavos con un modelo y ~14 con otro); pide al asistente que calcule coste de la API de IA + funciones + almacenamiento (con su documentación actual). **Margen objetivo:** con tu primera app apunta a 50–60 %, no 90 % (el autor ~70 %). **Nivel gratis:** déjalo, aunque cueste dinero: el usuario prueba el valor, reduce reembolsos y compartir en redes es publicidad gratuita («prefiero gastar 500 USD en usuarios gratuitos que en anuncios»). Pago único opcional con sobreprecio fuerte (~120 %) para quien teme suscribirse. Precios redondos (12, 99) y psicología del precio (el efecto de terminar en .99).
4. **Variables de entorno (`.env`):** URL base de Firebase (local: localhost), cuatro IDs de precio (se copian del menú de tres puntos del producto: «Copiar ID del precio»; no el ID de otro lado), clave secreta de Stripe (`sk_test…`; **nunca compartir**; en producción `sk_live…`) y secreto del webhook.
5. **Webhook (destino de eventos):** añade destino en Stripe con la versión de API más reciente y **nueve eventos**: `checkout.session.completed`, `customer.updated`, `customer.subscription.created`, `…deleted`, `…updated`, `invoice.payment_action_required`, `invoice.payment_failed`, `invoice.payment_succeeded`, `invoice.upcoming`. (Comprobado en pantalla en el minuto 5:37:50–5:38:03.) Punto final: `https://<región>-<id-proyecto>.cloudfunctions.net/stripeWebhook`; el secreto empieza con `whsec_`.
6. **Dos funciones:** (1) `processCheckout`/crear sesión de checkout (recibe nivel, cantidad y ciclo mensual/anual; fija URL de éxito → estudio y de cancelación → página de precios); (2) `stripeWebhook` (recibe todos los eventos; **es el código más valioso: carga toda la documentación posible y piensa en cada caso**: renovación mensual de créditos, cancelación (baja a plan gratis y no vuelve a reponer los créditos del plan de pago), fallo de pago, actualización de tarjeta).
7. **Prueba local con Stripe CLI:** en un tercer nodo (aparte del front y los emuladores) ejecuta el reenvío de eventos del CLI a tu endpoint local; sin eso el webhook falla en local. Tarjeta de prueba **4242 4242 4242 4242** (fecha futura, cualquier CVC); hay otras para fallos. Usa la **simulación** del cliente en el sandbox (avanzar el tiempo 1 mes) para ver la renovación, pagos fallidos y cambio de método.
8. **Datos de facturación:** documento `billing/subscription` con plan, ciclo, IDs de Stripe, método de pago; el front muestra «agency plan» aunque se guarde `agency`.
9. **Interfaz:** estado activo, pago fallido, cancelado, **sección de facturación** (facturas, actualizar tarjeta, próxima renovación, cambiar o cancelar plan), uso de créditos visible. Inspírate en cómo lo hacen servicios de IA conocidos. Puedes personalizar el checkout hospedado de Stripe (colores y logo); el autor lo recomienda por la confianza que da.
10. **Producción:** replica todo con claves **live**, URL real y webhook real; **compra tu propio servicio con una tarjeta real** (es el único camino que genera dinero: pruébalo). Si cambias precios más tarde, deja a los suscriptores actuales con el precio anterior (*grandfathering*).
11. Aprendizaje: el autor tardó ~8 h; un principiante, de 3 a 5 días.

## 3. Salida en vivo (episodio 10) [5:59:14–6:17:55]
- **Ritmo:** construir rápido, pero no código malo. El autor tardó 33 días a tiempo completo (antes habría tomado de 3 a 6 meses); **antes de lanzar tu aplicación en un día, revisa** la base de datos, rutas, Stripe… Antes de la v1 el código es «arcilla húmeda»: aprovecha para rehacer rutas sin migrar usuarios.
- **Prueba antes de empujar usuarios:** lanza y deja que las funciones programadas corran unos días.
- **Pasos finales:** ajustar marca en Google Cloud (pantalla de consentimiento) y claves; variables de entorno de producción; URL real.
- **Página de mantenimiento con interruptor:** documento `config/maintenance` con un booleano; el front lee el valor y muestra «en mantenimiento» a todos los usuarios con sesión, sin desplegar; se usa para emergencias y actualizaciones programadas (anunciadas por correo).
- **Conseguir usuarios:** el autor solo prueba el algoritmo de X (un post con 11 mil impresiones) y promete un video posterior; no da método. No cubre anuncios de pago.
- **Otros recursos que menciona:** centro de ayuda propio que reemplaza a un servicio de soporte de pago, video de demostración y siguiente serie de apps móviles (Flutter). Se omiten por no ser procedimiento.
- **Argumento final del autor** («cualquiera puede programar con IA»): opinión suya; no es parte del método.

## Pausas obligatorias
Cuentas de Google/Firebase/Stripe/GitHub, plan Blaze y facturación, claves de API y secretos, tarjeta real de la prueba final: las hace el usuario. La skill no escribe secretos en el chat ni en archivos versionados.
