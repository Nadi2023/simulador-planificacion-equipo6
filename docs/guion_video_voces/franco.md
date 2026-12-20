# Guion de voz · Franco Luca Medina · Diseñador de la Consola

**Video de demostración del simulador · Equipo 6** · José graba la pantalla y hace el montaje.

Te tocan **2 escenas**: 12, 13. Entre todas tus escenas suman como máximo **1:50** del video, que en total dura 15 minutos o menos.

## Cómo grabar

1. Usa la **Grabadora de sonidos** de Windows o las notas de voz del celular, en un lugar callado y con el micrófono a un palmo de la boca.
2. Graba **un audio por escena** y deja un segundo de silencio al principio y al final.
3. Lee con calma, como si se lo explicaras a un compañero. No hace falta que sea palabra por palabra, pero **di las cifras exactas**: son las que salen en pantalla.
4. Cada audio debe durar **menos que el tope** de su escena. Si te pasas, quita alguna frase en vez de hablar más rápido.
5. Nombra los archivos así: `escena12_franco.m4a`, `escena13_franco.m4a`, y mándaselos a José.

Para ver la escena completa, con las teclas, está el guion general: `docs/guion_video.md`.

## Escena 12 · Entradas inválidas · tope 1:10

**Lo que se ve mientras hablas:** Una letra en el menú, un quantum 0 y «abc», un ID repetido y un archivo que no existe: todos rechazados con su mensaje.

**Tu texto:**

> Cuidamos que ningún dato mal escrito cierre el programa. Una letra en el menú se rechaza y se vuelve a preguntar. Un quantum de cero o con letras también se rechaza, con un mensaje que explica qué se espera. Si se agrega un proceso con un identificador que ya existe, el programa lo avisa y la lista no cambia. Y si la ruta de un archivo no existe, lo dice claramente. Toda la interfaz es de consola, en C++17 puro, sin bibliotecas externas: los colores, las tablas, el Gantt y las barras se dibujan con caracteres.

## Escena 13 · Exportar los resultados · tope 0:40

**Lo que se ve mientras hablas:** El mensaje «Guardado en resultados_conjunto2.txt» y luego el informe abierto en el Bloc de notas.

**Tu texto:**

> Los resultados de la última simulación o comparación se pueden exportar. Si el nombre termina en punto txt, como aquí, se guarda un informe para leer en el Bloc de notas, con la tabla y las métricas de cada algoritmo. Si termina en punto csv, se guarda una tabla para Excel, con una fila por cada proceso de cada algoritmo y un resumen por algoritmo.
