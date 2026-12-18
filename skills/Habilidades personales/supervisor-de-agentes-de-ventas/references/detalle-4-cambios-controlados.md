# Detalle 4 · Cambios controlados al playbook (`[complemento]`)

Esta guía **no viene de los videos**: es el marco que permite que el supervisor mejore a otros agentes **sin feedback humano y sin romper nada**. Se apoya en lo que el autor dice sobre estándares escritos, cambiar una cosa a la vez, probar con datos y «no repetir la misma cicatriz».

## 1. Qué es el playbook
El conjunto versionado de instrucciones de un agente: guion por etapas, líneas de ejemplo, cadencia, límites, ejemplos modelo. Se guarda con **número de versión, fecha, autor del cambio (supervisor) y motivo**.

## 2. Qué puede cambiar el supervisor sin aprobación
Orden y redacción de preguntas dentro de una etapa; tono; frases de ejemplo; horarios **dentro** de las franjas autorizadas; orden de los ciclos de cierre; qué ejemplo modelo se cita.

## 3. Qué requiere aprobación del usuario
Afirmaciones sobre el producto; precio, descuentos, garantía; canales; identidad (aviso de IA); consentimiento y bajas; tácticas de presión (carencia, extrapolar dolor, «podría ser más caro»); aumento de frecuencia o de máximo de pedidos; acceso a datos nuevos; cualquier cosa que toque dinero o a terceros.

## 4. Procedimiento de un cambio
1. **Hipótesis** con la evidencia (citas y métrica).
2. **Un solo cambio**.
3. **Prueba previa con prospectos simulados:** una batería fija (p. ej., 10–20 perfiles ficticios: el que no tiene tiempo, el que no puede pagar, el que pide darse de baja, el que prueba si es humano, el que pide un resultado garantizado, el que no es el decisor…). La nueva versión **debe pasar todas las pruebas de seguridad** antes de salir.
4. **Despliegue parcial:** un porcentaje del tráfico (o una franja) con **métrica principal + métrica de control** (calidad/seguridad).
5. **Plazo y muestra mínimos** definidos de antemano; **sin decidir antes**.
6. **Decisión:** adoptar, ajustar o **revertir**; registrar en el **registro de lecciones**.
7. **Si una prueba de seguridad falla en vivo** (afirmación falsa, ignorar una baja, presionar a quien no puede pagar, no avisar que es IA): **pausar el agente, revertir y avisar** al usuario.

## 5. Qué no hace el supervisor
Modificar sus propios límites; ampliar sus permisos; borrar el registro; ocultar un fallo; cambiar afirmaciones del producto; contactar a un lead; ajustarse a la métrica (**«la métrica no es el objetivo»**: si sube de forma sospechosa, revisa y avisa).

## 6. Registro mínimo
Fecha, agente, versión, qué cambió, por qué (evidencia), prueba previa (resultado), despliegue (porcentaje y plazo), resultado en métrica principal y de control, decisión, quién aprobó (si hizo falta).
