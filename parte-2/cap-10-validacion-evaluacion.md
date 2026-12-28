---
title: "Cap. 10. Validación y evaluación del pronóstico"
---

# Cap. 10. Validación y evaluación del pronóstico

*Temas 2.3.1 y 2.3.2 del programa.*

## La pregunta financiera

Dos analistas presentan pronósticos de ventas. Uno falló por 126 unidades en promedio y la otra por 85. ¿Quién tiene el mejor modelo? No se puede saber sin preguntar contra qué datos se midieron, a qué horizonte y qué habría logrado alguien sin ningún modelo.

## Tres medidas de error

Sea $e_t = Y_t - \hat{Y}_t$ el error del pronóstico en cada uno de los $n$ periodos de prueba.

$$
\text{MAE} = \frac{1}{n}\sum |e_t|
\qquad
\text{RMSE} = \sqrt{\frac{1}{n}\sum e_t^2}
\qquad
\text{MAPE} = \frac{100}{n}\sum \left|\frac{e_t}{Y_t}\right|
$$

| Medida | Unidades | Cómo se dice | Cuidado con |
|---|---|---|---|
| **MAE** | Las de la serie | «Nos equivocamos por 126 autos en promedio» | No distingue un error enorme de varios pequeños |
| **RMSE** | Las de la serie | Castiga más los errores grandes | Es sensible a los atípicos |
| **MAPE** | Porcentaje | «Fallamos 3.6 % en promedio» | No sirve con valores cercanos a cero |

Si un error de 200 cuesta más del doble que uno de 100, conviene mirar el RMSE. Si el costo es proporcional, el MAE. El MAPE permite comparar series de distinto tamaño, pero tiene problemas serios con valores pequeños, y nunca debe usarse con rendimientos {cite:p}`hyndman2006another`.

## La vara mínima: el pronóstico ingenuo

Ningún error es bueno o malo por sí mismo. Se compara con un pronóstico que no requiere modelo:

- **ingenuo** (*naive*): el próximo valor será igual al último;
- **ingenuo estacional**: el próximo diciembre será igual al diciembre pasado.

:::{admonition} Regla de oro
:class: tip
Un modelo que no le gana al ingenuo no se presenta como modelo final. Se reporta el resultado y se usa el ingenuo.
:::

En las ventas simuladas, con 2025 como año de prueba:

| Pronóstico | MAE | RMSE | MAPE |
|---|---|---|---|
| Ingenuo | 449.3 | 484.4 | 12.9 % |
| ARIMA(1,1,1) | 275.1 | 329.0 | 7.8 % |
| Ingenuo estacional | 186.4 | 206.1 | 5.2 % |
| SARIMA(0,1,1)(0,1,1)₁₂ | 126.1 | 147.2 | 3.6 % |
| ETS(A,A,A) | 124.7 | 145.5 | 3.5 % |

El ARIMA sin temporada **pierde contra el ingenuo estacional**. Sin esa comparación, su MAE de 275 podría haber parecido aceptable.

## El problema de examinar una sola vez

Una sola división da una sola calificación, y puede depender de la suerte: quizá ese año fue fácil. La solución es repetir el examen moviendo la fecha de corte.

```{figure} ../figuras/08-origen-rodante.png
:name: fig-origen-rodante
:alt: Cinco renglones de puntos. En cada uno el tramo de entrenamiento crece un mes y los cuatro meses siguientes se usan para evaluar.

Pronóstico con origen rodante. En cada corte se entrena con lo que se sabía y se evalúan los meses siguientes.
```

1. Se entrena con los datos hasta el mes $c$.
2. Se pronostican los $h$ meses siguientes y se guardan los errores.
3. Se avanza un mes y se repite hasta agotar la serie.
4. Se promedian los errores **por horizonte**.

Hay dos variantes. Con **ventana expansiva**, el entrenamiento crece en cada paso. Con **ventana deslizante**, tiene siempre el mismo tamaño y olvida lo más viejo, lo que conviene cuando el comportamiento cambia con los años.

```python
for corte in range(inicio, len(serie) - H + 1):
    historia = serie.iloc[:corte]                       # expansiva
    # historia = serie.iloc[corte - ancho:corte]        # deslizante
    futuro = serie.iloc[corte:corte + H]
    pron = ajustar(historia).forecast(H)
```

Con 21 cortes y horizontes de uno a cuatro meses, el MAE del caso del libro es:

| Modelo | h = 1 | h = 2 | h = 3 | h = 4 | Promedio |
|---|---|---|---|---|---|
| Ingenuo estacional | 319.4 | 302.3 | 291.6 | 284.0 | 299.3 |
| SARIMA | 75.4 | 78.8 | 94.3 | 91.3 | 84.9 |
| ETS | 75.3 | 78.8 | 94.4 | 91.0 | 84.9 |

Tres lecturas. Los dos modelos le ganan por mucho al ingenuo estacional. El error tiende a crecer con el horizonte. Y entre SARIMA y ETS hay un **empate**: declarar ganador a uno por una décima sería inventar una diferencia.

## Elegir y evaluar son dos tareas

Si se prueban veinte modelos contra la misma prueba y se reporta el error del mejor, ese error está sesgado a la baja: parte de la victoria es suerte. Lo correcto es usar tres tramos, en orden cronológico:

1. **entrenamiento**, para estimar;
2. **validación**, con origen rodante, para elegir el modelo;
3. **prueba**, una sola vez, para reportar el error.

Si la serie es corta y no alcanza para tres, se dice en el reporte cuántos modelos se probaron.

:::{admonition} Errores que invalidan una evaluación
:class: warning
- Dividir al azar o validar con pliegues aleatorios.
- Medir el error en el entrenamiento.
- Comparar modelos en periodos u horizontes distintos.
- Reportar un MAPE con valores cercanos a cero.
- Concluir que un modelo es mejor por una diferencia mínima. Para eso existen pruebas formales, como la de {cite:t}`diebold1995comparing`.
:::

## Resumen

- MAE para comunicar, RMSE para castigar errores grandes, MAPE con cautela.
- Todo error se compara con el del pronóstico ingenuo adecuado.
- El origen rodante repite el examen y muestra el error por horizonte.
- El modelo se elige con unos datos y se califica con otros.

## Ejercicios

1. Los valores reales son 100, 120 y 110 y los pronósticos 110, 115 y 110. Calcula MAE, RMSE y MAPE.
2. Un modelo tiene MAE de 40 y el ingenuo de 38. El analista propone usar el modelo «porque es más completo». ¿Qué respondes?
3. ¿Por qué el ingenuo estacional tuvo un MAE de 186 en 2025 y de casi 300 en los 21 cortes? Pista: piensa en el crecimiento anual de las ventas.

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, secciones 5.8 y 5.10.
