# Plantilla: ficha de conocimiento

Rellénala a partir de las fuentes. Cada afirmación lleva su cita de origen. Lo que no esté en la fuente se marca `HUECO` o `[complemento]`.

Formatos de cita: `[video 03:12]`, `[video 03:12, fotograma]`, `[artículo §"Título de sección"]`, `[pdf p.7]`, `[usuario]`. Si hay varias fuentes, antepón su número: `[F2 05:40]`.

```markdown
# Ficha: <nombre del método / proceso / estándar>

## Fuentes
- F1: <título> — <autor/canal> — <URL o ruta> — <duración/extensión> — capturado <fecha>
- F2: ...

## Qué enseña (1–2 frases)
<proceso/estándar y para qué sirve, a quién va dirigido>

## Resultado esperado
<qué produce el proceso cuando se aplica bien: un entregable, una decisión, un estado>

## Prerrequisitos y herramientas
- <herramienta / dato / acceso necesario> [cita]

## Pasos / reglas (en orden)
1. **<paso>**: <qué se hace, parafraseado> — *Por qué:* <razón dada por la fuente o HUECO> [cita]
   - Detalle / sub-pasos: ...
2. ...

## Puntos de decisión
- Si <condición> → <acción> [cita]

## Criterios de calidad (checklist)
- [ ] <criterio verificable> [cita]

## Errores comunes / antipatrones
- <error> → <cómo evitarlo> [cita]

## Plantillas, fórmulas y ejemplos
- <plantilla o fórmula, parafraseada; cita literal corta solo si es imprescindible> [cita]
- Ejemplo bueno: ... / Ejemplo malo: ... [cita]

## Vocabulario propio
- **<término>**: <definición según la fuente> [cita]

## Opinión vs regla
- Regla (obligatorio según el autor): ...
- Preferencia / anécdota: ...

## Huecos, ambigüedades y contradicciones
- HUECO: <qué falta> — ¿Preguntar al usuario? sí/no
- CONTRADICCIÓN: F1 dice X [cita], F2 dice Y [cita]

## Complementos propuestos (no están en la fuente)
- [complemento] <qué añadirías y por qué> — requiere visto bueno del usuario
```

Consejos de extracción:
- **Videos:** el autor suele numerar los pasos de palabra ("primero", "lo segundo", "el error más común") y mostrarlos en pantalla. Cruza la transcripción con los fotogramas. Si dice "fíjate aquí" o "como ves", vuelve a ejecutar `/ver-video` con `--timestamps` en esos momentos.
- **Artículos:** los encabezados, las listas numeradas y los recuadros "tip" o "error común" son la estructura. Ignora la publicidad, las llamadas a suscribirse y las secciones sin relación.
- **Contenido promocional:** separa el método útil de la venta del curso o producto. La skill captura el método, no el anuncio.
