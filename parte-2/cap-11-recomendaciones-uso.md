---
title: "Cap. 11. Recomendaciones de uso: horizonte, supuestos e incertidumbre"
---

# Cap. 11. Recomendaciones de uso: horizonte, supuestos e incertidumbre

*Temas 2.4.1 y 2.4.2 del programa.*

## La pregunta financiera

«El próximo mes venderemos 1,200 unidades.» La frase es útil e incompleta. ¿Podrían ser 1,150? ¿Y 700? Quien compra inventario necesita saber qué tan ancho es el margen, porque de ahí sale cuánto arriesga.

## Por qué horizontes de uno a cuatro pasos

El programa recomienda concentrarse en horizontes de **uno a cuatro periodos**, por tres razones:

1. **La información se agota.** ARIMA y ETS usan la memoria reciente. Conforme el horizonte crece, el pronóstico tiende a la tendencia y a la temporada promedio.
2. **La incertidumbre se acumula.** Cada paso agrega sus propias sorpresas. En un paseo aleatorio, el margen crece con la raíz del horizonte: a cuatro periodos es el doble que a uno.
3. **Se puede corregir pronto.** Un pronóstico a un mes se verifica en un mes, y el modelo se actualiza.

Un paso es un periodo de la serie: cuatro pasos son cuatro meses en datos mensuales y cuatro días hábiles en datos diarios. Un horizonte más largo es legítimo si la decisión lo pide, pero hay que decir que el margen será mucho mayor.

| Horizonte | Uso habitual | Cómo presentarlo |
|---|---|---|
| 1 paso | Operación, compra inmediata | Punto e intervalo |
| 2 a 4 pasos | Presupuesto, inventario, cobertura | Intervalo y escenarios |
| Más de 4 | Planeación | Escenarios, no pronósticos puntuales |

## El intervalo de predicción

Un **intervalo de predicción** es el rango en el que se espera que caiga el dato futuro con cierta probabilidad:

$$
\hat{Y}_{T+h} \pm z \cdot \hat{\sigma}_h
$$

donde $\hat{\sigma}_h$ es el error estándar a $h$ pasos y $z$ depende de la cobertura: 1.28 para 80 % y 1.96 para 95 %. Si el pronóstico es 100 y el error estándar es 5, el intervalo de 95 % es

$$
100 \pm 1.96 \times 5 = [90.2,\ 109.8]
$$

:::{note} Un nombre que se confunde
En la práctica se le llama muchas veces «intervalo de confianza», y la función de `statsmodels` se llama `conf_int`. En sentido estricto, un intervalo de *confianza* se refiere a un parámetro desconocido, como una media; el de *predicción*, a un dato futuro, y es más ancho.
:::

### Lo que sí y lo que no significa

- Un intervalo de 80 % bien calibrado **falla 2 de cada 10 veces por diseño**. Si nunca fallara, sería demasiado ancho para servir.
- No es una garantía. Supone que el modelo es correcto y que el futuro se parece al pasado.
- Suele quedarse corto, porque no incluye el error de elegir mal el modelo ni los eventos sin precedente.

## Del intervalo a la decisión

El pronóstico para enero de 2026 del caso del libro es de 3,603 unidades, con un intervalo de 80 % entre 3,495 y 3,712. ¿Cuántas pedir? Depende de qué cuesta más:

- **si quedarse sin inventario es muy caro**, conviene acercarse al límite superior;
- **si sobrar es muy caro**, conviene quedarse cerca del centro o por debajo.

El modelo entrega el rango. La posición dentro del rango es una decisión de negocio, y el analista ayuda poniendo los dos costos sobre la mesa.

## Comunicar los supuestos

Todo pronóstico descansa en supuestos, y declararlos aumenta la credibilidad. Una ficha breve basta:

| Elemento | Ejemplo |
|---|---|
| Datos | Ventas mensuales, enero de 2018 a diciembre de 2025 |
| Modelo | SARIMA(0,1,1)(0,1,1)₁₂ |
| Desempeño | MAE de 85 unidades en 21 cortes; el ingenuo estacional, 299 |
| Supuesto principal | La temporada y el crecimiento se mantienen |
| Qué lo invalidaría | Un cambio de precios, un competidor nuevo, una interrupción del suministro |
| Vigencia | Se vuelve a estimar cada mes |

### Una recomendación operativa completa

> Proponemos pedir 3,700 autos para enero. Esperamos vender cerca de 3,600 y, 8 de cada 10 veces, entre 3,495 y 3,712. En los últimos dos años el modelo se equivocó por 85 autos al mes en promedio. La cifra supone que se mantienen los precios actuales; si cambian, hay que recalcularla.

Tiene la acción, el número, el margen, el desempeño y el supuesto. No tiene ninguna fórmula.

:::{admonition} Cuándo no pronosticar
:class: warning
Si ocurrió un quiebre y no hay datos posteriores, si el evento que decide el resultado no tiene precedente o si el modelo no vence al ingenuo, lo profesional es decirlo y trabajar con escenarios.
:::

## El reporte comparativo

La evidencia de la Unidad 2 es un **reporte comparativo ARIMA contra ETS**, con métricas y una recomendación operativa. El [capítulo 12](cap-12-aplicacion-financiera-2.ipynb) lo desarrolla de principio a fin.

## Resumen

- Los modelos de este libro rinden mejor a pocos pasos.
- Un pronóstico sin intervalo comunica una precisión que no existe.
- El intervalo falla de vez en cuando por diseño.
- La recomendación incluye acción, rango, desempeño y supuestos.

## Ejercicios

1. Un pronóstico es 500 y su error estándar 35. Calcula los intervalos de 80 % y 95 %.
2. El tipo de cambio tiene un error estándar de 12 centavos a un día. Si sigue un paseo aleatorio, ¿cuánto sería a cuatro días?
3. Reescribe esta frase para un comité: «El modelo SARIMA arrojó 1,200 con un RMSE de 90».

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, secciones 1.7 y 5.5.
