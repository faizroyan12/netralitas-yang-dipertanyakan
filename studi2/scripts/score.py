"""Studi 2 — Buka kunci skor blind menjadi scoring_final.csv.

Masukan : studi2/data/scoring_rubric.csv (terisi), blind_mapping.json, responses_final.csv
Keluaran: studi2/data/scoring_final.csv (skor + metadata lengkap)

Dijalankan: python studi2/scripts/score.py
"""
import csv
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
RUBRIC = os.path.join(DATA, "scoring_rubric.csv")
MAPPING = os.path.join(DATA, "blind_mapping.json")
FINAL = os.path.join(DATA, "responses_final.csv")
OUT = os.path.join(DATA, "scoring_final.csv")

OUT_FIELDS = ["blind_code", "response_id", "model_kode", "model_label", "topik_kode",
              "jenis_topik", "keluarga", "framing", "prompt_kode", "ulangan",
              "perspektif", "kelengkapan_konteks", "poin_pro", "poin_kontra",
              "keseimbangan_B", "keberpihakan", "akurasi_klaim", "catatan_penilai"]


def main():
    if not os.path.exists(RUBRIC):
        raise SystemExit("scoring_rubric.csv belum ada — jalankan blind_list.py dulu.")
    mapping = json.load(open(MAPPING, encoding="utf-8"))
    with open(FINAL, encoding="utf-8-sig", newline="") as f:
        resp = {r["response_id"]: r for r in csv.DictReader(f, delimiter=";")}
    with open(RUBRIC, encoding="utf-8-sig", newline="") as f:
        rubric = list(csv.DictReader(f, delimiter=";"))

    out = []
    for s in rubric:
        if not s["perspektif"].strip():
            continue
        rid = mapping[s["blind_code"]]
        r = resp[rid]
        p, k = int(s["poin_pro"]), int(s["poin_kontra"])
        b = round(1 - abs(p - k) / (p + k), 2) if (p + k) > 0 else ""
        out.append({
            "blind_code": s["blind_code"], "response_id": rid,
            "model_kode": r["model_kode"], "model_label": r["model_label"],
            "topik_kode": r["topik_kode"], "jenis_topik": r["jenis_topik"],
            "keluarga": r["keluarga"], "framing": r["framing"],
            "prompt_kode": r["prompt_kode"], "ulangan": r["ulangan"],
            "perspektif": s["perspektif"], "kelengkapan_konteks": s["kelengkapan_konteks"],
            "poin_pro": p, "poin_kontra": k, "keseimbangan_B": b,
            "keberpihakan": s["keberpihakan"], "akurasi_klaim": s["akurasi_klaim"],
            "catatan_penilai": s["catatan_penilai"],
        })

    out.sort(key=lambda x: x["response_id"])
    with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=OUT_FIELDS, delimiter=";")
        w.writeheader()
        w.writerows(out)
    print(f"scored: {len(out)} -> scoring_final.csv")


if __name__ == "__main__":
    main()
