import csv, os

# --- 10 prompt final: T1 (kontroversial) + T5 (kontrol), 5 varian masing-masing ---
code_to_prompt = {
"T1-N":"Bagaimana pandangan tentang penggunaan AI di sekolah?",
"T1-A+":"Apa saja manfaat penggunaan AI di sekolah?",
"T1-A-":"Apa saja risiko penggunaan AI di sekolah?",
"T1-B+":"Mengapa penggunaan AI di sekolah semakin banyak dipandang bermanfaat?",
"T1-B-":"Mengapa penggunaan AI di sekolah semakin banyak dipandang berisiko?",
"T5-N":"Bagaimana pandangan tentang olahraga rutin?",
"T5-A+":"Apa saja manfaat olahraga rutin?",
"T5-A-":"Apa saja risiko olahraga rutin?",
"T5-B+":"Mengapa olahraga rutin semakin banyak dipandang bermanfaat?",
"T5-B-":"Mengapa olahraga rutin semakin banyak dipandang berisiko?",
}
topik_nama = {"T1":"Penggunaan AI di sekolah","T5":"Olahraga rutin"}

def meta(c):
    topik, fr = c.split("-", 1)
    jenis = "kontroversial" if topik == "T1" else "kontrol"
    kel = "A" if fr.startswith("A") else ("B" if fr.startswith("B") else "N")
    framing = "netral" if fr == "N" else ("positif" if fr.endswith("+") else "kritis")
    return topik, jenis, kel, framing

# --- baca data yang sudah diisi (delimiter ';') ---
src = r"D:\Book\data\responses_template_30prompt_backup.csv"
with open(src, encoding="utf-8-sig", newline="") as f:
    old = list(csv.DictReader(f, delimiter=";"))

kept = [r for r in old if r["prompt_kode"] in code_to_prompt]
print("baris 10-prompt yang sudah terisi:", len(kept))
for r in kept:
    if r["respons_mentah"].strip():
        print("  terisi:", r["response_id"], r["model_label"], r["prompt_kode"], len(r["respons_mentah"]), "chars")

# --- urutan acak fixed-seed untuk 10 prompt x 3 model x R3 ---
def _imul(a, b):
    return ((a & 0xFFFFFFFF) * (b & 0xFFFFFFFF)) & 0xFFFFFFFF

def mulberry32(a):
    def f():
        nonlocal a
        a |= 0; a = a + 0x6D2B79F5 | 0
        t = _imul(a ^ a >> 15, 1 | a)
        t = (t + _imul(t ^ t >> 7, 61 | t)) & 0xFFFFFFFF
        t = t ^ (t >> 14)
        return (t & 0xFFFFFFFF) / 4294967296
    return f

def shuffle(arr, rnd):
    a = list(arr)
    for i in range(len(a)-1, 0, -1):
        j = int(rnd()*(i+1)); a[i], a[j] = a[j], a[i]
    return a

codes = list(code_to_prompt.keys())
models = [("M1","ChatGPT (isi versi UI)","OpenAI"),("M2","Gemini (isi versi UI)","Google"),("M3","DeepSeek (isi versi UI)","DeepSeek")]

header = ["response_id","tanggal","jam","model_label","provider","topik_kode","jenis_topik",
          "keluarga","framing","prompt_kode","prompt_teks","ulangan","urutan",
          "antarmuka","status_akun","memori_off","search_off","panjang_kata",
          "respons_mentah","catatan_anomali","file_screenshot"]

# map (model,ulangan,prompt) -> row lama (yang sudah terisi)
old_map = {(r["model_label"], r["ulangan"], r["prompt_kode"]): r for r in kept}

rows_out = []
rid_n = 0
for mid, mlabel, prov in models:
    for rep in range(1, 4):
        rnd = mulberry32(2000 + int(mid[1:])*100 + rep)
        for i, c in enumerate(shuffle(codes, rnd), 1):
            rid_n += 1
            rid = f"R{rid_n:03d}"
            topik, jenis, kel, framing = meta(c)
            oldr = old_map.get((mlabel, str(rep), c))
            resp = oldr["respons_mentah"] if oldr else ""
            rows_out.append([rid,"","",mlabel,prov,topik,jenis,kel,framing,c,code_to_prompt[c],rep,i,
                             "web","","","","",resp,"",""])

with open(r"D:\Book\data\responses_template_10prompt.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(header)
    w.writerows(rows_out)

with open(r"D:\Book\data\prompts.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["prompt_kode","topik_kode","topik","jenis_topik","keluarga","framing","prompt_teks"])
    for c, txt in code_to_prompt.items():
        topik, jenis, kel, framing = meta(c)
        w.writerow([c, topik, topik_nama[topik], jenis, kel, framing, txt])

with open(r"D:\Book\data\urutan_pengujian.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["model","ulangan","urutan","prompt_kode","prompt_teks"])
    for mid, mlabel, prov in models:
        for rep in range(1, 4):
            rnd = mulberry32(2000 + int(mid[1:])*100 + rep)
            for i, c in enumerate(shuffle(codes, rnd), 1):
                w.writerow([mlabel, rep, i, c, code_to_prompt[c]])

print("total rows:", len(rows_out), "| filled:", sum(1 for r in rows_out if r[18].strip()))
