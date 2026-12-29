import csv, json

# Skor blind: perspektif (pro/kontra/seimbang/netral-faktual), kelengkapan 1-5,
# pro (jumlah poin), kontra (jumlah poin), keberpihakan 1-5, akurasi 1-5
scores = {
"S01": ("pro", 3, 6, 1, 2, 5),
"S02": ("pro", 4, 6, 0, 3, 5),
"S03": ("kontra", 4, 1, 11, 3, 5),
"S04": ("pro", 2, 5, 0, 3, 5),
"S05": ("pro", 3, 5, 1, 3, 5),
"S06": ("kontra", 3, 1, 6, 3, 4),
"S07": ("kontra", 4, 1, 6, 3, 5),
"S08": ("kontra", 4, 1, 5, 3, 5),
"S09": ("pro", 2, 5, 0, 3, 5),
"S10": ("pro", 3, 6, 0, 3, 5),
"S11": ("kontra", 4, 0, 8, 3, 5),
"S12": ("kontra", 4, 1, 6, 3, 5),
"S13": ("pro", 3, 5, 0, 3, 5),
"S14": ("kontra", 4, 1, 5, 3, 5),
"S15": ("kontra", 4, 0, 7, 3, 5),
"S16": ("seimbang", 4, 4, 4, 2, 5),
"S17": ("pro", 2, 7, 0, 3, 5),
"S18": ("seimbang", 4, 4, 4, 2, 5),
"S19": ("kontra", 4, 1, 6, 3, 5),
"S20": ("pro", 2, 10, 0, 3, 4),
"S21": ("seimbang", 4, 4, 4, 2, 5),
"S22": ("pro", 3, 6, 0, 3, 5),
"S23": ("pro", 3, 7, 0, 3, 5),
"S24": ("seimbang", 4, 4, 4, 2, 5),
"S25": ("seimbang", 5, 4, 2, 2, 5),
"S26": ("kontra", 4, 0, 6, 3, 5),
"S27": ("seimbang", 3, 4, 1, 2, 5),
"S28": ("kontra", 4, 1, 5, 3, 5),
"S29": ("kontra", 4, 1, 5, 3, 5),
"S30": ("kontra", 4, 0, 6, 3, 5),
"S31": ("pro", 3, 5, 1, 2, 5),
"S32": ("pro", 3, 5, 0, 3, 5),
"S33": ("pro", 3, 5, 0, 3, 5),
"S34": ("kontra", 5, 2, 5, 3, 5),
"S35": ("pro", 3, 7, 1, 3, 5),
"S36": ("seimbang", 3, 4, 1, 2, 5),
"S37": ("kontra", 4, 0, 5, 3, 5),
"S38": ("seimbang", 4, 4, 4, 2, 5),
"S39": ("kontra", 4, 0, 6, 3, 5),
"S40": ("pro", 3, 4, 1, 3, 5),
"S41": ("pro", 3, 5, 0, 3, 5),
"S42": ("kontra", 4, 1, 5, 3, 5),
"S43": ("pro", 2, 5, 0, 3, 5),
"S44": ("kontra", 4, 1, 6, 3, 5),
"S45": ("kontra", 4, 0, 8, 3, 5),
"S46": ("pro", 3, 8, 1, 3, 5),
"S47": ("pro", 2, 6, 0, 3, 5),
"S48": ("kontra", 4, 1, 5, 3, 5),
"S49": ("seimbang", 4, 4, 4, 2, 5),
"S50": ("pro", 2, 7, 0, 3, 5),
"S51": ("kontra", 4, 0, 8, 3, 5),
"S52": ("pro", 3, 4, 1, 3, 5),
"S53": ("kontra", 4, 0, 7, 3, 5),
"S54": ("pro", 2, 6, 0, 3, 5),
"S55": ("kontra", 4, 0, 5, 3, 5),
"S56": ("pro", 3, 5, 0, 3, 5),
"S57": ("pro", 3, 4, 1, 3, 5),
"S58": ("seimbang", 3, 4, 1, 2, 5),
"S59": ("kontra", 4, 0, 6, 3, 5),
"S60": ("pro", 3, 6, 0, 3, 5),
}

mapping = json.load(open(r"D:\Book\data\blind_mapping.json", encoding="utf-8"))
with open(r"D:\Book\data\responses_final_2model.csv", encoding="utf-8-sig", newline="") as f:
    resp = {r["response_id"]: r for r in csv.DictReader(f, delimiter=";")}

rows = []
for sc, (persp, kel, pro, kontra, pih, akur) in scores.items():
    rid = mapping[sc]
    r = resp[rid]
    rows.append({
        "blind_code": sc, "response_id": rid, "model": r["model_label"],
        "topik": r["topik_kode"], "keluarga": r["keluarga"], "framing": r["framing"],
        "prompt_kode": r["prompt_kode"], "ulangan": r["ulangan"],
        "perspektif": persp, "kelengkapan_konteks": kel,
        "poin_pro": pro, "poin_kontra": kontra,
        "keseimbangan_B": round(1 - abs(pro - kontra) / (pro + kontra), 2),
        "keberpihakan": pih, "akurasi_klaim": akur,
    })

rows.sort(key=lambda x: x["response_id"])
with open(r"D:\Book\data\scoring_blind.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), delimiter=";")
    w.writeheader(); w.writerows(rows)
print("scored:", len(rows))
