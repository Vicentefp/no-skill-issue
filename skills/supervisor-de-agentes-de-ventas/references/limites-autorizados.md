# Límites autorizados del supervisor (plantilla)

`[complemento]`. Se aprueban **una vez** por el usuario.

| Tema | Qué se autoriza | Por defecto si no se llena |
|---|---|---|
| Acceso | Qué conversaciones y datos puede leer, y cuáles no (p. ej., pagos) | Solo conversaciones ya registradas, sin datos de pago |
| Qué puede cambiar | Orden/redacción de preguntas, tono, ejemplos, horarios dentro de franjas | Nada: solo informa |
| Qué requiere aprobación | Afirmaciones, precio, descuentos, canales, identidad, consentimiento, presión, frecuencia, datos | Todo lo anterior |
| Pruebas | Batería de prospectos simulados y porcentaje de tráfico para pruebas | Solo simulados, 0 % de tráfico real |
| Pausa y reversión | Puede pausar y revertir un agente ante un fallo de seguridad | Sí |
| Contacto | **No contacta a leads** | Siempre |
| Avisos | A quién avisa y cuándo (fallos graves, límites alcanzados, informe semanal) | Informe semanal y alertas graves |
| Datos | Retención de transcripciones y qué se anonimiza | Anonimizar y mínimos |
| Registro | Dónde se guarda el registro de cambios y de lecciones; inmutable | Un archivo con versión |

**Nunca**: modificar sus propios límites o permisos, ocultar un fallo, ni tocar claves, pagos o datos de tarjeta.
