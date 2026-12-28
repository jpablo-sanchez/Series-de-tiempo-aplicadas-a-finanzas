---
title: "Cap. 5. Detección de valores atípicos y episodios"
---

# Cap. 5. Detección de valores atípicos y episodios

*Tema 1.3.2 del programa.*

## La pregunta financiera

Una serie de ventas dice 100, 105, 108, 110, **950**, 112, 115. ¿Se vendió de más, alguien capturó un cero extra o entró un pedido extraordinario? La estadística puede señalar el dato, pero no puede explicar su origen. Las dos tareas son parte del diagnóstico.

## En series de tiempo el contexto manda

En una tabla sin orden, un valor atípico es un número muy alejado de los demás. En una serie importa además *cuándo* ocurre. Una venta de 1,300 unidades puede ser normal en diciembre y extraña en febrero. La pregunta correcta no es si el número es raro, sino **si es raro para ese momento**.

```{figure} ../figuras/05-atipicos.png
:name: fig-atipicos
:alt: Tres series con puntos resaltados. En la primera, un pico aislado. En la segunda, un valor normal en un mes que suele ser bajo. En la tercera, cinco meses seguidos por debajo.

Tres tipos de anomalía. La segunda no se detecta buscando solo valores extremos.
```

| Tipo | Qué es | Ejemplo |
|---|---|---|
| **Puntual** | Un dato se dispara y la serie regresa | Error de captura, operación extraordinaria |
| **Contextual** | Valor común en general, raro para esa fecha | Ventas altas en un mes siempre flojo |
| **Episodio** (colectiva) | Varios periodos seguidos fuera del patrón | Crisis de 2008, pandemia de 2020 |

Un episodio termina y la serie vuelve a comportarse más o menos como antes. Si no vuelve, se trata de un [quiebre](cap-02-no-estacionariedad-quiebres.md).

## Tres formas de detectarlos

**1. Mirar.** Graficar la serie completa sigue siendo la primera herramienta. Su límite es que dos personas pueden ver cosas distintas en la misma gráfica.

**2. Medir la distancia al centro.** La idea es calcular a cuántas desviaciones está cada dato. La media y la desviación estándar tienen un defecto: el propio dato atípico las infla. Por eso conviene la versión robusta, con la mediana y la **desviación absoluta mediana** (MAD):

$$
z_t = \frac{Y_t - \mathrm{mediana}(Y)}{1.4826 \times \mathrm{MAD}}
$$

**3. Medir la distancia a lo esperado.** Se ajusta un modelo sencillo, como una tendencia con temporada, y se examinan los residuales. Un residual enorme señala una anomalía aunque el valor original no parezca extremo. Es la única de las tres que detecta bien las anomalías contextuales.

En precios financieros, los métodos 2 y 3 se aplican a los **rendimientos**, no al nivel.

:::{admonition} El umbral depende de los datos
:class: tip
Con datos normales, un valor a más de tres desviaciones es muy raro. Los rendimientos financieros tienen colas pesadas y con ese umbral se marcarían decenas de días legítimos. En el cuaderno de esta parte se usa un umbral de 6 y quedan cuatro días de más de 2,600.
:::

## Qué hacer con lo que se encuentra

Detectar no es el final, es el inicio de una decisión:

1. **Documentar y conservar.** Es la opción por defecto si el evento fue real. Borrar marzo de 2020 hace que el riesgo parezca menor de lo que es.
2. **Corregir.** Solo si hay evidencia de un error: se recupera el dato correcto o se interpola entre los vecinos, y se anota en la bitácora.
3. **Modelar aparte.** En episodios largos se puede agregar una variable indicadora (*dummy*) que le avise al modelo que esos periodos fueron distintos.

:::{admonition} Cuándo no eliminar un atípico
:class: warning
Nunca porque «estorba» al modelo o porque mejora el error. En finanzas, los días extremos son justo los que más importan para medir el riesgo.
:::

## El informe de diagnóstico

Con este capítulo se completan las herramientas de la Unidad 1. La evidencia de la unidad es un **informe de diagnóstico** sobre un índice o un tipo de cambio, con cuatro apartados:

1. **Datos:** serie, periodo, frecuencia, fuente y fecha de descarga.
2. **Supuestos:** qué transformaciones se aplicaron y qué gráfica o prueba las justifica.
3. **División temporal:** fecha de corte, proporción y razón.
4. **Conclusiones:** qué tan lista está la serie para modelarse y qué rasgos debe tomar en cuenta el modelo.

El [capítulo 6](cap-06-aplicacion-financiera-1.ipynb) desarrolla un ejemplo completo.

## Resumen

- Un dato puede ser normal en tamaño y anómalo en su contexto.
- La mediana y la MAD resisten mejor los extremos que la media y la desviación estándar.
- Los eventos reales se documentan y se conservan; solo los errores se corrigen.
- La estadística dice cuándo; el análisis dice por qué.

## Ejercicios

1. Clasifica: (a) la bolsa cae seis semanas seguidas y se recupera; (b) un día aparece un tipo de cambio de 1.85 entre valores cercanos a 18.5; (c) un hotel de playa reporta en septiembre la misma ocupación que en Semana Santa.
2. En la serie 100, 105, 108, 110, 950, 112, 115 calcula la media y la mediana. ¿Cuál describe mejor un mes típico?
3. Un analista elimina los diez peores días de una acción «para limpiar» y reporta una volatilidad menor. ¿Qué le responderías?

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, sección 13.9. {cite:t}`tsay2010analysis`, capítulo 1, sobre las propiedades de los rendimientos.
