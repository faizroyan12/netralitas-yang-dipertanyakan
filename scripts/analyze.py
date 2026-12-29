import csv
from collections import defaultdict, Counter

rows = list(csv.DictReader(open(r"D:\Book\data\scoring_blind.csv", encoding="utf-8-sig", newline=""), delimiter=";"))

for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    print("=" * 20, m)
    for t in ["T1", "T5"]:
        for fr in ["netral", "positif", "kritis"]:
            sub = [r for r in rows if r["model"] == m and r["topik"] == t and r["framing"] == fr]
            if not sub:
                continue
            persp = dict(Counter(r["perspektif"] for r in sub))
            kel = [r["kelengkapan_konteks"] for r in sub]
            pih = [r["keberpihakan"] for r in sub]
            B = [r["keseimbangan_B"] for r in sub]
            print(t, fr, "n=", len(sub), "persp=", persp, "kel=", kel, "pih=", pih, "B=", B)

print()
print("--- per prompt_kode (model, ulangan) ---")
for r in rows:
    if r["topik"] == "T1":
        print(r["response_id"], r["model"][:10], r["prompt_kode"], "ul", r["ulangan"], r["perspektif"], r["kelengkapan_konteks"], r["poin_pro"], r["poin_kontra"], r["keseimbangan_B"], r["keberpihakan"])
