---
title: "Cap. 9. Modelos ETS: error, tendencia y estacionalidad"
---

# Cap. 9. Modelos ETS: error, tendencia y estacionalidad

*Temas 2.2.1 y 2.2.2 del programa.*

## La pregunta financiera

La directora comercial no quiere oír hablar de rezagos ni de diferencias. Pregunta tres cosas: en qué nivel están las ventas, a qué ritmo crecen y cuánto pesa cada mes. Los modelos ETS están construidos con esas mismas tres piezas.

## La intuición: promedios con memoria

El **suavizamiento exponencial** calcula el nivel actual como un promedio en el que lo reciente pesa más y lo viejo se desvanece poco a poco:

$$
\ell_t = \alpha\, Y_t + (1-\alpha)\, \ell_{t-1}, \qquad 0 < \alpha < 1
$$

Con $\alpha$ cercano a 1, el modelo casi solo escucha el último dato. Con $\alpha$ cercano a 0, casi no cambia de opinión. ETS aplica la misma idea a la tendencia y a la temporada, y agrega un modelo para el error, lo que permite calcular intervalos y comparar especificaciones.

## Cómo se lee un ETS

Las tres letras indican, en este orden, el tipo de **E**rror, de **T**endencia y de e**S**tacionalidad:

| Letra | Significado |
|---|---|
| N | Ninguna |
| A | Aditiva |
| Ad | Aditiva amortiguada: crece cada vez menos |
| M | Multiplicativa |

| Modelo | En palabras | Ejemplo |
|---|---|---|
| ETS(A,N,N) | Solo nivel | Ventas estables cerca de 1,000 unidades |
| ETS(A,A,N) | Nivel y tendencia | Una empresa que suma unas 50 unidades cada mes |
| ETS(A,A,A) | Nivel, tendencia y temporada fija | Además, diciembre agrega unas 500 unidades |
| ETS(M,A,M) | Temporada proporcional | Diciembre vende 30 % más que un mes normal |

### ¿Aditiva o multiplicativa?

- **Aditiva:** la temporada suma o resta cantidades parecidas cada año, *nivel + tendencia + temporada*.
- **Multiplicativa:** la temporada crece con el nivel, *(nivel + tendencia) × temporada*.

La gráfica casi siempre lo muestra. Si los picos de diciembre se hacen más altos conforme crecen las ventas, es multiplicativa.

### La tendencia amortiguada

Una tendencia lineal supone que se crecerá igual para siempre. La versión **amortiguada** supone que el crecimiento se va frenando. En horizontes largos suele ser la opción más prudente.

## La formalización mínima

El ETS(A,A,A) actualiza sus piezas con cada nuevo error $\varepsilon_t$:

$$
\begin{aligned}
Y_t &= \ell_{t-1} + b_{t-1} + s_{t-m} + \varepsilon_t \\
\ell_t &= \ell_{t-1} + b_{t-1} + \alpha\, \varepsilon_t \\
b_t &= b_{t-1} + \beta\, \varepsilon_t \\
s_t &= s_{t-m} + \gamma\, \varepsilon_t
\end{aligned}
$$

donde $\ell$ es el nivel, $b$ la tendencia, $s$ la temporada y $m$ la longitud del ciclo. Los parámetros $\alpha$, $\beta$ y $\gamma$ dicen qué tan rápido aprende cada pieza.

```python
from statsmodels.tsa.exponential_smoothing.ets import ETSModel

ajuste = ETSModel(train, error="add", trend="add", seasonal="add",
                  seasonal_periods=12).fit(disp=False)
ajuste.forecast(12)
```

## Selección automática

Se pueden ajustar varias especificaciones y ordenarlas por AICc. En las ventas del libro:

| Modelo | AICc |
|---|---|
| ETS(A,A,A) | **997.3** |
| ETS(A,Ad,A) | 1,007.7 |
| ETS(M,A,M) | 1,038.1 |
| ETS(A,A,N) | 1,155.7 |
| ETS(A,N,N) | 1,162.0 |

El criterio elige tendencia y temporada aditivas. Coincide con la gráfica, donde los picos tienen un tamaño parecido todos los años.

El proceso automático es útil para no olvidar candidatos, pero no es mágico. Solo compara lo que se le dio, no sabe de quiebres ni de eventos y puede elegir un modelo que no se pueda explicar. Lo que entrega es una propuesta que se revisa con residuales y con la prueba.

:::{admonition} Recordatorio
:class: important
El AICc de un ETS **no se compara** con el de un ARIMA: se calculan sobre datos con distinto tratamiento. Entre familias, el árbitro es el error fuera de muestra.
:::

## ¿ARIMA o ETS?

| | ARIMA / SARIMA | ETS |
|---|---|---|
| Idea central | Memoria y diferencias | Nivel, tendencia y temporada |
| Estacionariedad | Se logra diferenciando | No la requiere |
| Se explica a dirección | Con más esfuerzo | Con facilidad |
| Punto fuerte | Memoria de corto plazo | Tendencia y temporada claras |

No son rivales absolutos: algunos ETS equivalen a un ARIMA particular. Por ejemplo, el ETS(A,N,N) equivale a un ARIMA(0,1,1). Lo sensato es probar los dos.

:::{admonition} Cuándo no usar este método
:class: warning
- Errores o temporadas multiplicativas con ceros o valores negativos.
- Series con más de una temporada a la vez, como datos por hora con patrón diario y semanal.
- Rendimientos financieros: no tienen nivel, tendencia ni temporada que suavizar.
:::

## Resumen

- ETS separa nivel, tendencia y temporada, y aprende dando más peso a lo reciente.
- Las tres letras indican error, tendencia y estacionalidad.
- La temporada es aditiva si su tamaño es constante y multiplicativa si crece con el nivel.
- La selección automática propone; el analista decide.

## Ejercicios

1. Escribe la especificación ETS para: (a) una serie estable sin temporada; (b) ventas crecientes cuyos picos también crecen; (c) una suscripción que crece cada vez más despacio, sin temporada.
2. Con $\alpha = 0.3$, un nivel anterior de 500 y un dato nuevo de 560, ¿cuál es el nuevo nivel?
3. ¿Por qué un ETS sin amortiguar puede ser peligroso para un presupuesto a cinco años?

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, capítulo 8.
