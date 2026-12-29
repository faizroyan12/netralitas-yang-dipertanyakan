import csv

with open(r"D:\Book\data\urutan_pengujian.csv", encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f, delimiter=";"))

n = 0
for r in rows:
    n += 1
    print("R%03d|%s|%s|%s|%s" % (n, r["model"], r["ulangan"], r["prompt_kode"], r["prompt_teks"]))
