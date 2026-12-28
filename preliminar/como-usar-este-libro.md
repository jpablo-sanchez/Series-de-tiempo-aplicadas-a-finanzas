---
title: "Cómo usar este libro"
---

# Cómo usar este libro

Este libro enseña a diagnosticar, pronosticar y vigilar series financieras, y a explicar los resultados. Se puede recorrer de dos maneras: como texto principal de un **curso de 80 horas** o por **autoestudio**. El software y los datos se describen en el capítulo siguiente, [Datos y software](datos-y-software.md).

## Para quién es este libro

Está pensado para estudiantes y profesionales de finanzas, economía y negocios. Se recomienda llegar con tres conocimientos básicos:

- álgebra elemental y logaritmos,
- media, desviación estándar y la idea de una prueba de hipótesis,
- nociones de programación en Python.

No se necesita cálculo ni experiencia previa con series de tiempo. Tampoco hay que instalar nada: **todo el código se puede ejecutar en Google Colab**.

Es un libro **introductorio**. Deja fuera, deliberadamente, los modelos multivariados (VAR y cointegración), la volatilidad estocástica, los procesos en tiempo continuo y el aprendizaje profundo. El [apéndice F](../apendices/f-lecturas-opcionales.md) indica por dónde seguir.

## Cómo está organizado el libro

| Parte | Capítulos | Qué se aprende | Cierre |
|---|---|---|---|
| Introducción | | Por qué pronosticar es ayudar a decidir | |
| **I. Fundamentos y diagnóstico** | 1 a 6 | Reconocer los rasgos de una serie, transformarla, dividirla y diagnosticarla | Aplicación Financiera I (cap. 6) |
| **II. Pronóstico con ARIMA y ETS** | 7 a 12 | Construir modelos, revisar sus residuales y compararlos fuera de muestra | Aplicación Financiera II (cap. 12) |
| **III. Volatilidad y alertas** | 13 a 18 | Medir el riesgo, estimar un GARCH y convertirlo en un semáforo | Aplicación Financiera III (cap. 18) |
| **IV. Integración y comunicación** | 19 a 22 | Elegir el modelo final, escribir el informe y presentarlo a un comité | Aplicación Financiera IV (cap. 22) |
| **Apéndices** | A a F | Notación, entorno, datos, glosario, soluciones y lecturas | |

## Cómo está escrito un capítulo

Los capítulos comparten una misma estructura:

1. **Una pregunta financiera** que motiva el tema.
2. **La intuición**, antes que el formalismo.
3. **La formalización mínima**, con pocas ecuaciones.
4. **Ejemplos** en contextos financieros.
5. **Un recuadro** que advierte cuándo no usar la herramienta, o qué error evitar.
6. **Un resumen** de las ideas principales.
7. **Ejercicios** y **lecturas recomendadas**.

Los capítulos incluyen fragmentos cortos de código para ver cómo se escribe cada idea. El trabajo completo, con datos y resultados, está en los **cuadernos de cierre**: las cuatro *Aplicaciones Financieras*.

## Ruta 1: curso de 80 horas

El curso combina 40 horas de teoría y 40 de práctica. Cada parte del libro corresponde a una unidad del programa y termina con una entrega. La distribución por semanas es una propuesta para un ciclo de 20 semanas.

| Unidad | Semanas | Se lee | Se entrega | Valor |
|---|---|---|---|---|
| **1. Fundamentos y diagnóstico** | 1 a 4 | Caps. 1 a 6 | Informe de diagnóstico de un índice o tipo de cambio | 20 % |
| **2. Pronóstico con ARIMA/ETS** | 5 a 12 | Caps. 7 a 12 | Reporte comparativo de pronósticos con métricas y recomendación | 30 % |
| **3. Volatilidad y alertas** | 13 a 16 | Caps. 13 a 18 | Nota ejecutiva con umbrales y alertas | 20 % |
| **4. Integración y comunicación** | 17 a 20 | Caps. 19 a 22 | Presentación de 5 a 7 minutos y anexo técnico | 20 % |
| Todo el curso | 1 a 20 | | Participación y entregables breves | 10 % |

En una sesión de **teoría** se llega habiendo leído el capítulo. En una sesión de **práctica** se abre el cuaderno de cierre de la parte y se trabaja la sección correspondiente.

## Ruta 2: autoestudio

| Si… | Entonces… |
|---|---|
| Quieres una formación completa | Lee en orden y ejecuta los cuatro cuadernos |
| Ya sabes diagnosticar una serie | Ejecuta el cuaderno del capítulo 6 como autoevaluación y empieza en el capítulo 7 |
| Solo te interesa el riesgo | Lee los capítulos 2 y 3 y después la Parte III completa |
| Tienes que presentar un análisis pronto | Lee los capítulos 10 y 11 y después la Parte IV |

Estas son las lecturas previas de cada capítulo:

| Capítulo | Conviene haber leído antes |
|---|---|
| 1 a 5 | La introducción; se leen en orden |
| 7 y 8 | Capítulos 3 y 4 |
| 9 | Capítulos 1 y 3 |
| 10 y 11 | Capítulos 7 a 9 |
| 13 y 14 | Capítulos 2 y 3 |
| 15 a 17 | Capítulos 4, 13 y 14 |
| 19 a 21 | Capítulos 10, 11 y 17 |
| Cuadernos de cierre | Los capítulos de su parte |

## El proyecto integrador

El libro se puede organizar alrededor de un **único proyecto** con una serie elegida por el lector:

1. **Diagnóstico** de la serie y de sus riesgos (cap. 6).
2. **Pronóstico** con dos familias de modelos y una prueba honesta (cap. 12).
3. **Volatilidad y alertas** con umbrales y responsables (cap. 18).
4. **Recomendación** en una página, con presentación y anexo técnico (cap. 22).

## Cómo practicar

1. Lee primero los capítulos teóricos.
2. Abre en Colab el cuaderno de cierre, guarda tu propia copia en Drive y ejecútalo de principio a fin.
3. Cambia algo: un orden del modelo, el tamaño de la ventana, la fecha de corte. Observa qué ocurre con el resultado.
4. Repite el cuaderno con tu serie.
5. Resuelve los ejercicios y compáralos con el [apéndice E](../apendices/e-soluciones-ejercicios.md).

## Convenciones del libro

- **Notación.** Se resume en el [apéndice A](../apendices/a-notacion.md).
- **Términos en inglés.** Se usa el término en español y, cuando ayuda, el inglés en cursiva. El [apéndice D](../apendices/d-glosario.md) reúne el glosario.
- **Citas.** Aparecen en el texto como autor y año, con las referencias al final de cada capítulo.
- **Recuadros.** Los de *nota* aclaran un punto; los de *advertencia* señalan un error frecuente o una condición en la que el método deja de ser confiable.
- **Números.** El punto separa decimales y la coma separa miles: 1,250.75.

```{admonition} Declaración de asistencia de IA
:class: note
Este libro y su repositorio son elaborados con **asistencia de inteligencia artificial**, bajo la autoría, dirección académica, revisión y responsabilidad del Mtro. Pablo Sánchez (Universidad de Guadalajara).
```
