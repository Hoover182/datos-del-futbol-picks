# Datos del Fútbol: historial de picks

**En preparación: el reto todavía no empezó.**

Todos los picks del reto, ganados y perdidos. Cada fila se registra **antes**
del partido, con la hora del servidor de GitHub, y **no se edita ni se borra**.

> **Solo mayores de 18.** Son datos y probabilidades, no apuestas seguras ni
> promesa de ganancia. Se puede perder todo lo apostado. Si el juego te genera
> problemas, pide ayuda.

Este sitio no es un operador de apuestas ni recibe apuestas.

## Archivos
| Archivo | Qué es |
|---|---|
| `picks.csv` | Picks del reto, anotados antes del partido |
| `resultados.csv` | Resultado de cada pick, agregado después |
| `antes_del_reto.csv` | 18 picks previos al reto. **No cuentan para el reto** |
| `REGLAS.md` | Qué picks entran y cómo se calcula el resultado |
| `verificar.py` | Comprueba que nadie cambió una fila |

Las cuotas son **de referencia de Betano**, vía api-football: pueden diferir de
betano.co. **Verificá la cuota antes de apostar.**

## Antes del reto
18 picks, 10 ganados. Van aparte y completos, y **no cuentan para el reto**:
- 9 eran de mercados que el modelo no validó (goles, ambos marcan y corners) y
  que el reto no incluye: `mercado_oculto = SI`.
- Los 9 picks del 26/11 figuran como **"sin cuota registrada, no verificable"** y
  quedan fuera de cualquier cálculo de rentabilidad.
- No se anotaron en este repositorio antes de los partidos.

## Cómo comprobarlo
`python verificar.py` recalcula la cadena de hashes. Si alguien cambia o borra
una fila anterior, falla. Desde que empiece el reto, el último hash de cada día se publicará también en
Telegram: así se nota también si faltan las últimas filas, cosa que la cadena
sola no detecta.
