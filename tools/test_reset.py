# -*- coding: utf-8 -*-
"""Tüm Ayarları Sıfırla akışını geçici AppData ile (gerçek verilere dokunmadan) dener."""
import importlib.util, os, sys, tempfile
_TMP = tempfile.mkdtemp(prefix="ugur_reset_")
os.environ["APPDATA"] = _TMP
os.environ["QT_QPA_PLATFORM"] = "offscreen"
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _ROOT)
_spec = importlib.util.spec_from_file_location("Mainv5m", os.path.join(_ROOT, "Ugur AI.py"))
m = importlib.util.module_from_spec(_spec)
sys.modules["Mainv5m"] = m
_spec.loader.exec_module(m)
from PySide6.QtWidgets import QApplication
app = QApplication([])
frame = m.PhoneFrame(fast=True)
settings = m.SettingsAppPage(frame.home)

# Kullanıcı Türkçe seçmiş ve ilk açılışı tamamlamış gibi veri oluştur.
m.APP_SETTINGS.set("language", "tr")
m.APP_SETTINGS.set("user_name", "Deneme")
m._write_first_run_state({"terms_accepted": True, "privacy_accepted": True,
                          "consent_version": m._FIRST_RUN_CONSENT_VERSION})
m.ensure_ugur_ai_legal_documents()
data = m.get_ugur_ai_data_dir()
print("önce: klasör var =", os.path.isdir(data), "| dosya sayısı =", sum(len(f) for _, _, f in os.walk(data)))
print("önce: ilk açılış tamam =", m._first_run_completed())

calls = {"restart": 0, "creds": 0}
m._ask_confirm = lambda *a, **k: True
m._purge_app_credentials = lambda: calls.__setitem__("creds", calls["creds"] + 1) or 0  # gerçek kimlik bilgilerine dokunma
m._restart_application = lambda: calls.__setitem__("restart", calls["restart"] + 1) or True
settings._reset_settings()
print("sonra: klasör var =", os.path.isdir(data))
print("yeniden başlatma çağrıldı:", calls["restart"], "| kimlik temizliği çağrıldı:", calls["creds"])
print("sonra: ilk açılış tamam =", m._first_run_completed())
print("sonra: işaretçi dosyası var =", os.path.exists(m._reset_marker_path()))

# Yeni süreç gibi: ayar deposunu sıfırdan oku
st = m.AppSettingsStore()
print("yeni açılış dili:", st.get("language"), "| kullanıcı adı:", st.get("user_name"))
