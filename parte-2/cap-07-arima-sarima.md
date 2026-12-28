---
title: "Cap. 7. Modelos ARIMA y SARIMA: identificación y estimación"
---

# Cap. 7. Modelos ARIMA y SARIMA: identificación y estimación

*Tema 2.1.1 del programa.*

## La pregunta financiera

Una armadora debe decidir en diciembre cuántos autos pedir para los próximos meses. Tiene siete años de ventas mensuales y ninguna otra información. ¿Qué tanto puede extraer de su propia historia? Los modelos ARIMA responden esa pregunta: explican la serie usando solo su pasado.

## La intuición: tres ingredientes

ARIMA son las siglas en inglés de *modelo autorregresivo integrado de media móvil*. Cada parte aporta un ingrediente:

| Parte | Orden | Qué usa | Pregunta |
|---|---|---|---|
| **AR** | $p$ | Valores pasados de la serie | ¿Cuántos periodos recuerda? |
| **I** | $d$ | Diferencias | ¿Cuántas veces hay que diferenciar? |
| **MA** | $q$ | Errores pasados del modelo | ¿Cuántas sorpresas siguen influyendo? |

La parte MA es la que más se malinterpreta. **No es un promedio móvil** como los que suavizan una gráfica. Si el modelo se quedó corto en mayo, ese error puede ayudar a ajustar junio. El programa calcula esos errores al estimar; nadie los captura a mano.

## La formalización mínima

Un ARIMA(1,1,1) se escribe sobre la serie diferenciada, $\Delta Y_t = Y_t - Y_{t-1}$:

$$
\Delta Y_t = c + \phi_1\, \Delta Y_{t-1} + \varepsilon_t + \theta_1\, \varepsilon_{t-1}
$$

El cambio de hoy depende del cambio anterior ($\phi_1$), de la sorpresa anterior ($\theta_1$) y de una sorpresa nueva ($\varepsilon_t$). La constante $c$, cuando se incluye, representa el crecimiento promedio por periodo.

Dos casos particulares ya son conocidos: el ARIMA(0,1,0) sin constante es el paseo aleatorio, y por lo tanto el pronóstico ingenuo; con constante es el paseo aleatorio con deriva.

## Cuando hay temporada: SARIMA

Si el patrón se repite cada $s$ periodos, se agrega una segunda terna de órdenes que mira al mismo mes de los años anteriores:

$$
\text{SARIMA}(p,d,q)(P,D,Q)_s
$$

- $(p,d,q)$: memoria de un mes al siguiente;
- $(P,D,Q)$: memoria de un año al siguiente;
- $s$: longitud del ciclo, 12 en datos mensuales, 4 en trimestrales, 7 en diarios con patrón semanal.

La diferencia estacional $D = 1$ compara cada mes con el mismo mes del año anterior: diciembre de 2024 contra diciembre de 2023, y no solo contra noviembre.

```{figure} ../figuras/06-arima-sarima.png
:name: fig-arima-sarima
:alt: Ventas reales de los últimos tres años con dos pronósticos para 2025. El ARIMA es casi una línea horizontal y el SARIMA sigue los picos de la temporada.

Pronósticos para 2025 hechos con datos hasta diciembre de 2024. El ARIMA(1,1,1) promedia la temporada; el SARIMA la reproduce.
```

| Conviene ARIMA si… | Conviene SARIMA si… |
|---|---|
| No hay patrón de calendario | Hay picos de la ACF en $s$, $2s$, $3s$ |
| La memoria relevante es reciente | El mismo mes del año pasado ayuda a explicar |
| Ejemplo: un tipo de cambio | Ejemplo: ventas al menudeo, turismo, electricidad |

No se trata de usar el más avanzado, sino el que explica la estructura que se observa.

## Identificar: proponer candidatos

1. **Graficar** y anotar tendencia, temporada y quiebres.
2. **Transformar** si la variabilidad crece con el nivel.
3. **Elegir $d$ y $D$** con el menor número de diferencias que estabilice la serie. En la práctica, $d + D$ rara vez pasa de 2.
4. **Leer ACF y PACF** de la serie ya diferenciada: la PACF sugiere $p$; la ACF sugiere $q$; los picos en $s$ sugieren $P$ o $Q$.
5. **Escribir tres a cinco candidatos**, no uno.

En las ventas simuladas, la ACF con $d=1$ muestra un pico enorme en el rezago 12. Al agregar $D=1$ queda una barra negativa clara en 12 y otra en el borde de la banda en 1, que sugieren $q=1$ y $Q=1$. El candidato natural es SARIMA(0,1,1)(0,1,1)₁₂, conocido como *modelo de aerolíneas* porque Box y Jenkins lo usaron con datos de pasajeros {cite:p}`box2015time`.

## Estimar: ajustar los parámetros

```python
from statsmodels.tsa.arima.model import ARIMA

modelo = ARIMA(train, order=(0, 1, 1), seasonal_order=(0, 1, 1, 12))
ajuste = modelo.fit()
print(ajuste.summary())

salida = ajuste.get_forecast(steps=12)
media, intervalo = salida.predicted_mean, salida.conf_int(alpha=0.20)   # banda de 80 %
```

El programa busca los coeficientes que hacen más creíble lo observado, un procedimiento llamado **máxima verosimilitud**. Al analista le toca interpretar: si los coeficientes son distintos de cero, si el ajuste convergió y si los candidatos se distinguen entre sí.

### Comparar candidatos con criterios de información

Un modelo con más parámetros siempre se ajusta mejor a los datos que ya vio. El **AIC** y el **BIC** premian el ajuste y castigan la complejidad; el BIC castiga más. Menor es mejor. Con muestras pequeñas se prefiere el **AICc**, una versión corregida del AIC.

| Modelo | AICc | BIC |
|---|---|---|
| SARIMA(0,1,1)(0,1,1)₁₂ | 844.9 | 851.3 |
| SARIMA(1,1,1)(0,1,1)₁₂ | 845.0 | 853.5 |
| SARIMA(1,1,1)(1,1,1)₁₂ | 844.7 | 855.1 |

Los tres AICc son prácticamente iguales. Con un empate así gana el más sencillo, que además tiene el menor BIC.

:::{admonition} Solo se comparan modelos comparables
:class: warning
El AIC y el BIC sirven para comparar modelos ajustados **a los mismos datos y con las mismas diferencias**. No se puede usar el AIC para elegir entre un ARIMA(1,1,1) y un ARIMA(1,2,1), ni entre un ARIMA y un ETS. Para eso se usa el error fuera de muestra.
:::

:::{admonition} Cuándo no usar este método
:class: warning
- Con muy pocos datos: un SARIMA mensual pide al menos cuatro o cinco años.
- Después de un quiebre reciente, si no se trata aparte.
- Para pronosticar el riesgo: ARIMA modela la *media*. De la volatilidad se ocupa la [Parte III](../parte-3/cap-15-garch-formulacion.md).
- Con la esperanza de vencer al mercado: en precios diarios suele empatar con el pronóstico ingenuo.
:::

## Resumen

- AR usa valores pasados, I diferencia, MA usa errores pasados.
- SARIMA agrega la memoria del mismo mes en años anteriores.
- ACF y PACF proponen; AICc, residuales y prueba deciden.
- Entre modelos empatados, el más simple.

## Ejercicios

1. Explica en palabras qué significa cada número de un SARIMA(1,0,0)(0,1,1)₄. ¿Qué frecuencia tienen los datos?
2. Una serie mensual con $d=1$ tiene una ACF con picos en 12 y 24. ¿Qué cambiarías del modelo?
3. Un compañero elige ARIMA(5,2,5) porque «tiene el mejor ajuste en el entrenamiento». Dale dos razones para dudar.

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, capítulo 9. {cite:t}`box2015time`. {cite:t}`perez2011series`, en español.
