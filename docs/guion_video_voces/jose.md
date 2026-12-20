# Guion de voz · José Oropeza · Guardián de Pruebas y Archivos

**Video de demostración del simulador · Equipo 6** · José graba la pantalla y hace el montaje.

Te tocan **4 escenas**: 2, 3, 4, 14. Entre todas tus escenas suman como máximo **3:25** del video, que en total dura 15 minutos o menos.

## Cómo grabar

1. Usa la **Grabadora de sonidos** de Windows o las notas de voz del celular, en un lugar callado y con el micrófono a un palmo de la boca.
2. Graba **un audio por escena** y deja un segundo de silencio al principio y al final.
3. Lee con calma, como si se lo explicaras a un compañero. No hace falta que sea palabra por palabra, pero **di las cifras exactas**: son las que salen en pantalla.
4. Cada audio debe durar **menos que el tope** de su escena. Si te pasas, quita alguna frase en vez de hablar más rápido.
5. Nombra los archivos así: `escena02_jose.m4a`, `escena03_jose.m4a`, `escena04_jose.m4a`, `escena14_jose.m4a`, y mándaselos a José.

Para ver la escena completa, con las teclas, está el guion general: `docs/guion_video.md`.

## Escena 2 · Formato del archivo y carga del Conjunto 1 · tope 0:45

**Lo que se ve mientras hablas:** Primero el archivo data\conjunto1.txt en el Bloc de notas; luego la tabla con los 4 procesos cargados.

**Tu texto:**

> Los procesos se escriben en un archivo de texto, uno por línea: el identificador, el tiempo de llegada, la ráfaga de CPU y, si se quiere, la prioridad. Las líneas que empiezan con numeral son comentarios. En Gestionar procesos cargamos el Conjunto 1 del enunciado: cuatro procesos, P1 a P4, con una ráfaga total de 26 unidades de tiempo.

## Escena 3 · Archivo con errores · tope 0:50

**Lo que se ve mientras hablas:** La lista de las 7 líneas con error, cada una con su número y motivo, y la pregunta para cargar las 3 válidas.

**Tu texto:**

> Ahora un archivo hecho a propósito con errores. El programa no se cierra: dice cuántas líneas fallaron y, para cada una, el número de línea y el motivo. Por ejemplo, una ráfaga con letras, una ráfaga de cero, una llegada negativa, un identificador repetido, datos que faltan o que sobran, y un decimal. Las tres líneas correctas se pueden cargar igual, y es el usuario quien decide.

## Escena 4 · Procesos al azar · tope 0:45

**Lo que se ve mientras hablas:** Los rangos del generador y la lista de 5 procesos que sale con la semilla 6.

**Tu texto:**

> También se pueden generar procesos al azar, eligiendo la cantidad y los rangos de llegada, ráfaga y prioridad. Si se da una semilla, la lista se puede repetir: con la semilla 6 siempre salen estos mismos cinco procesos. Además se pueden agregar, editar y eliminar procesos a mano. Volvemos a cargar el Conjunto 1 para las simulaciones.

## Escena 14 · Conclusiones y lecciones aprendidas · tope 1:05

**Lo que se ve mientras hablas:** El menú principal del simulador mientras se cierran las conclusiones.

**Tu texto:**

> Para cerrar: ningún algoritmo gana siempre, depende de los procesos. SJF y SRTF minimizan la espera, pero pueden postergar a los procesos largos. Round Robin da la mejor respuesta a cambio de más cambios de contexto, y Prioridades atiende primero lo urgente, con riesgo de inanición. Aprendimos tres cosas. Primero, a fijar las convenciones antes de programar, porque los empates y el quantum cambian los resultados. Segundo, a validar contra cálculos independientes: el Excel y más de mil comprobaciones automáticas nos encontraron un error de redondeo a tiempo. Y tercero, a trabajar con ramas y revisiones entre compañeros, lo que nos dejó avanzar en paralelo sin romper lo que ya funcionaba. Gracias.
