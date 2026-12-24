"""Muestra la carpeta de la biblioteca de skills, esté donde esté.

Uso: python buscar_biblioteca.py [carpeta donde buscar ...]
Sin argumentos revisa la carpeta actual y sus superiores, y después la del usuario.
La reconoce porque tiene skills-index.json junto a .git. Imprime una ruta por línea.
Sale con 1 si no encuentra ninguna.
"""
import os
import sys
from pathlib import Path

OMITIR = {"AppData", "Library", "node_modules"}
NIVELES = 6  # shortcut: no mira más abajo, subir si la biblioteca queda más adentro


def es_biblioteca(carpeta):
    return (carpeta / "skills-index.json").is_file() and (carpeta / ".git").exists()


def buscar(raiz):
    for actual, carpetas, _ in os.walk(raiz):
        carpeta = Path(actual)
        if es_biblioteca(carpeta):
            yield carpeta
        # Las carpetas ocultas guardan las copias que descargan los plugins, no la original.
        if (carpeta / ".git").exists() or len(carpeta.relative_to(raiz).parts) >= NIVELES:
            carpetas.clear()
        carpetas[:] = [c for c in carpetas if c not in OMITIR and not c.startswith(".")]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    raices = [Path(r).expanduser().resolve() for r in sys.argv[1:]]
    if not raices:
        aqui = Path.cwd()
        cercana = next((c for c in (aqui, *aqui.parents) if es_biblioteca(c)), None)
        if cercana:
            print(cercana.as_posix())
            return 0
        raices = [Path.home()]
    rutas = sorted({c.as_posix() for r in raices for c in buscar(r)})
    print("\n".join(rutas) or "No encontré la biblioteca.", file=sys.stdout if rutas else sys.stderr)
    return 0 if rutas else 1


if __name__ == "__main__":
    sys.exit(main())
