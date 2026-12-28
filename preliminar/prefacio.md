(prefacio)=
# Prefacio

## ¿Qué es una serie de tiempo?

Una serie de tiempo es un conjunto de observaciones de una misma variable, registradas en orden. El tipo de cambio de cada día, la inflación de cada quincena y las ventas de cada mes son series de tiempo. Lo que las distingue de otros datos es que el orden contiene información: el valor de hoy guarda alguna relación con el de ayer, y esa relación es lo que se estudia, se modela y, cuando es posible, se aprovecha para pronosticar {cite:p}`hyndman2021forecasting`.

Esa característica cambia las reglas del análisis. Muchas herramientas de la estadística básica suponen que las observaciones son independientes entre sí. En una serie de tiempo casi nunca lo son, y por eso no se pueden revolver los datos, elegir al azar una muestra de prueba ni confiar en una correlación alta entre dos series que crecen. Trabajar con el tiempo exige métodos propios.

El análisis de series suele perseguir tres propósitos:

- **Describir.** Reconocer la tendencia, la temporada, los quiebres y los episodios agitados.
- **Pronosticar.** Anticipar los próximos valores y, sobre todo, decir con qué margen de error.
- **Medir el riesgo.** Estimar qué tan grandes pueden ser los movimientos, aunque no se sepa hacia dónde irán.

De los tres propósitos se desprende la idea que sostiene estas páginas: un pronóstico no es una promesa. Es un rango acompañado de una probabilidad, y vale en la medida en que ayuda a tomar una decisión.

## Las herramientas que vas a encontrar

El libro trabaja con pocas herramientas y las usa a fondo. En orden de aparición:

| Herramienta | Qué supone | Cuándo ayuda |
|---|---|---|
| Pronóstico ingenuo y sus variantes | Lo próximo se parece a lo último que se vio | Siempre: es la vara contra la que se mide lo demás |
| ARIMA y SARIMA | El presente depende de valores y errores pasados {cite:p}`box2015time` | Ventas, ingresos, inflación, demanda |
| ETS | El nivel, la tendencia y la temporada se actualizan con cada dato {cite:p}`hyndman2021forecasting` | Series con temporada clara |
| Volatilidad histórica y EWMA | El riesgo de mañana se parece al reciente {cite:p}`riskmetrics1996technical` | Límites de riesgo diarios |
| GARCH | La volatilidad tiene memoria y regresa a su nivel normal {cite:p}`engle1982autoregressive,bollerslev1986generalized` | Bandas y alertas para una tesorería |

Las tres primeras se ocupan del *nivel* de la serie y las dos últimas de la *intensidad* de sus movimientos. La distinción importa en la práctica. Adivinar hacia dónde irá el tipo de cambio es muy difícil; estimar qué tan bruscos serán sus movimientos lo es bastante menos. Buena parte de la utilidad del libro sale de esa diferencia.

## De las manchas solares al tipo de cambio

El punto de partida suele ubicarse en {cite:t}`yule1927method`, quien explicó las oscilaciones de las manchas solares con sus propios valores pasados. Es la idea autorregresiva, y nació fuera de la economía. Décadas después, George Box y Gwilym Jenkins ordenaron el trabajo en un procedimiento que se sigue enseñando: identificar, estimar, diagnosticar y pronosticar {cite:p}`box2015time`. La prueba de {cite:t}`dickey1979distribution` agregó una forma de comprobar si una serie tiene raíz unitaria antes de modelarla.

Las finanzas aportaron dos lecciones incómodas. {cite:t}`meese1983empirical` compararon los modelos económicos del tipo de cambio con un simple paseo aleatorio, y fuera de la muestra los modelos no lograron superarlo de manera sistemática en horizontes cortos. Desde entonces, ganarle al ingenuo es el examen que todo pronóstico cambiario debe presentar.

La segunda lección fue que el riesgo sí deja huella. {cite:t}`engle1982autoregressive` mostró que la varianza de hoy depende de las sorpresas recientes, y {cite:t}`bollerslev1986generalized` generalizó la idea en el modelo GARCH. {cite:t}`cont2001empirical` reunió las regularidades que comparten los rendimientos de muchos mercados: casi sin autocorrelación, con colas pesadas y con volatilidad que se agrupa en rachas.

La práctica del pronóstico maduró en paralelo gracias a las competencias, que ponen a muchos métodos a pronosticar las mismas series. En la cuarta, con 100,000 series, destacaron las combinaciones de métodos, mientras que los algoritmos de aprendizaje automático usados por sí solos quedaron por debajo de lo esperado {cite:p}`makridakis2018m4`. La complejidad, por sí misma, no garantiza un mejor pronóstico.

## Lo que un pronóstico no puede decir

Un modelo de series de tiempo aprende de lo que ya pasó. Puede anticipar las ventas del próximo trimestre si las condiciones se mantienen. No puede decir cuánto subirían si se duplicara la publicidad, porque para eso habría que saber qué provoca las ventas, y el modelo solo sabe cómo suelen comportarse.

Tampoco ve lo que no está en los datos: una elección, una huelga, un anuncio del banco central. Reconocer esos límites y escribirlos junto al resultado es parte del oficio, y cada capítulo dedica un espacio a hacerlo.

## Cuatro ideas que se repiten

1. **Un buen ajuste engaña.** Reproducir el pasado es fácil si el modelo es lo bastante complicado. Aquí todo modelo presenta su examen con datos que no conocía.
2. **Lo sencillo compite.** Si el modelo elaborado no supera con claridad al pronóstico ingenuo, se usa el ingenuo.
3. **El riesgo también se pronostica.** Aunque no se sepa la dirección de un precio, se puede acordar de antemano qué hacer cuando el movimiento cruce una línea.
4. **Lo que no se entiende no se usa.** Por eso la última parte está dedicada al informe, a las gráficas y a las preguntas incómodas de un comité.

## Del aula al libro

Este libro nació en el salón de clases. Reúne y ordena el material del curso *Series de tiempo aplicadas a las finanzas*, de la Licenciatura en Inteligencia Financiera y de Negocios del Centro Universitario de Guadalajara. De ahí conserva el tono: primero la pregunta, después la intuición y al final la fórmula, solo si aclara la idea.

Conserva también una costumbre del curso: al terminar cada análisis, preguntar *¿y con esto qué se decide?* La meta es que quien termine el libro sepa construir un pronóstico honesto, decir cuánto puede fallar y explicárselo a alguien que no sabe estadística.

% Pablo: este es un buen lugar para agregar un párrafo tuyo, en primera persona, sobre por qué quisiste hacer este libro.

*Mtro. Pablo Sánchez*
*Guadalajara, Jalisco, diciembre de 2026*

---

{sub}`Contenidos basados en las clases impartidas por el autor. Estructura, redacción y código elaborados con asistencia de inteligencia artificial.`
