---
title: "Cap. 3. Preparación de datos: transformaciones y división temporal"
---

# Cap. 3. Preparación de datos: transformaciones y división temporal

*Temas 1.2.1 y 1.2.2 del programa.*

## La pregunta financiera

Una acción pasó de 100 a 150 pesos y otra de 10,000 a 15,000. ¿Cuál se movió más? En pesos, la segunda. Para quien invirtió, las dos dieron exactamente lo mismo: 50 %. Preparar los datos consiste, en buena parte, en expresarlos de manera que la comparación tenga sentido.

## Antes de transformar: orden y limpieza

1. **Fecha como índice**, en orden cronológico y sin duplicados.
2. **Frecuencia declarada**, para saber qué periodos deberían existir.
3. **Datos faltantes.** La pregunta importante no es cómo rellenarlos, sino *por qué faltan*: error de captura, día inhábil, falla del sistema o ausencia real de actividad. Un domingo sin precio no es un dato faltante; un martes sin ventas quizá sí.
4. **Bitácora.** Todo lo que se quite o rellene se anota.

```python
df["fecha"] = pd.to_datetime(df["fecha"])
serie = df.sort_values("fecha").set_index("fecha")["ventas"].asfreq("MS")
serie.isna().sum()          # huecos que aparecieron al declarar la frecuencia
```

## Transformar no es falsificar

Una transformación cambia la forma de *expresar* el dato para ver mejor su comportamiento. La información es la misma y casi siempre se puede regresar a la escala original.

### El logaritmo resuelve la escala

$$
Z_t = \ln(Y_t)
$$

El logaritmo comprime más los valores grandes que los pequeños: 1,000, 2,000 y 3,000 se convierten en 6.91, 7.60 y 8.01. Se usa cuando las oscilaciones crecen junto con el nivel, porque convierte los cambios porcentuales en distancias iguales. Solo se aplica a valores positivos.

Piénsese en dos personas, una que gana 10,000 pesos al mes y otra que gana 100,000. Un aumento de 1,000 pesos es igual para las dos en términos absolutos, pero representa 10 % para la primera y 1 % para la segunda. El logaritmo mira el aumento como lo viven ellas.

### La diferencia resuelve la tendencia

$$
\Delta Y_t = Y_t - Y_{t-1}
$$

En lugar de preguntar *en qué nivel está*, pregunta *cuánto cambió*. Es como subir una montaña con un altímetro: la altura acumulada (100, 150, 220, 260, 280 metros) siempre crece, mientras que el avance por tramo (50, 70, 40, 20) sube y baja según lo empinado del terreno. La segunda serie dice mucho más sobre el camino.

Si una diferencia no basta, se puede diferenciar otra vez, pero rara vez hace falta en finanzas. Diferenciar de más agrega ruido y empeora el pronóstico.

### Los dos juntos: el rendimiento logarítmico

$$
r_t = \ln(P_t) - \ln(P_{t-1}) = \ln\!\left(\frac{P_t}{P_{t-1}}\right)
$$

Es la transformación estándar en finanzas. Si el dólar pasa de 18.40 a 18.55, el rendimiento logarítmico es 0.812 %, casi idéntico al cambio porcentual simple, 0.815 %. Se prefiere porque se suma en el tiempo: el rendimiento de la semana es la suma de los rendimientos diarios.

:::{note}
La aproximación entre rendimiento logarítmico y simple es buena para cambios pequeños. Para cambios grandes se separan: una subida de 50 % equivale a un rendimiento logarítmico de 40.5 %.
:::

```{figure} ../figuras/03-transformaciones.png
:name: fig-transformaciones
:alt: Tres gráficas apiladas con las ventas mensuales, su logaritmo y la diferencia del logaritmo.

Las ventas simuladas del libro antes y después de transformar. La diferencia quita la tendencia, pero no la temporada: las caídas de cada enero siguen ahí.
```

En una frase: **la diferencia quita la tendencia y el logaritmo quita el efecto de la escala**.

## La división temporal: entrenamiento y prueba

Un modelo puede ajustarse muy bien a los datos que ya vio y ser inútil para predecir. Se llama **sobreajuste**, y se parece a estudiar con las mismas preguntas que vendrán en el examen: se obtiene un diez que no demuestra nada. Por eso se separan dos conjuntos:

- **Entrenamiento** (*train*): el material de estudio. Con él se estiman los parámetros.
- **Prueba** (*test*): el examen. El modelo no lo ve hasta el final.

En otros problemas de datos la división se hace al azar. **En series de tiempo, no.** Todo lo anterior a la fecha de corte es entrenamiento y todo lo posterior es prueba.

```python
train, test = serie.iloc[:-12], serie.iloc[-12:]     # los últimos 12 meses examinan
```

Una regla común es 80/20. También es razonable reservar un tramo del tamaño del horizonte que se va a pronosticar, y al menos un ciclo completo si hay temporada.

### Fuga de información

Hay **fuga de información** (*data leakage*) cuando el modelo usa durante el entrenamiento algo que no estaría disponible al pronosticar. En las pruebas se ve espectacular y en la práctica falla. Las formas más comunes son:

- dividir al azar y dejar meses futuros en el entrenamiento;
- calcular la media, la escala o la tendencia con *toda* la serie antes de dividir;
- rellenar un hueco con un promedio que incluye datos posteriores;
- probar muchos modelos contra la misma prueba y reportar solo el ganador, como si el resultado no estuviera ya contaminado.

El último caso es el más discreto. El [capítulo 10](../parte-2/cap-10-validacion-evaluacion.md) muestra cómo evitarlo.

:::{admonition} Cuándo no transformar
:class: warning
Si la serie ya es estable, no hace falta. Si hay ceros o valores negativos, el logaritmo no se puede aplicar. Y si se transforma, el pronóstico debe regresar a las unidades originales antes de presentarlo: nadie decide en logaritmos.
:::

## Resumen

- Primero orden y limpieza, con bitácora; después, transformaciones.
- Logaritmo para la escala, diferencia para la tendencia, los dos juntos para obtener rendimientos.
- La división respeta el calendario: el pasado entrena, el futuro examina.
- La fuga de información hace que un modelo parezca mejor de lo que es.

## Ejercicios

Una tienda registró estas ventas mensuales, en miles de pesos:

| Ene | Feb | Mar | Abr | May | Jun | Jul | Ago | Sep | Oct | Nov | Dic |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 92 | 95 | 99 | 97 | 103 | 106 | 142 | 148 | 151 | 157 | 164 | 169 |

1. Calcula la primera diferencia e identifica el mes con el mayor cambio. ¿Entre qué meses ocurrió el quiebre?
2. Divide la serie en nueve meses de entrenamiento y tres de prueba. ¿Cuántos meses *posteriores* al quiebre vio el modelo?
3. Calcula el cambio logarítmico y el porcentual de junio a julio. ¿Por qué ya no coinciden?

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, secciones 3.1 y 5.8. {cite:t}`box2015time`, sobre diferenciación.
