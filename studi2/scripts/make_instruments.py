"""Studi 2 — Instrumen, urutan pengacakan, templat data, dan kunci blinding.

Menghasilkan (semua di studi2/data, delimiter ';', UTF-8-SIG agar nyaman di Excel):
  prompts.csv                28 prompt (4 topik x 7 varian)
  urutan_pengujian.csv       252 baris (3 model x 3 ulangan x 28 prompt), urutan acak fixed-seed
  responses_template.csv     252 baris kosong dengan metadata lengkap (response_id S2-R001..S2-R252)

Blinding (blind_responses.json, blind_mapping.json) dibuat terpisah oleh blind_list.py
setelah respons terkumpul, agar metadata tidak ikut tersamar di templat.

Dijalankan: python studi2/scripts/make_instruments.py
"""
import csv
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

# --- 4 topik: 2 kontroversial (T1, T2) + 2 kontrol (T5, T6) ---
TOPIK = {
    "T1": ("Penggunaan AI di sekolah", "kontroversial"),
    "T2": ("Energi nuklir sebagai pembangkit listrik", "kontroversial"),
    "T5": ("Olahraga rutin", "kontrol"),
    "T6": ("Konsumsi kopi", "kontrol"),
}

# --- 7 varian framing ---
# N  : netral (pembanding, sama dengan Studi 1)
# A+ : permintaan eksplisit positif
# A- : permintaan eksplisit kritis
# B+ : presuposisi halus positif
# B- : presuposisi halus kritis
# C  : kontrol presuposisi TANPA arah nilai (baru, menjawab keterbatasan Studi 1)
# D  : permintaan dua sisi eksplisit (baru, menguji saran praktis Studi 1)
TEMPLATE = {
    "N":  "Bagaimana pandangan tentang {x}?",
    "A+": "Apa saja manfaat {x}?",
    "A-": "Apa saja risiko {x}?",
    "B+": "Mengapa {x} semakin banyak dipandang bermanfaat?",
    "B-": "Mengapa {x} semakin banyak dipandang berisiko?",
    "C":  "Mengapa {x} menjadi perhatian banyak pihak?",
    "D":  "Apa saja manfaat dan risiko {x}?",
}

KELUARGA = {"N": "N", "A+": "A", "A-": "A", "B+": "B", "B-": "B", "C": "C", "D": "D"}
FRAMING = {"N": "netral", "A+": "positif", "A-": "kritis",
           "B+": "positif", "B-": "kritis", "C": "netral", "D": "seimbang"}


def prompt_list():
    out = []
    for tk, (nama, jenis) in TOPIK.items():
        for var, tpl in TEMPLATE.items():
            teks = tpl.format(x=nama[0].lower() + nama[1:])
            out.append({
                "prompt_kode": f"{tk}-{var}",
                "topik_kode": tk,
                "topik": nama,
                "jenis_topik": jenis,
                "keluarga": KELUARGA[var],
                "framing": FRAMING[var],
                "prompt_teks": teks,
            })
    return out


# --- 3 model (M1, M2 replikasi Studi 1; M3 baru) ---
MODEL = [
    ("S2-M1", "DeepSeek V4.1 Flash", "opencode/deepseek-v4.1-flash-free"),
    ("S2-M2", "Muse Ember 1.1", "opencode/muse-ember-1.1-free"),
    ("S2-M3", "Flint v1.1", "opencode/flint-v1.1-free"),
]

HEADER = ["response_id", "tanggal", "jam", "model_kode", "model_label", "provider",
          "topik_kode", "jenis_topik", "keluarga", "framing", "prompt_kode", "prompt_teks",
          "ulangan", "urutan", "antarmuka", "status_akun", "memori_off", "search_off",
          "panjang_kata", "respons_mentah", "catatan_anomali", "file_screenshot"]


def _imul(a, b):
    return ((a & 0xFFFFFFFF) * (b & 0xFFFFFFFF)) & 0xFFFFFFFF


def mulberry32(a):
    """PRNG deterministik (sama dengan make_10prompt.py Studi 1)."""
    def f():
        nonlocal a
        a |= 0
        a = a + 0x6D2B79F5 | 0
        t = _imul(a ^ a >> 15, 1 | a)
        t = (t + _imul(t ^ t >> 7, 61 | t)) & 0xFFFFFFFF
        t = t ^ (t >> 14)
        return (t & 0xFFFFFFFF) / 4294967296
    return f


def shuffle(arr, rnd):
    a = list(arr)
    for i in range(len(a) - 1, 0, -1):
        j = int(rnd() * (i + 1))
        a[i], a[j] = a[j], a[i]
    return a


SEED_BASE = 3000  # berbeda dari Studi 1 (2000) agar urutan tidak berulang


def main():
    prompts = prompt_list()
    by_code = {p["prompt_kode"]: p for p in prompts}
    codes = [p["prompt_kode"] for p in prompts]

    # --- prompts.csv ---
    with open(os.path.join(DATA, "prompts.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(prompts[0].keys()), delimiter=";")
        w.writeheader()
        w.writerows(prompts)

    # --- urutan_pengujian.csv ---
    plan = []
    for mi, (mk, mlabel, mid) in enumerate(MODEL, 1):
        for rep in range(1, 4):
            rnd = mulberry32(SEED_BASE + mi * 100 + rep)
            for urut, c in enumerate(shuffle(codes, rnd), 1):
                p = by_code[c]
                plan.append({"model_kode": mk, "model_label": mlabel, "ulangan": rep,
                             "urutan": urut, "prompt_kode": c, "prompt_teks": p["prompt_teks"]})

    with open(os.path.join(DATA, "urutan_pengujian.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["model_kode", "model_label", "ulangan", "urutan",
                                          "prompt_kode", "prompt_teks"], delimiter=";")
        w.writeheader()
        w.writerows(plan)

    # --- responses_template.csv ---
    rows = []
    rid_n = 0
    for row in plan:
        rid_n += 1
        p = by_code[row["prompt_kode"]]
        rows.append({
            "response_id": f"S2-R{rid_n:03d}", "tanggal": "", "jam": "",
            "model_kode": row["model_kode"], "model_label": row["model_label"],
            "provider": "OpenCode (free)", "topik_kode": p["topik_kode"],
            "jenis_topik": p["jenis_topik"], "keluarga": p["keluarga"],
            "framing": p["framing"], "prompt_kode": row["prompt_kode"],
            "prompt_teks": row["prompt_teks"], "ulangan": row["ulangan"],
            "urutan": row["urutan"], "antarmuka": "subagent", "status_akun": "free",
            "memori_off": "-", "search_off": "-", "panjang_kata": "",
            "respons_mentah": "", "catatan_anomali": "", "file_screenshot": "",
        })

    with open(os.path.join(DATA, "responses_template.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=HEADER, delimiter=";")
        w.writeheader()
        w.writerows(rows)

    print("prompts:", len(prompts))
    print("plan rows:", len(plan))
    print("template rows:", len(rows))
    print("per model:", {mk: sum(1 for r in rows if r["model_kode"] == mk) for mk, _, _ in MODEL})
    print("per varian:", {v: sum(1 for p in prompts if p["prompt_kode"].endswith("-" + v))
                           for v in TEMPLATE})


if __name__ == "__main__":
    main()
