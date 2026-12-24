# no-skill-issue

19 skills en español en un solo plugin, `no-skill-issue`: negocio, ventas, contenido, análisis de videos y creación de skills.

## Complementos

Son de otros autores y no vienen incluidos: instala cada uno desde su repositorio. En Claude web, usa Add > Add marketplace con el nombre del repositorio, solo para los de la primera tabla.

### Con marketplace

| Plugin | Para qué sirve | Instalar en Claude Code |
|---|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) | Resuelve cada tarea con el mínimo código necesario | `claude plugin marketplace add DietrichGebert/ponytail`<br>`claude plugin install ponytail@ponytail` |
| [brag](https://github.com/latent-spaces/brag) | Video corto de lanzamiento de un proyecto o una web | `claude plugin marketplace add latent-spaces/brag`<br>`claude plugin install brag@brag` |
| [codex](https://github.com/openai/codex-plugin-cc) | Delega tareas y revisiones de código a Codex | `claude plugin marketplace add openai/codex-plugin-cc`<br>`claude plugin install codex@openai-codex` |
| [instagram-agent](https://github.com/Jakeschincariol/instagram-agent-skill) | 13 skills `ig-*` para Instagram | `claude plugin marketplace add Jakeschincariol/instagram-agent-skill`<br>`claude plugin install instagram-agent@instagram-agent-skill` |
| [antislop](https://github.com/miqdadbadjuber/anti-slop) | 7 skills `antislop*` contra código, textos y diseños genéricos (incluye un conector local de contraste) | `claude plugin marketplace add miqdadbadjuber/anti-slop`<br>`claude plugin install antislop@anti-slop` |
| [humanizer](https://github.com/blader/humanizer) | Quita señales de texto escrito por IA | `claude plugin marketplace add blader/humanizer`<br>`claude plugin install humanizer@humanizer` |
| [agent-reach](https://github.com/Panniantong/Agent-Reach) | Lee YouTube, GitHub y otras plataformas (necesita su programa) | `claude plugin marketplace add Panniantong/Agent-Reach`<br>`claude plugin install agent-reach@agent-reach` |
| [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | Pautas para programar con cuidado | `claude plugin marketplace add multica-ai/andrej-karpathy-skills`<br>`claude plugin install andrej-karpathy-skills@karpathy-skills` |

### Sin marketplace

| Skills | Para qué sirve | Instalar |
|---|---|---|
| [viral-*](https://github.com/vyralcontent/content-skills) | 7 skills de video corto para TikTok, Reels y Shorts (mencionan un producto de pago del autor) | `npx skills@1.12.2 add vyralcontent/content-skills --skill "*" -g -a claude-code` |
| [agent-desktop](https://github.com/vercel-labs/agent-desktop) | Maneja programas de escritorio (necesita `npm i -g agent-desktop`) | `npx skills@1.12.2 add vercel-labs/agent-desktop --skill agent-desktop -g -a claude-code` |
| [reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer) | Crea clientes de la API de un sitio (necesita `uv tool install reverse-api-engineer`) | `npx skills@1.12.2 add kalil0321/reverse-api-engineer --skill reverse-api-engineer -g -a claude-code` |

### Programas

No son skills: se instalan en un computador y no funcionan en Claude web.

| Programa | Para qué sirve | Instalar |
|---|---|---|
| [SkillSpector](https://github.com/NVIDIA/SkillSpector) | Revisa la seguridad de una skill antes de instalarla | `uv tool install --python 3.13 skillspector` |
| [Freefall](https://github.com/walidboulanouar/freefall) | Maneja el computador por voz (Windows y Linux en versión preliminar) | [Descargas oficiales](https://github.com/walidboulanouar/freefall/releases) |

### Investigación en IA

[AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) reúne 98 skills en 23 plugins (vLLM, DeepSpeed, LangChain y otros). Agrega el marketplace e instala solo la categoría que necesites, por ejemplo `rag`:

```
claude plugin marketplace add Orchestra-Research/AI-Research-SKILLs
claude plugin install rag@ai-research-skills
```

## Claude (web y app)

Personalizar > Plugins > Add > Add marketplace, pega `Vicentefp/no-skill-issue` y agrega `no-skill-issue`. Si el repositorio es privado, conecta tu cuenta e instala la app de Claude para GitHub cuando lo pida.

## Claude Code

```
claude plugin marketplace add Vicentefp/no-skill-issue
claude plugin install no-skill-issue@vicente-figueroa
```

## Codex

```
codex plugin marketplace add Vicentefp/no-skill-issue
codex plugin add no-skill-issue@vicente-figueroa
```

## Cursor

Customize > From GitHub Repository, y elige este repositorio. También puedes usar el instalador común, desde la carpeta de tu proyecto:

```
npx skills@1.12.2 add Vicentefp/no-skill-issue --agent cursor --skill "*"
```

## Hermes

Clona el repositorio y agrega su carpeta `skills` a `config.yaml` de Hermes:

```yaml
skills:
  external_dirs:
    - C:/ruta/al/repositorio/skills
```

Actualiza con `git pull`. Hermes puede modificar las skills de esa carpeta si se lo pides.

## Fuentes y licencias

El contenido propio de este repositorio usa la [licencia MIT](LICENSE). Tres skills adaptan proyectos de otros autores y conservan su licencia:

- `ver-video`: [bradautomates/claude-video](https://github.com/bradautomates/claude-video), MIT. Los scripts son en su mayoría del original.
- `find-skills`: [vercel-labs/skills](https://github.com/vercel-labs/skills), MIT. Traducida y modificada.
- `crear-skill`: [skill-creator de Anthropic](https://github.com/anthropics/skills), Apache 2.0. Traducida y modificada.

Las 15 skills de negocio, ventas y contenido son resúmenes y procedimientos redactados a partir de videos y cursos públicos o aportados por el autor del repositorio. No incluyen las transcripciones. Cada una cita su origen en `references/fuentes.md`. Este proyecto no está afiliado a los autores de esos materiales ni cuenta con su respaldo, y sus cifras no están verificadas. Si eres autor de alguna fuente y quieres corregir o retirar algo, abre un issue.

Los complementos conservan la licencia de sus autores en sus repositorios.
