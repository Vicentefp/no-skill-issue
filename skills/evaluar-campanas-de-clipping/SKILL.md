---
name: evaluar-campanas-de-clipping
description: "Evalúa campañas de clipping que pagan por vistas (Whop, Content Rewards y similares) y decide si conviene entrar, sobre todo trabajando desde Chile: tarifa por 1.000 vistas, tope y mínimo por clip, presupuesto que queda de verdad, requisitos de audiencia por país, comisiones de retiro e ingreso por hora. Basada en videos, no validada. Úsala cuando digas «¿me conviene esta campaña?», «compara estas campañas de clipping», «cuánto pagaría este clip», «pagan $3 por mil vistas, ¿entro?» o «¿puedo cobrar esto desde Chile?». No sirve para campañas de anuncios pagados ni para editar el clip."
---

# Evaluar campañas de clipping

> **Basado en videos, no validado.** Las reglas vienen de creadores que muestran pocos resultados propios. Solo la cobertura de países y las comisiones de retiro salen de documentación oficial. Dilo al entregar.

Entrega una decisión por campaña: **no conviene**, **faltan datos** o **probar en pequeño**. Nunca «ganarás X».

## Datos que necesitas
Léelos de la ficha de la campaña. No inventes los que falten: van a la lista de pendientes.

| Dato | Por qué importa |
|---|---|
| Tarifa por 1.000 vistas, por red | Suele cambiar entre TikTok, Instagram y YouTube |
| Tope y mínimo por clip | El tope decide cuántas vistas se pagan; bajo el mínimo no se paga nada |
| Presupuesto total y ya pagado | Lo que importa es lo que queda |
| Vistas mínimas y países exigidos | Pueden dejarte fuera aunque el clip funcione |
| Reglas de contenido | Material permitido, frases, etiquetas, aviso de publicidad, plazo sin borrar |
| Tus vistas habituales, % de audiencia en esos países y horas por clip | Usa la mediana de tus últimos clips, no el mejor |

## Proceso
1. **Descarta por requisitos.** Compara el país de *tu audiencia* con lo que exige la campaña. Vivir en Chile y tener audiencia chilena son cosas distintas: puedes cobrar desde Chile y aun así no calificar.
2. **Calcula** con `scripts/evaluar.py`:
   ```
   python scripts/evaluar.py --tarifa 2 --tope 500 --minimo 20 --presupuesto 50000 --pagado 34000 --vistas 3000 --clips 10 --horas-clip 1 --audiencia-exigida 50 --mi-audiencia 10
   ```
   Omite los datos que no tengas; el resultado los pide. Si la tarifa cambia por red, corre el cálculo una vez por red, con `--retiro-fijo 0` en todas menos la primera, y suma los netos; así el retiro se descuenta una sola vez. Las comisiones (`--comision`, `--retiro-fijo`, `--retiro-pct`) entran con valores supuestos: decláralos siempre.
3. **Mira la tarifa junto con el tope.** Vistas pagables = tope ÷ tarifa × 1.000. Una tarifa de $10 con tope de $20 paga solo 2.000 vistas.
4. **Revisa si pagan.** Prefiere campañas con pagos ya hechos y sin lista de espera. Muy pocos pagos = poca evidencia; 90 % o más usado = puede agotarse antes de que te aprueben.
5. **Revisa el cobro desde Chile** con [cobro-desde-chile.md](references/cobro-desde-chile.md). Si pasaron más de 30 días desde su fecha, vuelve a consultar la fuente oficial.
6. **Decide y propone una prueba pequeña:** 3 a 5 clips, midiendo aprobación, vistas y horas. Parar si rechazan la mayoría, si casi ninguno llega al mínimo o si el presupuesto usado pasa de 90 %. Los números de la prueba son un punto de partida, no una regla de los videos.

## Decisiones
- No cumples un requisito obligatorio, o no queda presupuesto → **no conviene**, aunque la tarifa sea alta.
- Falta tope, presupuesto, audiencia o tus vistas → **faltan datos**. Pide primero el que podría descartarla.
- Pasa los filtros → **probar en pequeño**, con el ingreso como escenario.
- Tarifa bajo $2 → avisa que un autor no la considera rentable; sobre $3 → busca la exigencia extra. Tope que paga menos de unas 20.000 vistas por clip → avisa que el techo es bajo. Son señales, no motivos de descarte.
- La campaña promueve apuestas, promesas de dinero o algo que no quieres asociar a tu nombre → la decisión queda en **faltan datos**, por buenos que sean los números, hasta que confirme tres cosas: que es legal promoverlo desde Chile, que las redes lo permiten y que acepta asociar su nombre.
- Exige usar material sin permiso o esconder que es publicidad → no conviene.

## Errores a evitar
- Comparar solo la tarifa.
- Usar el presupuesto total en vez del restante.
- Contar vistas anteriores al envío del link: en las campañas vistas solo valen las posteriores.
- Tomar el ejemplo de un video como tu proyección.

## Formato de salida
**Decisión** en una línea. Luego una tabla, con una columna por campaña si se lee mejor: tarifa, vistas máximas pagadas, vistas mínimas, presupuesto restante, audiencia exigida frente a la tuya, escenario bruto, neto y neto por hora, con sus supuestos. Después: motivos, datos faltantes, riesgos y próximo paso. Con varias campañas, primero las que conviene probar, luego las que tienen datos pendientes y al final las descartadas, sin ingreso calculado.

No te unas, no envíes clips ni crees cuentas: eso lo hace el usuario.

## Verificación antes de entregar
- [ ] La decisión coincide con la calculadora, salvo por apuestas, permiso o publicidad encubierta, que ella no conoce. Cada descarte cita su requisito.
- [ ] Lo desconocido aparece como desconocido.
- [ ] El ingreso dice «escenario» y muestra sus supuestos.
- [ ] Cobro desde Chile y audiencia exigida están separados.
- [ ] Se avisa que el método no está validado.

## Referencias
- [cobro-desde-chile.md](references/cobro-desde-chile.md): países, retiro, comisiones y lo que falta confirmar.
- [ficha-original.md](references/ficha-original.md): reglas con su cita y complementos.
- [fuentes.md](references/fuentes.md): procedencia.
