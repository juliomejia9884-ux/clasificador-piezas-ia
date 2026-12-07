# Bitacora del Proyecto
## SEMANA 1 - Encuadre y configuración del entorno

### Antes de la clase

Comenzamos con la planeacion de todo lo que haremos y se instalaron las cosas necesarias para realizar las actividades, se busca realizar las cosas de manera eficaz utilizando material adquirido, se configuraron los entornos y todo lo que se necesita

1. ¿Cuál es la diferencia entre programar la regla y aprender la regla? 
- Es de codigo que uno le pone y el otro de como de que aprende
2. ¿Cuál es tu dominio y cuáles son tus tres tipos de pieza?
- Clasificacion por tamaño (Chico, Mediano, Grande)
3. Describe el bucle de control de tu sistema: qué mide tu sensor, qué tiene que decidir el modelo y qué haría el actuador con cada uno de tus tres tipos.
- El HC-SR04 mide la distancia entre el sensor y la pieza. El modelo analiza esa medida para decidir si la pieza es Chica, Mediana o Grande.Después, el actuador realiza una acción diferente para cada tamaño: Chica → la desvía al área 1, Mediana → al área 2 y Grande → al área 3.

## SEMANA 2 
### BLOQUE 1
1. ¿Qué sensor vas a usar y qué tipo de salida tiene?
 - HC-SR04, sensor ultrasónico que tiene una salida digital, cuyo tiempo permite calcular la distancia.
2. Tres líneas de ejemplo tal como se van a ver saliendo de tu Arduino, con valores plausibles para tu caso.
  - 5.2
  - 10.4
  - 16.8
3. Por qué el Arduino no puede mandar Serial.println("Leyendo...").
 - El Arduino no puede mandar solo Serial.println("Leyendo...") porque el modelo necesita datos numéricos del sensor para poder analizar la distancia y clasificar la pieza como chica, mediana o grande.

###  BLOQUE 2
1. ¿Cuánto tarda tu pieza en cruzar frente al sensor?
- Aproximadamente 1 segundo.
2. ¿Qué delay() eliges para tener al menos 20 muestras del evento?
- Elegiría un delay(50) ms, porque:
1000 ms ÷ 50 ms = 20 muestras.
3. ¿Cuántas muestras te da eso mientras la pieza pasa?
- Me da aproximadamente 20 muestras mientras la pieza cruza frente al sensor.b
## SEMANA 3 
### BLOQUE 1
1. Las columnas exactas de tu datos.csv, con el nombre de cada una y qué guarda.
- Tres
2. Tus tres etiquetas, escritas tal como van a aparecer en el archivo (una palabra, minúsculas, sin acentos).
- Chico Mediano Grande
3. Cinco filas de ejemplo de tu tabla, con valores plausibles para tu sensor.
- 5.2,chico
- 6.1,chico
- 10.4,mediano
- 11.2,mediano
- 16.5,grande

### BLOQUE 2
1. Cuántas ventanas por clase vas a capturar.
- Capturaré 30 ventanas por cada clase, para un total de 90 ventanas. Las clases serán chico, mediano y grande.
2. En qué orden.
- chico, mediano, grande, y repetiré el orden hasta completar las 30 ventanas de cada clase.
3. Cómo vas a mantener pareja la velocidad de la mano, en concreto: qué vas a marcar, medir o fijar.
- Marcaré un punto de inicio y uno de final en la mesa, usando siempre el mismo recorrido. Intentaré mantener una velocidad aproximada de un segundo por recorrido.
4. A qué distancia del sensor va a pasar la pieza.
- Mantendré la pieza aproximadamente a 5 cm del sensor HC-SR04 durante el recorrido, utilizando una guía para mantener una posición constante.

## SEMANA 4 
### BLOQUE 1
1. Qué tipo de ruido ves en tu señal y de dónde crees que viene.
- Se observa principalmente ruido aleatorio o pequeñas variaciones en la señal. Puede venir de cambios en la medición del sensor ultrasónico, objetos que reflejan el sonido, interferencias o pequeñas variaciones en el tiempo de lectura.
2. Qué rango físico tiene tu sensor y qué valores estás descartando por imposibles.
- El sensor ultrasónico HC-SR04 tiene un rango aproximado de 2 a 400 cm. Por eso se descartan los valores menores a 2 cm y mayores a 400 cm, ya que están fuera de su rango de medición.
3. Qué tamaño de filtro elegiste y por qué, en relación con la duración de tu evento.
- Elegí un filtro de media móvil de 5 muestras porque permite reducir el ruido de la señal sin afectar demasiado los cambios del evento. El tamaño del filtro es pequeño en comparación con la duración del evento, por lo que conserva sus características principales.

### BLOQUE 2
1. ¿Cuánto se movió tu línea base entre la primera y la última ventana de la sesión?
- En la gráfica de la ventana 0 se observa que la señal original comienza aproximadamente en 28 cm y presenta variaciones durante la captura. Después de aplicar el filtrado y la corrección de línea base, se reducen las variaciones de la señal. Sin embargo, para determinar cuánto se movió la línea base entre la primera y la última ventana, es necesario comparar ambas capturas, ya que la gráfica únicamente muestra la ventana 0.

2. ¿Qué normalización elegiste y por qué?
- Elegí la normalización Min-Max, porque permite transformar los valores de la señal a un rango de 0 a 1. Esto facilita la comparación de las mediciones del sensor ultrasónico y permite trabajar con datos en una escala uniforme, lo que será útil para el entrenamiento del modelo de inteligencia artificial.

3. Al comparar antes y después, ¿se parecen más entre sí las ventanas de una misma clase?
- Al comparar las gráficas antes y después de la limpieza, se observa que la señal procesada presenta menos variaciones bruscas y una forma más suavizada. Esto permite identificar mejor el comportamiento de la señal. Aunque se espera que las ventanas de una misma clase sean más consistentes después del procesamiento, sería necesario comparar varias ventanas de la misma clase para confirmarlo.

### Avance del proyecto esta semana 4

**1. Qué le hice a mi señal, en orden, y por qué en ese orden.**

Primero eliminé los datos vacíos o incorrectos. Después quité las mediciones fuera del rango de 2 a 400 cm. Luego apliqué un filtro de media móvil de 5 muestras para reducir el ruido. Posteriormente corregí la línea base utilizando las primeras 20 muestras de cada ventana y finalmente normalicé los valores entre 0 y 1 para facilitar la comparación de las señales.

**2. Qué tanto se parecen las ventanas de una misma clase después de limpiar, comparado con antes.**

Después de la limpieza las señales presentan menos variaciones bruscas y se observan más uniformes. El filtrado ayuda a reducir el ruido y la normalización permite comparar mejor las formas de las ventanas. Sin embargo, todavía es necesario comparar la galería completa para determinar qué tanto se parecen las ventanas de cada clase.

**3. Si dos de mis clases se traslapan, qué voy a hacer al respecto.**

Si dos clases presentan señales similares, revisaré sus ventanas y características para identificar cuáles son más difíciles de distinguir. Si es necesario, realizaré nuevas capturas para mejorar la separación entre las clases.

**4. Ventanas descartadas y resultados de limpieza.**

Se tenían 23,000 muestras originales y después de eliminar las mediciones fuera del rango establecido quedaron 22,276 muestras. Se descartaron 724 muestras, pero no se eliminó ninguna ventana completa.

Se conservaron las 115 ventanas originales, distribuidas de la siguiente manera:

- Chico: 39 ventanas.
- Grande: 38 ventanas.
- Mediana: 38 ventanas.

El dataset limpio se guardó en `datos/datos_limpios.csv` y la gráfica de comparación se guardó en `figuras/limpieza.png`.


## SEMANA 5 
### BLOQUE 1
| Característica | ¿Por qué debería distinguir mis clases? |
|---|---|
| Media | Permite conocer la distancia promedio detectada por el sensor durante el paso de cada pieza. |
| Desviación estándar | Ayuda a identificar las variaciones de distancia que se producen durante la detección. |
| Mínimo | Identifica la menor distancia registrada, que puede cambiar dependiendo del tamaño y posición de la pieza. |
| Máximo | Permite conocer la distancia máxima registrada durante cada ventana. |
| Rango | Mide la diferencia entre el valor máximo y mínimo, ayudando a comparar los cambios de distancia. |
| Duración del evento | Permite conocer cuántas muestras permanece una pieza frente al sensor, lo que podría ayudar a distinguir piezas chicas, medianas y grandes. |

### BLOQUE 2  
1. ¿Cuántas filas y cuántas columnas quedó tu features.csv, y por qué ese número de filas?
- Mi archivo features.csv contiene 8 columnas y al menos 8 filas de datos. Cada fila representa una ventana capturada por el sensor ultrasónico y cada columna contiene una característica calculada o su identificación. En la gráfica se observan 8 puntos de la clase grande. Para confirmar el número exacto de filas, es necesario revisar el archivo CSV.

2. ¿Qué par de características separa mejor tus clases, con la gráfica que lo muestra?
- Seleccioné las características de rango y duración del evento, representadas en la gráfica features.png. Se observan diferencias entre las mediciones de las piezas grandes, pero todavía no puedo determinar si estas características separan correctamente las tres clases, porque únicamente aparecen datos de la clase grande.

3. Si hay dos clases que se encimen, ¿cuáles y qué vas a hacer?
- Por el momento no puedo identificar qué clases se enciman, ya que la gráfica solamente muestra la clase grande. Para comprobarlo, necesito capturar y procesar también las piezas chicas y medianas. Después compararé sus características y, si existe un traslape, revisaré el umbral de detección y otras características que permitan diferenciarlas mejor.

### Avance del proyecto

**1. Qué características me quedé y cuáles descarté, con la razón.**

Conservé las seis características que propuse en el Bloque 1: media, desviación estándar, mínimo, máximo, rango y duración del evento. Además, agregué características de frecuencia como frecuencia dominante, centroide y energía espectral en bandas baja, media y alta para analizar mejor el comportamiento de las señales. Por el momento no he descartado ninguna característica.

**2. Cuál característica separa mejor mis clases y si coincidió con lo que predije en el Bloque 1.**

Inicialmente predije que el rango y la duración del evento serían características útiles para distinguir las piezas chicas, medianas y grandes. Estas siguen siendo las principales características que estoy utilizando para compararlas. Todavía necesito revisar los resultados de las tres clases para confirmar cuál logra separarlas mejor.

**3. Si tuve que recapturar, qué cambié y qué mejoró.**

En esta etapa trabajé con los datos capturados anteriormente. No realicé una nueva captura ni instalé un segundo sensor. Utilicé los datos limpios para extraer las características y comparar las tres clases.

## SEMANA 6
### BLOQUE 1
### Semana 6 - Características en el dominio de la frecuencia

### Antes de la clase
1. Frecuencia de muestreo (fs)
- Se utiliza un sensor ultrasónico conectado a Arduino. El programa contiene un retardo de 100 milisegundos entre mediciones, por lo que se estima una frecuencia de muestreo máxima aproximada de 10 Hz. La frecuencia real puede ser menor debido al tiempo que tarda el sensor en realizar cada medición.

2. Frecuencia de Nyquist
- La frecuencia de Nyquist se calcula dividiendo la frecuencia de muestreo entre dos.
fN = 10 / 2 = 5 Hz
Se obtiene un valor aproximado máximo de 5 Hz. Esto significa que las frecuencias superiores a ese límite no pueden representarse correctamente con dicho muestreo y pueden producir aliasing.

3. Resolución en frecuencia
- Se identificaron 8 ventanas con un promedio de 194.875 muestras por ventana. Para el cálculo se utiliza un tamaño representativo de 195 muestras.
Δf = 10 / 195 = 0.0513 Hz
La resolución estimada es de aproximadamente 0.0513 Hz. Este resultado deberá verificarse con la frecuencia de muestreo real.

4. Predicción sobre la separación de clases
- Considero que las características en frecuencia podrían aportar información adicional para distinguir los diferentes tipos de piezas. Sin embargo, debido a que el sensor ultrasónico mide principalmente cambios de distancia durante el paso de las piezas, es posible que las características del dominio del tiempo sean más útiles. Esto se comprobará mediante el análisis de los espectros.

### BLOQUE 2 
1. Frecuencia dominante y sentido físico
- La frecuencia dominante representa la frecuencia en la que se presenta la mayor magnitud de la señal del sensor HC-SR04. En este proyecto, la frecuencia dominante permite identificar las principales variaciones que ocurren cuando una pieza pasa frente al sensor.
Debido a que el proceso de detección es relativamente lento, se espera que las frecuencias dominantes sean bajas. Esto tiene sentido físico porque el sensor detecta cambios de distancia conforme las piezas pasan frente a él, en lugar de medir vibraciones de alta frecuencia.
2. ¿Las características de frecuencia separan las clases?
- Las características espectrales permiten analizar el comportamiento de la señal para las tres clases: chico, mediano y grande.
Sin embargo, estas características no necesariamente permiten distinguir las clases por sí solas, ya que el sensor HC-SR04 mide principalmente cambios de distancia y no las dimensiones directamente mediante frecuencias.
Para comprobarlo, se utiliza la gráfica espectro.png, donde se comparan las frecuencias de una ventana de cada clase. Si los espectros presentan formas y magnitudes similares, significa que las características de frecuencia no ofrecen una separación clara entre las piezas.
3. Decisión final
- Por el momento, se conservarán las características espectrales para realizar las pruebas de comparación con las características del dominio del tiempo.
Sin embargo, si después de analizar las gráficas se observa que no existe una diferencia importante entre las clases, se eliminarán de features.csv, ya que no estarían aportando información útil para mejorar la clasificación.
Se dará prioridad a las características que permitan distinguir correctamente las piezas chicas, medianas y grandes.


### Avance del proyecto

**1. ¿La frecuencia me sirvió o no? Explicación física.**

Agregué características de frecuencia para complementar las características del dominio del tiempo. Sin embargo, todavía no puedo asegurar que mejoren la separación de mis clases. En los resultados se observa que la mayor parte de la energía espectral se concentra en la banda baja. Esto puede deberse a que los cambios de distancia producidos por el movimiento de las piezas generan variaciones lentas en la señal del sensor ultrasónico.

**2. Lista final de características con las que voy a entrenar.**

Voy a utilizar las siguientes 12 características:

- Media.
- Desviación estándar.
- Mínimo.
- Máximo.
- Rango.
- Duración del evento.
- Frecuencia dominante.
- Centroide espectral.
- Energía espectral total.
- Energía de banda baja.
- Energía de banda media.
- Energía de banda alta.

**3. ¿Cómo se ve la separación de mis clases?**

Mi dataset contiene 115 ventanas distribuidas en tres clases: 39 chicas, 38 medianas y 38 grandes. La distribución está equilibrada. Espero que las características de tiempo, principalmente el rango y la duración del evento, ayuden a distinguir los tamaños. Las características de frecuencia servirán como información complementaria. La separación definitiva se comprobará durante el entrenamiento del clasificador.

## SEMANA 7 
### BLOQUE 1

**1. ¿Con cuántos ejemplos voy a entrenar y con cuántos voy a probar?**
- Actualmente mi dataset cuenta con 114 ventanas. Voy a utilizar aproximadamente el 80% de los datos para entrenar el modelo y el 20% para probarlo.
- Datos de entrenamiento: 91 ventanas.
- Datos de prueba: 23 ventanas.
De esta manera, el modelo podrá aprender con la mayoría de los ejemplos y después comprobaré qué tan bien clasifica datos que no ha visto anteriormente.

**2. ¿Qué algoritmo elijo para empezar y por qué?**
- Para comenzar voy a utilizar un árbol de decisión (Decision Tree), porque es un algoritmo sencillo de entender y permite clasificar mis piezas de acuerdo con sus características. En mi proyecto necesito distinguir tres tamaños: chico, mediano y grande. Además, puedo observar las decisiones que toma el modelo para realizar la clasificación.

**3. ¿Por qué un modelo que acierta 100% en los datos de entrenamiento puede ser inútil?**
- Porque puede estar memorizando los datos con los que fue entrenado en lugar de aprender a identificar correctamente las características de cada clase. Esto provoca que cuando recibe datos nuevos pueda equivocarse. Por eso es importante probar el modelo con datos que no haya utilizado durante el entrenamiento.

### BLOQUE 2 
**1. ¿Cuál fue mi exactitud en el conjunto de prueba?**

- Mi modelo KNN obtuvo una exactitud del 56.52% en el conjunto de prueba. Esto significa que clasificó correctamente 13 de las 23 muestras evaluadas. El resultado indica que todavía hay aspectos que se pueden mejorar para conseguir una clasificación más precisa.

**2. ¿Qué par de clases se confunde más?**

- Las clases que más se confunden son chico y grande. En la matriz de confusión se observa que algunas piezas grandes fueron clasificadas como chicas y también algunas piezas chicas fueron clasificadas como grandes. Esto puede deberse a que sus características no tienen una separación suficientemente clara para el modelo.

**3. ¿El resultado coincidió con lo que predije en la semana 6?**

- Los resultados muestran que existe dificultad para separar correctamente algunas clases. Esto permite relacionar el comportamiento del modelo con el análisis de las características realizado en la semana 6. También me permite identificar que necesito mejorar la separación de las clases para conseguir mejores resultados en la clasificación.

### Avance del proyecto

1. **Algoritmo elegido:** Elegí KNN con 5 vecinos y StandardScaler, porque permite comparar las características de las piezas y clasificarlas según su parecido con otras muestras.

2. **Exactitud de entrenamiento y prueba:** Utilicé una división de 80% para entrenamiento y 20% para prueba. El modelo calcula la exactitud de prueba, pero todavía no tengo registrado el porcentaje de entrenamiento.

3. **Qué confunde mi modelo:** Puede confundir piezas de diferentes tamaños cuando sus señales tienen características similares. Esto puede deberse a que el sensor HC-SR04 no siempre obtiene lecturas suficientemente diferentes entre las piezas.

4. **Fuga de información:** No puedo asegurar completamente que no exista fuga de información, porque algunas ventanas de una misma pasada podrían quedar en entrenamiento y prueba. También puede influir la velocidad de mi mano al mover las piezas, haciendo que el modelo aprenda patrones del movimiento y no solamente del tamaño.

## SEMANA 8
### BLOQUE 1
**1. Tabla comparativa de modelos**

| Modelo | Exactitud train | Exactitud test |
|---|---:|---:|
| KNN (semana 7) | 65.22% | 56.52% |
| Red (10 neuronas) | 98.91% | 52.17% |
| Red (50 neuronas) | 100.00% | 52.17% |

**2. ¿Cuál modelo se queda en mi sistema y por qué?**

Me quedo con KNN de 5 vecinos, porque obtuvo la mejor exactitud de prueba, con 56.52%. Aunque las redes neuronales consiguieron mejores resultados en entrenamiento, no lograron mejorar la clasificación de piezas nuevas.

**3. ¿Por qué la red neuronal no necesariamente gana?**

Una red neuronal necesita suficientes datos para aprender correctamente. En mi proyecto tengo pocas muestras, por lo que las redes pueden aprender demasiado bien los datos de entrenamiento, pero fallar al clasificar datos nuevos. Esto se observa en sus resultados, ya que obtuvieron hasta 100% en entrenamiento, pero solamente 52.17% en prueba.

### Avance del proyecto

#### 1. Tabla de acciones del sistema

El sistema utiliza una banda transportadora para mover las piezas y un sensor ultrasónico HC-SR04 para medir su tamaño. Después, los datos obtenidos se envían al programa de Python, donde el modelo KNN realiza la clasificación. De acuerdo con el resultado, Arduino controla el servomotor para separar las piezas.

| Clase detectada | Acción del sistema |
|---|---|
| Chico | El servomotor cambia de posición para desviar la pieza hacia su salida. |
| Mediana | La banda transporta la pieza hasta la zona correspondiente a su clasificación. |
| Grande | La pieza continúa por la banda hasta llegar a su salida asignada. |

El objetivo es que la clasificación y separación de las piezas se realice de manera automática, sin tener que identificar manualmente cada una.

#### 2. Exactitud en vivo comparada con la del CSV

En las pruebas realizadas con el conjunto de datos del CSV, el clasificador KNN obtuvo una exactitud de 56.52% en los datos de prueba.

La exactitud en vivo se medirá pasando diez piezas de cada clase, para tener un total de 30 piezas. Este resultado permitirá conocer qué tan bien funciona el sistema cuando trabaja con el sensor y la banda transportadora.

La diferencia entre la exactitud del CSV y la obtenida en vivo puede deberse a que durante el funcionamiento real existen variaciones en las mediciones del sensor HC-SR04, cambios en la posición de las piezas y movimiento de la banda. Estos factores pueden modificar las características que recibe el modelo y provocar algunas clasificaciones incorrectas.

- Exactitud del CSV: 56.52%.
- Piezas probadas en vivo: 30.
- Piezas clasificadas correctamente: Pendiente de prueba.
- Exactitud en vivo: Pendiente de prueba.

#### 3. Problemas al conectar el sistema y soluciones

Durante la integración del proyecto es necesario comprobar que exista una comunicación correcta entre Python y Arduino mediante el puerto serial. También se debe verificar que el sensor HC-SR04 envíe correctamente las mediciones y que el programa pueda procesarlas para obtener una clasificación.

Otro punto importante es la respuesta del servomotor, ya que debe recibir la orden correspondiente después de que el modelo identifica el tamaño de la pieza.

Se realizarán pruebas por separado del sensor, la comunicación serial, la banda transportadora y el servomotor para identificar cualquier problema y corregirlo antes de ejecutar el sistema completo.

#### 4. Revisión del repositorio

Para preparar la revisión de la semana 9, se verificará que el repositorio contenga los siguientes elementos:

- Archivo de datos originales: `datos.csv`.
- Archivo de datos limpios: `datos_limpios.csv`.
- Archivo de características: `features.csv`.
- Modelo entrenado: `modelo.pkl`.
- Los cinco scripts principales del proyecto.
- Las figuras generadas durante las prácticas.
- La bitácora completa de las semanas 1 a 8.
- Video del sistema clasificando y separando las piezas.

El propósito de este avance es integrar el modelo de inteligencia artificial con los componentes físicos para conseguir que la banda transportadora clasifique las piezas de acuerdo con su tamaño.

## SEMANA 10
### BLOQUE 1
1. ¿Cuántas características tiene tu features.csv y por qué eso es difícil de visualizar?
- Mi archivo features.csv contiene varias características extraídas de las señales del sensor. En la gráfica se comparan dos de ellas: el rango y la duración del evento. Es difícil visualizar todas las características al mismo tiempo porque se necesitarían más dimensiones para representarlas, por eso se utilizan gráficas que permiten comparar algunas de ellas.
2. ¿Qué le pasaría a tu sistema actual si por la banda pasara un objeto que no es ninguna de tus tres clases?
- El modelo lo clasificaría como una de las tres clases que conoce: chico, mediano o grande, aunque el objeto no pertenezca a ninguna. Esto sucede porque el modelo solamente fue entrenado para reconocer esas tres categorías.
3. Con tus palabras, ¿qué busca PCA?
- PCA busca reducir la cantidad de características de los datos, conservando la mayor cantidad de información posible. Esto permite representar los datos de una manera más sencilla, visualizar mejor su distribución y observar qué tan separadas están las diferentes clases.

### BLOQUE 2
1. ¿Qué porcentaje de varianza explican tus dos primeras componentes?
- Las dos primeras componentes explican un total de 62.78% de la varianza. La primera componente (PC1) explica el 38.50% y la segunda (PC2) explica el 24.28%. Esto significa que podemos representar una buena parte de la información de los datos utilizando solamente dos dimensiones.
2. ¿Si tus clases se separan solas en el plano de PCA, y qué significa que sí o que no?
- Mis clases no se separan completamente en el plano de PCA, ya que algunos puntos de las categorías chico, mediana y grande se encuentran mezclados. Esto significa que las características tienen algunas similitudes entre las clases y que no es posible distinguirlas completamente utilizando solamente las dos primeras componentes.
3. ¿Viste algún punto atípico, cuál ventana era y qué encontraste al graficar su señal?
- En la gráfica se observan algunos puntos alejados de la mayoría, que podrían ser datos atípicos. Sin embargo, no se puede identificar el número de ventana ni conocer cómo era su señal solamente con esta gráfica.

### Avance del proyecto

#### 1. Captura de piezas raras

Para esta práctica se utilizarán objetos que no pertenecen a las tres clases del clasificador (chico, mediana y grande). Se eligieron objetos diferentes para comprobar cómo responde el modelo cuando recibe mediciones que no conoce.

Los objetos considerados para las pruebas son:

- Un tornillo, porque tiene una forma y dimensiones diferentes a las piezas normales.
- Una goma, porque su material y forma son distintos.
- Un pedazo de cartón, porque tiene una superficie y características diferentes.
- Una pieza dañada o colocada al revés, para comprobar si el modelo puede confundirse cuando una pieza conocida cambia de posición o condición.

Las mediciones se guardarán en el archivo `datos/anomalias.csv`, utilizando la etiqueta `anomalia`. Este archivo se mantendrá separado de `datos.csv` para no modificar los datos originales de entrenamiento.

#### 2. Respuesta del clasificador ante las piezas raras

El clasificador KNN fue entrenado para reconocer únicamente tres clases: chico, mediana y grande.

Cuando recibe un objeto que no pertenece a ninguna de esas categorías, el modelo intenta asignarlo a la clase que considera más cercana. Por lo tanto, puede reconocer incorrectamente un objeto extraño como si fuera una pieza normal.

Esto demuestra que el clasificador no identifica automáticamente los objetos desconocidos y que es necesario implementar un método adicional para detectar anomalías.

Resultados de las pruebas:

- Objetos probados: pendiente de registrar.
- Predicciones del clasificador: pendiente de registrar.
- Clase asignada a cada objeto: pendiente de registrar.

#### 3. Análisis de PCA con anomalías

Se generará una gráfica PCA incluyendo las piezas normales y las anomalías. Las anomalías se representarán con un símbolo diferente para distinguirlas de las tres clases originales.

Con esta gráfica se podrá observar si los objetos extraños quedan separados de los grupos de piezas normales o si se mezclan con alguno de ellos.

Este análisis es importante porque permite conocer qué tan diferentes son las anomalías respecto a los datos utilizados durante el entrenamiento.

- Archivo de salida: `figuras/pca.png`.
- Resultado de la separación de anomalías: pendiente de revisar la gráfica.

#### 4. Conclusión

Esta práctica permite comprobar las limitaciones del clasificador KNN cuando recibe objetos que no pertenecen a las clases con las que fue entrenado.

Aunque el modelo puede asignar una categoría a cualquier medición, eso no significa que el objeto realmente pertenezca a ella. Por este motivo, la detección de anomalías será importante para mejorar la confiabilidad del proyecto y evitar que objetos desconocidos sean clasificados como piezas normales.

## SEMANA 11
### BLOQUE 1
1. Tabla cruzada

- col_0   0   1   2
- etiqueta
- chico      11  27   1
- grande     14   9  15
- mediana    10  23   5


2. ¿K-Means encontró tus clases o no, y qué te dice eso de tu problema?
- K-Means no logró identificar correctamente las tres clases de piezas, ya que los grupos generados contienen diferentes tamaños. Aunque se observa que el grupo 2 concentra principalmente piezas grandes, los grupos 0 y 1 mezclan piezas chicas, medianas y grandes. Esto demuestra que algunas características de las señales son similares entre los distintos tamaños, por lo que no existe una separación clara entre todas las clases. 

3. Si no las encontró: ¿qué crees que separó en su lugar?
- K-Means agrupó las muestras de acuerdo con la similitud de sus características numéricas, como el rango, la duración del evento y las demás características extraídas de las señales del sensor. Es decir, identificó patrones de comportamiento similares entre las mediciones, pero estos patrones no necesariamente corresponden al tamaño real de las piezas. Esto indica que las características utilizadas no representan por completo las diferencias entre las tres categorías.

### BLOQUE 1
1. Tabla de resultados de DBSCAN
- bEpsilon	Grupos encontrados	Puntos de ruido
- 0.8	0	115
- 1.0	0	115
- 1.2	0	115
- 1.5	2	102
- 1.8	4	67
- 2.0	1	46
- 2.5	2	21
- 3.0	1	9
- 4.0	1	4
- Se seleccionó un valor de eps = 2.5, ya que permitió identificar dos grupos y reducir la cantidad de puntos considerados como ruido.

2. ¿Cuántos grupos encontró DBSCAN sin decirle cuántos debía encontrar? ¿Coincide con tus tres clases?
- DBSCAN encontró dos grupos con el valor de eps = 2.5. Esto significa que no logró separar completamente las tres clases originales (chico, mediano y grande). Por lo tanto, las características de las piezas no presentan una separación clara para este método de agrupamiento.

3. ¿Cuántas piezas raras detectó como ruido?
- Con eps = 2.5, DBSCAN identificó 21 puntos como ruido dentro de los 115 registros analizados. Estos puntos fueron considerados diferentes al comportamiento de los grupos principales.

## SEMANA 11
### BLOQUE 1
1. ¿Por qué obligar a la red a pasar por un cuello de botella es lo que hace que el truco funcione?
- Porque al reducir la información de ocho características a solamente dos neuronas, la red tiene que aprender cuáles son los datos más importantes para poder reconstruir la entrada. Así evita simplemente copiar los datos y aprende a identificar los patrones normales de las piezas.

2. ¿Por qué el autoencoder se entrena solo con piezas normales? ¿Qué pasaría si le metieras también las anómalas?
- Se entrena solamente con piezas normales para que aprenda cómo se comportan las piezas que están dentro de las tres clases conocidas: chico, mediano y grande. Si también se entrenara con anomalías, podría aprender a reconstruirlas como si fueran normales, haciendo más difícil detectarlas.

3. Da un ejemplo concreto, de tu propio dominio, de una anomalía que tu clasificador de la semana 7 no podría manejar.
- Un ejemplo sería una pieza que tenga un tamaño irregular o una deformación que provoque que el sensor HC-SR04 registre medidas fuera de lo normal. El clasificador de la semana 7 podría confundirla con una pieza chica, mediana o grande, porque solamente conoce esas tres clases y no fue entrenado para reconocer anomalías nuevas.

### BLOQUE 2
1. Tu umbral y por qué elegiste ese percentil.
- Mi umbral fue de 1.1530, utilizando el percentil 95 del error de reconstrucción de las piezas normales. Elegí este percentil porque permite establecer un límite basado en el comportamiento normal de las piezas y detectar aquellas que presentan errores de reconstrucción más altos.

2. Cuántas de tus piezas raras detectó, comparado con las que detectaba DBSCAN la semana pasada.
- El autoencoder detectó las 10 anomalías sintéticas de prueba, logrando un 100% de detección. En comparación con DBSCAN, el autoencoder identificó todas las anomalías de esta prueba. Sin embargo, no tengo el número exacto de piezas raras que detectó DBSCAN para hacer una comparación directa.

3. Cuántas falsas alarmas produce sobre piezas normales.
- El autoencoder produjo 2 falsas alarmas de 35 piezas normales, es decir, clasificó incorrectamente 2 piezas normales como anómalas.

### Avance del proyecto

#### 1. Comparación de los métodos de agrupamiento

En esta práctica se compararon dos métodos de agrupamiento: K-Means y DBSCAN. También se utilizó PCA para representar los datos en dos dimensiones y observar cómo se distribuyen las piezas.

K-Means trabaja buscando grupos a partir de una cantidad de agrupaciones establecida, mientras que DBSCAN busca grupos según la densidad de los datos y puede identificar puntos que no pertenecen a ningún grupo.

Al comparar los resultados con las etiquetas reales, se puede observar que la estructura natural de los datos no necesariamente coincide con las tres clases del proyecto: chico, mediana y grande. Esto significa que las características medidas por el sensor no siempre separan las piezas de la misma manera que las etiquetas originales.

#### 2. Parámetros utilizados en DBSCAN

Para DBSCAN se utilizaron los siguientes parámetros:

- `eps = 0.8`
- `min_samples = 5`

Se eligió este valor de `eps` después de realizar pruebas y observar la cantidad de grupos encontrados y los puntos identificados como ruido.

Con estos parámetros, DBSCAN presentó dificultades para encontrar grupos estables y llegó a marcar las piezas como ruido. Esto indica que los datos no tienen una separación por densidad suficientemente clara con la configuración utilizada.

#### 3. Tasa de detección de piezas raras

DBSCAN permite identificar como ruido los datos que no pertenecen a un grupo definido. Esta característica se utilizó para evaluar las piezas raras.

- Piezas raras registradas: 10.
- Piezas raras detectadas como ruido: 10.
- Tasa de detección: 100%.

Aunque se detectaron las piezas raras, el resultado debe analizarse con cuidado, porque DBSCAN también puede marcar piezas normales como ruido. Por eso no basta con tener una tasa de detección alta; también es importante revisar las falsas detecciones.

#### 4. Reflexión sobre el agrupamiento

Esta práctica me permitió entender que las etiquetas que asignamos durante la captura de datos no siempre representan la estructura natural que encuentra un algoritmo de agrupamiento.

El agrupamiento trabaja con las características numéricas de las piezas y no conoce previamente las categorías. Por eso puede encontrar separaciones diferentes a las esperadas.

También aprendí que DBSCAN puede ser útil para detectar datos extraños, pero que sus resultados dependen mucho de los parámetros utilizados. Si la densidad de los datos no es adecuada, puede clasificar demasiados puntos como ruido.

Esto demuestra que para mi proyecto no es suficiente con clasificar las piezas por tamaño; también es importante analizar las características de los datos y detectar cuándo una medición no corresponde a una pieza normal.

#### 5. Figura comparativa

Se generó la figura `figuras/clustering.png` para comparar en el mismo plano PCA las etiquetas reales, los grupos encontrados por K-Means y los resultados de DBSCAN.


## SEMANA 12
### BLOQUE 1

**1. ¿Por qué obligar a la red a pasar por un cuello de botella hace que funcione el autoencoder?**

El cuello de botella obliga a la red neuronal a comprimir la información de entrada utilizando menos neuronas. De esta manera, no puede copiar directamente todos los datos, sino que debe aprender cuáles son las características más importantes para reconstruirlos. Así aprende los patrones de las piezas normales y puede identificar cuándo una pieza presenta características diferentes.

**2. ¿Por qué el autoencoder se entrena solamente con piezas normales? ¿Qué pasaría si también se incluyeran las anómalas?**

Se entrena solamente con piezas normales porque el objetivo es que aprenda cómo son las piezas que pertenecen a las clases chico, mediana y grande. Cuando recibe una pieza diferente, puede presentar un error de reconstrucción mayor y detectarla como anomalía.

Si también se entrenara con piezas anómalas, la red podría aprender a reconstruirlas como si fueran normales, haciendo más difícil identificarlas correctamente.

**3. Da un ejemplo concreto de una anomalía que tu clasificador de la semana 7 no podría manejar.**

Un ejemplo sería un tornillo colocado frente al sensor HC-SR04. El clasificador KNN de la semana 7 solamente conoce las clases chico, mediana y grande, por lo que intentaría clasificar el tornillo dentro de alguna de ellas, aunque no sea una pieza normal del proyecto.

Con el autoencoder se busca detectar este tipo de objetos mediante el error de reconstrucción, sin necesidad de conocer previamente todas las anomalías posibles.

### Bloque 2: Autoencoder y elección del umbral

**1. Tu umbral y por qué elegiste ese percentil, en función de tu proceso.**

El umbral obtenido fue de **1.1530**, utilizando el percentil 95 de los errores de reconstrucción de las piezas normales. Elegí este percentil porque permite detectar piezas diferentes sin generar demasiadas falsas alarmas. En mi proyecto es importante identificar objetos que no pertenecen a las tres clases, pero también evitar que la banda se detenga constantemente por errores.

**2. ¿Cuántas de tus piezas raras detectó, comparado con las que detectaba DBSCAN la semana pasada?**

El autoencoder detectó las **10 piezas anómalas de 10**, lo que representa un 100% de detección. Comparado con DBSCAN, el autoencoder también logró identificar las piezas raras y permitió evaluar su detección mediante el error de reconstrucción.

**3. ¿Cuántas falsas alarmas produce sobre piezas normales?**

El detector produjo **2 falsas alarmas de un total de 35 piezas normales**. Esto significa que algunas piezas normales fueron clasificadas como anomalías, pero la mayoría se identificó correctamente.

### Avance del proyecto

#### 1. Tabla de resultados

| Resultado                       | Detectadas | Total | Tasa |
|---------------------------------|------------|-------|------|
| Anomalías                       | 10         | 10    | 100% |
| Falsas alarmas sobre normales   | 2          | 35    | 5.71% |

El autoencoder logró detectar todas las anomalías registradas. También produjo dos falsas alarmas entre las piezas normales.

**Nota:** Estos resultados corresponden a las 10 ventanas de anomalías que había registrado anteriormente. Todavía falta ampliar `datos/anomalias.csv` a por lo menos 15 ventanas y volver a ejecutar el detector para actualizar la tabla.

#### 2. ¿Qué tipo de anomalía detecta bien tu sistema y cuál se le escapa?

El sistema detecta mejor los objetos que son muy diferentes a las piezas normales, porque sus características producen un error de reconstrucción más alto. En cambio, las anomalías más difíciles de detectar son las sutiles, como una pieza de las clases conocidas que tenga un pequeño daño o esté colocada en una posición incorrecta, ya que sus características pueden parecerse a las normales.

Para comprobar cuáles se detectan y cuáles se escapan, es necesario probar diferentes tipos de anomalías.

#### 3. ¿Qué acción vas a disparar cuando se detecte una anomalía?

Cuando el autoencoder detecte una anomalía, el sistema enviará una señal al Arduino para activar el servomotor y desviar la pieza hacia una zona de rechazo. Así se evitará que una pieza desconocida o defectuosa continúe con las piezas clasificadas como normales.

## SEMANA 13
### BLOQUE 1

#### Bloque 1: qué hace un sistema cuando no sabe

**1. Diagrama de decisión completo**
**1. Diagrama de decisión completo**

```text
              Llega una pieza
                    |
                    v
          ¿Es una anomalía?
          (Autoencoder)
               /       \
             Sí         No
             |           |
             v           v
          RECHAZAR    Clasificar pieza
                          |
                          v
                  ¿Confianza >= 0.6?
                     /       \
                   No         Sí
                   |           |
                   v           v
                RECHAZAR   Ejecutar acción
                           según su clase:
                           chico, mediana
                           o grande
```

**2. ¿Qué hace tu sistema ante una anomalía y por qué esa acción y no otra?**

Cuando el autoencoder detecta una anomalía, el sistema activa el servomotor para enviar la pieza a una zona de rechazo. Elegí esta acción porque permite separar los objetos desconocidos o defectuosos de las piezas normales y evita que continúen por la banda transportadora. Es mejor rechazarlos que clasificarlos incorrectamente.

**3. ¿Por qué el detector de anomalías va antes que el clasificador?**

Porque primero se necesita comprobar que la pieza tenga características parecidas a las que el sistema conoce. Si se clasifica primero, el modelo siempre intentará asignarle una de las tres clases, aunque sea un objeto desconocido. El autoencoder permite detectar esas diferencias antes de tomar una decisión de clasificación.

**4. Da un ejemplo de una pieza que pasaría el detector de anomalías pero debería ser rechazada por baja confianza.**

Un ejemplo sería una pieza de tamaño intermedio entre chico y mediana. Puede tener características suficientemente parecidas a las piezas normales para pasar el detector de anomalías, pero el clasificador podría tener poca confianza para decidir entre esas dos clases. En ese caso, el sistema debe rechazarla en lugar de asignarle una clase incorrecta.

### Bloque 2: control.py con anomalías

**Tabla de acciones del sistema**

| Clasificación | Carácter | Actuador | Efecto físico |
|---|---|---|---|
| Chico | A | Servomotor | Dirige la pieza a su posición correspondiente. |
| Mediana | B | Servomotor | Dirige la pieza a su posición correspondiente. |
| Grande | C | Servomotor | Dirige la pieza a su posición correspondiente. |
| Rechazo | R | Servomotor | Envía la pieza a la zona de rechazo. |

**¿Cómo funciona el control con anomalías?**

Primero, el sistema analiza la pieza con el autoencoder para saber si es una anomalía. Si detecta algo fuera de lo normal, envía la orden de rechazo y no continúa con la clasificación. Si la pieza pasa esta revisión, el clasificador KNN determina si es chica, mediana o grande. También se revisa que la confianza sea suficiente; si es menor a 0.6, la pieza se rechaza.

**¿Por qué se coloca el detector antes del clasificador?**

Porque el clasificador solamente reconoce las tres clases con las que fue entrenado. El detector permite identificar piezas desconocidas o fuera de lo normal antes de que el clasificador intente asignarles una categoría.

**Resultado del bloque**

Se integró el detector de anomalías al bucle de control para que el sistema pueda distinguir entre piezas normales, piezas anómalas y clasificaciones con poca confianza. De esta manera, se agrega una decisión de rechazo antes de ejecutar la acción correspondiente.

### Avance del proyecto

#### 1. Medición del sistema completo en vivo

Se realizaron pruebas para evaluar la clasificación de piezas normales, la detección de anomalías y las falsas alarmas.

| Medición | Correctas | Total | Tasa |
|---|---:|---:|---:|
| Clasificación de piezas normales | ___ | 10 | ___% |
| Detección de anomalías | ___ | 10 | ___% |
| Falsas alarmas | ___ | 10 | ___% |

#### 2. Anomalías que se escaparon

La anomalía que no detectó el sistema fue: **[escribir qué pieza o situación no detectó]**.

Considero que se escapó porque sus características eran parecidas a las de una pieza normal, por lo que el autoencoder no encontró suficiente diferencia para marcarla como anomalía.

#### 3. Falsas alarmas

Se presentaron **___ falsas alarmas** durante las pruebas.

Una posible causa es que algunas piezas normales produjeran valores diferentes a los utilizados durante el entrenamiento, debido a variaciones en la lectura del sensor o en el procesamiento de las características.

#### 4. Reflexión de cierre de la Unidad 3

El detector de anomalías y el clasificador se parecen porque ambos analizan las características de las piezas para tomar una decisión. Sin embargo, trabajan de manera diferente: el detector identifica si una pieza se sale del comportamiento normal que aprendió, mientras que el clasificador determina a qué categoría pertenece una pieza, en este caso chica, mediana o grande.

Trabajando juntos, el detector revisa primero si la pieza es normal y después el clasificador identifica su tamaño. Si se detecta una anomalía o la confianza de la clasificación es baja, el sistema manda la pieza a rechazo.

### Avance del proyecto
Se comenzo con todo lo que tenemos que ver para crear carpetas, guardarlas de forma segura, lo commit y guardar.

Prueba agregar
Este es el procedimiento para hacer push:
- Para hacer push primero edito
- Luego hago git add .
- Luego git commit
- Luego git push

