# Detalle 3 · Métricas pareadas, tabla de causas y decisiones (videos de ventas, 12 reglas y charla de marca)

Citas: `[S]` video de ventas; `[R]` video de 12 reglas; `[M]` charla de marca. Del autor salvo `[complemento]`.

## 1. Pares de métricas (cantidad con calidad) [M 1:07:03–1:07:24; M 2:17:52–2:18:15; R 4:58–5:34]
| Cantidad | Calidad que la acompaña |
|---|---|
| Conversaciones o intentos | Conversaciones >3 minutos; reservas calificadas |
| Reservas | Asistencia y cierre |
| Cierres | Margen y retención del cliente nuevo |
| Mensajes enviados | Respuestas calificadas (ver `investigar-mercado-con-ia`) |
| Velocidad de respuesta | Satisfacción/aceptación de la conversación |
Regla del autor: **una métrica sola se puede inflar** (vistas por vistas); el par controla ambos lados. Aplica a todo departamento.

## 2. Tabla de causas por etapa (resumen)
Detalle en `agente-calificador-de-leads` (`detalle-3`) y `agente-cerrador-de-ventas` (`detalle-3`). El supervisor aplica esta lógica en orden:
1. **¿La oferta es mala?** (nadie compra aunque la conversación vaya bien) → arreglar la oferta, no al agente (`mejorar-modelo-de-negocio`).
2. **¿La persona no está lista?** (llamadas largas, demasiadas preguntas, varias llamadas) → más marco previo, agenda de varias llamadas y pruebas entre llamadas.
3. **Si es de venta**, qué etapa: **contacto** (sistema: horario, lista, reputación), **contacto→conversación** (mal inicio), **conversación→reserva** (descubrimiento sin estado deseado u obstáculo), **asistencia** (calificación, plazo, hora, video no visto), **llamada→cierre** (intro/descubrimiento/propuesta/cierre).
4. **Mide cada etapa, corrige una cosa y vuelve a medir.**

## 3. Datos del autor para contextualizar (no son metas) 
- Embudo de un negocio de ticket alto: reserva **≥ 70 % de asistencia**; **5 reservas : 1 cierre** (algunos con 2,5:1 a 3:1); más de 30 % puede **cerrar con el primer pedido** y otro tanto con los universales (80 % acumulado) [S 1:09:48–1:10:33; 2:41:41].
- **Cierre** del 35 % para un vendedor presencial con proceso correcto; si es **mayor**, subir precio; si es **menor**, arreglar proceso antes de bajarlo [R 56:49–57:03] (ver `mejorar-modelo-de-negocio`).
- **Lead respondido en 60 s**; calendario ~70 % de utilización (humanos).
- `[complemento]` **Calibración:** las metas son **del negocio del autor** (EE. UU., ticket alto); el supervisor construye **su línea base** con datos propios y compara contra ella, no contra estos números.

## 4. Retroalimentación a marketing [S 2:30:21–2:31:23]
Informar a marketing de la **calidad de los leads** (patrones raros, contactos falsos, ausencia de «dolor»). Es una de las funciones más importantes del gerente: **el problema puede estar arriba del embudo**.

## 5. Decisiones que el supervisor toma solo y cuáles escala
| Decisión | Quién |
|---|---|
| Ajustar el orden o la redacción de preguntas, el tono, el orden de mensajes dentro de la cadencia | El supervisor (con prueba y registro) |
| Cambiar horarios dentro de las franjas autorizadas | El supervisor |
| Añadir ejemplos al playbook | El supervisor |
| Cambiar **afirmaciones** del producto, precio, descuentos, garantía, canal, identidad, consentimiento o tácticas de presión | **Escala** al usuario |
| Pausar un agente por riesgo o por fallo de seguridad | El supervisor (aviso inmediato) |
| Revertir una versión | El supervisor |
| Cambios de oferta o modelo | Escala; el modelo lo mejora `mejorar-modelo-de-negocio` |
