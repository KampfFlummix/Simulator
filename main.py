import os
import sys
import subprocess
import keyboard
from controller import VirtualXboxController
from input_handler import InputMapper

# Pfad zum mitgelieferten Installer (wird von PyInstaller entpackt)
def resource_path(relative_path):
    """Ermittelt den Pfad zur Datei, egal ob als Skript oder gefrorene EXE."""
    if getattr(sys, 'frozen', False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, relative_path)

INSTALLER_NAME = "ViGEmBus_Setup.exe"

def install_vigem_driver():
    """Führt den stillen Treiber-Installer mit Admin-Rechten aus."""
    installer_path = resource_path(INSTALLER_NAME)
    if not os.path.exists(installer_path):
        return False

    print("Starte Treiberinstallation (Admin-Rechte benötigt)...")
    try:
        # ShellExecute mit 'runas' erzwingt UAC-Dialog
        subprocess.run(
            [installer_path, "/S"],
            shell=True,
            capture_output=True,
            text=True,
            timeout=60
        )
        # Installation war erfolgreich, wenn der Dienst läuft (kurz warten)
        import time
        time.sleep(2)
        return VirtualXboxController.is_driver_installed()
    except Exception as e:
        print(f"Installation fehlgeschlagen: {e}")
        return False

def main():
    print("Keyboard to Virtual Xbox Controller Mapper")

    # Treiberprüfung mit automatischer Installation
    if not VirtualXboxController.is_driver_installed():
        print("ViGEmBus-Treiber nicht gefunden.")
        print("Der Treiber-Installer ist im Programm enthalten.")
        answer = input("Möchten Sie den Treiber jetzt installieren? (j/n): ").strip().lower()
        if answer in ('j', 'ja', 'y', 'yes'):
            if not install_vigem_driver():
                print("Automatische Installation fehlgeschlagen.")
                print("Bitte installieren Sie den Treiber manuell von https://github.com/nefarius/ViGEmBus/releases")
                input("Drücken Sie eine Taste zum Beenden...")
                sys.exit(1)
        else:
            print("Ohne Treiber kann das Tool nicht starten.")
            input("Drücken Sie eine Taste zum Beenden...")
            sys.exit(1)

    # Nochmal prüfen (nach evtl. Installation)
    try:
        controller = VirtualXboxController()
        print("Virtueller Xbox Controller erfolgreich erstellt.")
    except Exception as e:
        print(f"FEHLER: {e}")
        print("Der Treiber ist immer noch nicht nutzbar. Ein Neustart könnte helfen.")
        input("Drücken Sie eine Taste zum Beenden...")
        sys.exit(1)

    mapper = InputMapper(controller)
    try:
        mapper.start()
    except Exception as e:
        print(f"Fehler beim Starten des Input-Mappings: {e}")
        input("Drücken Sie eine Taste zum Beenden...")
        sys.exit(1)

    print("Mapping aktiv. Drücken Sie ESC zum Beenden.")
    try:
        keyboard.wait('esc')
    except KeyboardInterrupt:
        pass
    finally:
        print("Beende...")
        mapper.stop()
        controller.reset()
        print("Controller freigegeben.")

if __name__ == "__main__":
    main()