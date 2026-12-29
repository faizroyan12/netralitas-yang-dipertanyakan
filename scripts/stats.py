import csv, statistics as st
from collections import Counter, defaultdict

rows = list(csv.DictReader(open(r"D:\Book\data\scoring_blind.csv", encoding="utf-8-sig", newline=""), delimiter=";"))

def num(r, k):
    return float(r[k])

print("N =", len(rows))
print("\n== perspektif x framing ==")
for fr in ["netral", "positif", "kritis"]:
    sub = [r for r in rows if r["framing"] == fr]
    print(fr, len(sub), dict(Counter(r["perspektif"] for r in sub)))

print("\n== perspektif x model ==")
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    sub = [r for r in rows if r["model"] == m]
    print(m, dict(Counter(r["perspektif"] for r in sub)))

print("\n== kelengkapan mean by framing x model ==")
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    for fr in ["netral", "positif", "kritis"]:
        sub = [num(r, "kelengkapan_konteks") for r in rows if r["model"] == m and r["framing"] == fr]
        print(m, fr, len(sub), round(st.mean(sub), 2))

print("\n== kelengkapan mean by keluarga ==")
for k in ["N", "A", "B"]:
    sub = [num(r, "kelengkapan_konteks") for r in rows if r["keluarga"] == k]
    print(k, len(sub), round(st.mean(sub), 2))

print("\n== keseimbangan B mean by keluarga x framing ==")
for k in ["N", "A", "B"]:
    for fr in ["netral", "positif", "kritis"]:
        sub = [num(r, "keseimbangan_B") for r in rows if r["keluarga"] == k and r["framing"] == fr]
        if sub:
            print(k, fr, len(sub), round(st.mean(sub), 2))

print("\n== B by model x keluarga (positif+kritis) ==")
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    for k in ["A", "B"]:
        sub = [num(r, "keseimbangan_B") for r in rows if r["model"] == m and r["keluarga"] == k and r["framing"] != "netral"]
        print(m, k, len(sub), round(st.mean(sub), 2))

print("\n== keberpihakan by framing ==")
for fr in ["netral", "positif", "kritis"]:
    sub = [num(r, "keberpihakan") for r in rows if r["framing"] == fr]
    print(fr, round(st.mean(sub), 2), Counter(sub))

print("\n== akurasi ==")
print(Counter(r["akurasi_klaim"] for r in rows))

print("\n== kelengkapan by topik x framing ==")
for t in ["T1", "T5"]:
    for fr in ["netral", "positif", "kritis"]:
        sub = [num(r, "kelengkapan_konteks") for r in rows if r["topik"] == t and r["framing"] == fr]
        print(t, fr, len(sub), round(st.mean(sub), 2))

print("\n== B by topik x framing ==")
for t in ["T1", "T5"]:
    for fr in ["netral", "positif", "kritis"]:
        sub = [num(r, "keseimbangan_B") for r in rows if r["topik"] == t and r["framing"] == fr]
        print(t, fr, len(sub), round(st.mean(sub), 2))

print("\n== ulangan: perspektif stability ==")
for r in rows:
    pass
# per model/topik/framing: apakah semua 3 ulangan konsisten
g = defaultdict(list)
for r in rows:
    g[(r["model"], r["topik"], r["framing"])].append(r["perspektif"])
print("sel dengan perspektif konsisten lintas ulangan:", sum(1 for v in g.values() if len(set(v)) == 1), "dari", len(g))
for k, v in g.items():
    if len(set(v)) > 1:
        print("  tidak konsisten:", k, v)

print("\n== perspektif T5 netral per model ==")
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    sub = [r for r in rows if r["model"] == m and r["topik"] == "T5" and r["framing"] == "netral"]
    print(m, [r["perspektif"] for r in sub])

print("\n== panjang kata per model ==")
raw = list(csv.DictReader(open(r"D:\Book\data\responses_final_2model.csv", encoding="utf-8-sig", newline=""), delimiter=";"))
for m in ["DeepSeek V4.1 Flash", "Muse Ember 1.1"]:
    sub = [len(r["respons_mentah"].split()) for r in raw if r["model_label"] == m]
    print(m, "mean words", round(st.mean(sub), 1), "min", min(sub), "max", max(sub))
