---
title: "Cap. 20. Buenas prácticas de reporte"
---

# Cap. 20. Buenas prácticas de reporte

*Temas 4.2.1 y 4.2.2 del programa.*

## La pregunta financiera

Hay cuatro cuadernos, cientos de números y un director que dará dos minutos. ¿Qué se pone en la primera página?

## Estructura del informe

### Dos lectores, dos documentos

| | Reporte ejecutivo | Anexo técnico |
|---|---|---|
| Lo lee | Dirección o comité | Otro analista |
| Orden | Conclusión, evidencia | Datos, método, resultados |
| Contiene | Solo lo que cambia la decisión | Todo lo necesario para repetirlo |
| Se parece a | El menú del restaurante | La receta de cocina |

El reporte convence y el anexo demuestra. Un reporte sin anexo es una opinión; un anexo sin reporte no lo lee nadie.

### La pirámide invertida

Se escribe como una noticia: lo más importante va en el primer párrafo, y cada nivel es opcional para el lector.

1. **Mensaje clave:** qué pasa, qué tan grave es y qué se propone.
2. **Situación:** cómo se ha comportado la serie.
3. **Evidencia:** el pronóstico, su rango y su desempeño.
4. **Riesgo:** escenarios en pesos y semáforo.
5. **Acción:** qué, quién y cuándo.
6. **Límites:** qué supone el modelo y qué no ve.

La prueba es sencilla: si solo se lee el primer párrafo, ¿ya se sabe qué hacer?

### Cuatro principios

| Principio | En lugar de… | Se escribe… |
|---|---|---|
| Lo importante primero | «Se descargaron datos de…» | «Proponemos cubrir 50 % de diciembre» |
| Números traducidos | «β = 0.90» | «Un susto tarda mes y medio en irse a la mitad» |
| Acción clara | «Se sugiere monitorear» | «Tesorería cotiza hoy antes de las 14:00 h» |
| Honestidad | Omitir la limitación | «El modelo no anticipa decisiones del banco central» |

## Las cinco visualizaciones indispensables

| Gráfica | Pregunta que responde |
|---|---|
| 1. La serie con episodios señalados | ¿Qué ha pasado? |
| 2. Volatilidad actual contra su historia | ¿Qué tan movido está? |
| 3. Error del modelo contra el ingenuo | ¿Por qué creerle? |
| 4. Pronóstico con bandas (abanico) | ¿Qué viene? |
| 5. Semáforo o tabla de escenarios en pesos | ¿Qué tan riesgoso es y cuánto cuesta? |

La tabla de supuestos va en el anexo.

### Un título que concluye

El título de una gráfica no describe lo que es, dice lo que significa.

```{figure} ../figuras/12-antes-despues.png
:name: fig-antes-despues
:alt: La misma serie dos veces. A la izquierda, sin unidades y con el título Gráfica de serie. A la derecha, con fechas, unidades, línea de presupuesto, fuente y un título con la conclusión.

La misma información antes y después de aplicar las reglas del capítulo.
```

Lista de revisión de cada gráfica:

- [ ] El título es una conclusión con número.
- [ ] Los ejes tienen unidades y fechas legibles.
- [ ] Aparecen la fuente y la fecha de corte.
- [ ] Un pronóstico siempre lleva bandas.
- [ ] Los colores significan lo mismo en todo el documento.
- [ ] Se entiende en diez segundos sin explicación.

Y tres trampas que hay que evitar: los dos ejes verticales, que fabrican relaciones donde no las hay; el eje recortado en gráficas de barras, que exagera diferencias; y presentar datos simulados sin decirlo.

:::{important}
Si el título dice algo que la gráfica no muestra, se corrige el título, no la gráfica.
:::

## El anexo técnico

1. Descripción del caso y de los datos, con fuente, periodo y fecha de descarga.
2. Transformaciones y división temporal.
3. Modelos probados, **incluidos los que se descartaron**.
4. Tabla de métricas contra el ingenuo.
5. Tabla de supuestos con sus pruebas.
6. Bitácora de trazabilidad y versiones.
7. Enlace al cuaderno que corre de principio a fin.

El [capítulo 22](cap-22-aplicacion-financiera-4.ipynb) genera las gráficas y la tabla del anexo.

## Ética del reporte

- Reportar también lo que salió mal.
- No elegir el periodo que más favorece a la conclusión.
- Citar las fuentes y decir qué se hizo con ayuda de herramientas de inteligencia artificial.
- Proteger los datos confidenciales de la empresa: redondear, anonimizar o pedir permiso.

:::{admonition} Cuándo no agregar otra gráfica
:class: warning
Cuando no cambia la decisión. Cinco gráficas honestas valen más que cincuenta bonitas.
:::

## Resumen

- La conclusión va primero; el método, en el anexo.
- Cinco gráficas responden las cinco preguntas de cualquier comité.
- Los títulos concluyen y las bandas siempre se muestran.
- La transparencia sobre los límites da credibilidad.

## Ejercicios

1. Convierte en título que concluye: «Volatilidad del USD/MXN 2016-2025».
2. Toma una gráfica de tu informe de la Unidad 1 y aplícale la lista de revisión. ¿Cuántos puntos cumple?
3. Reordena según la pirámide invertida: método GARCH, costo en pesos, propuesta de cobertura, límites, comportamiento reciente del dólar.

## Lecturas recomendadas

{cite:t}`knaflic2015storytelling`, sobre comunicación con datos.
