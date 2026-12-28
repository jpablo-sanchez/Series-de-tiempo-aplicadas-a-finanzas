---
title: "Cap. 16. GARCH: reglas de uso y límites"
---

# Cap. 16. GARCH: reglas de uso y límites

*Tema 3.2.2 del programa.*

## La pregunta financiera

Una fintech de pagos internacionales estimó un GARCH para el peso con datos de enero de 2020 a junio de 2021. Obtuvo $\alpha + \beta = 0.999$ y una volatilidad normal de 25 % anual. Cinco años después lo sigue usando, sin volver a estimarlo, para fijar su colchón de liquidez. ¿Qué está haciendo mal? El caso se resuelve al final del capítulo.

## Antes de estimar: ¿hace falta un GARCH?

| Se revisa | Regla práctica | Si no se cumple |
|---|---|---|
| Cantidad de datos | 500 rendimientos diarios o más, unos dos años | Los parámetros son inestables |
| Escala | Rendimientos logarítmicos en % | El optimizador puede fallar |
| Agrupamiento | Efecto ARCH significativo | El GARCH no aporta nada |
| Datos limpios | Sin errores de captura | Un cero de más parece una crisis |

El agrupamiento se comprueba con la prueba **ARCH-LM** de {cite:t}`engle1982autoregressive`. Un valor p pequeño indica que sí hay efecto ARCH y que tiene sentido seguir.

```python
from statsmodels.stats.diagnostic import het_arch

valor_p = het_arch(rend, nlags=5)[1]
```

## Después de estimar: tres condiciones

1. $\omega > 0$: debe existir un piso positivo.
2. $\alpha \geq 0$ y $\beta \geq 0$: un susto no puede reducir la varianza.
3. $\alpha + \beta < 1$: si no, no hay ancla ni nivel normal.

Si alguna falla, el modelo no está listo. Primero se revisan los datos y la escala.

### Un semáforo de parámetros

Valores orientativos para datos *diarios* de divisas e índices. Es una guía práctica, no una ley.

| | Razonable | Revisar | No reportar así |
|---|---|---|---|
| $\alpha$ | 0.03 a 0.15 | 0.15 a 0.30 | Negativo o mayor que 0.30 |
| $\beta$ | 0.80 a 0.95 | 0.50 a 0.80, o más de 0.95 | Negativo o menor que 0.50 |
| $\alpha+\beta$ | 0.90 a 0.99 | 0.99 a 0.999 | 1 o más |
| Grados de libertad de la t | 4 a 15 | 2.5 a 4 | 2 o menos (varianza infinita) |
| Convergencia | Sin advertencias | — | No convergió |

## El diagnóstico de los residuales

Se calculan los residuales **estandarizados**, $z_t = \varepsilon_t / \sigma_t$. Si el modelo capturó la volatilidad, sus cuadrados ya no tienen memoria:

```python
z = ajuste.std_resid.dropna()
acorr_ljungbox(z ** 2, lags=[10])       # se busca un valor p alto
```

En el caso del libro, el valor p del efecto ARCH es prácticamente cero antes del modelo, y el de Ljung-Box sobre $z^2$ es 0.92 después. El GARCH absorbió el agrupamiento.

## Lo que hace y lo que no hace

| Sí hace | No hace |
|---|---|
| Pronosticar el *tamaño* del movimiento de los próximos días | Decir si el precio sube o baja |
| Adaptarse a la calma y a la tormenta | Anticipar noticias o crisis |
| Regresar a un nivel normal | Detectar por sí solo un cambio de régimen |
| Dar la base para bandas y alertas | Sustituir el juicio del analista |

El GARCH se parece al GPS. Sabe cómo está el tráfico y cuál es el habitual a esa hora. No sabe del choque que ocurrirá en diez minutos ni de la calle que cerraron hoy. Cuando el camino cambia, hay que recalcular la ruta.

## Los límites que se declaran

**Simetría.** Subir o bajar 3 % aumenta la volatilidad lo mismo. En acciones, las caídas suelen asustar más, algo que se conoce como efecto apalancamiento. Lo capturan extensiones como GJR-GARCH (en `arch`, `o=1`) o EGARCH.

**Solo mira hacia atrás.** Aprende de lo ocurrido; no anticipa choques nuevos.

**Cambio de régimen.** Si cambió la política monetaria o terminó una crisis, los parámetros viejos engañan. Una persistencia casi igual a uno puede ser señal de un quiebre sin tratar, y no de una memoria larguísima.

**Horizonte.** Es útil a días o semanas. A meses, el pronóstico es casi el nivel normal.

:::{admonition} Frase para la nota ejecutiva
:class: tip
«El modelo describe la dinámica reciente de la volatilidad; no anticipa eventos extraordinarios.»
:::

## Con qué frecuencia se vuelve a estimar

No hay una regla universal. Una práctica razonable es actualizar el pronóstico a diario, reestimar los parámetros cada mes y hacerlo de inmediato después de un evento que cambie el comportamiento del mercado. Lo importante es que la frecuencia esté escrita.

## Solución del caso

La fintech rompe tres reglas. Usó unos 18 meses, menos de los 500 datos recomendados y todos de un periodo de crisis. Aceptó una persistencia de 0.999, casi sin ancla. Y no ha vuelto a estimar en cinco años. Su volatilidad normal de 25 % refleja la pandemia, así que probablemente mantiene **demasiado dinero inmovilizado**. El error contrario, calibrar en un periodo tranquilo, sería más peligroso: el colchón se quedaría corto justo cuando hace falta.

La recomendación es reestimar con varios años que incluyan calma y tormenta, comparar los parámetros entre periodos y fijar un calendario de revisión.

## Resumen

- Antes: suficientes datos, escala en % y efecto ARCH.
- Después: $\omega > 0$, $\alpha, \beta \ge 0$, $\alpha + \beta < 1$ y $z^2$ sin memoria.
- Los límites se declaran: simetría, pasado reciente, régimen y horizonte.
- Un modelo sin fecha de revisión caduca sin avisar.

## Ejercicios

1. Un GARCH del peso da $\alpha = 0.07$ y $\beta = 0.95$. ¿Qué haces antes de presentarlo?
2. Después de estimar, el Ljung-Box de $z^2$ da un valor p de 0.01. ¿Qué significa y qué intentarías?
3. ¿En cuál caso confiarías menos: la volatilidad del peso para mañana, o la de una criptomoneda de tres meses de vida a dos años? Da dos razones.

## Lecturas recomendadas

{cite:t}`tsay2010analysis`, capítulo 3. {cite:t}`hainaut2022continuous`, para quien quiera ver modelos avanzados con cambio de régimen; exige matemáticas de posgrado.
