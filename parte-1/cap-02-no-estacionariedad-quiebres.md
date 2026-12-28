---
title: "Cap. 2. No estacionariedad y quiebres"
---

# Cap. 2. No estacionariedad y quiebres

*Tema 1.1.2 del programa.*

## La pregunta financiera

Una empresa quiere pronosticar el turismo de 2022 con datos de 2015 a 2021. ¿Le sirven los años anteriores a la pandemia? Los modelos aprenden del pasado, y eso solo funciona si el pasado se parece al futuro. Este capítulo le pone nombre a esa condición y explica qué ocurre cuando se rompe.

## La intuición de la estacionariedad

Una serie es **estacionaria** cuando su comportamiento estadístico no depende del momento en que se observa. Puede subir y bajar, pero lo hace alrededor de un nivel estable y con una intensidad estable:

$$
10,\ 12,\ 9,\ 11,\ 8,\ 10,\ 12,\ 9,\ 11,\ 10
$$

Compárese con esta otra, que al principio ronda 100 y al final 140:

$$
100,\ 102,\ 105,\ 110,\ 116,\ 123,\ 131,\ 140
$$

En la primera, la media calculada con la primera mitad se parece a la de la segunda mitad. En la segunda no: es **no estacionaria**.

:::{admonition} Regla de oro
:class: tip
Estacionaria no quiere decir quieta. Quiere decir estable en sus propiedades: el nivel, la dispersión y la forma en que un valor se relaciona con los anteriores.
:::

## La formalización mínima

Una serie es **débilmente estacionaria** si cumple tres condiciones para todo $t$ y todo rezago $k$:

$$
E[Y_t] = \mu, \qquad
\mathrm{Var}(Y_t) = \sigma^2, \qquad
\mathrm{Cov}(Y_t, Y_{t-k}) = \gamma_k
$$

La media y la varianza son constantes, y la relación entre dos observaciones depende solo de cuántos periodos las separan, no de la fecha.

Hay tres formas comunes de violarlas:

| Qué cambia | Ejemplo | Remedio habitual |
|---|---|---|
| La media, por tendencia | Un índice que crece durante años | Diferenciar ([cap. 3](cap-03-preparacion-de-datos.md)) |
| La media, por temporada | Ventas que suben cada diciembre | Diferencia estacional ([cap. 7](../parte-2/cap-07-arima-sarima.md)) |
| La varianza | Oscilaciones que crecen con el nivel | Logaritmo ([cap. 3](cap-03-preparacion-de-datos.md)) |

### El paseo aleatorio

El caso más importante en finanzas es el **paseo aleatorio**:

$$
P_t = P_{t-1} + \varepsilon_t
$$

El precio de hoy es el de ayer más una sorpresa. Cada sorpresa se queda para siempre, así que la serie no regresa a ningún nivel. Muchos precios y tipos de cambio se parecen a este proceso, con dos consecuencias prácticas: el precio no es estacionario, y su mejor pronóstico simple es el último valor observado. Ese pronóstico, llamado **ingenuo**, será la vara con la que se midan todos los modelos del libro.

## Cómo se comprueba

**Primero, a la vista.** Se grafica la serie con una media móvil. Si la media se pasea, hay no estacionariedad.

**Después, con una prueba.** La más conocida es la de Dickey y Fuller en su versión aumentada, o **ADF** {cite:p}`dickey1979distribution`. Su hipótesis nula es que la serie *tiene raíz unitaria*, es decir, que no es estacionaria:

- valor p pequeño (menor que 0.05): se rechaza la nula, hay evidencia de estacionariedad;
- valor p grande: no se puede rechazar que sea no estacionaria.

```python
from statsmodels.tsa.stattools import adfuller

estadistico, valor_p = adfuller(serie.dropna())[:2]
```

En el tipo de cambio simulado del libro, el precio da un valor p de 0.31 y el rendimiento uno prácticamente de cero. El precio no es estacionario y su rendimiento sí, el patrón típico de los mercados.

## Quiebres estructurales

Un **quiebre estructural** es un cambio abrupto y persistente en el comportamiento de la serie: en su nivel, su tendencia o su variabilidad {cite:p}`bai2003computation`. Por ejemplo:

$$
100,\ 102,\ 101,\ 103,\ 102,\ \mathbf{150},\ 152,\ 151,\ 153
$$

Suelen provocarlo crisis, pandemias, reformas, cambios de política monetaria, fusiones o cambios de tecnología.

```{figure} ../figuras/02-quiebre-volatilidad.png
:name: fig-quiebre
:alt: A la izquierda, una serie que se agita unos periodos y regresa a su nivel. A la derecha, una serie que salta a un nivel más alto y se queda ahí.

La volatilidad es movimiento intenso alrededor del mismo comportamiento. El quiebre cambia el comportamiento.
```

¿Por qué importa tanto? Un modelo entrenado con datos de antes y después del quiebre aprende un promedio de dos mundos que ya no existe. Hay tres respuestas posibles: entrenar solo con los datos posteriores, incluir una variable que marque el cambio, o conservar toda la historia y declarar la limitación. La peor opción es no mencionarlo.

:::{admonition} Cuándo no usar solo la prueba ADF
:class: warning
Un quiebre puede hacer que una serie estacionaria *parezca* no estacionaria, porque la prueba confunde el escalón con una tendencia. Si la gráfica muestra un salto, hay que reportarlo junto con el resultado de la prueba.
:::

## Resumen

- Estacionariedad significa estabilidad estadística, no ausencia de movimiento.
- Los precios suelen ser no estacionarios; los rendimientos suelen ser estacionarios en media.
- La prueba ADF parte de suponer que la serie *no* es estacionaria.
- Un quiebre cambia las reglas del juego: el pasado anterior puede dejar de ser representativo.

## Ejercicios

1. Para cada serie indica si parece estacionaria y por qué: (a) la temperatura media anual de una ciudad durante 80 años; (b) el rendimiento diario de una acción; (c) las ventas mensuales de una juguetería.
2. Una prueba ADF arroja un valor p de 0.42. Un compañero concluye: «está demostrado que la serie no es estacionaria». Corrige la frase.
3. Busca la serie del PIB trimestral de México y marca el segundo trimestre de 2020. ¿Fue un dato atípico, un episodio o un quiebre? Justifica con lo que ocurrió después.

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, sección 9.1. {cite:t}`linton2025time`, sobre estacionariedad y paseos aleatorios.
