# no-skill-issue

52 skills en un solo plugin, `no-skill-issue`.

## Claude (web y app)

Personalizar > Plugins > Add > Add marketplace, pega `Vicentefp/no-skill-issue` y agrega `no-skill-issue`. Si el repositorio es privado, conecta tu cuenta e instala la app de Claude para GitHub cuando lo pida.

## Claude Code

```
claude plugin marketplace add Vicentefp/no-skill-issue
claude plugin install no-skill-issue@no-skill-issue
```

## Codex

```
codex plugin marketplace add Vicentefp/no-skill-issue
codex plugin add no-skill-issue@no-skill-issue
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

Actualiza con `git pull`. No uses `hermes skills tap add`: solo busca un nivel de carpetas y no encontrará estas skills. Hermes puede modificar las skills de esa carpeta si se lo pides.

## Licencias

Las skills descargadas conservan la licencia de sus autores, dentro de cada skill o en `licencias/`. El origen de cada una está en `skills-index.json`. La música de `brag` es de Sascha Ende (ende.app), CC BY 4.0.
