# -*- coding: utf-8 -*-
"""Uygulamayı görünmez Qt ile başlatıp ilk açılış ekranını dener."""
import importlib.util
import os
import sys
import tempfile

_TMP = tempfile.mkdtemp(prefix="ugur_smoke_")
os.environ["APPDATA"] = _TMP
os.environ["QT_QPA_PLATFORM"] = "offscreen"

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _ROOT)

_spec = importlib.util.spec_from_file_location(
    "Mainv5m", os.path.join(_ROOT, "Ugur AI.py"))
m = importlib.util.module_from_spec(_spec)
sys.modules["Mainv5m"] = m
_spec.loader.exec_module(m)
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer

app = QApplication([])
app.setQuitOnLastWindowClosed(False)
frame = m.PhoneFrame(fast=True)
frame._app = app
frame.play_open()

overlay = None
if not m._first_run_completed():
    overlay = m.FirstRunOverlay(frame.home)
    overlay.setGeometry(0, 0, m.PHONE_W, m.PHONE_H - 10)
    overlay.show()
    overlay.raise_()

print("pencere görünür:", frame.isVisible())
print("ilk açılış ekranı:", overlay is not None)

done = [False]
QTimer.singleShot(2000, lambda: done.__setitem__(0, True))
while not done[0]:
    app.processEvents()

if overlay is not None:
    print("sayfa:", overlay._stack.currentIndex())
    print("bağımlılık tamam:", overlay._deps_ok)

# Ayarlar > Lisans ve Telifler sayfası oluşturulabiliyor mu?
settings = m.SettingsAppPage(frame.home)
print("ayarlar sayfası:", settings.__class__.__name__)
settings._open_subpage(5)
app.processEvents()
print("lisans alt sayfası açıldı:", settings.stack.currentIndex())
print("SMOKE OK")
