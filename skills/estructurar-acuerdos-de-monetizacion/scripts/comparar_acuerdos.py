"""Escenarios de caja y valor de salida para estructuras de acuerdo (supuestos del usuario; no es asesoría).

Uso: py -B scripts/comparar_acuerdos.py datos.json      (o JSON por stdin)
     py -B scripts/comparar_acuerdos.py --test
Claves (todas opcionales; porcentajes como fracción 0-1):
  afiliado:   {ventas, ticket, comision}
  patrocinio: {impresiones, cpm, publicaciones}
  sociedad:   {valor_salida, pct_inicial, clientes_nuevos, pct_por_mil, tope_pct,
               pct_consolidacion, prob_consolidacion, prob_exito, caja_inicial}
"""
import json
import sys


def _pct(x, nombre):
    if not 0 <= x <= 1:
        raise ValueError(f"{nombre} debe estar entre 0 y 1")
    return x


def afiliado(ventas, ticket, comision):
    return {"caja_12m": round(ventas * ticket * _pct(comision, "comision"), 2), "valor_salida": 0.0}


def patrocinio(impresiones, cpm, publicaciones=1):
    return {"caja_12m": round(impresiones / 1000 * cpm * publicaciones, 2), "valor_salida": 0.0}


def sociedad(valor_salida, pct_inicial=0.0, clientes_nuevos=0, pct_por_mil=0.0, tope_pct=0.0,
             pct_consolidacion=0.0, prob_consolidacion=1.0, prob_exito=1.0, caja_inicial=0.0):
    rendimiento = min(clientes_nuevos / 1000 * pct_por_mil, tope_pct)  # el tope limita el rendimiento
    pct = pct_inicial + rendimiento + pct_consolidacion * _pct(prob_consolidacion, "prob_consolidacion")
    if pct > 1:
        raise ValueError("la participación esperada supera 100 %")
    return {"caja_12m": caja_inicial, "pct_esperado": round(pct, 4),
            "valor_salida": round(valor_salida * pct * _pct(prob_exito, "prob_exito"), 2)}


def comparar(d):
    return {k: f(**d[k]) for k, f in (("afiliado", afiliado), ("patrocinio", patrocinio),
                                       ("sociedad", sociedad)) if k in d}


def _test():
    assert afiliado(100, 50, .2)["caja_12m"] == 1000
    assert patrocinio(1_000_000, 20, 2)["caja_12m"] == 40000
    s = sociedad(10_000_000, .02, 3000, .01, .05, .01, 1.0, .5)
    assert s["pct_esperado"] == .06 and s["valor_salida"] == 300000
    assert sociedad(10_000_000, .02, 10_000, .01, .05)["pct_esperado"] == .07  # el tope limita
    for malo in (lambda: afiliado(1, 1, 1.5), lambda: sociedad(1, pct_inicial=1.2)):
        try:
            malo()
            raise SystemExit("debió fallar")
        except ValueError:
            pass
    print("ok: autopruebas pasadas")


if __name__ == "__main__":
    if "--test" in sys.argv:
        _test()
    else:
        fuente = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 else sys.stdin
        print(json.dumps(comparar(json.load(fuente)), ensure_ascii=False, indent=2))
