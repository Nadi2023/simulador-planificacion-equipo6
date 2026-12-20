# Guion de voz · Paola Zambrano · Analista de Rendimiento

**Video de demostración del simulador · Equipo 6** · José graba la pantalla y hace el montaje.

Te tocan **2 escenas**: 10, 11. Entre todas tus escenas suman como máximo **2:30** del video, que en total dura 15 minutos o menos.

## Cómo grabar

1. Usa la **Grabadora de sonidos** de Windows o las notas de voz del celular, en un lugar callado y con el micrófono a un palmo de la boca.
2. Graba **un audio por escena** y deja un segundo de silencio al principio y al final.
3. Lee con calma, como si se lo explicaras a un compañero. No hace falta que sea palabra por palabra, pero **di las cifras exactas**: son las que salen en pantalla.
4. Cada audio debe durar **menos que el tope** de su escena. Si te pasas, quita alguna frase en vez de hablar más rápido.
5. Nombra los archivos así: `escena10_paola.m4a`, `escena11_paola.m4a`, y mándaselos a José.

Para ver la escena completa, con las teclas, está el guion general: `docs/guion_video.md`.

## Escena 10 · Comparación de las 8 variantes · tope 1:30

**Lo que se ve mientras hablas:** La comparación de las 8 variantes: tabla ordenada con estrella, gráficos de barras y la conclusión automática.

**Tu texto:**

> Comparar algoritmos ejecuta todos sobre la misma lista. Esta es la comparación completa: FCFS, SJF, Round Robin con quantum 2, 4 y 6, Prioridades con y sin desalojo, y SRTF. La tabla los ordena de mejor a peor y marca al ganador con una estrella. Abajo están los gráficos de barras de espera, retorno, respuesta y cambios de contexto. La conclusión automática elige SRTF, con 4,00 de espera. El criterio es la menor espera promedio, que es lo que el planificador realmente controla. Si hay empate, decide el menor retorno, luego la menor respuesta y luego los menos cambios de contexto. Si empatan en todo, el programa lo dice.

## Escena 11 · Los 4 obligatorios y la validación · tope 1:00

**Lo que se ve mientras hablas:** La comparación de los 4 algoritmos obligatorios, donde gana Prioridad (apropiativo) con 4,80.

**Tu texto:**

> Si comparamos solo los cuatro algoritmos obligatorios, gana Prioridades con desalojo, con 4,80, seguido de SJF con 6,60. Round Robin usa el quantum que quedó configurado, 4, y aquí tiene la mayor espera, 9,00. Las métricas son las del enunciado: retorno es fin menos llegada, espera es retorno menos ráfaga, respuesta es la primera vez en la CPU menos la llegada, y uso de CPU es tiempo ocupado entre tiempo total. Todos estos resultados los validamos contra una hoja de Excel: coinciden las 21 corridas y los 105 procesos.
