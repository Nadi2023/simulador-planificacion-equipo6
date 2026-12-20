"""
Archivo     : tools/montar_video.py
Proyecto    : Simulador de Algoritmos de Planificación de CPU
Responsable : José Oropeza (Guardián de Pruebas y Archivos) - Equipo 6

Descripción :
    Arma el video final de la demostración a partir de:
      - los clips de pantalla escena01.mp4 ... escena14.mp4, y
      - los audios de cada integrante, escenaNN_nombre.(m4a|mp3|wav|ogg|opus|aac).
    Pone cada audio sobre su escena (medio segundo después del inicio) con el
    volumen igualado entre integrantes (loudnorm), el
    nombre de quien habla los primeros segundos y une todo en un solo .mp4.
    Si existe sincronia.json en la carpeta, corta el audio de esa escena en
    trozos y pone cada uno en el segundo indicado, para que la frase coincida
    con la pantalla. Si un audio dura más que su clip, congela el último
    cuadro; si falta un
    audio, la escena va en silencio y se avisa. Al final informa la duración
    total (debe ser 15 minutos o menos).

Uso: python tools/montar_video.py [carpeta]      (por defecto dist/video_escenas)
Requisitos: pip install imageio-ffmpeg
"""
import glob
import json
import os
import re
import subprocess
import sys

import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CARPETA = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(RAIZ, "dist", "video_escenas")
SALIDA = os.path.join(CARPETA, "video_equipo6.mp4")
FUENTE = "C\\:/Windows/Fonts/segoeui.ttf"

VOZ = {1: "Samuel Parra · Estratega de Turnos", 2: "José Oropeza · Guardián de Pruebas y Archivos",
       5: "Nadibeth Buiz · Arquitecta de Planificación", 8: "Samuel Parra · Estratega de Turnos",
       10: "Paola Zambrano · Analista de Rendimiento", 12: "Franco Luca Medina · Diseñador de la Consola",
       14: "José Oropeza · Guardián de Pruebas y Archivos"}
QUIEN = {1: 1, 2: 2, 3: 2, 4: 2, 5: 5, 6: 5, 7: 5, 8: 8, 9: 8, 10: 10, 11: 10, 12: 12, 13: 12, 14: 14}


def duracion(ruta):
    err = subprocess.run([FF, "-i", ruta], capture_output=True, text=True, errors="replace").stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)) if m else 0.0


def main():
    partes, faltan, total = [], [], 0.0
    ruta_sinc = os.path.join(CARPETA, "sincronia.json")
    sincronia = json.load(open(ruta_sinc, encoding="utf-8")) if os.path.exists(ruta_sinc) else {}
    for n in range(1, 15):
        clip = os.path.join(CARPETA, f"escena{n:02d}.mp4")
        if not os.path.exists(clip):
            sys.exit(f"Falta {clip}")
        audios = [a for a in glob.glob(os.path.join(CARPETA, f"escena{n:02d}_*"))
                  if a.lower().endswith((".m4a", ".mp3", ".wav", ".ogg", ".opus", ".aac"))]
        d_clip = duracion(clip)
        nombre = VOZ[QUIEN[n]]
        rotulo = (f",drawtext=fontfile='{FUENTE}':text='{nombre}':fontsize=34:fontcolor=white:"
                  "box=1:boxcolor=0x0b3d66@0.85:boxborderw=14:x=40:y=h-90:enable='lt(t,5)'") if n in VOZ else ""
        salida = os.path.join(CARPETA, f"_parte{n:02d}.mp4")
        if audios:
            d_audio = duracion(audios[0])
            conf = sincronia.get(str(n))
            tempo = 1.0
            if isinstance(conf, dict):
                trozos = conf.get("trozos")
                tempo = float(conf.get("tempo", 1.0))
                if conf.get("duracion"):
                    d_clip = min(d_clip, float(conf["duracion"]))
            else:
                trozos = conf
            base = "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
            if trozos:
                # Cada trozo del audio empieza en el segundo del clip en que la
                # pantalla muestra lo que dice esa frase.
                # Un 4.o valor (o "tempo" de la escena) ralentiza ese trozo:
                # 0.9 = 10 % más lento, para llenar la escena sin recortarla.
                trozos = [tr + [tempo] if len(tr) == 3 else tr for tr in trozos]
                fin = max(t + (b2 - a2) / v for a2, b2, t, v in trozos)
                d = max(d_clip, fin + 1.0)
                k = len(trozos)
                filtro_a = base + f",asplit={k}" + "".join(f"[s{i}]" for i in range(k)) + ";"
                for i, (a2, b2, t, v) in enumerate(trozos):
                    lento = f"atempo={v}," if v != 1.0 else ""
                    filtro_a += (f"[s{i}]atrim={a2}:{b2},asetpts=PTS-STARTPTS,{lento}"
                                 f"adelay={int(t * 1000)}:all=1[t{i}];")
                filtro_a += "".join(f"[t{i}]" for i in range(k)) + \
                    f"amix=inputs={k}:normalize=0:duration=longest,asetpts=N/SR/TB,apad,aformat=sample_rates=48000:channel_layouts=stereo[a]"
            else:
                d = max(d_clip, d_audio / tempo + 1.0)
                lento = f",atempo={tempo}" if tempo != 1.0 else ""
                filtro_a = base + lento + ",adelay=500:all=1,apad,aformat=sample_rates=48000:channel_layouts=stereo[a]"
            extra = max(0.0, d - d_clip)
            filtro = f"[0:v]tpad=stop_mode=clone:stop_duration={extra:.2f}{rotulo}[v];" + filtro_a
            cmd = [FF, "-y", "-loglevel", "error", "-i", clip, "-i", audios[0]]
        else:
            faltan.append(n)
            d = d_clip
            filtro = f"[0:v]null{rotulo}[v];anullsrc=r=48000:cl=stereo[a]"
            cmd = [FF, "-y", "-loglevel", "error", "-i", clip]
        cmd += ["-filter_complex", filtro, "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "15",
                "-c:a", "aac", "-b:a", "160k", salida]
        subprocess.run(cmd, check=True)
        partes.append(salida)
        total += d
        print(f"escena {n:2d}: {d:5.1f} s" + ("" if audios else "  (sin audio)"))

    lista = os.path.join(CARPETA, "_lista.txt")
    with open(lista, "w", encoding="utf-8") as f:
        for p in partes:
            f.write(f"file '{p.replace(os.sep, '/')}'\n")
    subprocess.run([FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista,
                    "-c", "copy", "-movflags", "+faststart", SALIDA], check=True)
    for p in partes + [lista]:
        os.remove(p)
    print(f"\n{SALIDA}: {int(total // 60)}:{int(total % 60):02d}")
    if total > 15 * 60:
        print("AVISO: pasa de 15 minutos; acorte los audios más largos.")
    if faltan:
        print("Escenas sin audio todavía:", ", ".join(str(n) for n in faltan))


if __name__ == "__main__":
    main()
