"""Reglas de escalado de anuncios (ver references/detalle-3). Herramienta de apoyo; no ejecuta nada en ninguna plataforma.

Uso: py -B scripts/reglas_de_escala.py datos.json   (o JSON por stdin)    |    py -B scripts/reglas_de_escala.py --test
Entrada: {"roas_pagado": 4.1, "margen_bruto": 0.8, "eventos_semana": 60, "gasto_diario": 100,
          "tope_diario": 500, "aumento_costo": 1.0}
 aumento_costo = costo por resultado actual / costo previo al último aumento de gasto (1.0 si no hay).
"""
import json
import sys

UMBRAL_ESCALA = 3.0      # del autor: retorno pagado en la parte frontal > 3x
PASO = 1.20              # del autor: ~20 % por día
MIN_EVENTOS = 50         # del autor: 50 eventos por conjunto por semana
TECHO_COSTO = 1.5        # [complemento]: costo >= 1,5x el previo = techo


def roas_equilibrio(margen_bruto):
    if not 0 < margen_bruto <= 1:
        raise ValueError("margen_bruto debe estar en (0, 1]")
    return round(1 / margen_bruto, 3)


def decidir(roas_pagado, margen_bruto, eventos_semana, gasto_diario, tope_diario, aumento_costo=1.0):
    if min(roas_pagado, gasto_diario, tope_diario) < 0 or aumento_costo <= 0:
        raise ValueError("valores no válidos")
    eq = roas_equilibrio(margen_bruto)
    r = {"roas_equilibrio": eq, "gasto_diario": gasto_diario}
    if eventos_semana < MIN_EVENTOS:
        return {**r, "accion": "esperar_datos", "motivo": f"menos de {MIN_EVENTOS} eventos por semana: no decidir cambios"}
    if roas_pagado < eq:
        return {**r, "accion": "pausar_o_iterar", "motivo": "retorno pagado bajo el equilibrio"}
    if aumento_costo >= TECHO_COSTO:
        return {**r, "accion": "mantener_y_crear_iteraciones", "motivo": "techo de escala: el costo subió tras escalar"}
    if roas_pagado > UMBRAL_ESCALA:
        nuevo = min(round(gasto_diario * PASO, 2), tope_diario)
        if nuevo <= gasto_diario:
            return {**r, "accion": "mantener_en_tope", "motivo": "ya está en el tope autorizado"}
        return {**r, "accion": "escalar", "gasto_diario": nuevo, "motivo": "retorno pagado > 3x: +20 % dentro del tope; no tocar el conjunto"}
    return {**r, "accion": "mantener", "motivo": "rentable pero sin superar 3x"}


def _test():
    assert roas_equilibrio(0.8) == 1.25
    assert decidir(4, .8, 60, 100, 500)["accion"] == "escalar"
    assert decidir(4, .8, 60, 100, 500)["gasto_diario"] == 120
    assert decidir(4, .8, 60, 450, 500)["gasto_diario"] == 500            # el tope limita
    assert decidir(4, .8, 60, 500, 500)["accion"] == "mantener_en_tope"
    assert decidir(2, .8, 60, 100, 500)["accion"] == "mantener"           # sobre equilibrio, bajo 3x
    assert decidir(1, .8, 60, 100, 500)["accion"] == "pausar_o_iterar"
    assert decidir(4, .8, 30, 100, 500)["accion"] == "esperar_datos"
    assert decidir(4, .8, 60, 100, 500, aumento_costo=1.7)["accion"] == "mantener_y_crear_iteraciones"
    for malo in (lambda: roas_equilibrio(0), lambda: decidir(-1, .8, 60, 100, 500)):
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
        print(json.dumps(decidir(**json.load(fuente)), ensure_ascii=False, indent=2))
