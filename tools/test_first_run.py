# -*- coding: utf-8 -*-
"""İlk açılış ekranını görünmez (offscreen) Qt ile uçtan uca dener."""
import importlib.util
import os
import sys
import tempfile

_TMP = tempfile.mkdtemp(prefix="ugur_first_run_")
os.environ["APPDATA"] = _TMP
os.environ["QT_QPA_PLATFORM"] = "offscreen"

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _ROOT)

_spec = importlib.util.spec_from_file_location(
    "Mainv5m", os.path.join(_ROOT, "Ugur AI.py"))
m = importlib.util.module_from_spec(_spec)
sys.modules["Mainv5m"] = m
_spec.loader.exec_module(m)
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import QTimer

app = QApplication([])
host = QWidget()
host.resize(m.PHONE_W, m.PHONE_H - 10)
host.show()

overlay = m.FirstRunOverlay(host)
overlay.setGeometry(0, 0, m.PHONE_W, m.PHONE_H - 10)
overlay.show()
app.processEvents()

state = {"accepted": False}
overlay.accepted.connect(lambda: state.update(accepted=True))

# Bağımlılık kontrolü QTimer ile başlar; olay döngüsünü kısa süre çalıştır.
loop_end = [False]
QTimer.singleShot(1500, lambda: loop_end.__setitem__(0, True))
while not loop_end[0]:
    app.processEvents()

print("sayfa (0=hazırlık,1=şartlar,2=gizlilik):", overlay._stack.currentIndex())
print("bağımlılık tamam:", overlay._deps_ok)
print("birincil düğme etkin:", overlay._primary.isEnabled())

# Şartlar sayfasına geç ve onay kutusunu işaretle.
overlay._go_page(1)
print("sayfa 1 başlık:", overlay._title.text())
print("onay yokken düğme etkin:", overlay._primary.isEnabled())
overlay._terms_check.setChecked(True)
print("onay sonrası düğme etkin:", overlay._primary.isEnabled())
overlay._on_primary()
print("gizlilik sayfası:", overlay._stack.currentIndex())

overlay._privacy_check.setChecked(True)
overlay._on_primary()
print("profil sayfası:", overlay._stack.currentIndex())
overlay._name_edit.setText("Test Kişi")
overlay._user_edit.setText("TestKisi")
overlay._on_primary()
app.processEvents()
print("kayıtlı profil:", overlay._profile_values())

print("kabul sinyali:", state["accepted"])
print("onay dosyası var:", os.path.exists(m._first_run_state_path()))
print("ilk açılış tamamlandı:", m._first_run_completed())
print("durum:", m._read_first_run_state())

# İkinci açılışta ekran gösterilmemeli.
print("ikinci açılışta gösterilir mi:", not m._first_run_completed())
