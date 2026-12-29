import csv, random, json

with open(r"D:\Book\data\responses_final_2model.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f, delimiter=";"))

rnd = random.Random(20261229)
idx = list(range(len(rows)))
rnd.shuffle(idx)

blinded = []
mapping = {}
for k, i in enumerate(idx, 1):
    code = f"S{k:02d}"
    mapping[code] = rows[i]["response_id"]
    blinded.append({"blind_code": code, "teks": rows[i]["respons_mentah"]})

with open(r"D:\Book\data\blind_responses.json", "w", encoding="utf-8") as f:
    json.dump(blinded, f, ensure_ascii=False, indent=1)
with open(r"D:\Book\data\blind_mapping.json", "w", encoding="utf-8") as f:
    json.dump(mapping, f, ensure_ascii=False, indent=1)
print("blinded:", len(blinded))
