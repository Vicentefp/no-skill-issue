"""Calculadora de las reglas prácticas de references/detalle-4-reglas-de-numeros.md.

Uso:  py -B scripts/calcular_modelo.py datos.json     (o JSON por stdin)
      py -B scripts/calcular_modelo.py --test
Claves de entrada (todas opcionales; se calcula lo que haya datos):
  tasa_cierre (0-1) · costo_entrega + margen_objetivo (0-1) ·
  utilidad_bruta_anual_cliente + retencion_anual (0-1) · ltv · cac ·
  pasos_humanos (0-3, admite 0.5) · caja_30d + cogs
"""
import json
import sys


def multiplo_precio_por_cierre(c):
    """Rango de múltiplo de precio según tasa de cierre; None si <30% (arreglar proceso antes)."""
    for minimo, rango in ((.8, (3, 4)), (.6, (2, 3)), (.5, (1.5, 2)), (.4, (1.25, 1.5)), (.3, (1, 1))):
        if c >= minimo:
            return rango
    return None


def calcular(d):
    r = {}
    if "tasa_cierre" in d:
        r["multiplo_precio"] = multiplo_precio_por_cierre(d["tasa_cierre"])
    if "costo_entrega" in d and "margen_objetivo" in d:
        if not 0 <= d["margen_objetivo"] < 1:
            raise ValueError("margen_objetivo debe estar en [0, 1)")
        r["precio_minimo"] = round(d["costo_entrega"] / (1 - d["margen_objetivo"]), 2)
    if "utilidad_bruta_anual_cliente" in d and "retencion_anual" in d:
        if not 0 <= d["retencion_anual"] < 1:
            raise ValueError("retencion_anual debe estar en [0, 1)")
        r["ltv"] = round(d["utilidad_bruta_anual_cliente"] / (1 - d["retencion_anual"]), 2)
    ltv = r.get("ltv", d.get("ltv"))
    if "pasos_humanos" in d:
        if not 0 <= d["pasos_humanos"] <= 3:
            raise ValueError("pasos_humanos debe estar entre 0 y 3")
        r["razon_objetivo"] = 3 * (1 + d["pasos_humanos"])  # 3, 6, 9, 12; lineal entre medias
        if ltv:
            r["cac_maximo"] = round(ltv / r["razon_objetivo"], 2)
    if ltv and d.get("cac"):
        r["razon_actual"] = round(ltv / d["cac"], 2)
        if "razon_objetivo" in r:
            r["cumple_razon"] = r["razon_actual"] >= r["razon_objetivo"]
    if {"caja_30d", "cogs", "cac"} <= d.keys():
        r["recupera_en_30d"] = d["caja_30d"] >= d["cogs"] + d["cac"]
    return r


def _test():
    assert calcular({"costo_entrega": 100, "margen_objetivo": .8})["precio_minimo"] == 500
    assert calcular({"costo_entrega": 100, "margen_objetivo": .7})["precio_minimo"] == 333.33
    assert calcular({"costo_entrega": 100, "margen_objetivo": .9})["precio_minimo"] == 1000
    assert calcular({"utilidad_bruta_anual_cliente": 100, "retencion_anual": .5})["ltv"] == 200
    assert calcular({"utilidad_bruta_anual_cliente": 100, "retencion_anual": .8})["ltv"] == 500
    assert calcular({"pasos_humanos": 0})["razon_objetivo"] == 3
    assert calcular({"pasos_humanos": 3})["razon_objetivo"] == 12
    assert calcular({"pasos_humanos": 1.5})["razon_objetivo"] == 7.5
    assert calcular({"ltv": 900, "pasos_humanos": 2})["cac_maximo"] == 100
    assert calcular({"tasa_cierre": .85})["multiplo_precio"] == (3, 4)
    assert calcular({"tasa_cierre": .35})["multiplo_precio"] == (1, 1)
    assert calcular({"tasa_cierre": .25})["multiplo_precio"] is None
    assert calcular({"caja_30d": 300, "cogs": 100, "cac": 150})["recupera_en_30d"] is True
    assert calcular({"caja_30d": 200, "cogs": 100, "cac": 150})["recupera_en_30d"] is False
    try:
        calcular({"utilidad_bruta_anual_cliente": 1, "retencion_anual": 1})
        raise SystemExit("debió fallar con retención 100%")
    except ValueError:
        pass
    print("ok: autopruebas pasadas")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        fuente = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 else sys.stdin
        print(json.dumps(calcular(json.load(fuente)), ensure_ascii=False, indent=2))
