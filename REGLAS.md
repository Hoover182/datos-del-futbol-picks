# Reglas del reto (v1)

- **Mercados:** resultado a 90 minutos (local, empate, visitante) y doble
  oportunidad (1X, X2).
- **Probabilidad:** 60% o más, después de corregirla a la baja con el historial.
- **Cuota de referencia:** entre 1,40 y 2,20.
- **Ventaja:** probabilidad × cuota − 1 de 5% o más.
- **Tope:** diferencia con la casa, sin su margen, de 8 puntos o menos.
- **Pick del día:** uno, elegido a las 08:00 de Bogotá, sin re-elegir, entre partidos que
  empiezan ese día desde las 09:00. Si no hay
  candidato, no hay pick. Los atrasados no se publican.
- **Stake:** 1 unidad fija por pick.
- Los umbrales son una elección prudente; **no están validados como rentables**.

## Resultado
- Marcador a 90 minutos más agregado. La prórroga y los penales no cuentan.
- Ganado: cuota − 1. Perdido: −1. Anulado o no evaluable: 0, y se muestra.
- El resultado lo calcula un programa, no una persona. Si hay que corregirlo, se
  agrega una fila nueva con el motivo; la anterior queda.
- Se muestran aciertos, ganancia por unidad con su margen de error y cuota media.
  Con 30 picks el margen es de unos 24 puntos: no demuestra rentabilidad.

Un cambio de reglas es una versión nueva, con fecha. No reescribe lo anterior.

## Historial de versiones y enmiendas
Horas del servidor de GitHub (UTC). Ningún partido evaluado había empezado en
ninguna de estas fechas, y en ningún caso se miraron resultados.

| Fecha y hora | Qué | Detalle |
|---|---|---|
| 01/12/2026 17:49 (en vigor 17:55) | Versión 1 | Criterio congelado antes de calcular candidatos |
| 01/12/2026 18:03 | Enmienda 1 | La regla no cambia. Una corrida (18:02) leyó mal la escala de las probabilidades: evaluó 0 partidos y quedó anulada, sin borrarla |
| 01/12/2026 18:14 | Enmienda 2 | Pick del día: de "partidos nuevos de la primera corrida" a corte fijo a las 08:00 de Bogotá, sin re-elegir y con desempate fijo. La regla original casi nunca daba pick. Los umbrales no cambian |
