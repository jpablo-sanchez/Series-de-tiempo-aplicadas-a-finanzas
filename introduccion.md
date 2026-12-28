---
title: "Introducción. Pronosticar para decidir"
---

# Introducción. Pronosticar para decidir

Una empresa mexicana debe pagar dos millones de dólares cada mes. Su presupuesto supone un tipo de cambio de 18.20 pesos y hoy el dólar está en 18.50. El director de finanzas hace la pregunta de siempre: *¿a cuánto va a estar el dólar en tres semanas?*

La respuesta honesta es que nadie lo sabe. Parece una mala noticia, pero no deja al director con las manos vacías. Con la historia de la serie se puede decir algo más útil: que ocho de cada diez veces el dólar quedaría dentro de cierto rango, cuánto costaría cada extremo de ese rango y a partir de qué línea conviene actuar. La primera pregunta pedía una adivinanza. La segunda respuesta permite **decidir**.

Este libro trata de ese cambio de pregunta. Su propósito es enseñar a leer una serie financiera, a pronosticarla sin prometer de más y a convertir el resultado en una recomendación que alguien pueda ejecutar.

## Preguntas financieras que dependen del tiempo

| Decisión | Serie | Qué se necesita saber | Dónde se trabaja |
|---|---|---|---|
| ¿Cuánto producir el próximo trimestre? | Ventas mensuales | El nivel esperado, con su temporada | Parte II |
| ¿Conviene cubrir los pagos en dólares? | Tipo de cambio | El rango probable y su costo | Partes III y IV |
| ¿Es normal el movimiento de hoy? | Rendimiento diario | La volatilidad esperada para el día | Parte III |
| ¿Sigue siendo válido el modelo del año pasado? | Errores del pronóstico | Si el comportamiento cambió | Partes I y IV |

Estas preguntas comparten tres rasgos:

1. **El orden de los datos importa.** Lo que ocurrió ayer dice algo sobre hoy.
2. **La respuesta llega con incertidumbre.** Un número solo, sin rango, está incompleto.
3. **Alguien va a actuar.** Si nadie cambiará nada según la respuesta, el pronóstico es un adorno.

## Tres cosas distintas: ajustar, pronosticar y decidir

- **Ajustar** es describir el pasado. Un modelo con suficientes parámetros puede reproducirlo casi a la perfección.
- **Pronosticar** es acertar con datos que el modelo no vio. Es un examen mucho más difícil, y el único que cuenta.
- **Decidir** es elegir una acción sabiendo cuánto puede fallar el pronóstico y cuánto cuesta cada error.

Muchos análisis se quedan en el primer paso y se presentan como si fueran el tercero. El libro avanza en ese orden para que cada paso se gane.

Hay además un cuarto verbo que este libro **no** cubre: *intervenir*. Saber qué pasaría con las ventas si se bajara el precio es una pregunta causal, y un modelo de series de tiempo no la contesta por predecir bien. Ese es el tema de *Machine Learning Causal* {cite:p}`gomezdiaz2026ml`.

## La tesis del libro

La tesis se enuncia en una línea:

> **Un pronóstico vale por la decisión que mejora, no por lo complicado del modelo.**

De ella se desprenden tres reglas que aparecen una y otra vez:

- **Primero la referencia simple.** Todo modelo compite contra el pronóstico ingenuo. Si no lo supera con claridad, se usa el ingenuo y se dice por qué.
- **Siempre fuera de muestra.** El pasado entrena y el futuro examina. Nunca al revés.
- **El rango antes que el punto.** Se comunica un intervalo y se comprueba que cumple lo que promete.

### Dónde ayuda el modelo y dónde no

| Paso | Pregunta | ¿Qué aporta el modelo? |
|---|---|---|
| **Diagnosticar** | ¿Qué hace la serie? | Poco: pesan más la gráfica y el conocimiento del negocio |
| **Pronosticar** | ¿Qué valores son probables? | **Mucho**, si la serie tiene un patrón estable |
| **Medir el riesgo** | ¿Qué tan bruscos pueden ser los movimientos? | **Mucho**, incluso cuando no se puede anticipar la dirección |
| **Recomendar** | ¿Qué conviene hacer? | Nada por sí solo: hacen falta costos, límites y responsables |

### Dos errores que conviene evitar

1. **«El modelo se ajusta muy bien, así que pronostica bien».** Son cosas distintas, y el capítulo 10 enseña a separarlas.
2. **«El pronóstico falló, así que el modelo no sirve».** Un rango de 80 % *debe* fallar dos de cada diez veces. Lo preocupante sería que fallara mucho más, o que nunca fallara.

## Mapa del libro y del proyecto

| Parte | Pregunta guía | Capítulos | Al terminar sabrás… |
|---|---|---|---|
| **I. Fundamentos y diagnóstico** | ¿Qué hace esta serie? | 1 a 6 | Reconocer tendencia, temporada, quiebres y atípicos, y preparar los datos sin hacer trampa |
| **II. Pronóstico con ARIMA y ETS** | ¿Qué es probable que siga? | 7 a 12 | Construir dos familias de modelos, compararlas y elegir con evidencia |
| **III. Volatilidad y alertas** | ¿Qué tan brusco puede ser? | 13 a 18 | Medir el riesgo, estimar un GARCH y diseñar un semáforo con responsables |
| **IV. Integración y comunicación** | ¿Y con esto qué se decide? | 19 a 22 | Defender una recomendación ante un comité y respaldarla con un anexo |

Cada parte cierra con una *Aplicación Financiera*, un cuaderno donde se practica lo aprendido. El apartado [Cómo usar este libro](preliminar/como-usar-este-libro.md) detalla las rutas de lectura, y [Datos y software](preliminar/datos-y-software.md) explica cómo trabajar en Google Colab.

### El proyecto

A lo largo del libro se desarrolla un **único proyecto** propio, que empieza con una serie y termina con una decisión:

1. **Serie y decisión:** qué se mide y quién usará la respuesta.
2. **Diagnóstico:** qué rasgos tiene y qué riesgos presenta (capítulo 6).
3. **Pronóstico:** qué modelo gana fuera de muestra y por cuánto (capítulo 12).
4. **Riesgo:** qué volatilidad se espera y cuándo suena la alarma (capítulo 18).
5. **Recomendación:** qué se propone, en una página y ante un comité (capítulo 22).

```{admonition} Antes de pasar al capítulo 1
:class: tip
Escribe en una sola frase tu proyecto, con esta forma: «Voy a analizar **[serie]** para que **[persona]** pueda decidir **[acción]**». Por ejemplo: «Voy a analizar el tipo de cambio para que la tesorera pueda decidir qué parte de los pagos en dólares cubrir».

Si no logras llenar la tercera parte, busca otra serie. La irás afinando con cada capítulo.
```

```{admonition} Declaración de asistencia de IA
:class: note
Este libro y su repositorio son elaborados con **asistencia de inteligencia artificial**, bajo la autoría, dirección académica, revisión y responsabilidad del Mtro. Pablo Sánchez (Universidad de Guadalajara).
```
