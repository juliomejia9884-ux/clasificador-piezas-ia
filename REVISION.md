# Retroalimentacion

Esto lo llena tu asesor despues de cada revision de avances (semanas 9, 14 y
17). Lo ves haciendo un `git pull` normal de tu repositorio. No lo edites:
crece con una seccion nueva en cada revision, las anteriores no se borran.

Los niveles son los de la rubrica de `evaluacion/individual`: **Excelente**,
**Bueno**, **Suficiente**, **Insuficiente**.

Evidencias, en este curso, es tu codigo en `codigo/`, tus datos en `datos/`,
tus figuras en `figuras/` y la demo del bucle de control.

---

### Nota rápida (2026-09-14) - s02
Tus tres líneas de ejemplo del bloque 1 mezclan texto con el dato (`Tiempo: 300 us   Distancia: 5.2 cm, Tamaño: Chico`), aunque tu propia respuesta a la pregunta 3 explica bien por qué el Arduino no debe mandar texto. Cuando lo cargues el miércoles, la línea real que mande tu `sensor.ino` debe ser solo el número. Aparte, tu `sensor.ino` quedó guardado en `codigo/sensor/sensor.ino` en vez de `codigo/sensor.ino`: conviene moverlo antes de que la ruta se use en otro script.

### Nota rápida (2026-09-14) - s03
En el bloque 1 de la semana 3, la pregunta de las columnas de `datos.csv` quedó contestada solo con "Tres" (sin decir cuáles), y el ejemplo de "cinco filas" que pusiste (`5.2,chico`) tiene dos columnas, no las cuatro (`ventana,t,valor,etiqueta`) que pide el formato. No hay carpeta `datos/` en tu repositorio, así que probablemente esto quedó en la parte de diseño y todavía no hiciste la captura; la semana 4 ya la brincaste sin datos que limpiar. Vale la pena volver al bloque 1 de esta semana antes de seguir, porque si el formato de columnas no queda claro ahora, cuesta más corregirlo después con datos ya capturados. Aparte, `sensor.ino` sigue en `codigo/sensor/sensor.ino` en vez de `codigo/sensor.ino`, el mismo problema que ya se comentó la semana pasada.

### Nota rápida (2026-09-14) - s04
Esto es más grave de lo que parece a primera vista: tu repositorio no tiene carpeta `datos/` (ni `datos.csv` ni nada), el mismo hueco que ya te había comentado la semana pasada. Tu `codigo/limpiar.py` está bien escrito (filtro por rango, media móvil por ventana con `groupby`, manejo correcto de los NaN de las orillas), pero como no existe `datos/datos.csv` no puede haberse ejecutado nunca sobre datos reales: por ahora es código de plantilla, no una limpieza real. Por eso no hay bloque 2 ni `datos_limpios.csv`, y el "Avance del proyecto" de tu bitácora no describe qué le hiciste a tu señal (solo menciona haber creado carpetas). Además `sensor.ino` sigue en `codigo/sensor/sensor.ino` en vez de `codigo/sensor.ino`, lo mismo que se comentó la semana pasada. Lo más urgente ahora es volver a la semana 3: capturar y subir tu `datos.csv` real, porque sin eso las semanas 4, 5 y 6 no tienen sobre qué trabajar.

### Nota rápida (2026-09-21) - s05
No veo commits de la semana 05 (`s05 bloque 1`/`s05 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

### Nota rápida (2026-10-19) - s06
No veo commits de la semana 06 (`s06 bloque 1`/`s06 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

### Nota rápida (2026-10-19) - s07
Veo tu commit del bloque 1 de la semana 2, bien que te estés poniendo al día. De la semana 07 todavía no veo commits (`s07 bloque 1`/`s07 bloque 2`). Si tuviste un problema, cuéntamelo para que quede en la bitácora.

## Revision 2 (semana 14)

| Instrumento | Peso | Nivel |
|---|---|---|
| Evidencias | 50% | Bueno |
| BITACORA.md | 30% | Bueno |
| Preguntas | 20% | 50.00 |

### Evidencias

Semanas 10 a 12 con código y evidencia: PCA (62.78%), K-Means y DBSCAN, y el autoencoder con `detector.pkl` y `anomalias.png` (umbral 1.1530, 10 de 10 anomalías sintéticas, 2 falsas alarmas de 35).

La semana 13 no tiene código: en tu repositorio no está `codigo/control.py` ni `codigo/control/control.ino`, así que el detector no está integrado en ningún bucle. Además, tu `pca.py` ya no guarda `figuras/pca.png`; la figura que está es de antes.

### BITACORA.md

Están las semanas 10 a 13 y las tablas principales, pero quedaron huecos y contradicciones:
- En la semana 10, "Objetos probados: pendiente de registrar" y "Resultado de la separación: pendiente de revisar la gráfica".
- En la semana 13, la tabla de medición en vivo tiene `___` en lugar de números y quedó el texto "[escribir qué pieza o situación no detectó]".
- Dos `eps` distintos: 2.5 en el bloque 2 y 0.8 en el avance. Y en el bloque 2 reportas 21 puntos de ruido entre los normales donde se preguntaba por las piezas raras.
- La semana 11 aparece dos veces y el bloque 1 de la semana 12 quedó bajo "SEMANA 11".

### Preguntas

- "¿Cuáles son los pasos de K-Means?": elegiste "asignar cada punto a la clase más votada por sus k vecinos", que es k-NN. K-Means: elige k centros, asigna cada punto al centro más cercano, recalcula cada centro como el promedio de sus puntos y repite hasta que no cambien.
- La de tu proyecto (qué anomalía detecta bien y cuál se le escapa) la contestaste muy bien.

### Autoevaluacion entre pares (proyecto integrador)

Tomé tu autoevaluación de `Evaluacion.md`.

### Para la siguiente revision

Esta fue la última revisión del semestre. Si sigues con el sistema, lo que falta es `codigo/control.py` con el detector antes del clasificador, y llenar la tabla de la semana 13 con lo que salga de verdad.

### Calificacion final

| Rubro | Peso | Calificación |
|---|---|---|
| **Prácticas** | **35%** | **87.86** |
| Revisión 1 (semana 9) | 33% | 90.00 |
| Revisión 1: evidencias | 50% | 80.00 |
| Revisión 1: bitácora | 30% | 100.00 |
| Revisión 1: preguntas | 20% | 100.00 |
| Revisión 2 (semana 14) | 34% | 74.00 |
| Revisión 2: evidencias | 50% | 80.00 |
| Revisión 2: bitácora | 30% | 80.00 |
| Revisión 2: preguntas | 20% | 50.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| **Proyecto integrador** | **35%** | **94.62** |
| Revisión 1 (semana 9) | 33% | 94.50 |
| Revisión 1: evidencias | 45% | 100.00 |
| Revisión 1: bitácora | 25% | 100.00 |
| Revisión 1: preguntas | 20% | 72.50 |
| Revisión 1: autoevaluación | 10% | 100.00 |
| Revisión 2 (semana 14) | 34% | 89.50 |
| Revisión 2: evidencias | 45% | 100.00 |
| Revisión 2: bitácora | 25% | 80.00 |
| Revisión 2: preguntas | 20% | 72.50 |
| Revisión 2: autoevaluación | 10% | 100.00 |
| Revisión 3 (semana 17) | 33% | 100.00 |
| Proyecto final de carrera | 20% | 90.00 |
| Actividades integradoras | 5% | 100.00 |
| Asistencia | 5% | 100.00 |
| Maqueta del integrador | | +3.00 |
| **Final** | | **94.87** |

```
Final = 0.35 * Prácticas + 0.35 * Proyecto integrador
      + 0.20 * Proyecto final de carrera
      + 0.05 * Actividades integradoras + 0.05 * Asistencia
      + Maqueta del integrador
(la calificación final no pasa de 100)

Final = 0.35 * 87.86 + 0.35 * 94.62 + 0.20 * 90.00 + 0.05 * 100.00 + 0.05 * 100.00 + 3.00
      = 91.87 + 3.00
      = 94.87
```
