---
title: "Cap. 8. Diagnóstico de residuales"
---

# Cap. 8. Diagnóstico de residuales

*Tema 2.1.2 del programa.*

## La pregunta financiera

El modelo ya corrió, no marcó errores y entregó un pronóstico. ¿Se puede confiar en él? Que el código funcione no dice nada sobre la calidad del modelo. Un modelo se juzga por **lo que no pudo explicar**.

## La intuición

El **residual** es la diferencia entre el dato real y el valor que el modelo ajustó:

$$
e_t = Y_t - \hat{Y}_t
$$

Si en un mes se vendieron 1,000 autos y el modelo estimaba 950, el residual es 50.

Los residuales son la basura que el modelo tira. Si en ella todavía hay cosas útiles, como un patrón, una temporada o una racha, el modelo dejó información sobre la mesa. Lo que se busca es **ruido blanco**: media cero, dispersión estable y ninguna memoria. En este tema, no encontrar nada es la buena noticia.

## Las cuatro revisiones

**1. La serie de residuales.** ¿Oscila alrededor de cero o conserva una tendencia? ¿Hay épocas con residuales mucho más grandes?

**2. El histograma.** ¿Es aproximadamente simétrico y con forma de campana? La normalidad no es necesaria para el pronóstico puntual, pero sí influye en los intervalos.

**3. La ACF de los residuales.** Casi todas las barras deberían quedar dentro de la banda. Un pico en el rezago 12 delata una temporada sin modelar.

```{figure} ../figuras/07-residuales.png
:name: fig-residuales
:alt: Dos correlogramas de residuales. El del ARIMA tiene barras altas en los rezagos 12 y 24. El del SARIMA queda dentro de la banda.

Los residuales del ARIMA(1,1,1) todavía «dicen algo»: el pico en 12 es la temporada que no vio.
```

**4. La prueba de Ljung-Box.** Revisa varios rezagos en conjunto {cite:p}`ljung1978measure`. Su hipótesis nula es que *no hay autocorrelación*:

- **valor p alto** (mayor que 0.05): no se detecta patrón, buena noticia;
- **valor p bajo**: queda estructura sin capturar.

```python
from statsmodels.stats.diagnostic import acorr_ljungbox

resid = ajuste.resid.iloc[13:]                 # sin los residuales de arranque
acorr_ljungbox(resid, lags=[12])
```

:::{admonition} Cuidado con los primeros residuales
:class: warning
Al diferenciar, los primeros residuales son artificiales, porque el modelo aún no tiene historia con qué comparar. En un SARIMA con $d=1$ y $D=1$ conviene descartar los primeros $1 + s$, 13 en datos mensuales. Si se dejan, dominan la gráfica y distorsionan la prueba.
:::

## Lectura en el caso del libro

| Modelo | Ljung-Box, 12 rezagos (valor p) | Lectura |
|---|---|---|
| ARIMA(1,1,1) | menor que 0.001 | Queda patrón |
| SARIMA(0,1,1)(0,1,1)₁₂ | 0.39 | No se detecta patrón |

La diferencia entre los dos no es un matiz: el primero ignora la temporada y sus residuales lo delatan.

## Qué hacer si algo falla

| Síntoma | Qué revisar |
|---|---|
| Autocorrelación en rezagos 1 a 3 | Aumentar $p$ o $q$ |
| Pico en $s$ | Agregar parte estacional |
| Media distinta de cero | Incluir constante o deriva |
| Dispersión que crece con el nivel | Aplicar logaritmo |
| Rachas agitadas y tranquilas | Modelar la varianza ([cap. 15](../parte-3/cap-15-garch-formulacion.md)) |
| Uno o dos residuales enormes | Volver al [cap. 5](../parte-1/cap-05-atipicos-episodios.md) |

Las pruebas no son un trámite de aprobado o reprobado. Con muchos datos, Ljung-Box rechaza por autocorrelaciones minúsculas y sin importancia práctica; con pocos, deja pasar problemas reales. El valor p se lee junto con la gráfica.

:::{admonition} Residuales limpios no garantizan un buen pronóstico
:class: warning
Un modelo puede dejar ruido blanco y aun así pronosticar mal, porque el futuro cambió o porque la serie es difícil de predecir. El diagnóstico descarta modelos incompletos; la [validación](cap-10-validacion-evaluacion.md) mide su utilidad.
:::

## Errores típicos

- Presentar un modelo sin haber visto sus residuales.
- Leer Ljung-Box al revés: aquí un valor p alto es lo deseable.
- Decir que «los residuales son ruido blanco»: solo se puede decir que no hay evidencia de lo contrario.
- Agregar parámetros hasta que todas las pruebas pasen, y terminar con un modelo sobreajustado.

## Resumen

- Los residuales muestran lo que el modelo no explicó.
- Se revisan en el tiempo, en histograma, en su ACF y con Ljung-Box.
- Un patrón en los residuales indica qué le falta al modelo.

## Ejercicios

1. Un modelo da Ljung-Box con valor p de 0.004. ¿Se acepta? ¿Qué harías primero?
2. Los residuales no tienen autocorrelación, pero son pequeños en 2019 y muy grandes en 2020. ¿Qué supuesto falla y qué parte del libro lo atiende?
3. El residual promedio de un modelo de ventas es +35 unidades. ¿Está pronosticando de más o de menos?

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, secciones 5.3 y 5.4.
