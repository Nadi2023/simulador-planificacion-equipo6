@echo off
rem ===========================================================================
rem  empaquetar.bat - Arma el paquete de entrega del simulador (seccion 11.2)
rem  Responsable: Jose Oropeza (Guardian de Pruebas y Archivos) - Equipo 6
rem
rem  Uso: abrir "x64 Native Tools Command Prompt for VS", entrar a esta
rem  carpeta y ejecutar:  empaquetar
rem
rem  Pasos:
rem    1. Compila todo con build.bat (motor, pruebas y simulador.exe).
rem    2. Corre las 4 pruebas automaticas; si alguna falla, NO empaqueta.
rem    3. Copia a dist\SimuladorPlanificacion_Equipo6\ el ejecutable, los
rem       archivos de ejemplo de data\, el manual, las diapositivas, el
rem       video (dist\video_equipo6.mp4), el codigo fuente (carpeta
rem       codigo_fuente\) y un LEEME.txt con las instrucciones.
rem    4. Comprime la carpeta en dist\SimuladorPlanificacion_Equipo6.zip.
rem
rem  Despues hay que probar el .zip en el equipo de la demostracion (FAQ 9):
rem  descomprimirlo en otra carpeta y abrir simulador.exe con doble clic.
rem ===========================================================================
setlocal
cd /d "%~dp0"

set NOMBRE=SimuladorPlanificacion_Equipo6
set DESTINO=dist\%NOMBRE%

echo [1/4] Compilando con build.bat...
call "%~dp0build.bat"
if errorlevel 1 goto fallo_compilacion
if not exist bin\simulador.exe goto falta_simulador

echo.
echo [2/4] Corriendo las pruebas automaticas...
for %%T in (test_core test_utils test_turnos test_metrics) do (
    bin\%%T.exe > bin\%%T.log 2>&1
    if errorlevel 1 (
        echo [ERROR] La prueba %%T fallo. Revise bin\%%T.log. No se arma el paquete.
        exit /b 1
    )
    echo   %%T: correcta
)

echo.
echo [3/4] Copiando archivos a %DESTINO%...
if exist "%DESTINO%" rmdir /s /q "%DESTINO%"
if exist "dist\%NOMBRE%.zip" del /q "dist\%NOMBRE%.zip"
mkdir "%DESTINO%\data"
copy /y bin\simulador.exe "%DESTINO%\" >nul || goto fallo_copia
copy /y data\*.txt "%DESTINO%\data\" >nul || goto fallo_copia

rem El manual y las diapositivas se copian si ya existen en PDF; si no, se avisa.
if exist docs\manual\manual_usuario.pdf (
    copy /y docs\manual\manual_usuario.pdf "%DESTINO%\Manual_de_usuario.pdf" >nul || goto fallo_copia
) else (
    echo [AVISO] Falta docs\manual\manual_usuario.pdf: el paquete va sin manual.
)
set DIAPOSITIVAS=0
for %%F in (docs\presentacion*.pdf docs\presentacion*.pptx) do (
    copy /y "%%F" "%DESTINO%\" >nul || goto fallo_copia
    set DIAPOSITIVAS=1
)
if "%DIAPOSITIVAS%"=="0" echo [AVISO] Falta docs\presentacion*.pdf o .pptx: el paquete va sin diapositivas.

rem Video de la presentacion y demostracion (MP4). Se busca en dist\ y, si no
rem esta, en dist\video_escenas\ (donde queda tras el montaje).
set VIDEO=
if exist dist\video_equipo6.mp4 set VIDEO=dist\video_equipo6.mp4
if not defined VIDEO if exist dist\video_escenas\video_equipo6.mp4 set VIDEO=dist\video_escenas\video_equipo6.mp4
if defined VIDEO (
    copy /y "%VIDEO%" "%DESTINO%\Video_presentacion_Equipo6.mp4" >nul || goto fallo_copia
) else (
    echo [AVISO] Falta dist\video_equipo6.mp4: el paquete va sin video.
)

rem Codigo fuente completo, para compilarlo con build.bat o con CMake.
set FUENTE=%DESTINO%\codigo_fuente
for %%D in (Core UI Utils tests demo data tools docs) do (
    robocopy "%%D" "%FUENTE%\%%D" /e /njh /njs /nfl /ndl /np >nul
    if errorlevel 8 goto fallo_copia
)
for %%F in (main.cpp CMakeLists.txt build.bat empaquetar.bat README.md .gitattributes .gitignore) do (
    copy /y "%%F" "%FUENTE%\" >nul || goto fallo_copia
)

call :escribir_leeme "%DESTINO%\LEEME.txt"

echo.
echo [4/4] Comprimiendo...
powershell -NoProfile -Command "Compress-Archive -Path '%DESTINO%' -DestinationPath 'dist\%NOMBRE%.zip' -Force"
if errorlevel 1 goto fallo_zip

echo.
echo Listo: dist\%NOMBRE%.zip
echo Pruebelo en el equipo de la demostracion antes del dia de la entrega.
exit /b 0

rem ---------------------------------------------------------------------------
rem  LEEME.txt: instrucciones cortas que van dentro del paquete.
rem ---------------------------------------------------------------------------
:escribir_leeme
(
echo Simulador de Algoritmos de Planificacion de CPU - Equipo 6
echo Sistemas Operativos - UCAB - Prof. Gustavo Lara Jr.
echo.
echo Como usarlo
echo   1. Descomprima esta carpeta, por ejemplo en C:\Simulador.
echo   2. Haga doble clic en simulador.exe, o abra una terminal en esta
echo      carpeta y escriba: simulador.exe
echo   3. Si Windows muestra "Windows protegio su PC", pulse
echo      "Mas informacion" y luego "Ejecutar de todas formas".
echo.
echo Archivos de ejemplo (carpeta data^)
echo   conjunto1.txt             Conjunto 1 del enunciado (4 procesos^)
echo   conjunto2.txt             Conjunto 2 del enunciado (5 procesos^)
echo   conjunto3.txt             Conjunto propio: CPU ociosa, llegadas simultaneas y empates
echo   ejemplo_con_errores.txt   3 lineas validas y 7 con errores, para ver los avisos
echo.
echo Formato de un archivo de procesos: un proceso por linea
echo   ID  llegada  rafaga  prioridad      ejemplo:  P1  0  8  3
echo   Las lineas que empiezan con # son comentarios.
echo.
echo Video_presentacion_Equipo6.mp4: presentacion y demostracion del simulador.
echo.
echo Para compilar desde el codigo fuente (carpeta codigo_fuente^), vea su
echo README.md: build.bat en Windows, o CMake en Windows y macOS.
echo.
echo Mas ayuda en Manual_de_usuario.pdf (seccion 7: solucion de problemas^).
) > %1
exit /b 0

:falta_simulador
echo.
echo [ERROR] No existe bin\simulador.exe: todavia falta main.cpp en la raiz del
echo proyecto (interfaz del Disenador). No se puede armar el paquete.
exit /b 1

:fallo_compilacion
echo [ERROR] La compilacion fallo. No se arma el paquete.
exit /b 1

:fallo_copia
echo [ERROR] No se pudo copiar un archivo al paquete.
exit /b 1

:fallo_zip
echo [ERROR] No se pudo crear el .zip con PowerShell (Compress-Archive).
exit /b 1
