# Guion del video de demostración

**Equipo 6 · Coordina: José Oropeza** · Versión 1.0 · 20/12/2026

El video muestra el simulador funcionando, grabado en la pantalla, y **cada integrante pone su voz** sobre las escenas que le tocan. No es una presentación con diapositivas: todo lo que se ve es el programa real. Duración: **unos 13 minutos, máximo 15**. José graba la pantalla y hace el montaje.

Todas las teclas y cifras de este guion se comprobaron el 20/12/2026 corriendo la secuencia completa en `simulador.exe` desde el paquete de entrega. Si se siguen las escenas **en orden y sin saltarse ninguna**, la pantalla muestra exactamente lo que dice cada texto.

---

## 1. Cómo se hace

### 1.1 Reparto y tiempos

El video dura **como máximo 15 minutos**. Cada escena tiene un tope; sumados dan **13:55**, y queda un minuto de margen para títulos y transiciones. Cada integrante tiene su guion aparte, con solo sus escenas, en [`docs/guion_video_voces/`](guion_video_voces/).

| Escena | Voz | Qué se ve | Tope |
|---|---|---|---|
| 1 | Samuel | Presentación y menú principal | 0:55 |
| 2 | José | Formato del archivo y carga del Conjunto 1 | 0:45 |
| 3 | José | Archivo con errores | 0:50 |
| 4 | José | Procesos al azar con semilla | 0:45 |
| 5 | Nadibeth | FCFS con el Conjunto 1 | 1:00 |
| 6 | Nadibeth | SJF con el Conjunto 1 | 0:40 |
| 7 | Nadibeth | CPU ociosa, empates y traza de estados (Conjunto 3) | 1:10 |
| 8 | Samuel | Round Robin con quantum 2 y 4 | 1:15 |
| 9 | Samuel | Prioridades con y sin desalojo, y SRTF (Conjunto 2) | 1:10 |
| 10 | Paola | Comparación de las 8 variantes y conclusión automática | 1:30 |
| 11 | Paola | Comparación de los 4 obligatorios y cómo se validó | 1:00 |
| 12 | Franco | La interfaz no se cae: entradas inválidas | 1:10 |
| 13 | Franco | Exportar los resultados a un informe .txt | 0:40 |
| 14 | José | Conclusiones y lecciones aprendidas | 1:05 |
| | | **Total** | **13:55** |

Leído con calma, cada texto dura unos 10 segundos menos que su tope. Ese espacio es para que la pantalla muestre el resultado antes y después de la voz.

### 1.2 Grabar la pantalla (hecho el 20/12/2026)

Los 14 clips ya están grabados en el simulador real, con la duración tope de cada escena, en `dist\video_escenas\escena01.mp4` … `escena14.mp4` (carpeta fuera de git). Se grabaron así:

1. El `simulador.exe` del paquete de entrega, en una consola de 120 × 48 con colores, llevada a un cuadro de 1920 × 1080.
2. Las teclas de la sección 2, enviadas por un script a velocidad de escritura humana, en orden y sin cerrar el programa, de modo que el estado (lista cargada, quantum) pasa de una escena a la siguiente.
3. El Bloc de notas de las escenas 2 y 13 aparece ampliado y sin la barra de pestañas.

Si hubiera que repetir una escena, se graba de nuevo con Win + Alt + R siguiendo la sección 2.

### 1.3 Grabar la voz (cada uno la suya, con su guion de `docs/guion_video_voces/`)

- Con la **Grabadora de sonidos** de Windows o la app de notas de voz del celular, en un lugar callado y con el micrófono a un palmo.
- Leer el texto de su escena con calma y naturalidad; no hace falta que sea palabra por palabra.
- Un archivo por escena: `escena05_nadibeth.m4a`, `escena06_nadibeth.m4a`, …
- Dejar un segundo de silencio al principio y al final.
- Mandarle los audios a José, que hace el montaje.

### 1.4 Montaje (José)

1. Copiar los audios en `dist\video_escenas\` con su nombre (`escena05_nadibeth.m4a`, etc.). Sirven .m4a, .mp3, .wav, .ogg, .opus (notas de voz de WhatsApp) y .aac.
2. Ejecutar `python tools/montar_video.py` (necesita `pip install imageio-ffmpeg`). Pone cada audio sobre su escena, el nombre de quien habla los primeros 5 segundos y une todo en `dist\video_escenas\video_equipo6.mp4`.
3. **Sincronía:** si alguien habla más rápido que la pantalla (por ejemplo, nombra el quantum 4 mientras todavía se ve el 2), se anota en `dist\video_escenas\sincronia.json` en qué segundos del audio está cada frase y en qué segundo del clip debe empezar; el script corta el audio en esos trozos y los coloca ahí. Los segundos de cada frase se sacan transcribiendo el audio (Whisper) y los del clip, detectando los cambios de pantalla. Ya está hecho para las escenas 8 y 9 de Samuel.
4. El volumen de todos los audios se iguala (loudnorm), así no importa con qué celular grabó cada uno.
5. Si un audio dura más que su clip, el último cuadro se congela. Al final el script dice la duración total, que debe ser 15 minutos o menos, y qué escenas siguen sin audio.
6. Ver el video completo antes de entregarlo.

---

## 2. Escenas

Notación: **`1` → `1`** quiere decir «escribir 1 y Enter, luego 1 y Enter». **Enter** solo es pulsar Enter sin escribir nada.

### Escena 1 · Samuel · Presentación

**Pantalla:** el simulador recién abierto, en el menú principal. No se teclea nada.

**Voz:**
> Somos el Equipo 6 de Sistemas Operativos: Nadibeth Buiz, Paola Zambrano, Franco Luca Medina, José Oropeza y yo, Samuel Parra. Un sistema operativo tiene que decidir en cada instante qué proceso usa la CPU, y cada política de planificación da tiempos distintos. Hicimos un simulador en C++17 que ejecuta FCFS, SJF, Round Robin, Prioridades y, como extra, SRTF; dibuja el diagrama de Gantt, calcula las métricas de rendimiento y recomienda el mejor algoritmo. Este es el Panel de Control: arriba se ve el estado actual y abajo las seis opciones.

### Escena 2 · José · Formato del archivo y carga del Conjunto 1

**Pantalla:**
1. Mostrar unos segundos `data\conjunto1.txt` abierto en el Bloc de notas.
2. En el simulador: **`1` → `1`**. Aparece «Cargados 4 proceso(s)» y la tabla del Conjunto 1.
3. **Enter**.

**Voz:**
> Los procesos se escriben en un archivo de texto, uno por línea: el identificador, el tiempo de llegada, la ráfaga de CPU y, si se quiere, la prioridad. Las líneas que empiezan con numeral son comentarios. En Gestionar procesos cargamos el Conjunto 1 del enunciado: cuatro procesos, P1 a P4, con una ráfaga total de 26 unidades de tiempo.

### Escena 3 · José · Archivo con errores

**Pantalla:** **`4`**. Se ven las 7 líneas con error y la pregunta; responder **`S`** y luego **Enter**.

**Voz:**
> Ahora un archivo hecho a propósito con errores. El programa no se cierra: dice cuántas líneas fallaron y, para cada una, el número de línea y el motivo. Por ejemplo, una ráfaga con letras, una ráfaga de cero, una llegada negativa, un identificador repetido, datos que faltan o que sobran, y un decimal. Las tres líneas correctas se pueden cargar igual, y es el usuario quien decide.

### Escena 4 · José · Procesos al azar

**Pantalla:**
1. **`9`**, luego **Enter** siete veces (se aceptan los rangos por defecto).
2. **`S`** para que el primero llegue en t = 0, y semilla **`6`**. Aparece la lista P1 (0, 2, 3), P2 (4, 7, 4), P3 (4, 6, 1), P4 (8, 5, 3), P5 (8, 8, 1).
3. **Enter**. Luego, para dejar listo lo que sigue: **`1`** → **Enter** → **`0`** (vuelve a cargar el Conjunto 1 y regresa al menú principal).

**Voz:**
> También se pueden generar procesos al azar, eligiendo la cantidad y los rangos de llegada, ráfaga y prioridad. Si se da una semilla, la lista se puede repetir: con la semilla 6 siempre salen estos mismos cinco procesos. Además se pueden agregar, editar y eliminar procesos a mano. Volvemos a cargar el Conjunto 1 para las simulaciones.

### Escena 5 · Nadibeth · FCFS

**Antes de grabar** (solo si se reinició el programa): `1` → `1` → Enter → `0`.

**Pantalla:** **`2`** → **`1`**. Se ve el resultado de FCFS: Gantt, tabla por proceso y métricas. Esperar y luego **Enter**.

**Voz:**
> En Ejecutar un algoritmo elegimos FCFS: el primero en llegar es el primero en ser atendido. En el diagrama de Gantt, P1 usa la CPU de 0 a 8, P2 de 8 a 12, P3 de 12 a 21 y P4 de 21 a 26. Debajo está la tabla de cada proceso, con su retorno, espera y respuesta. El tiempo de retorno promedio es 15,25 y la espera promedio 8,75. P4 llegó en el instante 3 pero esperó 18 unidades detrás de procesos más largos: es el efecto convoy.

### Escena 6 · Nadibeth · SJF

**Pantalla:** **`2`**. Resultado de SJF. **Enter** y luego **`0`** (menú principal).

**Voz:**
> Con SJF, el trabajo más corto primero, cuando P1 termina ya llegaron los otros tres, y se elige la ráfaga más corta. El orden cambia a P1, P2, P4 y P3. La espera promedio baja de 8,75 a 7,75 y el retorno de 15,25 a 14,25, porque P4 ya no espera detrás de P3.

### Escena 7 · Nadibeth · CPU ociosa, empates y traza

**Pantalla:**
1. **`1`** → **`3`** → **Enter** → **`0`** (carga el Conjunto 3).
2. **`2`** → **`2`** (SJF). Mostrar el tramo **IDLE** de 6 a 9 y el uso de CPU **84,21 %**.
3. **`T`**: se ve la traza de estados. **Enter** y luego **`0`**.

**Voz:**
> El Conjunto 3 lo armamos nosotros para probar los casos difíciles. En el instante 0 llegan P1 y P2 con la misma ráfaga: es un empate y gana P1, que está primero en el archivo. De 6 a 9 no hay ningún proceso listo, así que la CPU queda ociosa y el Gantt lo marca como IDLE. Por eso el uso de CPU es 84,21 %: 16 unidades ocupadas de 19. Con la tecla T se ve la traza de estados: cada proceso pasa de Nuevo a Listo, a Ejecutando y a Terminado, con el instante exacto de cada cambio.

### Escena 8 · Samuel · Round Robin

**Pantalla:**
1. **`1`** → **`1`** → **Enter** → **`0`** (Conjunto 1).
2. **`2`** → **`3`**, quantum **`2`**. Resultado: respuesta promedio **2,00**. **Enter**.
3. **`3`**, quantum **`4`**. Resultado: retorno **18,25**, espera **11,75**, respuesta **4,50**. **Enter** y luego **`0`**.

**Voz:**
> Round Robin le da a cada proceso un quantum de CPU y lo manda al final de la cola. Con quantum 2 en el Conjunto 1, la respuesta promedio es de solo 2 unidades, pero hay 12 cambios de contexto. Con quantum 4 bajan a 7 cambios, a cambio de una respuesta de 4,50. Esa es la decisión de diseño de Round Robin: un quantum chico responde rápido pero cambia mucho de proceso. Acordamos una convención: si un proceso llega justo cuando otro agota su quantum, entra primero a la cola el que llega. El quantum que se elige queda guardado como valor por defecto.

### Escena 9 · Samuel · Prioridades y SRTF

**Pantalla:**
1. **`1`** → **`2`** → **Enter** → **`0`** (Conjunto 2).
2. **`2`** → **`4`** (Prioridades con desalojo). Espera **4,80**. **Enter**.
3. **`5`** (sin desalojo). Espera **7,00**. **Enter**.
4. **`6`** (SRTF). Espera **4,00**. **Enter** y luego **`0`**.

**Voz:**
> En Prioridades, el número menor es la prioridad más alta. Con desalojo, P2, de prioridad 1, le quita la CPU a P1 en el instante 2. En el instante 8 llega P5 con la misma prioridad que P1, y no lo desaloja: un empate nunca desaloja. La espera promedio es 4,80. Sin desalojo, P1 termina su ráfaga completa y la espera sube a 7,00. Y SRTF, la versión apropiativa de SJF que agregamos como extra, siempre ejecuta al proceso al que le queda menos: logra la menor espera de todas, 4,00.

### Escena 10 · Paola · Comparación de las 8 variantes

**Pantalla:** con el Conjunto 2 cargado, **`3`** → **`2`**. Recorrer despacio la tabla, los gráficos de barras y la conclusión. **Enter**.

**Voz:**
> Comparar algoritmos ejecuta todos sobre la misma lista. Esta es la comparación completa: FCFS, SJF, Round Robin con quantum 2, 4 y 6, Prioridades con y sin desalojo, y SRTF. La tabla los ordena de mejor a peor y marca al ganador con una estrella. Abajo están los gráficos de barras de espera, retorno, respuesta y cambios de contexto. La conclusión automática elige SRTF, con 4,00 de espera. El criterio es la menor espera promedio, que es lo que el planificador realmente controla. Si hay empate, decide el menor retorno, luego la menor respuesta y luego los menos cambios de contexto. Si empatan en todo, el programa lo dice.

### Escena 11 · Paola · Los 4 obligatorios y la validación

**Pantalla:** **`1`**. Se ve la tabla de los 4 obligatorios: gana **Prioridad (apropiativo)** con **4,80**; Round Robin aparece con q = 4 y espera **9,00**. **Enter** y luego **`0`**.

**Voz:**
> Si comparamos solo los cuatro algoritmos obligatorios, gana Prioridades con desalojo, con 4,80, seguido de SJF con 6,60. Round Robin usa el quantum que quedó configurado, 4, y aquí tiene la mayor espera, 9,00. Las métricas son las del enunciado: retorno es fin menos llegada, espera es retorno menos ráfaga, respuesta es la primera vez en la CPU menos la llegada, y uso de CPU es tiempo ocupado entre tiempo total. Todos estos resultados los validamos contra una hoja de Excel: coinciden las 21 corridas y los 105 procesos.

### Escena 12 · Franco · Entradas inválidas

**Pantalla:**
1. En el menú principal escribir **`x`**: «Entrada inválida».
2. **`4`** → **`1`**, quantum **`0`** (rechazado), **`abc`** (rechazado) y **`2`** (aceptado). **Enter** y **`0`**.
3. **`1`** → **`6`**, ID **`P1`**, llegada `3`, ráfaga `2`, prioridad `1`: «Ya existe un proceso con el ID "P1"». **Enter**.
4. **`5`**, ruta **`data/no_existe.txt`**: «No se pudo abrir el archivo». **Enter** y **`0`**.

**Voz:**
> Cuidamos que ningún dato mal escrito cierre el programa. Una letra en el menú se rechaza y se vuelve a preguntar. Un quantum de cero o con letras también se rechaza, con un mensaje que explica qué se espera. Si se agrega un proceso con un identificador que ya existe, el programa lo avisa y la lista no cambia. Y si la ruta de un archivo no existe, lo dice claramente. Toda la interfaz es de consola, en C++17 puro, sin bibliotecas externas: los colores, las tablas, el Gantt y las barras se dibujan con caracteres.

### Escena 13 · Franco · Exportar los resultados

**Pantalla:**
1. **`5`**, archivo **`resultados_conjunto2.txt`**: «Guardado en…». **Enter**.
2. El informe abierto en el Bloc de notas: título, algoritmos y la tabla de FCFS con sus métricas.

**Voz:**
> Los resultados de la última simulación o comparación se pueden exportar. Si el nombre termina en punto txt, como aquí, se guarda un informe para leer en el Bloc de notas, con la tabla y las métricas de cada algoritmo. Si termina en punto csv, se guarda una tabla para Excel, con una fila por cada proceso de cada algoritmo y un resumen por algoritmo.

### Escena 14 · José · Conclusiones y lecciones aprendidas

**Pantalla:** el menú principal (o, si se prefiere, un texto en pantalla con los tres puntos de las lecciones). Al final, **`0`** para salir.

**Voz:**
> Para cerrar: ningún algoritmo gana siempre, depende de los procesos. SJF y SRTF minimizan la espera, pero pueden postergar a los procesos largos. Round Robin da la mejor respuesta a cambio de más cambios de contexto, y Prioridades atiende primero lo urgente, con riesgo de inanición. Aprendimos tres cosas. Primero, a fijar las convenciones antes de programar, porque los empates y el quantum cambian los resultados. Segundo, a validar contra cálculos independientes: el Excel y más de mil comprobaciones automáticas nos encontraron un error de redondeo a tiempo. Y tercero, a trabajar con ramas y revisiones entre compañeros, lo que nos dejó avanzar en paralelo sin romper lo que ya funcionaba. Gracias.

---

## 3. Antes de entregar el video

- [ ] Se escucha la voz de los cinco integrantes.
- [ ] Se lee el texto de la consola en pantalla completa.
- [ ] Las cifras que se dicen coinciden con las que se ven (si alguna escena se grabó fuera de orden, revisar las escenas 8 y 11: dependen del quantum).
- [ ] Dura **15 minutos o menos** (cada escena dentro de su tope).
- [ ] Copia del video en el Google Drive del equipo y en la memoria USB.
