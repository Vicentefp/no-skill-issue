# Biblioteca de Skills

52 skills en un solo plugin, `biblioteca`.

## Claude (web y app)

Personalizar > Plugins > Add > Add marketplace, pega `Vicentefp/biblioteca-de-skills` y agrega `biblioteca`. Si el repositorio es privado, conecta tu cuenta e instala la app de Claude para GitHub cuando lo pida.

## Claude Code

```
claude plugin marketplace add Vicentefp/biblioteca-de-skills
claude plugin install biblioteca@biblioteca-de-skills
```

## Codex

```
codex plugin marketplace add Vicentefp/biblioteca-de-skills
codex plugin add biblioteca@biblioteca-de-skills
```

## Cursor

Customize > From GitHub Repository, y elige este repositorio. También puedes usar el instalador común, desde la carpeta de tu proyecto:

```
npx skills@1.12.2 add Vicentefp/biblioteca-de-skills --agent cursor --skill "*"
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
