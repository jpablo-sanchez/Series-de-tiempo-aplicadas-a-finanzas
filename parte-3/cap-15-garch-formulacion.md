---
title: "Cap. 15. GARCH básico: formulación e interpretación"
---

# Cap. 15. GARCH básico: formulación e interpretación

*Tema 3.2.1 del programa.*

## La pregunta financiera

Hoy el dólar se movió 3 %, algo muy raro. ¿Qué se espera para mañana? ¿Y para dentro de un mes? La respuesta intuitiva es buena: mañana seguirá nervioso, y dentro de un mes probablemente se habrá calmado. El GARCH pone números a esa intuición.

## La intuición: ancla, susto y memoria

Si ayer cayó una tormenta en Guadalajara, hoy es probable que llueva, pero tarde o temprano regresa el clima normal de la temporada. El GARCH describe la volatilidad con esas tres piezas:

| Parámetro | Nombre | Pregunta |
|---|---|---|
| $\omega$ | el **ancla** | ¿Cuál es el nivel de base? |
| $\alpha$ | el **susto** | ¿Cuánto pesa la sorpresa de ayer? |
| $\beta$ | la **memoria** | ¿Cuánto del nerviosismo de ayer se queda? |

El nombre completo, *Generalized AutoRegressive Conditional Heteroskedasticity*, solo dice que la varianza cambia con el tiempo y depende de su pasado. Lo propuso {cite:t}`bollerslev1986generalized` como generalización del modelo ARCH de {cite:t}`engle1982autoregressive`, trabajo por el que Engle recibió el Premio Nobel de Economía en 2003.

## La formalización mínima

El rendimiento es una media más una sorpresa, y la varianza de la sorpresa se actualiza cada día:

$$
r_t = \mu + \varepsilon_t, \qquad \varepsilon_t = \sigma_t z_t
$$

$$
\sigma^2_t = \omega + \alpha\, \varepsilon^2_{t-1} + \beta\, \sigma^2_{t-1}
$$

donde $z_t$ tiene media cero y varianza uno. Es una receta recursiva: para saber la varianza de hoy basta con la varianza y la sorpresa de ayer.

### GARCH es una EWMA con ancla

Si $\omega = 0$, $\alpha = 0.06$ y $\beta = 0.94$, la ecuación es exactamente la EWMA del [capítulo anterior](cap-14-episodios-ewma.md). Hay dos diferencias: el GARCH **estima** los pesos con los datos, y con $\alpha + \beta < 1$ **regresa** a un nivel normal. La EWMA es un globo que sube con cada susto; el GARCH es el mismo globo amarrado a una piedra.

## A mano

Con $\omega = 0.02$, $\alpha = 0.08$ y $\beta = 0.90$, una volatilidad de ayer de 0.8 % y una sorpresa de −2 %:

$$
\sigma^2 = \underbrace{0.02}_{\text{ancla}} + \underbrace{0.08 \times 4}_{\text{susto}} + \underbrace{0.90 \times 0.64}_{\text{memoria}} = 0.916
\quad\Rightarrow\quad \sigma \approx 0.96\,\%
$$

La volatilidad pasó de 0.80 a 0.96 % en un día. Si la sorpresa hubiera sido de +2 %, el resultado sería idéntico, porque el modelo usa el cuadrado.

## De dónde salen los parámetros

Nadie los calcula a mano. La computadora prueba combinaciones y se queda con la que hace más creíble lo observado: **máxima verosimilitud**. Es como tener el pozole ya hecho y querer adivinar la receta: se prueba una, se compara, se ajusta y se repite hasta que sabe igual.

```python
from arch import arch_model

rend = 100 * np.log(precio).diff().dropna()        # en porcentaje
ajuste = arch_model(rend, mean="Constant", vol="GARCH", p=1, q=1, dist="t").fit(disp="off")
print(ajuste.summary())
```

:::{admonition} Detalles que evitan errores
:class: tip
- En la librería `arch`, `p` es el número de sorpresas al cuadrado (el término $\alpha$) y `q` el de varianzas pasadas (el término $\beta$). Otros textos usan las letras al revés.
- Los rendimientos van en porcentaje (× 100). Con números muy pequeños el optimizador puede no converger.
- `dist="t"` usa la distribución t de Student, que representa mejor los días extremos.
:::

## Los cuatro números que se interpretan

Los parámetros sueltos dicen poco. Se traducen así:

| Número | Fórmula | Con el ejemplo | En palabras |
|---|---|---|---|
| Persistencia | $\alpha + \beta$ | 0.98 | «Los sustos duran» |
| Vida media | $\ln 0.5 / \ln(\alpha+\beta)$ | 34 días hábiles | «En mes y medio se va la mitad del susto» |
| Varianza normal | $\omega / (1-\alpha-\beta)$ | 1.00, es decir σ = 1 % | «Lo típico es moverse 1 % al día» |
| Volatilidad anual normal | $\sigma \times \sqrt{252}$ | 15.9 % | «Para comparar con otros activos» |

La vida media crece muy rápido cuando la persistencia se acerca a uno:

| $\alpha+\beta$ | 0.90 | 0.95 | 0.98 | 0.99 |
|---|---|---|---|---|
| Vida media (días hábiles) | 6.6 | 13.5 | 34 | 69 |

### Nervioso o memorioso

Un activo con $\alpha = 0.15$ y $\beta = 0.80$ es **nervioso**: cada noticia lo sacude, pero se calma en unas dos semanas y media. Uno con $\alpha = 0.03$ y $\beta = 0.96$ es **memorioso**: casi no reacciona, pero lo que se le mete tarda más de tres meses en irse a la mitad.

## Pronosticar

El pronóstico a un día sale directo de la ecuación. A más días, la varianza camina hacia su nivel normal, desde arriba después de una tormenta y desde abajo en plena calma.

```{figure} ../figuras/10-garch-ancla.png
:name: fig-garch-ancla
:alt: Dos curvas de volatilidad pronosticada, una que baja desde 2 por ciento y otra que sube desde 0.5 por ciento, y las dos se acercan a la línea de 1 por ciento.

Pronóstico a 120 días con ω = 0.02, α = 0.08 y β = 0.90, desde dos puntos de partida.
```

Para el riesgo acumulado de varios días **se suman varianzas, no volatilidades**:

$$
\sigma_{1:h} = \sqrt{\sigma^2_{T+1} + \sigma^2_{T+2} + \dots + \sigma^2_{T+h}}
$$

## Resumen

- GARCH: ancla, más susto, más memoria.
- Es una EWMA que aprende sus pesos y regresa a un nivel normal.
- Se reportan persistencia, vida media y volatilidad normal, no α y β sueltos.
- Pronostica el tamaño del movimiento, nunca su dirección.

## Ejercicios

1. Con $\omega = 0.02$, $\alpha = 0.08$, $\beta = 0.90$, $\sigma^2_{t-1} = 1$ y una sorpresa de −2.5 %, calcula la volatilidad de hoy.
2. Si $\alpha + \beta = 0.97$, ¿cuál es la vida media de un choque?
3. Escribe una frase para un director a partir de estos resultados: $\alpha = 0.05$, $\beta = 0.94$ y volatilidad anual normal de 12 %.

## Lecturas recomendadas

{cite:t}`tsay2010analysis`, capítulo 3. {cite:t}`linton2025time`, sobre modelos de volatilidad.
