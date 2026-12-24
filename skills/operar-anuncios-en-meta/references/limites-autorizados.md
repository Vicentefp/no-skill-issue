# Límites autorizados del agente de anuncios (plantilla)

`[complemento]`. Se aprueban **una vez** por el usuario. Dentro de estos límites el agente actúa; fuera, propone y espera aprobación.

| Tema | Qué se autoriza | Por defecto si no se llena |
|---|---|---|
| Acceso a la cuenta | **Nunca** maneja contraseñas; usa un acceso delegado que el usuario cree o ejecuta el usuario | Solo borradores y recomendaciones |
| Gasto | Tope diario y mensual por campaña y total; paso máximo de escalado (por defecto +20 %/día) | 0 |
| Qué puede cambiar | Presupuesto dentro del tope, pausar, duplicar iteraciones | Nada (solo propone) |
| Publicar | Qué anuncios puede publicar y con qué aprobación | No publica |
| Datos al píxel | Qué evento se informa y con qué umbral; **sin datos personales sensibles** | Solo el evento estándar sin detalle |
| Afirmaciones | Qué se puede decir; **ingresos y resultados no se prometen** | Solo hechos verificables |
| Pruebas | Capturas, casos y testimonios reales que puede usar | Ninguno |
| Segmentación | **Sin segmentar ni excluir por características protegidas**; categorías especiales (vivienda, empleo, crédito) revisadas | Revisión humana de cada categoría especial |
| Creativos | Qué formatos y quién los produce (el agente no graba ni genera video salvo herramienta autorizada) | Solo briefs y guiones |
| Escalar | Qué escala siempre: gasto sobre el tope, rechazo de anuncios, cierre de cuenta, quejas, temas legales | Todos |
| Registro | Dónde queda cada decisión con su regla y su dato | Un archivo por campaña |

**Nunca**: contraseñas, datos de pago de la cuenta de anuncios, aceptar términos de la plataforma por el usuario, ocultar un fallo o inventar pruebas.
