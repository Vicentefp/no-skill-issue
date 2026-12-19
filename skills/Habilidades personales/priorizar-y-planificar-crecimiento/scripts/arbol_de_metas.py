"""Árbol de motores: base, meta y cuánto debe mover cada palanca (herramienta de pensamiento, no pronóstico).

Uso: py -B scripts/arbol_de_metas.py datos.json   (o JSON por stdin)    |    py -B scripts/arbol_de_metas.py --test
Entrada: {"base": {"potenciales": 500, "cierre": 0.20, "precio": 5000},
          "objetivo": {"potenciales": 1500, "cierre": 0.34, "precio": 10000}}
Cualquier motor extra numérico se multiplica igual (p. ej. "retencion_meses").
"""
import json
import sys


def calcular(d):
    b, o = d["base"], d["objetivo"]
    if set(b) != set(o):
        raise ValueError("base y objetivo deben tener los mismos motores")
    mult = {}
    for k in b:
        if b[k] <= 0:
            raise ValueError(f"{k} base debe ser > 0")
        mult[k] = round(o[k] / b[k], 3)
    producto = lambda xs: __import__("math").prod(xs)
    ing_base, ing_obj = producto(b.values()), producto(o.values())
    return {"multiplicadores": mult, "base": round(ing_base, 2), "objetivo": round(ing_obj, 2),
            "aumento_total": round(ing_obj / ing_base, 2)}


def _test():
    r = calcular({"base": {"potenciales": 500, "cierre": 0.20, "precio": 5000},
                  "objetivo": {"potenciales": 1500, "cierre": 0.34, "precio": 10000}})
    assert r["base"] == 500000 and r["objetivo"] == 5100000 and r["aumento_total"] == 10.2
    assert r["multiplicadores"] == {"potenciales": 3.0, "cierre": 1.7, "precio": 2.0}
    try:
        calcular({"base": {"a": 0}, "objetivo": {"a": 1}})
        raise SystemExit("debió fallar con base 0")
    except ValueError:
        pass
    try:
        calcular({"base": {"a": 1}, "objetivo": {"b": 1}})
        raise SystemExit("debió fallar con motores distintos")
    except ValueError:
        pass
    print("ok: autopruebas pasadas")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        fuente = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 else sys.stdin
        print(json.dumps(calcular(json.load(fuente)), ensure_ascii=False, indent=2))
