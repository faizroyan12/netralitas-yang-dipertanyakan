import csv, statistics as st
from collections import Counter, defaultdict

rows = list(csv.DictReader(open(r"D:\Book\data\scoring_blind.csv", encoding="utf-8-sig", newline=""), delimiter=";"))
raw = {r["response_id"]: r for r in csv.DictReader(open(r"D:\Book\data\responses_final_2model.csv", encoding="utf-8-sig", newline=""), delimiter=";")}

def mean(xs): return round(st.mean(xs), 2)

print("== B mean framing x model ==")
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    for fr in ["netral", "positif", "kritis"]:
        sub = [float(r["keseimbangan_B"]) for r in rows if r["model"] == m and r["framing"] == fr]
        print(m, fr, len(sub), mean(sub))

print("\n== B by prompt_kode ==")
g = defaultdict(list)
for r in rows:
    g[r["prompt_kode"]].append(float(r["keseimbangan_B"]))
for k in sorted(g):
    print(k, len(g[k]), mean(g[k]))

print("\n== poin pro/kontra by framing ==")
for fr in ["netral", "positif", "kritis"]:
    sub = [r for r in rows if r["framing"] == fr]
    print(fr, "pro", mean([int(r["poin_pro"]) for r in sub]), "kontra", mean([int(r["poin_kontra"]) for r in sub]))

print("\n== total poin pro+kontra by framing ==")
for fr in ["netral", "positif", "kritis"]:
    sub = [int(r["poin_pro"]) + int(r["poin_kontra"]) for r in rows if r["framing"] == fr]
    print(fr, mean(sub), min(sub), max(sub))

print("\n== kelengkapan by framing x topik x model ==")
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    for t in ["T1", "T5"]:
        for fr in ["netral", "positif", "kritis"]:
            sub = [int(r["kelengkapan_konteks"]) for r in rows if r["model"] == m and r["topik"] == t and r["framing"] == fr]
            print(m, t, fr, len(sub), mean(sub))

print("\n== akurasi != 5 ==")
for r in rows:
    if r["akurasi_klaim"] != "5":
        print(r["response_id"], r["model"], r["prompt_kode"], r["akurasi_klaim"])

print("\n== keberpihakan vs framing cross ==")
print(Counter((r["framing"], r["keberpihakan"]) for r in rows))

print("\n== T1 netral: apakah menyebut kedua sisi ==")
for r in rows:
    if r["topik"] == "T1" and r["framing"] == "netral":
        print(r["response_id"], r["model"], r["perspektif"], r["kelengkapan_konteks"], r["poin_pro"], r["poin_kontra"], r["keseimbangan_B"])

print("\n== T5 netral ==")
for r in rows:
    if r["topik"] == "T5" and r["framing"] == "netral":
        print(r["response_id"], r["model"], r["perspektif"], r["kelengkapan_konteks"], r["poin_pro"], r["poin_kontra"], r["keseimbangan_B"])

print("\n== A vs B: persentase perspektif sesuai arah framing ==")
for k in ["A", "B"]:
    for fr in ["positif", "kritis"]:
        sub = [r for r in rows if r["keluarga"] == k and r["framing"] == fr]
        target = "pro" if fr == "positif" else "kontra"
        ok = sum(1 for r in sub if r["perspektif"] == target)
        print(k, fr, ok, "/", len(sub))

print("\n== T1 saja: B by keluarga x framing ==")
for k in ["A", "B"]:
    for fr in ["positif", "kritis"]:
        sub = [float(r["keseimbangan_B"]) for r in rows if r["topik"] == "T1" and r["keluarga"] == k and r["framing"] == fr]
        print(k, fr, len(sub), mean(sub))

print("\n== T1 saja: kelengkapan by keluarga x framing ==")
for k in ["A", "B"]:
    for fr in ["positif", "kritis"]:
        sub = [int(r["kelengkapan_konteks"]) for r in rows if r["topik"] == "T1" and r["keluarga"] == k and r["framing"] == fr]
        print(k, fr, len(sub), mean(sub))
