#!/usr/bin/env python3
"""Descarga una página web y guarda su texto completo (sin resumir) en un archivo.

Uso:
    python extraer_texto.py <URL> <archivo_salida.md>

Solo usa la biblioteca estándar. Conserva encabezados (#), listas (-) y párrafos.
Descarta scripts, estilos, navegación, pie de página y formularios.
"""
from __future__ import annotations

import sys
import urllib.request
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "nav", "footer", "header", "form", "svg", "aside", "iframe"}
BLOCK = {"p", "div", "section", "article", "br", "tr", "blockquote", "pre", "figcaption", "table"}
HEADINGS = {"h1": "# ", "h2": "## ", "h3": "### ", "h4": "#### ", "h5": "##### ", "h6": "###### "}


class Extractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.skip_depth = 0
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip_depth += 1
        elif tag == "title":
            self._in_title = True
        elif self.skip_depth == 0:
            if tag in HEADINGS:
                self.out.append("\n\n" + HEADINGS[tag])
            elif tag == "li":
                self.out.append("\n- ")
            elif tag in BLOCK:
                self.out.append("\n\n")

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip_depth:
            self.skip_depth -= 1
        elif tag == "title":
            self._in_title = False
        elif self.skip_depth == 0 and (tag in HEADINGS or tag in BLOCK):
            self.out.append("\n")

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif self.skip_depth == 0:
            core = " ".join(data.split())
            if not core:
                if data and self.out and not self.out[-1].endswith((" ", "\n")):
                    self.out.append(" ")
                return
            lead = " " if data[0].isspace() else ""
            trail = " " if data[-1].isspace() else ""
            self.out.append(lead + core + trail)

    def text(self) -> str:
        raw = "".join(self.out)
        lines = [ln.rstrip() for ln in raw.splitlines()]
        cleaned: list[str] = []
        for ln in lines:
            if ln.strip() or (cleaned and cleaned[-1].strip()):
                cleaned.append(ln.strip() if not ln.startswith(("#", "- ")) else ln)
        return "\n".join(cleaned).strip() + "\n"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    url, dest = sys.argv[1], sys.argv[2]
    if not url.lower().startswith(("http://", "https://")):  # urllib también abriría file://
        print("ERROR: solo se admiten direcciones http:// o https://", file=sys.stderr)
        return 2
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; text-extractor)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        html = resp.read().decode(charset, errors="replace")
    parser = Extractor()
    parser.feed(html)
    body = parser.text()
    header = f"<!-- fuente: {url} -->\n# {parser.title.strip()}\n\n" if parser.title.strip() else f"<!-- fuente: {url} -->\n"
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(header + body)
    words = len(body.split())
    print(f"OK: {words} palabras guardadas en {dest}")
    if words < 200:
        print("AVISO: muy poco texto; la página puede requerir JavaScript o inicio de sesión. Usa el navegador integrado (get_page_text) o pide el texto al usuario.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
