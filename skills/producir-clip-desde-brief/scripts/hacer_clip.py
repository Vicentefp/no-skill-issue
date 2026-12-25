"""Corta un tramo, lo deja vertical 1080x1920 y quema subtítulos. Necesita FFmpeg con libass.

python hacer_clip.py largo.mp4 clip.mp4 --inicio 12:04 --fin 12:41 --srt largo.srt
python hacer_clip.py largo.mp4 clip.mp4 --inicio 12:04 --fin 12:41 --titulo "Perdí todo en 3 meses"
python hacer_clip.py --probar
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ESTILO = "Fontname=Arial,Bold=1,Fontsize=13,Outline=2,Alignment=2,MarginV=70,MarginL=25,MarginR=25"
# libass usa aquí la numeración antigua: 6 es arriba al centro.
ESTILO_TITULO = ESTILO.replace("Alignment=2,MarginV=70", "Alignment=6,MarginV=40") + ",BorderStyle=3"


def segundos(t):
    if not re.fullmatch(r"(\d+:){0,2}\d+([.,]\d+)?", t):
        raise argparse.ArgumentTypeError(f"tiempo no válido: {t}")
    total = 0
    for parte in t.replace(",", ".").split(":"):
        total = total * 60 + float(parte)
    return total


def marca(s):
    ms = round(s * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def recortar_srt(texto, inicio, fin):
    """Deja solo los subtítulos del tramo, con el tiempo contado desde el inicio del clip."""
    salida = []
    for bloque in re.split(r"\n\s*\n", texto.replace("\r\n", "\n").strip()):
        m = re.search(r"([\d:,.]+)\s*-->\s*([\d:,.]+)[^\n]*\n(.+)", bloque, re.S)
        if m:
            a, b = max(segundos(m[1]), inicio), min(segundos(m[2]), fin)
            if a < b:
                salida.append(f"{len(salida) + 1}\n{marca(a - inicio)} --> {marca(b - inicio)}\n{m[3].strip()}\n")
    return "\n".join(salida)


def medir(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration",
                        "-of", "json", str(video)], capture_output=True, text=True, check=True)
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    if not v:
        raise ValueError("El archivo no tiene video")
    return float(d["format"]["duration"]), (v["width"], v["height"]), any(s["codec_type"] == "audio" for s in d["streams"])


def hacer(video, salida, inicio, fin, srt=None, encuadre="recortar", x=0.5, titulo=None):
    video, salida = Path(video).resolve(), Path(salida).resolve()
    if salida.exists():
        raise ValueError(f"Ya existe {salida}; usa otro nombre")
    if not 0 <= x <= 1:
        raise ValueError("--x va de 0 a 1")
    largo, _, audio = medir(video)
    if not 0 <= inicio < fin <= largo + 0.1:
        raise ValueError(f"El tramo debe estar dentro del video ({marca(largo)})")
    if encuadre == "recortar":
        filtro = f"[0:v]crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':(iw-ow)*{x}:(ih-oh)/2,scale=1080:1920,setsar=1"
    else:
        filtro = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30[f];"
                  "[b]scale=1080:1920:force_original_aspect_ratio=decrease[c];[f][c]overlay=(W-w)/2:(H-h)/2,setsar=1")
    with tempfile.TemporaryDirectory() as tmp:
        if srt:
            subs = recortar_srt(Path(srt).read_text(encoding="utf-8-sig"), inicio, fin)
            if not subs:
                raise ValueError("El .srt no tiene texto en ese tramo; revisa que use los tiempos del video largo")
            # Se usa un nombre corto dentro de tmp porque FFmpeg interpreta los «:» de las rutas de Windows.
            (Path(tmp) / "s.srt").write_text(subs, encoding="utf-8")
            filtro += f",subtitles=s.srt:force_style='{ESTILO}'"
        if titulo:
            (Path(tmp) / "t.srt").write_text(f"1\n{marca(0)} --> {marca(min(4, fin - inicio))}\n{titulo}\n", encoding="utf-8")
            filtro += f",subtitles=t.srt:force_style='{ESTILO_TITULO}'"
        subprocess.run(["ffmpeg", "-v", "error", "-n", "-ss", str(inicio), "-i", str(video), "-t", str(fin - inicio),
                        "-filter_complex", filtro + "[v]", "-map", "[v]", "-map", "0:a:0?", "-c:v", "libx264", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(salida)], cwd=tmp, check=True)
    dur, tam, con_audio = medir(salida)
    if tam != (1080, 1920) or abs(dur - (fin - inicio)) > 0.5 or con_audio != audio:
        raise ValueError(f"El clip salió distinto a lo pedido: {tam}, {dur:.1f} s, audio={con_audio}")
    return dur, con_audio


def probar():
    texto = "1\n00:00:01,000 --> 00:00:03,000\nantes\n\n2\n00:00:04,500 --> 00:00:09,000\nhola\nmundo\n"
    assert recortar_srt(texto, 4, 6) == "1\n00:00:00,500 --> 00:00:02,000\nhola\nmundo\n"
    assert segundos("1:02:03.5") == 3723.5
    with tempfile.TemporaryDirectory() as tmp:
        largo, srt = Path(tmp) / "largo.mp4", Path(tmp) / "l.srt"
        srt.write_text(texto, encoding="utf-8")
        for tam in ("640x360", "360x640"):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=s={tam}:d=8", "-f", "lavfi", "-i",
                            "sine=d=8", "-pix_fmt", "yuv420p", str(largo)], check=True)
            for modo in ("recortar", "ajustar"):
                dur, audio = hacer(largo, Path(tmp) / f"{tam}-{modo}.mp4", 4, 6, srt, modo, titulo="Prueba: ¿sí?")
                assert audio and abs(dur - 2) < 0.2
        for a, b in ((6, 4), (4, 60)):
            try:
                hacer(largo, Path(tmp) / "malo.mp4", a, b)
            except ValueError:
                continue
            raise AssertionError((a, b))
    print("Pruebas correctas")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--probar" in sys.argv:
        probar()
        sys.exit()
    p = argparse.ArgumentParser(description="Hace un clip vertical")
    p.add_argument("video")
    p.add_argument("salida")
    p.add_argument("--inicio", type=segundos, required=True)
    p.add_argument("--fin", type=segundos, required=True)
    p.add_argument("--srt")
    p.add_argument("--titulo", help="gancho en pantalla durante los primeros 4 segundos")
    p.add_argument("--encuadre", choices=["recortar", "ajustar"], default="recortar")
    p.add_argument("--x", type=float, default=0.5, help="0 izquierda, 1 derecha")
    try:
        dur, audio = hacer(**vars(p.parse_args()))
    except (ValueError, OSError, subprocess.CalledProcessError) as e:
        p.exit(1, f"No se hizo el clip: {e}\n")
    print(f"Listo: 1080x1920, {dur:.1f} s, {'con' if audio else 'SIN'} audio. Falta verlo y escucharlo completo.")
