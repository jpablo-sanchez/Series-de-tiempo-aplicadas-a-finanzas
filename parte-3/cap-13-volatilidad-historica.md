---
title: "Cap. 13. Volatilidad histórica"
---

# Cap. 13. Volatilidad histórica

*Tema 3.1.1 del programa.*

## La pregunta financiera

Dos viajes de Guadalajara a la Ciudad de México llegan a la misma hora. Uno fue tranquilo y el otro lleno de frenones. Si solo se mira la hora de llegada, son iguales. La Parte II enseñó a pronosticar *a dónde* se llega; esta parte trata de *qué tan movido* es el camino.

En una empresa la pregunta suena así: ¿cuánto nos puede mover el dólar en un día malo?

## La intuición

La **volatilidad** es la intensidad con la que se mueven los rendimientos alrededor de su promedio. Tres ideas la resumen:

- **Es intensidad, no dirección.** Subir 2 % y bajar 2 % cuentan igual. Volatilidad alta no significa que el precio va a caer.
- **Se calcula con rendimientos, nunca con precios.** El precio no es estacionario y su desviación estándar depende de la tendencia.
- **Cambia con el tiempo.** Hay rachas tranquilas y rachas agitadas.

Importa a los dos lados de la operación. Para una distribuidora que paga en dólares es riesgo de costo; para una tequilera que cobra en dólares, riesgo de ingreso.

### La desviación estándar, desde cero

Dos camiones tardan en promedio 24 minutos. El A hizo 23, 24, 25, 24 y 24; el B, 10, 40, 15, 35 y 20. Para medir la diferencia del B:

1. distancia al promedio: −14, +16, −9, +11, −4;
2. al cuadrado, para que no se cancelen: 196, 256, 81, 121, 16;
3. promedio, dividiendo entre $n-1$: $670/4 = 167.5$, la **varianza**;
4. raíz, para regresar a minutos: $\sqrt{167.5} \approx 12.9$, la **desviación estándar**.

El camión A se desvía 0.7 minutos. Mismo promedio, experiencia muy distinta. La volatilidad es exactamente esa cuenta aplicada a rendimientos.

## La receta en tres pasos

**Paso 1. Rendimientos.** $\ r_t = \ln(P_t / P_{t-1})$

**Paso 2. Desviación estándar.**

$$
\hat{\sigma} = \sqrt{\frac{1}{n-1}\sum_{t=1}^{n}(r_t - \bar{r})^2}
$$

**Paso 3. Anualizar**, para poder comparar.

$$
\sigma_{\text{anual}} = \sigma_{\text{diaria}} \times \sqrt{252}
$$

```python
rend = 100 * np.log(precio).diff().dropna()
vol_anual = rend.std() * np.sqrt(252)
```

### ¿Por qué la raíz?

Porque unos días suben y otros bajan, y los movimientos se compensan en parte. Cien pasos al azar alejan en promedio unos diez, no cien. El riesgo crece con la **raíz** del tiempo.

| Datos | Factor para anualizar |
|---|---|
| Diarios | $\sqrt{252} \approx 15.87$ |
| Semanales | $\sqrt{52} \approx 7.21$ |
| Mensuales | $\sqrt{12} \approx 3.46$ |

Se usan 252 y no 365 porque ese es el número aproximado de días hábiles de mercado en un año. La regla supone rendimientos sin autocorrelación y con varianza constante. Lo segundo no se cumple del todo, así que la cifra anual sirve para comparar, no como una promesa.

## Del porcentaje a los pesos

Traducir es la habilidad que más se valora. Con una volatilidad anual de 12 % y el dólar en 18.50:

- volatilidad diaria: $12\,\% / 15.87 \approx 0.76\,\%$;
- movimiento típico de un día: $18.50 \times 0.0076 \approx 14$ centavos;
- día malo, al 95 %: $1.96 \times 14 \approx 27$ centavos.

### Caso: una exportadora de botanas

Una empresa ficticia cobra 250,000 dólares al mes y paga sus costos en pesos. El dólar está en 18.60 y su volatilidad anual es de 15 %.

1. Ingreso a tipo de cambio de hoy: $250{,}000 \times 18.60 = 4.65$ millones de pesos.
2. Volatilidad mensual: $15\,\%/\sqrt{12} \approx 4.33\,\%$.
3. Variación en un mes típico: $4.33\,\% \times 4.65$ millones $\approx 201$ mil pesos.
4. Colchón de dos desviaciones, cerca de 95 %: unos 403 mil pesos.

Le preocupa que el dólar **baje**, porque cobra en dólares y paga en pesos. A una importadora con la misma exposición le preocuparía lo contrario.

## ¿Cuántos días mirar hacia atrás?

Un solo número para diez años mezcla meses tranquilos con crisis. Por eso se calcula con una ventana móvil:

| Ventana | Comportamiento | Uso habitual |
|---|---|---|
| 21 días (un mes) | Reacciona rápido y brinca mucho | Tesorería |
| 63 días (un trimestre) | Equilibrio | Reporte trimestral |
| 252 días (un año) | Muy estable, llega tarde a la crisis | Presupuesto |

Es como un termómetro: el que mide cada minuto avisa pronto pero oscila; el que promedia el día es estable y tarda.

:::{admonition} Cuándo no usar la volatilidad histórica
:class: warning
- Como pronóstico: es una fotografía del pasado.
- Con muy pocos datos: con 21 observaciones la estimación tiene mucho error.
- Como medida completa del riesgo: no distingue subidas de bajadas ni describe bien los días extremos. Los rendimientos tienen colas más pesadas que la distribución normal.
:::

## Errores comunes

- Sacar la desviación estándar de los *precios*.
- Anualizar con 365, o multiplicar por 252 en lugar de por su raíz.
- Mezclar frecuencias, como usar $\sqrt{12}$ con datos diarios.

Si la volatilidad del dólar resulta de 300 % anual, ocurrió uno de los tres.

## Resumen

- Volatilidad es la desviación estándar de los rendimientos.
- La receta: rendimientos, desviación, raíz del tiempo.
- Siempre se traduce a pesos y se dice qué dirección duele.
- El tamaño de la ventana decide entre rapidez y estabilidad.

## Ejercicios

1. Un activo tiene volatilidad diaria de 1 %. Calcula la mensual (21 días) y la anual.
2. Los rendimientos de cuatro días son +0.81, −0.43, +1.24 y −0.43 %. Calcula la volatilidad diaria.
3. Una importadora paga 100,000 dólares al mes. El dólar está en 18.50 y la volatilidad anual es de 12 %. ¿De qué tamaño es un colchón mensual de dos desviaciones?

## Lecturas recomendadas

{cite:t}`tsay2010analysis`, capítulo 3. {cite:t}`funcas2023analisis`, sobre análisis financiero con datos masivos.
