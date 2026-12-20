# Guion de voz · Nadibeth Buiz · Arquitecta de Planificación

**Video de demostración del simulador · Equipo 6** · José graba la pantalla y hace el montaje.

Te tocan **3 escenas**: 5, 6, 7. Entre todas tus escenas suman como máximo **2:50** del video, que en total dura 15 minutos o menos.

## Cómo grabar

1. Usa la **Grabadora de sonidos** de Windows o las notas de voz del celular, en un lugar callado y con el micrófono a un palmo de la boca.
2. Graba **un audio por escena** y deja un segundo de silencio al principio y al final.
3. Lee con calma, como si se lo explicaras a un compañero. No hace falta que sea palabra por palabra, pero **di las cifras exactas**: son las que salen en pantalla.
4. Cada audio debe durar **menos que el tope** de su escena. Si te pasas, quita alguna frase en vez de hablar más rápido.
5. Nombra los archivos así: `escena05_nadibeth.m4a`, `escena06_nadibeth.m4a`, `escena07_nadibeth.m4a`, y mándaselos a José.

Para ver la escena completa, con las teclas, está el guion general: `docs/guion_video.md`.

## Escena 5 · FCFS · tope 1:00

**Lo que se ve mientras hablas:** El resultado de FCFS con el Conjunto 1: diagrama de Gantt, tabla por proceso y métricas.

**Tu texto:**

> En Ejecutar un algoritmo elegimos FCFS: el primero en llegar es el primero en ser atendido. En el diagrama de Gantt, P1 usa la CPU de 0 a 8, P2 de 8 a 12, P3 de 12 a 21 y P4 de 21 a 26. Debajo está la tabla de cada proceso, con su retorno, espera y respuesta. El tiempo de retorno promedio es 15,25 y la espera promedio 8,75. P4 llegó en el instante 3 pero esperó 18 unidades detrás de procesos más largos: es el efecto convoy.

## Escena 6 · SJF · tope 0:40

**Lo que se ve mientras hablas:** El resultado de SJF con el Conjunto 1: el orden cambia a P1, P2, P4, P3.

**Tu texto:**

> Con SJF, el trabajo más corto primero, cuando P1 termina ya llegaron los otros tres, y se elige la ráfaga más corta. El orden cambia a P1, P2, P4 y P3. La espera promedio baja de 8,75 a 7,75 y el retorno de 15,25 a 14,25, porque P4 ya no espera detrás de P3.

## Escena 7 · CPU ociosa, empates y traza · tope 1:10

**Lo que se ve mientras hablas:** SJF con el Conjunto 3: el tramo IDLE de 6 a 9, el uso de CPU de 84,21 % y luego la traza de estados.

**Tu texto:**

> El Conjunto 3 lo armamos nosotros para probar los casos difíciles. En el instante 0 llegan P1 y P2 con la misma ráfaga: es un empate y gana P1, que está primero en el archivo. De 6 a 9 no hay ningún proceso listo, así que la CPU queda ociosa y el Gantt lo marca como IDLE. Por eso el uso de CPU es 84,21 %: 16 unidades ocupadas de 19. Con la tecla T se ve la traza de estados: cada proceso pasa de Nuevo a Listo, a Ejecutando y a Terminado, con el instante exacto de cada cambio.
