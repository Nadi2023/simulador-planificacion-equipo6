# Guion de voz · Samuel Parra · Estratega de Turnos

**Video de demostración del simulador · Equipo 6** · José graba la pantalla y hace el montaje.

Te tocan **3 escenas**: 1, 8, 9. Entre todas tus escenas suman como máximo **3:20** del video, que en total dura 15 minutos o menos.

## Cómo grabar

1. Usa la **Grabadora de sonidos** de Windows o las notas de voz del celular, en un lugar callado y con el micrófono a un palmo de la boca.
2. Graba **un audio por escena** y deja un segundo de silencio al principio y al final.
3. Lee con calma, como si se lo explicaras a un compañero. No hace falta que sea palabra por palabra, pero **di las cifras exactas**: son las que salen en pantalla.
4. Cada audio debe durar **menos que el tope** de su escena. Si te pasas, quita alguna frase en vez de hablar más rápido.
5. Nombra los archivos así: `escena01_samuel.m4a`, `escena08_samuel.m4a`, `escena09_samuel.m4a`, y mándaselos a José.

Para ver la escena completa, con las teclas, está el guion general: `docs/guion_video.md`.

## Escena 1 · Presentación · tope 0:55

**Lo que se ve mientras hablas:** El simulador recién abierto, en el menú principal (Panel de Control).

**Tu texto:**

> Somos el Equipo 6 de Sistemas Operativos: Nadibeth Buiz, Paola Zambrano, Franco Luca Medina, José Oropeza y yo, Samuel Parra. Un sistema operativo tiene que decidir en cada instante qué proceso usa la CPU, y cada política de planificación da tiempos distintos. Hicimos un simulador en C++17 que ejecuta FCFS, SJF, Round Robin, Prioridades y, como extra, SRTF; dibuja el diagrama de Gantt, calcula las métricas de rendimiento y recomienda el mejor algoritmo. Este es el Panel de Control: arriba se ve el estado actual y abajo las seis opciones.

## Escena 8 · Round Robin · tope 1:15

**Lo que se ve mientras hablas:** Round Robin con el Conjunto 1, primero con quantum 2 y luego con quantum 4.

**Tu texto:**

> Round Robin le da a cada proceso un quantum de CPU y lo manda al final de la cola. Con quantum 2 en el Conjunto 1, la respuesta promedio es de solo 2 unidades, pero hay 12 cambios de contexto. Con quantum 4 bajan a 7 cambios, a cambio de una respuesta de 4,50. Esa es la decisión de diseño de Round Robin: un quantum chico responde rápido pero cambia mucho de proceso. Acordamos una convención: si un proceso llega justo cuando otro agota su quantum, entra primero a la cola el que llega. El quantum que se elige queda guardado como valor por defecto.

## Escena 9 · Prioridades y SRTF · tope 1:10

**Lo que se ve mientras hablas:** El Conjunto 2 con Prioridades con desalojo, luego sin desalojo y luego SRTF.

**Tu texto:**

> En Prioridades, el número menor es la prioridad más alta. Con desalojo, P2, de prioridad 1, le quita la CPU a P1 en el instante 2. En el instante 8 llega P5 con la misma prioridad que P1, y no lo desaloja: un empate nunca desaloja. La espera promedio es 4,80. Sin desalojo, P1 termina su ráfaga completa y la espera sube a 7,00. Y SRTF, la versión apropiativa de SJF que agregamos como extra, siempre ejecuta al proceso al que le queda menos: logra la menor espera de todas, 4,00.
