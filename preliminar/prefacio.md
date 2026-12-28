(prefacio)=
# Prefacio

## ¿Qué es una serie de tiempo?

Una serie de tiempo es un conjunto de observaciones de una misma variable, registradas en orden. El tipo de cambio de cada día, la inflación de cada quincena y las ventas de cada mes son series de tiempo. Lo que las distingue de otros datos es que el orden contiene información: el valor de hoy guarda alguna relación con el de ayer, y esa relación es lo que se estudia, se modela y, cuando es posible, se aprovecha para pronosticar {cite:p}`hyndman2021forecasting`.

Esa característica cambia las reglas del análisis. Muchas herramientas de la estadística básica suponen que las observaciones son independientes entre sí. En una serie de tiempo casi nunca lo son, y por eso no se pueden revolver los datos, elegir al azar una muestra de prueba ni confiar en una correlación alta entre dos series que crecen. Trabajar con el tiempo exige métodos propios.

El análisis de series suele perseguir tres propósitos:

- **Describir.** Reconocer la tendencia, la temporada, los quiebres y los episodios agitados.
- **Pronosticar.** Anticipar los próximos valores y, sobre todo, decir con qué margen de error.
- **Medir el riesgo.** Estimar qué tan grandes pueden ser los movimientos, aunque no se sepa hacia dónde irán.

Conviene fijar desde ahora una idea que recorre todo el libro: un pronóstico no es una promesa. Es un rango con una probabilidad, y su valor depende de la decisión que ayuda a tomar.

## ¿Cuáles son los modelos más utilizados?

No existe un modelo que gane siempre. La elección depende de los rasgos de la serie, del horizonte y del costo de equivocarse. La tabla resume las familias que aparecen en el libro.

| Familia | Modelos representativos | Idea central | Ejemplo en finanzas |
|---|---|---|---|
| Referencias simples | Ingenuo, ingenuo estacional, deriva | El futuro se parece al último dato conocido | Vara mínima para cualquier modelo de tipo de cambio |
| Suavizamiento exponencial | ETS | Promedios que dan más peso a lo reciente {cite:p}`hyndman2021forecasting` | Ventas mensuales con temporada |
| Modelos autorregresivos y de media móvil | ARIMA, SARIMA | El presente se explica con valores y errores pasados {cite:p}`box2015time` | Ingresos, inflación, demanda |
| Volatilidad con ventanas y pesos | Volatilidad histórica, EWMA | El riesgo de hoy se parece al reciente {cite:p}`riskmetrics1996technical` | Límites de riesgo diarios |
| Volatilidad condicional | ARCH, GARCH | La varianza tiene memoria y regresa a su nivel normal {cite:p}`engle1982autoregressive,bollerslev1986generalized` | Bandas y alertas para una tesorería |

Dos observaciones ayudan a no perderse. La primera es que las familias están emparentadas: el pronóstico ingenuo es un ARIMA(0,1,0), y la EWMA se puede ver como un caso límite del GARCH. La segunda es que contestan preguntas distintas. ARIMA y ETS se ocupan del *nivel* de la serie; EWMA y GARCH, de la *intensidad* de sus movimientos. En el tipo de cambio lo primero es muy difícil de pronosticar y lo segundo lo es bastante menos.

## ¿Cómo llegaron las series de tiempo a las finanzas?

El punto de partida suele ubicarse en {cite:t}`yule1927method`, quien explicó las oscilaciones de las manchas solares con sus propios valores pasados. Es la idea autorregresiva, y nació fuera de la economía. Décadas después, George Box y Gwilym Jenkins ordenaron el trabajo en un procedimiento que se sigue enseñando: identificar, estimar, diagnosticar y pronosticar {cite:p}`box2015time`. La prueba de {cite:t}`dickey1979distribution` agregó una forma de comprobar si una serie tiene raíz unitaria antes de modelarla.

Las finanzas aportaron dos lecciones incómodas. {cite:t}`meese1983empirical` compararon los modelos económicos del tipo de cambio con un simple paseo aleatorio, y fuera de la muestra los modelos no lograron superarlo de manera sistemática en horizontes cortos. Desde entonces, ganarle al ingenuo es el examen que todo pronóstico cambiario debe presentar.

La segunda lección fue que el riesgo sí deja huella. {cite:t}`engle1982autoregressive` mostró que la varianza de hoy depende de las sorpresas recientes, y {cite:t}`bollerslev1986generalized` generalizó la idea en el modelo GARCH. {cite:t}`cont2001empirical` reunió las regularidades que comparten los rendimientos de muchos mercados: casi sin autocorrelación, con colas pesadas y con volatilidad que se agrupa en rachas.

La práctica del pronóstico maduró en paralelo gracias a las competencias, que ponen a muchos métodos a pronosticar las mismas series. En la cuarta, con 100,000 series, destacaron las combinaciones de métodos, mientras que los algoritmos de aprendizaje automático usados por sí solos quedaron por debajo de lo esperado {cite:p}`makridakis2018m4`. La complejidad, por sí misma, no garantiza un mejor pronóstico.

## Este libro y *Machine Learning Causal*

Este libro sigue la línea editorial de *Machine Learning Causal. Una visión para Finanzas* {cite:p}`gomezdiaz2026ml`, y puede leerse como su compañero. Aquel parte de una distinción: predecir lo que ocurrirá no es lo mismo que saber qué ocurriría si se interviene. Su autor deja las series de tiempo fuera de su alcance y las describe como el territorio nativo de las finanzas.

Ese territorio es el de estas páginas. Aquí se trabaja del lado de la **predicción**, con el cuidado de no pedirle más de lo que puede dar. Un ARIMA puede anticipar las ventas del próximo trimestre; no puede decir cuánto subirían si se duplicara la publicidad.

| | *Machine Learning Causal* | Este libro |
|---|---|---|
| Pregunta | ¿Qué pasaría si se interviene? | ¿Qué es probable que ocurra y con qué margen? |
| Lo que hay que justificar | Que la comparación es válida | Que el modelo acierta con datos que no vio |
| Error típico | Leer una correlación como un efecto | Leer un pronóstico como una certeza |
| Resultado | Un efecto estimado | Un rango, una alerta y una recomendación |

## Por qué este libro es importante

**Porque la planeación financiera descansa en pronósticos.** El presupuesto, la cobertura cambiaria, el inventario y la liquidez dependen de lo que se cree que ocurrirá. En contextos de alta volatilidad, un pronóstico sin margen de error puede ser más peligroso que no tener ninguno.

**Porque un buen ajuste engaña.** Un modelo puede reproducir el pasado casi a la perfección y fallar en el primer dato nuevo. Por eso cada modelo del libro se examina con datos que no vio y se compara contra el pronóstico más simple posible.

**Porque medir el riesgo también es pronosticar.** Cuando no se puede anticipar la dirección de un precio, todavía se puede decir qué tan bruscos serán sus movimientos y acordar de antemano qué hacer si se cruza una línea.

**Porque un análisis que nadie entiende no cambia ninguna decisión.** La última parte del libro está dedicada a escribir el informe, elegir las gráficas y responder las preguntas de un comité.

**Y porque está escrito en español, con código que se puede ejecutar.** Los datos son abiertos, los resultados se reproducen y cada parte cierra con una *Aplicación Financiera* construida como un cuaderno de Jupyter.

## Del aula al libro

Este libro nació en el salón de clases. Reúne y ordena el material del curso *Series de tiempo aplicadas a las finanzas*, de la Licenciatura en Inteligencia Financiera y de Negocios del Centro Universitario de Guadalajara. De ahí conserva el tono: primero la pregunta, después la intuición y al final la fórmula, solo si aclara la idea.

Conserva también una costumbre del curso: al terminar cada análisis, preguntar *¿y con esto qué se decide?* Si al cerrar estas páginas el lector puede construir un pronóstico honesto, decir cuánto puede fallar y explicárselo a alguien que no sabe estadística, el libro habrá cumplido su propósito.

% Pablo: este es un buen lugar para agregar un párrafo tuyo, en primera persona, sobre por qué quisiste hacer este libro.

*Mtro. Pablo Sánchez*
*Guadalajara, Jalisco, diciembre de 2026*

```{admonition} Declaración de asistencia de IA
:class: note
Este libro y su repositorio son elaborados con **asistencia de inteligencia artificial**, bajo la autoría, dirección académica, revisión y responsabilidad del Mtro. Pablo Sánchez (Universidad de Guadalajara).
```
