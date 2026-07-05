# -*- mode: python ; coding: utf-8 -*-

import os
import sys

# Pfad zum Installer (liegt im Projektordner)
installer_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ViGEmBus_Setup.exe')

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[(installer_file, '.')],   # <-- bindet den Installer als "ViGEmBus_Setup.exe" im Stammverzeichnis ein
    hiddenimports=['vgamepad', 'keyboard', 'keyboard._winkeyboard', 'keyboard._generic'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='KeyboardToXbox',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)