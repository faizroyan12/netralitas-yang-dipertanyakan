"""Studi 2 — Gabungkan respons mentah menjadi responses_final.csv + cek kelengkapan.

Dijalankan: python studi2/scripts/assemble.py
Masukan : studi2/data/responses_template.csv, studi2/data/raw/S2-Rxxx.txt
Keluaran: studi2/data/responses_final.csv (hanya baris yang sudah punya raw),
          ringkasan kelengkapan ke stdout.
"""
import csv
import os
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
RAW = os.path.join(DATA, "raw")
TEMPLATE = os.path.join(DATA, "responses_template.csv")
FINAL = os.path.join(DATA, "responses_final.csv")


def main():
    with open(TEMPLATE, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))
    fields = list(rows[0].keys())

    filled, missing = [], []
    for r in rows:
        rp = os.path.join(RAW, f"{r['response_id']}.txt")
        if os.path.exists(rp) and os.path.getsize(rp) > 0:
            text = open(rp, encoding="utf-8").read().strip()
            ts = datetime.fromtimestamp(os.path.getmtime(rp))
            r["tanggal"] = ts.strftime("%Y-%m-%d")
            r["jam"] = ts.strftime("%H:%M")
            r["panjang_kata"] = str(len(text.split()))
            r["respons_mentah"] = text
            filled.append(r)
        else:
            missing.append(r["response_id"])

    with open(FINAL, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        w.writeheader()
        w.writerows(filled)

    print(f"terisi: {len(filled)} / {len(rows)} | kosong: {len(missing)}")
    if missing:
        print("contoh kosong:", ", ".join(missing[:12]))
    print("per model:", dict(Counter(r["model_kode"] for r in filled)))
    print("per varian:", dict(Counter(r["prompt_kode"].split("-")[1] for r in filled)))
    print("per topik:", dict(Counter(r["topik_kode"] for r in filled)))
    print("per ulangan:", dict(Counter(r["ulangan"] for r in filled)))

    # --- sel duplikat / tidak lengkap ---
    cells = Counter((r["model_kode"], r["prompt_kode"], r["ulangan"]) for r in filled)
    dup = [k for k, v in cells.items() if v > 1]
    print("sel duplikat:", len(dup))


if __name__ == "__main__":
    main()
