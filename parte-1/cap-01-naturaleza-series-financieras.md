---
title: "Cap. 1. Naturaleza de las series financieras"
---

# Cap. 1. Naturaleza de las series financieras

*Tema 1.1.1 del programa: tendencia, estacionalidad y volatilidad.*

## La pregunta financiera

Si se conoce cómo se comportó el dólar durante los últimos cinco años, ¿esa información ayuda a entender o a pronosticar lo que puede ocurrir después? Todo el libro trata de responder esa pregunta con honestidad. El primer paso es aprender a mirar: antes de elegir un modelo hay que describir qué hace la serie.

## Qué es una serie de tiempo

Una **serie de tiempo** es un conjunto de observaciones de una variable, registradas en orden a lo largo del tiempo {cite:p}`hyndman2021forecasting`. Se escribe

$$
\{Y_t\}, \qquad t = 1, 2, \dots, T
$$

donde $Y_t$ es el valor de la variable en el momento $t$ y $T$ es el número de periodos.

Lo que la distingue de cualquier otra tabla de datos es que **el orden importa**. Si se revuelven los renglones de una encuesta, no se pierde nada. Si se revuelven los precios de un año, se pierde justo lo que se quería estudiar: cómo un día lleva al siguiente.

Una **serie de tiempo financiera** registra una variable de los mercados o de la empresa: un tipo de cambio, el precio de una acción, un índice bursátil, una tasa de interés, las ventas mensuales. Las series de mercado tienen un rasgo propio, la incertidumbre: incluso con toda la historia a la mano, el siguiente valor nunca se conoce por completo {cite:p}`tsay2010analysis`.

### La frecuencia

La **frecuencia** es la periodicidad con la que se registra el dato: diaria, semanal, mensual, trimestral o anual. No es un detalle técnico, porque decide qué se puede ver. Las ventas diarias de una tienda muestran la quincena y el fin de semana; las mensuales muestran la temporada navideña y esconden lo anterior.

| Serie | Frecuencia habitual | Fuente en México |
|---|---|---|
| Tipo de cambio FIX | Diaria (días hábiles) | Banco de México |
| Índice Nacional de Precios al Consumidor | Quincenal y mensual | INEGI |
| Producto interno bruto | Trimestral | INEGI |
| Ventas de una empresa | Diaria o mensual | Registros internos |

## Los tres rasgos que se buscan primero

```{figure} ../figuras/01-componentes.png
:name: fig-componentes
:alt: Tres gráficas de línea que muestran una serie con tendencia creciente, una serie con ondas regulares y una serie con un periodo agitado.

Tendencia, estacionalidad y volatilidad en tres series simuladas. En la práctica suelen aparecer mezcladas.
```

### Tendencia

Hay **tendencia** cuando los datos aumentan o disminuyen a largo plazo. No tiene que ser una línea recta y puede cambiar de dirección. La pregunta que responde es *¿hacia dónde va?*

:::{admonition} Un error frecuente
:class: warning
Si una acción cae hoy 5 %, no se puede afirmar que tiene tendencia decreciente. Un movimiento de un día es una **fluctuación**. La tendencia se ve en muchos periodos.
:::

### Estacionalidad

Hay **estacionalidad** cuando un patrón se repite con un periodo fijo y conocido, casi siempre ligado al calendario: el mes, el trimestre, el día de la semana. Una empresa que vende juguetes conoce bien el suyo. La pregunta es *¿qué se repite y cada cuánto?*

No debe confundirse con un **ciclo**, que también sube y baja, pero sin duración fija. Las expansiones y recesiones de la economía son ciclos: nadie puede marcarlas en el calendario del próximo año.

### Volatilidad

La **volatilidad** mide qué tan grandes son las fluctuaciones, y en finanzas se calcula con la desviación estándar de los rendimientos. La pregunta es *¿qué tanto se mueve?* Compárense dos activos:

- Activo A: 100, 101, 100, 102, 101, 102.
- Activo B: 100, 120, 85, 130, 75, 125.

Los dos cambian todos los días, pero el segundo es mucho más volátil. La volatilidad no dice hacia dónde irá el precio, solo con cuánta fuerza se mueve. La [Parte III](../parte-3/cap-13-volatilidad-historica.md) está dedicada a medirla y pronosticarla.

## Descomponer para entender

Una forma útil de pensar una serie es como la suma de sus partes:

$$
Y_t = T_t + S_t + R_t
$$

donde $T_t$ es la tendencia, $S_t$ la estacionalidad y $R_t$ lo que queda sin explicar. Cuando la temporada crece junto con el nivel, por ejemplo si diciembre siempre vende 30 % más y no «500 unidades más», describe mejor la versión multiplicativa, $Y_t = T_t \times S_t \times R_t$. Esta distinción regresa en el [capítulo 9](../parte-2/cap-09-modelos-ets.md).

En las series de precios de mercado, la estacionalidad suele ser débil o inexistente. Si el dólar bajara cada febrero de forma evidente, muchos lo aprovecharían y el patrón desaparecería. En las ventas, el turismo o el consumo eléctrico, en cambio, la temporada suele ser el rasgo dominante.

## Qué anotar al ver una serie por primera vez

1. ¿Qué mide, en qué unidades, con qué frecuencia y de qué fuente?
2. ¿Tiene tendencia? ¿Cambia de dirección?
3. ¿Algo se repite con el calendario?
4. ¿Hay épocas tranquilas y épocas agitadas?
5. ¿Hay saltos, datos raros o huecos?

Las primeras cuatro se contestan con lo visto aquí. La quinta es el tema de los capítulos [2](cap-02-no-estacionariedad-quiebres.md), [3](cap-03-preparacion-de-datos.md) y [5](cap-05-atipicos-episodios.md).

## Resumen

- Una serie de tiempo es una secuencia ordenada: el orden es información.
- Tendencia es dirección de largo plazo; estacionalidad, repetición con el calendario; volatilidad, intensidad del movimiento.
- Fluctuar no es lo mismo que ser volátil, y un ciclo no es una temporada.
- La primera herramienta de diagnóstico es una gráfica bien leída.

## Ejercicios

1. Clasifica cada caso como tendencia, estacionalidad, ciclo o volatilidad: (a) la venta de helados sube cada verano; (b) un índice crece durante diez años; (c) una criptomoneda sube 12 % y baja 9 % en la misma semana; (d) la inversión cae en una recesión y se recupera tres años después.
2. ¿Qué se pierde al pasar las ventas de una cafetería de frecuencia diaria a mensual? ¿Qué se gana?
3. Una empresa vende 1,000 unidades en un mes normal y 1,300 en diciembre. Cinco años después vende 2,000 en un mes normal. ¿Cuánto venderá en diciembre si la temporada es aditiva? ¿Y si es multiplicativa?

Las soluciones están en el [apéndice E](../apendices/e-soluciones-ejercicios.md).

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, capítulos 2 y 3. {cite:t}`tsay2010analysis`, capítulo 1. En español, {cite:t}`pena2010analisis`.
