---
title: "Cap. 14. Episodios de alta volatilidad y EWMA"
---

# Cap. 14. Episodios de alta volatilidad y EWMA

*Tema 3.1.2 del programa.*

## La pregunta financiera

«El mercado está muy nervioso.» ¿Comparado con qué? ¿Desde cuándo? Este capítulo convierte esa impresión en una regla con fechas, y presenta una medida que reacciona a lo reciente sin olvidar de golpe lo anterior.

## La volatilidad llega en racimos

Los días agitados no se reparten al azar: llegan juntos, igual que las tormentas de julio en Guadalajara. Un día movido suele traer otro. Este **agrupamiento de volatilidad** es una de las regularidades más estables de las finanzas {cite:p}`cont2001empirical`, junto con otras dos:

- **regreso a la media**: después de cada pico, la volatilidad vuelve poco a poco a un nivel normal;
- **colas pesadas**: los movimientos extremos son más frecuentes de lo que predice una distribución normal.

El agrupamiento es una buena noticia: si la volatilidad tiene memoria, se puede pronosticar.

## Una regla para definir un episodio

Una regla útil es la que cualquiera puede repetir y obtener lo mismo:

1. **Medir** la volatilidad de 21 días, día por día.
2. **Fijar un umbral**, por ejemplo el percentil 90 de la historia. Por construcción, 10 % de los días queda por encima.
3. **Exigir duración**: cuenta como episodio si se mantiene al menos cinco días hábiles seguidos.
4. **Buscar la causa** en las noticias de esas fechas.

La estadística dice *cuándo*; el análisis dice *por qué*. El percentil y la duración son convenciones que se pueden cambiar, siempre que se declaren.

:::{admonition} El percentil 90 siempre encuentra algo
:class: warning
Aun en una década tranquila, 10 % de los días estará arriba del percentil 90. Un episodio es «alto» respecto de la historia que se eligió. Por eso se reporta también el nivel, por ejemplo «33 % anual contra una mediana de 9 %», y el periodo usado.
:::

### Episodios que todo analista del peso conoce

| Cuándo | Qué ocurrió | Tipo de choque |
|---|---|---|
| Fines de 2008 y principios de 2009 | Crisis financiera global: el dólar pasó de cerca de 10 a más de 14 pesos | Global |
| Noviembre de 2016 | Elección presidencial en Estados Unidos | Político externo |
| Marzo de 2020 | Pandemia: el dólar se acercó a 25 pesos en unas semanas | Global |
| Junio de 2024 | Elección en México: de cerca de 17 a más de 18 en días | Local |

Las cifras son aproximadas. Antes de citarlas en un reporte se verifican en la serie del Banco de México.

## EWMA: lo reciente pesa más

La ventana móvil tiene un defecto. Todos sus días pesan lo mismo, y cuando un día extremo sale de la ventana, la volatilidad cae de golpe aunque ese día no haya pasado nada.

La **media móvil con ponderación exponencial** (EWMA) lo corrige:

$$
\sigma^2_t = \lambda\, \sigma^2_{t-1} + (1-\lambda)\, r^2_{t-1}
$$

Con $\lambda = 0.94$, valor que popularizó RiskMetrics para datos diarios {cite:p}`riskmetrics1996technical`, la varianza de hoy es 94 % de lo que se creía ayer más 6 % de la sorpresa de ayer.

```{figure} ../figuras/09-ewma-ventana.png
:name: fig-ewma
:alt: Después de un susto de 4 por ciento, la volatilidad de ventana sube, se queda plana 21 días y cae de golpe. La EWMA sube y desciende gradualmente.

La ventana recuerda el susto completo durante 21 días y después lo olvida de un día para otro. La EWMA lo olvida poco a poco.
```

### A mano

Ayer la volatilidad era de 1 % y el peso se movió 3 %:

$$
\sigma^2 = 0.94 \times 1^2 + 0.06 \times 3^2 = 0.94 + 0.54 = 1.48
\quad\Rightarrow\quad \sigma \approx 1.22\,\%
$$

Un solo susto subió la volatilidad de 1.00 a 1.22 %. El peso de cada día es 94 % del peso del siguiente: el rendimiento de ayer pesa 6 %, el de hace diez días 3.4 % y el de hace 21, 1.7 %.

```python
ewma = np.sqrt((rend ** 2).ewm(alpha=0.06, adjust=False).mean()) * np.sqrt(252)
```

En `pandas`, `alpha` es $1 - \lambda$. Además, el valor calculado en la fecha $t$ ya incluye el rendimiento de ese día; para compararlo con lo que se sabía la víspera hay que recorrerlo un día con `.shift(1)`.

## El límite de la EWMA

La EWMA no tiene **ancla**. No sabe cuál es el nivel normal, así que su pronóstico para mañana, para la próxima semana y para dentro de un año es el mismo. Si hoy hay tormenta, supone tormenta para siempre. Los datos dicen otra cosa: la volatilidad regresa. El modelo que incorpora ese regreso es el [GARCH](cap-15-garch-formulacion.md).

## Resumen

- La volatilidad se agrupa, regresa a la media y convive con colas pesadas.
- Un episodio se define con medida, umbral y duración, todo declarado.
- La EWMA da más peso a lo reciente y no olvida de golpe.
- Le falta un nivel normal al cual regresar.

## Ejercicios

1. Ayer $\sigma = 0.8\,\%$ y el rendimiento fue de −2 %. Calcula la volatilidad EWMA de hoy con $\lambda = 0.94$.
2. ¿Qué pasa con la EWMA si se usa $\lambda = 0.80$? ¿Y con $\lambda = 0.99$?
3. La volatilidad supera el percentil 90 durante tres días y regresa. Según la regla del capítulo, ¿es un episodio? ¿Lo mencionarías de todos modos?

## Lecturas recomendadas

{cite:t}`cont2001empirical`, un artículo breve y muy citado. {cite:t}`riskmetrics1996technical`.
