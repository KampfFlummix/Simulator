@echo off
setlocal enabledelayedexpansion

echo ==============================================
echo  Baue KeyboardToXbox.exe (mit integriertem Treiber)
echo ==============================================

:: Prüfe, ob der ViGEmBus-Installer vorhanden ist
if not exist ViGEmBus_Setup.exe (
    echo FEHLER: ViGEmBus_Setup.exe wurde nicht gefunden!
    echo Bitte laden Sie die aktuelle Version von
    echo https://github.com/nefarius/ViGEmBus/releases
    echo herunter und benennen Sie die Datei in "ViGEmBus_Setup.exe" um.
    echo Legen Sie sie in diesen Ordner und starten Sie das Build-Skript erneut.
    pause
    exit /b 1
)

:: Virtuelle Umgebung und Abhängigkeiten
if not exist venv (
    echo Erstelle virtuelle Umgebung...
    python -m venv venv
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
    pip install pyinstaller
) else (
    call venv\Scripts\activate.bat
)

:: Build
pyinstaller --clean keyboard_to_xbox.spec
if errorlevel 1 (
    echo FEHLER beim Build.
    pause
    exit /b 1
)

echo.
echo ==============================================
echo  Fertig! Die EXE liegt unter:
echo  dist\KeyboardToXbox.exe
echo ==============================================
echo Diese EXE enthält den ViGEmBus-Installer und
echo installiert ihn bei Bedarf automatisch (Admin).
pause