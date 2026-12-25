"""Evalúa una campaña que paga por vistas. Montos en dólares.

python evaluar.py --tarifa 2 --tope 500 --presupuesto 50000 --pagado 34000 --vistas 3000
python evaluar.py --probar
"""
import argparse
import sys


def evaluar(tarifa, tope=None, minimo=None, presupuesto=None, pagado=None, vistas=None, clips=10,
            horas_clip=None, vistas_minimas=0, audiencia_exigida=None, mi_audiencia=None,
            comision=10, retiro_fijo=23, retiro_pct=0):
    if tarifa <= 0 or clips <= 0:
        raise ValueError("La tarifa y los clips deben ser mayores que cero")
    if any(x is not None and x < 0 for x in (tope, minimo, presupuesto, pagado, vistas, horas_clip, vistas_minimas)):
        raise ValueError("Los montos, vistas y horas no pueden ser negativos")
    if any(x is not None and not 0 <= x <= 100 for x in (audiencia_exigida, mi_audiencia, comision, retiro_pct)):
        raise ValueError("Los porcentajes van de 0 a 100")
    no, falta, ojo = [], [], []
    if minimo is None:
        falta.append("el pago mínimo por clip (usa 0 si no hay)")
    piso = max((minimo or 0) / tarifa * 1000, vistas_minimas)
    r = {} if minimo is None else {"vistas mínimas para cobrar": piso}

    if audiencia_exigida is None:
        falta.append("si exige audiencia de ciertos países (usa 0 si no exige)")
    elif audiencia_exigida > 0 and mi_audiencia is None:
        falta.append("qué % de tu audiencia está en los países exigidos")
    elif audiencia_exigida > 0 and mi_audiencia < audiencia_exigida:
        no.append(f"exige {audiencia_exigida:g} % de audiencia en ciertos países y tienes {mi_audiencia:g} %")

    if tope is None:
        falta.append("el tope por clip")
    else:
        r["vistas máximas pagadas por clip"] = tope / tarifa * 1000
        if r["vistas máximas pagadas por clip"] < piso:
            no.append("el tope se alcanza antes que el mínimo exigido")
        elif r["vistas máximas pagadas por clip"] < 20000:
            ojo.append("el tope paga menos de 20.000 vistas por clip")

    queda = None
    if presupuesto is None or pagado is None:
        falta.append("presupuesto total y ya pagado")
    else:
        queda = max(presupuesto - pagado, 0)
        uso = 100 if presupuesto == 0 else pagado / presupuesto * 100
        r["presupuesto restante"], r["% usado"] = queda, uso
        if uso >= 90:
            no.append(f"ya se usó el {uso:.0f} % del presupuesto")
        elif uso < 20:
            ojo.append("ha pagado poco todavía: hay menos evidencia de que pague")

    if tarifa < 2:
        ojo.append("tarifa bajo $2: un autor no la considera rentable")
    elif tarifa > 3:
        ojo.append("tarifa sobre $3: busca exigencias extra")

    if vistas is None:
        falta.append("tus vistas habituales por clip (mediana)")
    else:
        por_clip = 0 if vistas < piso else vistas * tarifa / 1000
        if tope is not None:
            por_clip = min(por_clip, tope)
        bruto = por_clip * clips
        if queda is not None and bruto > queda:
            bruto = queda
            ojo.append("el escenario supera el presupuesto que queda")
        if bruto == 0:
            no.append("con tus vistas habituales no llegas al mínimo para cobrar")
        neto = bruto * (1 - comision / 100)
        neto = max(neto * (1 - retiro_pct / 100) - retiro_fijo, 0)
        r["escenario bruto"], r["escenario neto tras un retiro"] = bruto, neto
        if bruto and not neto:
            ojo.append("las comisiones se comen todo: habría que juntar más antes de retirar")
        if horas_clip:
            r["neto por hora"] = neto / (horas_clip * clips)
    decision = "NO CONVIENE" if no else "FALTAN DATOS" if falta else "PROBAR EN PEQUEÑO"
    return decision, r, no, falta, ojo


def probar():
    ok = dict(tarifa=2, tope=500, minimo=20, presupuesto=50000, pagado=30000, vistas=20000, audiencia_exigida=0)
    d, r, *_ = evaluar(**ok, horas_clip=1)
    assert d == "PROBAR EN PEQUEÑO" and r["escenario bruto"] == 400 and round(r["neto por hora"], 1) == 33.7
    assert evaluar(**{**ok, "audiencia_exigida": 50, "mi_audiencia": 10})[0] == "NO CONVIENE"
    assert evaluar(**{**ok, "audiencia_exigida": 50})[0] == "FALTAN DATOS"
    assert evaluar(**{**ok, "pagado": 45000})[0] == "NO CONVIENE"
    assert evaluar(**{**ok, "vistas": 9999})[0] == "NO CONVIENE"
    assert evaluar(**{**ok, "vistas": 10**6})[1]["escenario bruto"] == 5000
    assert evaluar(**{**ok, "minimo": None})[0] == "FALTAN DATOS"
    assert evaluar(tarifa=10, tope=20)[1]["vistas máximas pagadas por clip"] == 2000
    assert evaluar(**{**ok, "pagado": 0, "presupuesto": 200})[1]["escenario bruto"] == 200
    for malo in ({"tarifa": 0}, {"tarifa": 2, "tope": -1}, {"tarifa": 2, "mi_audiencia": 101}):
        try:
            evaluar(**malo)
        except ValueError:
            continue
        raise AssertionError(malo)
    print("Pruebas correctas")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--probar" in sys.argv:
        probar()
        sys.exit()
    p = argparse.ArgumentParser(description="Evalúa una campaña de clipping (dólares)")
    p.add_argument("--tarifa", type=float, required=True, help="pago por 1.000 vistas")
    for n, h in {"tope": "pago máximo por clip", "minimo": "pago mínimo por clip; 0 si no hay", "presupuesto": "total de la campaña", "pagado": "ya pagado",
                 "vistas": "tu mediana por clip", "horas-clip": "horas de trabajo por clip",
                 "audiencia-exigida": "%% exigido en ciertos países; 0 si no exige", "mi-audiencia": "%% tuyo en esos países"}.items():
        p.add_argument("--" + n, type=float, help=h)
    for n, v, h in (("vistas-minimas", 0, "vistas mínimas exigidas"),
                    ("comision", 10, "%% que descuenta la plataforma; supuesto sin confirmar"),
                    ("retiro-fijo", 23, "costo fijo por retiro"), ("retiro-pct", 0, "%% por retiro")):
        p.add_argument("--" + n, type=float, default=v, help=h)
    p.add_argument("--clips", type=int, default=10)
    try:
        a = p.parse_args()
        d, r, no, falta, ojo = evaluar(**vars(a))
    except ValueError as e:
        p.error(str(e))
    print(d)
    for k, v in r.items():
        print(f"- {k}: {v:,.2f}")
    for titulo, lista in (("Motivos de descarte", no), ("Falta saber", falta), ("Ojo", ojo)):
        if lista:
            print(titulo + ": " + "; ".join(lista))
    if a.vistas is not None:
        print(f"Supuestos: todos los clips aprobados, comisión {a.comision:g} % (sin confirmar), un retiro de ${a.retiro_fijo:g} + {a.retiro_pct:g} %")
    print("Escenario, no pronóstico. Método basado en videos, no validado.")
