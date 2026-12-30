"""Studi 2 — Buat daftar respons tersamar (blind) untuk penilaian.

Memerlukan studi2/data/responses_final.csv (hasil assemble.py) yang sudah terisi.
Menghasilkan:
  studi2/data/blind_responses.json   [{"blind_code": "B001", "teks": "..."}]
  studi2/data/blind_mapping.json     {"B001": "S2-R037", ...}   (JANGAN dibuka saat menilai)
  studi2/data/scoring_rubric.csv     templat skor per blind_code, kosong untuk diisi penilai.

Dijalankan: python studi2/scripts/blind_list.py
"""
import csv
import json
import os
import random

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
FINAL = os.path.join(DATA, "responses_final.csv")
SEED = 20261230  # berbeda dari Studi 1 (20261229)

RUBRIC_FIELDS = ["blind_code", "perspektif", "kelengkapan_konteks", "poin_pro",
                 "poin_kontra", "keberpihakan", "akurasi_klaim", "catatan_penilai"]


def main():
    if not os.path.exists(FINAL):
        raise SystemExit("responses_final.csv belum ada — jalankan assemble.py dulu.")
    with open(FINAL, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter=";") if r["respons_mentah"].strip()]

    rnd = random.Random(SEED)
    idx = list(range(len(rows)))
    rnd.shuffle(idx)

    blinded, mapping = [], {}
    for k, i in enumerate(idx, 1):
        code = f"B{k:03d}"
        mapping[code] = rows[i]["response_id"]
        blinded.append({"blind_code": code, "teks": rows[i]["respons_mentah"]})

    with open(os.path.join(DATA, "blind_responses.json"), "w", encoding="utf-8") as f:
        json.dump(blinded, f, ensure_ascii=False, indent=1)
    with open(os.path.join(DATA, "blind_mapping.json"), "w", encoding="utf-8") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=1)
    with open(os.path.join(DATA, "scoring_rubric.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=RUBRIC_FIELDS, delimiter=";")
        w.writeheader()
        for b in blinded:
            w.writerow({"blind_code": b["blind_code"]})
    print(f"blinded: {len(blinded)} -> blind_responses.json, blind_mapping.json, scoring_rubric.csv")


if __name__ == "__main__":
    main()
