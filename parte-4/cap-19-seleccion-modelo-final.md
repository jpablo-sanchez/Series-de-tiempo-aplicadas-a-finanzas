---
title: "Cap. 19. Selección del modelo final: estabilidad, trazabilidad y supuestos"
---

# Cap. 19. Selección del modelo final: estabilidad, trazabilidad y supuestos

*Temas 4.1.1 y 4.1.2 del programa.*

## La pregunta financiera

Quedan tres modelos candidatos y una sola presentación. ¿Cuál se lleva al comité? El mejor modelo no es el que gana en una métrica: es el que se puede **explicar, repetir y defender**.

## Tres preguntas para elegir

1. **¿Acierta?** Tiene menor error en datos de prueba, no de entrenamiento, y le gana al pronóstico ingenuo.
2. **¿Es estable?** Su error no se dispara al mover la fecha de corte ni el horizonte.
3. **¿Es sencillo?** Si dos empatan, gana el más simple: se explica mejor, se mantiene mejor y falla de forma más comprensible.

En las ventas del libro, SARIMA y ETS empataron con un MAE de 84.9 unidades. Los dos son defendibles. Si el comité piensa en nivel, crecimiento y temporada, el ETS se explica con menos esfuerzo, y esa es una razón legítima para elegirlo.

En el tipo de cambio, ningún modelo superó al ingenuo. La conclusión no es seguir buscando hasta que alguno gane por azar, sino aceptar que el **nivel** no es pronosticable con esta información y dedicar el esfuerzo al **riesgo**, que sí lo es.

## Estabilidad

Un modelo inestable es como una báscula que marca 70, 64 y 76 kilos en el mismo minuto: no se sabe cuál lectura creer.

**En el error.** Con origen rodante se revisa que el MAE sea parecido entre cortes y que un solo mes no lo explique todo.

**En los parámetros.** Se estima en dos periodos distintos y se comparan los coeficientes. Si $\alpha + \beta$ pasa de 0.95 a 0.999, algo cambió en el mercado y no en el modelo.

```python
for inicio, fin in [("2016", "2019"), ("2021", "2025")]:
    a = arch_model(rend.loc[inicio:fin], p=1, q=1, dist="t").fit(disp="off")
    print(inicio, fin, round(a.params["alpha[1]"] + a.params["beta[1]"], 3))
```

Variar un poco es normal. Lo que preocupa es que cambien el signo, el orden de magnitud o la conclusión.

## Trazabilidad

Un análisis es **trazable** si otra persona puede llegar al mismo número. Funciona como un recibo de compra: qué, cuándo, dónde y cuánto.

| Elemento | Qué se registra |
|---|---|
| Datos | Fuente, clave de la serie y fecha de descarga |
| Limpieza | Qué se quitó o rellenó, y por qué |
| Código | Cuaderno que corre de principio a fin, con semilla fija |
| Decisiones | Por qué ese modelo, esa ventana y esos umbrales |
| Versión | Fecha del archivo y versiones de las librerías |

La fecha de descarga importa más de lo que parece: las fuentes corrigen datos hacia atrás, y la misma consulta puede dar otro resultado meses después. Conviene guardar una copia de los datos usados.

:::{admonition} Prueba de fuego
:class: tip
Un compañero abre el cuaderno, ejecuta todo y obtiene lo mismo sin preguntar nada.
:::

## Revisión de supuestos

| Supuesto | Cómo se revisa | Si falla |
|---|---|---|
| La serie modelada es estable | Gráfica y prueba ADF | Diferenciar o usar rendimientos |
| Residuales sin memoria | Ljung-Box, valor p mayor que 0.05 | Ajustar órdenes o temporada |
| Varianza constante | ARCH-LM, valor p mayor que 0.05 | Modelar la varianza con GARCH |
| Distribución adecuada | Curtosis e histograma | Usar t de Student |
| Sin quiebres recientes | Gráfica y estabilidad de parámetros | Acortar la muestra o declararlo |

Revisar supuestos es como la verificación del coche: el vehículo puede andar sin ella, pero no conviene sacarlo a carretera. **Un supuesto que no se cumple no se esconde: se declara como límite.**

## Ficha del modelo final

> **Modelo:** ETS(A,A,A) sobre ventas mensuales, 2018 a 2025.
> **Por qué:** empata con SARIMA en error y se explica mejor.
> **Desempeño:** MAE de 85 unidades en 21 cortes; ingenuo estacional, 299.
> **Supuestos por vigilar:** crecimiento lineal y temporada constante.
> **Reemplazo:** se revisa si el error supera 150 unidades dos meses seguidos.

La última línea suele faltar y es de las más útiles: define desde hoy cuándo dejará de confiarse en el modelo.

:::{admonition} Cuándo no elegir el modelo más preciso
:class: warning
Cuando su ventaja es mínima y no se puede explicar, cuando depende de datos que no llegarán a tiempo o cuando nadie más en el equipo puede mantenerlo.
:::

## Resumen

- Acertar, ser estable y ser sencillo, en ese orden.
- Si nada vence al ingenuo, se reporta así.
- Trazable significa que otra persona obtiene el mismo número.
- Los supuestos se revisan y los que fallan se declaran.

## Ejercicios

1. El modelo A tiene MAE de 80 con cortes entre 75 y 86. El B tiene 77 con cortes entre 40 y 190. ¿Cuál eliges?
2. Enumera tres razones por las que un cuaderno puede dar otro resultado seis meses después.
3. Redacta la ficha del modelo final de tu proyecto, incluida la condición de reemplazo.

## Lecturas recomendadas

{cite:t}`hyndman2021forecasting`, capítulo 5. {cite:t}`kristjanpoller2025incorporating`, un caso de estudio sobre ideas causales en el pronóstico de series.
