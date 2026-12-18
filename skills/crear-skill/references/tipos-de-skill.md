# Tipos de skill según lo que enseña el contenido

Elige uno, o combina dos si el usuario lo pide (por ejemplo, ejecutor + verificador).

| Tipo | Cuándo | Qué hace Claude con la skill | Núcleo del SKILL.md |
|---|---|---|---|
| **Ejecutor de proceso** | El contenido enseña un *cómo se hace* paso a paso (un flujo de trabajo, una receta técnica, un procedimiento) | Hace el proceso por el usuario | Pasos numerados con su porqué, entradas que pedir, decisiones, checklist final |
| **Revisor / auditor de estándar** | Enseña un *cómo debe ser* (normas, buenas prácticas, criterios de calidad, guía de estilo, checklist) | Evalúa un trabajo existente contra el estándar y propone correcciones | Lista de criterios con su severidad, formato de informe (criterio → cumple/no → evidencia → arreglo) |
| **Generador con plantilla** | Enseña una fórmula o estructura (copywriting, guiones, emails, prompts, documentos) | Produce contenido nuevo siguiendo la estructura | La plantilla, reglas de cada parte, ejemplos buenos/malos, variantes |
| **Guía / tutor** | El usuario quiere aprender o aplicar el método él mismo | Acompaña paso a paso, pregunta y valida cada etapa | Etapas, preguntas por etapa, criterios para avanzar |
| **Marco de decisión** | Enseña a elegir o diagnosticar (frameworks, matrices, árboles de diagnóstico) | Analiza la situación del usuario y recomienda | Variables a recoger, reglas de decisión, formato de recomendación |

## Plantilla base del SKILL.md generado

```markdown
---
name: <kebab-case>
description: <Qué hace en una frase, basada en el método "<nombre del método>" de <autor/fuente>>. Úsala cuando <situaciones y frases reales del usuario, 3–6 variantes>, aunque no mencione el método por su nombre.
---

# <Título legible>

<2–3 líneas: qué método aplica, de dónde viene (ver references/fuentes.md) y qué resultado produce.>

## Antes de empezar
<Datos que hay que pedir al usuario si faltan; prerrequisitos.>

## Proceso  (o "Criterios", "Plantilla", según el tipo)
1. **<Paso>**: <instrucción imperativa>. *Por qué:* <razón>.
   ...

## Decisiones
- Si <condición> → <acción>.

## Errores a evitar
- <error> → <alternativa>.

## Verificación antes de entregar
- [ ] <criterio de calidad de la fuente>
...

## Formato de salida
<estructura exacta del entregable, si aplica>

## Referencias
- `references/fuentes.md`: procedencia del método.
- `references/<detalle>.md`: lee esto cuando <situación>.
```

## Qué NO hacer en la skill generada
- No pegues la transcripción ni el artículo dentro de la skill. Parafrasea el método y cita la fuente.
- No conviertas anécdotas del autor en reglas.
- No ates la skill a los ejemplos concretos del video (nombres de su empresa, sus números); generalízalos.
- No pases de ~300 líneas en SKILL.md: lo largo va a `references/`.
