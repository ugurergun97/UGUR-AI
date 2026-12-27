# -*- coding: utf-8 -*-
"""Ugur AI portable exe derleme betiği (PyInstaller onefile).

Kullanım:
    python build_portable.py

Çıktı: dist/UGUR_AI_Portable.exe
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = "UGUR_AI_Portable"
ICON = os.path.join(ROOT, "assets", "ugur_ai.ico")
ENTRY = os.path.join(ROOT, "Ugur AI.py")

HIDDEN = [
    "legal_docs",
    "PySide6.QtCore",
    "PySide6.QtGui",
    "PySide6.QtWidgets",
    "PySide6.QtMultimedia",
    "PySide6.QtMultimediaWidgets",
    "PySide6.QtPdf",
    "PySide6.QtSvg",
    "keyring.backends.Windows",
    "keyring.backends.fail",
    "PIL.Image",
    "PIL.ImageOps",
    "PIL.ImageEnhance",
    "PIL.ImageSequence",
    "PIL.ExifTags",
    "psutil",
    "requests",
]

EXCLUDES = [
    "tkinter",
    "unittest",
    "pydoc",
    "doctest",
    "test",
    "distutils",
    "setuptools",
    "pip",
    "matplotlib",
    "scipy",
    "pandas",
    "PySide6.QtWebEngineCore",
    "PySide6.QtWebEngineWidgets",
    "PySide6.QtQuick",
    "PySide6.QtQml",
]


def main():
    if not os.path.exists(ICON):
        raise SystemExit("İkon bulunamadı: %s (önce tools/make_icon.py)" % ICON)

    for folder in ("build", "dist"):
        path = os.path.join(ROOT, folder)
        if os.path.isdir(path):
            shutil.rmtree(path, ignore_errors=True)

    cmd = [
        sys.executable, "-m", "PyInstaller.utils.cliutils.makespec",
        "--onefile", "--windowed", "--noupx",
        "--name", NAME,
        "--icon", ICON,
        "--specpath", os.path.join(ROOT, "build"),
        "--add-data", ICON + ";assets",
        "--add-data", os.path.join(ROOT, "assets", "ugur_ai.png") + ";assets",
        "--add-data", os.path.join(ROOT, "README.md") + ";.",
        "--add-data", os.path.join(ROOT, "THIRD_PARTY_NOTICES") + ";.",
        "--add-data", os.path.join(ROOT, "ASSET_SOURCES.md") + ";.",
        "--add-data", os.path.join(ROOT, "LICENSE") + ";.",
        "--add-data", os.path.join(ROOT, "Licenses") + ";Licenses",
    ]
    for module in HIDDEN:
        cmd += ["--hidden-import", module]
    for module in EXCLUDES:
        cmd += ["--exclude-module", module]
    cmd.append(ENTRY)

    print("Spec dosyası oluşturuluyor...")
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        raise SystemExit("Spec üretilemedi (kod %d)" % result.returncode)

    # Qt Virtual Keyboard GPLv3/ticari lisanslıdır (LGPL değil); program
    # kullanmadığı için pakete girmesin.
    spec = os.path.join(ROOT, "build", NAME + ".spec")
    with open(spec, "r", encoding="utf-8") as fh:
        text = fh.read()
    marker = "pyz = PYZ("
    if marker not in text:
        raise SystemExit("Spec biçimi tanınmadı: PYZ satırı yok")
    filt = (
        "_vk = lambda e: 'virtualkeyboard' in (str(e[0]) + str(e[1])).lower()\n"
        "a.binaries = [e for e in a.binaries if not _vk(e)]\n"
        "a.datas = [e for e in a.datas if not _vk(e)]\n\n"
    )
    text = text.replace(marker, filt + marker, 1)
    with open(spec, "w", encoding="utf-8") as fh:
        fh.write(text)

    print("PyInstaller çalışıyor...")
    result = subprocess.run([
        sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean",
        "--distpath", os.path.join(ROOT, "dist"),
        "--workpath", os.path.join(ROOT, "build", "work"),
        spec,
    ], cwd=ROOT)
    if result.returncode != 0:
        raise SystemExit("Derleme başarısız (kod %d)" % result.returncode)

    exe = os.path.join(ROOT, "dist", NAME + ".exe")
    if not os.path.exists(exe):
        raise SystemExit("Exe üretilmedi: %s" % exe)
    print("hazır: %s (%.1f MB)" % (exe, os.path.getsize(exe) / (1024 * 1024)))


if __name__ == "__main__":
    main()
