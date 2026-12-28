---
title: "Cómo usar este libro"
---

# Cómo usar este libro

Puedes leerlo de corrido, seguirlo como texto de clase o abrirlo solo cuando necesites resolver algo. Esta página te ayuda a escoger.

## Lo que conviene saber antes

Basta con manejar logaritmos, media y desviación estándar, haber visto alguna vez una prueba de hipótesis y no asustarse con unas líneas de Python. No se pide cálculo ni haber trabajado antes con series de tiempo.

Si algún símbolo o palabra se atora, el [apéndice A](../apendices/a-notacion.md) reúne la notación y el [apéndice D](../apendices/d-glosario.md) el vocabulario en español e inglés.

## Las cuatro partes

- **Parte I. Fundamentos y diagnóstico (capítulos 1 a 6).** Mirar una serie, transformarla y decidir qué se le puede pedir.
- **Parte II. Pronóstico con ARIMA y ETS (capítulos 7 a 12).** Construir dos familias de modelos y ponerlas a competir con datos que no vieron.
- **Parte III. Volatilidad y alertas (capítulos 13 a 18).** Medir el riesgo, estimar un GARCH y volverlo un semáforo.
- **Parte IV. Integración y comunicación (capítulos 19 a 22).** Escoger el modelo final y defenderlo frente a un comité.

El último capítulo de cada parte es un cuaderno de *Aplicación Financiera*: ahí se juntan los datos, el código y las conclusiones.

## Por dónde empezar

| Tu situación | Un buen camino |
|---|---|
| Es mi primer curso del tema | Del capítulo 1 al 22, sin saltos |
| Ya sé leer una ACF y diferenciar una serie | Corre el cuaderno del capítulo 6; si no te sorprende nada, pasa al 7 |
| Trabajo en riesgos o tesorería | Capítulos 2 y 3, luego los seis de la Parte III |
| Presento la próxima semana | Capítulos 10 y 11 para no prometer de más, y luego la Parte IV |

Dos dependencias que vale la pena respetar: el GARCH del capítulo 15 se entiende mejor después de la EWMA del 14, y ningún modelo de la Parte II debería usarse sin el capítulo 10.

## Si lo usas en clase

El libro cubre las cuatro unidades de la materia *Series de tiempo aplicadas a las finanzas*, que suma 40 horas de teoría y 40 de práctica. El calendario es una propuesta para un ciclo de 20 semanas.

| Unidad | Semanas | Capítulos | Entrega | Peso |
|---|---|---|---|---|
| 1 | 1 a 4 | 1 a 6 | Informe de diagnóstico de un índice o tipo de cambio | 20 % |
| 2 | 5 a 12 | 7 a 12 | Reporte que compara ARIMA y ETS, con recomendación | 30 % |
| 3 | 13 a 16 | 13 a 18 | Nota ejecutiva con umbrales y alertas | 20 % |
| 4 | 17 a 20 | 19 a 22 | Presentación de 5 a 7 minutos con anexo técnico | 20 % |

El 10 % restante corresponde a la participación y a los entregables breves.

Las cuatro entregas funcionan mejor si todas usan la misma serie. Así, al final del curso cada estudiante tiene un análisis completo y no cuatro tareas sueltas.

## Cómo sacarle jugo a cada capítulo

Todos abren con una situación de empresa y cierran con ejercicios. Entre una cosa y otra hay una explicación en palabras, las fórmulas indispensables, un ejemplo con números y una advertencia sobre cuándo desconfiar de la herramienta.

Una forma de estudiar que da resultado:

- Contesta la pregunta inicial con tu intuición antes de seguir leyendo.
- Haz a mano la cuenta del ejemplo, aunque sea una vez.
- En el cuaderno, mueve una sola cosa y anota qué esperabas que pasara y qué pasó.
- Intenta los ejercicios antes de abrir el [apéndice E](../apendices/e-soluciones-ejercicios.md).

## Detalles de escritura

Los números usan punto decimal y coma para los miles: 1,250.75. Las palabras en inglés van en cursiva y solo aparecen cuando así se encuentran en los programas o en la literatura. Las obras citadas se listan al pie de cada página.

## Lo que quedó fuera

No se tratan los modelos con varias series a la vez (VAR, cointegración), la volatilidad estocástica, los procesos en tiempo continuo ni las redes neuronales. El [apéndice F](../apendices/f-lecturas-opcionales.md) sugiere lecturas para continuar.
