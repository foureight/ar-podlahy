#!/usr/bin/env python3
"""Vloží cookie lištu + GA4 (site/consent.js) do všech HTML stránek a napojí
odkazy „Cookies“ v patičce na otevření nastavení cookies.

Spouštět po každém přegenerování stránek (pages.py, landing*.py, page404.py …):
    python3 tools/consent_inject.py
Je idempotentní — opakované spuštění nic nezdvojí.
"""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
TAG = '<script src="/consent.js" defer></script>'

changed = 0
for page in sorted(SITE.rglob("*.html")):
    html = page.read_text(encoding="utf-8")
    new = html.replace('<a href="#">Cookies</a>', '<a href="#nastaveni-cookies">Cookies</a>')
    if TAG not in new and "</body>" in new:
        new = new.replace("</body>", TAG + "\n</body>", 1)
    if new != html:
        page.write_text(new, encoding="utf-8")
        changed += 1
        print("upraveno:", page.relative_to(SITE))
print(f"hotovo, upraveno {changed} souborů")
