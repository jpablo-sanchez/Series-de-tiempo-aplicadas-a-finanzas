---
title: "Cap. 4. Herramientas diagnósticas: ACF y PACF"
---

# Cap. 4. Herramientas diagnósticas: ACF y PACF

*Tema 1.3.1 del programa (nivel introductorio).*

## La pregunta financiera

¿El rendimiento de ayer dice algo sobre el de hoy? ¿Las ventas de este mes se parecen a las del mes pasado, a las de hace un año o a ninguna? Las dos preguntas son sobre la **memoria** de la serie, y hay dos gráficas que la muestran.

## La intuición: una serie comparada consigo misma

La correlación común mide la relación entre dos variables distintas, como ventas y publicidad. La **autocorrelación** compara la serie con su propio pasado. El desfase se llama **rezago** (*lag*):

- rezago 1: cada valor contra el anterior;
- rezago 2: contra el de dos periodos antes;
- rezago 12, en datos mensuales: contra el mismo mes del año pasado.

Es como preguntar si el ánimo de hoy se parece al de ayer, y al de hace una semana, pero con números entre −1 y +1.

## La ACF: el parecido total

La **función de autocorrelación** (ACF) reúne esas correlaciones para cada rezago $k$:

$$
\rho_k = \frac{\mathrm{Cov}(Y_t, Y_{t-k})}{\mathrm{Var}(Y_t)}
$$

La gráfica se llama **correlograma**. Mide la relación total: la directa y la que llega «de rebote» por los periodos intermedios. Si enero se parece a febrero y febrero a marzo, enero se parecerá a marzo aunque no haya una relación directa.

## La PACF: el parecido directo

La **función de autocorrelación parcial** (PACF) mide la relación entre $Y_t$ y $Y_{t-k}$ después de quitar el efecto de los rezagos intermedios:

$$
\phi_{kk} = \mathrm{Corr}\left(Y_t,\ Y_{t-k} \mid Y_{t-1}, \dots, Y_{t-k+1}\right)
$$

Una analogía ayuda a separarlas. El parecido de una persona con su abuelo incluye lo que le llegó a través de su madre o su padre: eso es la ACF. La PACF es el parecido con el abuelo una vez descontado lo que ya explica la generación intermedia.

## Cómo se lee un correlograma

La banda sombreada marca lo que podría ser casualidad, aproximadamente

$$
\pm \frac{1.96}{\sqrt{T}}
$$

Una barra fuera de la banda sugiere memoria en ese rezago. Pero la banda es de 95 %, así que con 20 rezagos se espera que **una barra salga por puro azar**. Por eso se lee el patrón completo, no la barra más alta.

```{figure} ../figuras/04-firmas-acf-pacf.png
:name: fig-firmas
:alt: Seis correlogramas. Con tendencia, la ACF baja despacio. Con un proceso autorregresivo, la ACF decae y la PACF tiene un solo pico. Con ruido blanco no hay barras relevantes.

Tres firmas que conviene reconocer.
```

| Lo que se ve | Lo que sugiere |
|---|---|
| ACF alta que baja muy despacio | Tendencia: falta diferenciar |
| Picos en 12, 24, 36 (datos mensuales) | Estacionalidad anual |
| ACF decae poco a poco, PACF se corta en $p$ | Estructura autorregresiva, AR($p$) |
| PACF decae poco a poco, ACF se corta en $q$ | Estructura de media móvil, MA($q$) |
| Casi todo dentro de la banda | Ruido blanco: no queda memoria lineal |

```python
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

plot_acf(cambios, lags=24, zero=False)
plot_pacf(cambios, lags=24, zero=False, method="ywm")
```

El orden correcto es **primero estabilizar y después interpretar**. La ACF de una serie con tendencia solo repite que hay tendencia.

## Qué esperar en datos financieros

Los rendimientos diarios suelen tener una ACF casi vacía: el rendimiento de ayer ayuda muy poco a predecir el de hoy. Sin embargo, la ACF de los rendimientos *al cuadrado* suele tener muchas barras positivas. La dirección no tiene memoria, pero la **intensidad** sí. Ese hallazgo, uno de los más estables de las finanzas empíricas {cite:p}`cont2001empirical`, es la razón de ser de la Parte III.

:::{admonition} Cuándo no usar ACF y PACF
:class: warning
- Para hablar de causas: la autocorrelación dice que un valor se parece al anterior, no por qué.
- Con series muy cortas: con 12 meses la banda es de ±0.57 y casi nada resulta significativo.
- Como única guía cuando hay términos AR y MA a la vez: las dos funciones decaen y la lectura visual deja de ser clara.
:::

## El puente hacia los modelos

La PACF ayuda a proponer el orden $p$ y la ACF el orden $q$ de un modelo ARIMA. Proponer no es decidir: los candidatos se comparan después con criterios de información, residuales y error fuera de muestra, como se verá en la [Parte II](../parte-2/cap-07-arima-sarima.md).

## Resumen

- La ACF mide el parecido total con el pasado y la PACF el parecido directo.
- Una ACF que baja despacio es señal de tendencia.
- Se lee el patrón, no una barra aislada.
- En rendimientos financieros, la dirección casi no tiene memoria; la volatilidad, sí.

## Ejercicios

1. Una serie mensual ya diferenciada tiene 100 observaciones. ¿Cuál es la banda aproximada de 95 %? ¿Es significativa una autocorrelación de 0.15?
2. Una ACF con 40 rezagos muestra dos barras apenas fuera de la banda, en los rezagos 17 y 31. ¿Qué concluyes?
3. Las ventas de una heladería muestran barras altas en los rezagos 12 y 24. ¿Es un error del cálculo?

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, secciones 2.8 y 9.5. {cite:t}`box2015time`, sobre identificación.
