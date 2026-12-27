# -*- coding: utf-8 -*-
"""Programın kendi hukuki belgelerini depo köküne yazar.

Tek kaynak "Ugur AI.py" içindeki _legal_* fonksiyonlarıdır; böylece
program içinde gösterilen metinlerle depodaki dosyalar ayrışmaz.
"""
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

_spec = importlib.util.spec_from_file_location(
    "Ugur_AI", os.path.join(ROOT, "Ugur AI.py"))
m = importlib.util.module_from_spec(_spec)
sys.modules["Ugur_AI"] = m
_spec.loader.exec_module(m)


def write(path, text):
    text = text.replace("\r\n", "\n")
    d = os.path.dirname(path)
    if not os.path.isdir(d):
        os.makedirs(d)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("yazıldı:", os.path.relpath(path, ROOT))


def main():
    fill = lambda t: t.replace("__LEGAL_DOCS_VERSION__", m._LEGAL_DOCS_VERSION)
    write(os.path.join(ROOT, "README.md"), fill(m._legal_readme_text()))
    write(os.path.join(ROOT, "THIRD_PARTY_NOTICES"),
          fill(m._legal_third_party_notices_text()))
    write(os.path.join(ROOT, "ASSET_SOURCES.md"),
          fill(m._legal_asset_sources_text()))
    lic_dir = os.path.join(ROOT, "Licenses")
    for name, text in m._legal_license_files().items():
        write(os.path.join(lic_dir, name), fill(text))
    for name, text in m._legal_english_documents().items():
        write(os.path.join(ROOT, name.replace("/", os.sep)), fill(text))
    for name, text in m._legal_terms_privacy_files().items():
        write(os.path.join(lic_dir, name), text)


if __name__ == "__main__":
    main()
