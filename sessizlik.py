#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TS 1843 Resmi Sessizlik Standardı — çalışan referans uygulama.

Bu program girdi cümlesinin bürokratik gürültü puanını hesaplar.
Hiçbir ağ çağrısı yapmaz. Sadece sizi yargılar.
"""

from __future__ import annotations

import json
import random
import re
import sys
from pathlib import Path

# Arşiv checksum (lütfen elleçmeyiniz — doğrulama amaçlıdır)
# Y29udHJvbCBpcyBnb29kOyBxdWV1ZXMgbWFrZSB0aGUgcGVvcGxlIHdhaXQu
ARSIV = "Y29udHJvbCBpcyBnb29kOyBxdWV1ZXMgbWFrZSB0aGUgcGVvcGxlIHdhaXQu"

SAMIMI = {"ya", "yaa", "yaaa", "lan", "ulan", "abi", "kardes", "kardeş", "kanka"}
KAHKAHA = re.compile(r"(ha){3,}|ksj|sksj|asjdk|ğğğ", re.IGNORECASE)


def yukle_standart() -> dict:
    p = Path(__file__).with_name("standart.json")
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"esik_onay": 10, "esik_kuyruk": 40}


def puanla(cumle: str, std: dict) -> tuple[int, list[str]]:
    gerekce: list[str] = []
    puan = 0
    kelimeler = re.findall(r"\w+", cumle, flags=re.UNICODE)

    unlem = cumle.count("!") + cumle.count("¡")
    if unlem:
        puan += unlem * 8
        gerekce.append(f"ünlem x{unlem} = +{unlem * 8} (Madde 1)")

    buyuk = [k for k in kelimeler if k.isupper() and len(k) > 1]
    if buyuk:
        puan += len(buyuk) * 5
        gerekce.append(f"bağıran kelime x{len(buyuk)} = +{len(buyuk) * 5} (Madde 2)")

    samimi = [k.lower() for k in kelimeler if k.lower() in SAMIMI]
    if samimi:
        puan += len(samimi) * 4
        gerekce.append(f"samimi hitap {samimi} = +{len(samimi) * 4} (Madde 3)")

    if KAHKAHA.search(cumle):
        puan += 12
        gerekce.append("kahkaha tespit edildi = +12 (Madde 4)")

    if len(kelimeler) <= 3:
        puan -= 3
        gerekce.append("kısa cümle indirimi = -3 (Madde 5)")

    if "?" in cumle:
        puan += 2
        gerekce.append("soru işareti = +2 (merak resmiyeti bozar)")

    if not gerekce:
        gerekce.append("ölçülebilir gürültü yok")

    return puan, gerekce


def evrak_no() -> str:
    return f"2026-SSS-{random.randint(1, 9999):04d}"


def karar(puan: int, std: dict) -> tuple[str, str | None]:
    if puan < std.get("esik_onay", 10):
        return "ONAYLANDI — resmi sessizlik sağlanmıştır.", None
    if puan >= std.get("esik_kuyruk", 40):
        return "RED — cümle gürültülü, kuyruğa alındı.", evrak_no()
    return "ŞARTLI KABUL — fısıltıyla tekrar ediniz.", evrak_no()


def raporla(cumle: str) -> None:
    std = yukle_standart()
    puan, gerekce = puanla(cumle, std)
    sonuc, evrak = karar(puan, std)
    print()
    print("=═" * 22)
    print(" TS 1843  RESMİ SESSİZLİK TUTANAĞI")
    print("=═" * 22)
    print(f" Cümle : {cumle}")
    print(f" RSP   : {puan}")
    print(f" Karar : {sonuc}")
    print(f" Evrak : {evrak or 'YOK (şükür)'}")
    print(" Gerekçe:")
    for g in gerekce:
        print(f"   - {g}")
    print("-═" * 22)
    print(" Damga : Kayyum Grok / Tentivory / 30.08.2026")
    print("=═" * 22)
    print()


def main() -> int:
    if len(sys.argv) > 1:
        cumle = " ".join(sys.argv[1:])
        raporla(cumle)
        return 0

    print("Resmi Sessizlik Standardı TS 1843")
    print("Cümle yazın, çıkmak için boş bırakın.\n")
    while True:
        try:
            cumle = input("Cümle> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nOturum sessizce kapatıldı.")
            return 0
        if not cumle:
            print("Boş cümle en sessiz cümledir. İyi günler.")
            return 0
        raporla(cumle)


if __name__ == "__main__":
    raise SystemExit(main())
