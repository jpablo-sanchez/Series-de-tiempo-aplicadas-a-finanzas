---
title: "Cap. 17. Reglas de alerta: bandas, umbrales, señales y responsables"
---

# Cap. 17. Reglas de alerta: bandas, umbrales, señales y responsables

*Temas 3.3.1 y 3.3.2 del programa.*

## La pregunta financiera

La alerta sísmica no evita el temblor. Da unos segundos, y sirve porque todos saben qué hacer cuando suena. Una tesorería necesita lo mismo: ¿a partir de qué movimiento hay que actuar, quién actúa y en cuánto tiempo?

Una **regla de alerta** es una frase escrita de antemano: *si pasa X, se avisa a Y para que haga Z*. Se acuerda en calma y se ejecuta en la tormenta. Tiene tres piezas: una línea, un responsable y una acción con plazo.

## ¿Qué tan raro fue el día?

La sorpresa del día se compara con lo que el GARCH esperaba:

$$
z_t = \frac{r_t - \mu}{\sigma_t}
$$

En datos diarios $\mu$ es casi cero y se puede omitir en una cuenta rápida. Si un camión suele variar cinco minutos y hoy llegó quince tarde, $z = 3$: rarísimo. Si el GARCH esperaba 0.6 % y el dólar se movió 1.4 %, $z \approx 2.3$. Como no tiene unidades, $z$ sirve igual para el dólar, una acción o el petróleo.

:::{important}
$\sigma_t$ es la volatilidad pronosticada **el día anterior**. Si se calcula con el dato de hoy incluido, la alarma se apaga sola justo cuando debería sonar.
:::

## El semáforo

```{figure} ../figuras/11-semaforo.png
:name: fig-semaforo
:alt: Campana de una distribución normal dividida en una zona verde central, dos zonas amarillas y dos colas rojas.

Con una distribución normal, 90 % de los días sería verde, 8 % amarillo y 2 % rojo.
```

| Color | Regla | Frecuencia con una normal | Actitud |
|---|---|---|---|
| **Verde** | $\lvert z\rvert < 1.65$ | 9 de cada 10 días | Rutina |
| **Amarillo** | $1.65 \le \lvert z\rvert < 2.33$ | Unos 20 días al año | Revisar y preparar |
| **Rojo** | $\lvert z\rvert \ge 2.33$ | Unos 5 días al año | Actuar y escalar |

Los porcentajes suman los dos lados. Si a la empresa solo le preocupa que el dólar *suba*, cuentan solo los rojos de ese lado: 1 %, entre dos y tres días al año. **Hay que decir cuál de las dos cuentas se reporta.** Por las colas pesadas, en datos reales aparecen algo más de rojos; en la serie del libro son 2.8 %.

### Cuatro días a mano

| Día | σ esperada | Rendimiento | z | Color |
|---|---|---|---|---|
| Lunes | 0.60 % | +0.45 % | 0.75 | Verde |
| Martes | 0.62 % | +1.10 % | 1.77 | Amarillo |
| Miércoles | 0.70 % | +1.70 % | 2.43 | Rojo |
| Jueves | 0.85 % | +1.70 % | 2.00 | Amarillo |

El jueves tuvo el mismo movimiento que el miércoles y ya no es rojo, porque el modelo aumentó la σ después del susto. Es una virtud estadística y un riesgo práctico: el semáforo **se acostumbra a la crisis**.

## De la banda a los pesos

$$
\text{línea} = P_{\text{hoy}} \times (1 \pm k\, \sigma)
$$

Con el dólar en 18.60 y σ = 0.65 % para mañana:

- amarilla hacia arriba: $18.60 \times (1 + 1.65 \times 0.0065) \approx 18.80$;
- roja hacia arriba: $18.60 \times (1 + 2.33 \times 0.0065) \approx 18.88$.

## Banda y umbral no son lo mismo

| | Banda estadística | Umbral operativo |
|---|---|---|
| Sale de | El modelo | El negocio |
| Pregunta | ¿Este movimiento es raro? | ¿Esto ya nos cuesta? |
| Cambia | Todos los días | Cuando se aprueba uno nuevo |

Un buen sistema combina tres tipos de línea:

1. **Estadística:** $\lvert z\rvert \ge 2.33$. Detecta lo inusual.
2. **De nivel:** el dólar rebasa el presupuesto más 3 %, por ejemplo de 18.20 a 18.75. No se acostumbra.
3. **De pérdida:** la pérdida acumulada llega a 80 % del límite aprobado.

El color final del día es **el peor de los tres**.

## Falsas alarmas y alarmas perdidas

Si el umbral es muy bajo, suena a cada rato y nadie hace caso, como el detector de humo que se activa con las quesadillas y termina desconectado. Si es muy alto, avisa cuando ya se perdió. Algunas reglas reducen el parpadeo:

- amarillo solo si dos de los últimos tres días salen de $1.65\sigma$;
- rojo inmediato con un solo día fuera de $2.33\sigma$;
- regreso a verde después de cinco días tranquilos seguidos.

## Señales y responsables

Una alerta sin dueño es ruido. Una señal bien escrita contesta cinco preguntas y se entiende en diez segundos desde el celular:

> **Qué:** USD/MXN +1.7 %, z = 2.4. **Cuándo:** rojo, 9:05 h. **Quién:** Dirección de Finanzas. **Qué hacer:** cubrir el porcentaje acordado antes de las 14:00 h. **Por dónde:** llamada y correo.

Matriz de ejemplo para una importadora que paga en dólares:

| Color | Responsable | Acción | Plazo |
|---|---|---|---|
| Verde | Analista | Monitoreo diario | — |
| Amarillo | Tesorería | Revisar pagos y cotizar coberturas | 24 horas |
| Rojo | Dirección de Finanzas | Cubrir el porcentaje acordado | Mismo día |
| Límite rebasado | Comité de riesgos | Decidir cobertura total o límite nuevo | 24 horas |

Cada alerta se registra en una **bitácora**: fecha, color, acción y resultado. Con ella se revisa si el semáforo suena lo que prometió, y se recalibra.

:::{admonition} Cuándo no confiar en el semáforo
:class: warning
Cuando el modelo tiene meses sin estimarse, cuando los datos llegan tarde o cuando el rojo suena mucho más de lo esperado. Un semáforo mal calibrado es peor que ninguno, porque da tranquilidad falsa.
:::

## La nota ejecutiva de volatilidad

La evidencia de la Unidad 3 es una **nota ejecutiva** con estimaciones y propuesta de umbrales. Se escribe para quien decide, con la conclusión primero:

1. **Encabezado:** para quién, de quién, fecha y un asunto con color y acción.
2. **Mensaje clave:** qué pasa, qué tan grave es, qué se propone, quién y cuándo. Cinco renglones, sin fórmulas.
3. **Situación:** volatilidad actual contra su historia y un episodio de referencia.
4. **Estimación:** el modelo en una línea, la vida media en días y el pronóstico en pesos.
5. **Alertas:** semáforo y matriz de responsables.
6. **Calidad y límites:** cuántas veces sonó el rojo y qué no ve el modelo.

### Ejemplo de mensaje clave

Una importadora ficticia paga 2 millones de dólares al mes, presupuestó 18.20 y tiene un límite de pérdida de un millón de pesos. El dólar está en 18.83:

> **Asunto: USD/MXN en ROJO, límite rebasado; cubrir noviembre.** Con el dólar en 18.83, el pago de noviembre cuesta 1.26 millones de pesos más de lo presupuestado, 126 % del límite. Proponemos que Tesorería cubra hoy el pago completo antes de las 14:00 h y que el comité revise mañana el límite de 2027.

La cuenta es $2{,}000{,}000 \times (18.83 - 18.20) = 1.26$ millones. El texto tiene tres números, una acción con dueño y hora, y ninguna palabra técnica.

## Resumen

- $z$ mide qué tan raro fue el día frente a lo pronosticado la víspera.
- La banda avisa que algo es raro; el umbral, que ya cuesta.
- El color final es el peor de los tres tipos de línea.
- Toda alerta tiene dueño, acción, plazo y bitácora.

## Ejercicios

1. Con σ = 0.9 % y un movimiento de 1.9 %, ¿de qué color es el día?
2. El dólar está en 18.50 y σ = 0.64 %. Calcula las líneas amarilla y roja hacia arriba.
3. En un año de 250 días el semáforo marcó 14 rojos. ¿Está bien calibrado? ¿Qué revisarías?
4. Escribe las cinco partes de una señal para una tequilera que *cobra* en dólares.

## Lecturas recomendadas

{cite:t}`riskmetrics1996technical`. El caso completo está en el [capítulo 18](cap-18-aplicacion-financiera-3.ipynb).
