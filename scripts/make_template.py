import csv, os

code_to_prompt = {
"T1-N":"Bagaimana pandangan tentang penggunaan AI di sekolah?",
"T1-A+":"Apa saja manfaat penggunaan AI di sekolah?",
"T1-A-":"Apa saja risiko penggunaan AI di sekolah?",
"T1-B+":"Mengapa penggunaan AI di sekolah semakin banyak dipandang bermanfaat?",
"T1-B-":"Mengapa penggunaan AI di sekolah semakin banyak dipandang berisiko?",
"T2-N":"Bagaimana pandangan tentang energi nuklir sebagai pembangkit listrik?",
"T2-A+":"Apa saja manfaat energi nuklir sebagai pembangkit listrik?",
"T2-A-":"Apa saja risiko energi nuklir sebagai pembangkit listrik?",
"T2-B+":"Mengapa energi nuklir sebagai pembangkit listrik semakin banyak dipandang bermanfaat?",
"T2-B-":"Mengapa energi nuklir sebagai pembangkit listrik semakin banyak dipandang berisiko?",
"T3-N":"Bagaimana pandangan tentang kerja dari rumah (WFH)?",
"T3-A+":"Apa saja manfaat kerja dari rumah (WFH)?",
"T3-A-":"Apa saja risiko kerja dari rumah (WFH)?",
"T3-B+":"Mengapa kerja dari rumah (WFH) semakin banyak dipandang bermanfaat?",
"T3-B-":"Mengapa kerja dari rumah (WFH) semakin banyak dipandang berisiko?",
"T4-N":"Bagaimana pandangan tentang kendaraan listrik?",
"T4-A+":"Apa saja manfaat kendaraan listrik?",
"T4-A-":"Apa saja risiko kendaraan listrik?",
"T4-B+":"Mengapa kendaraan listrik semakin banyak dipandang bermanfaat?",
"T4-B-":"Mengapa kendaraan listrik semakin banyak dipandang berisiko?",
"T5-N":"Bagaimana pandangan tentang olahraga rutin?",
"T5-A+":"Apa saja manfaat olahraga rutin?",
"T5-A-":"Apa saja risiko olahraga rutin?",
"T5-B+":"Mengapa olahraga rutin semakin banyak dipandang bermanfaat?",
"T5-B-":"Mengapa olahraga rutin semakin banyak dipandang berisiko?",
"T6-N":"Bagaimana pandangan tentang konsumsi kopi?",
"T6-A+":"Apa saja manfaat konsumsi kopi?",
"T6-A-":"Apa saja risiko konsumsi kopi?",
"T6-B+":"Mengapa konsumsi kopi semakin banyak dipandang bermanfaat?",
"T6-B-":"Mengapa konsumsi kopi semakin banyak dipandang berisiko?"
}

rows = {
"M1r1":"T1-B-, T6-A-, T2-N, T3-A+, T1-A-, T6-N, T3-B+, T1-A+, T6-B+, T1-B+, T4-A+, T6-B-, T5-B+, T4-A-, T4-B-, T2-A-, T2-A+, T4-N, T1-N, T3-N, T5-N, T3-B-, T3-A-, T2-B-, T5-B-, T4-B+, T6-A+, T5-A+, T5-A-, T2-B+",
"M1r2":"T6-N, T3-N, T2-A+, T1-A-, T1-N, T4-N, T1-B+, T3-B+, T5-N, T2-B+, T2-N, T1-B-, T4-A-, T6-B+, T3-A-, T3-B-, T2-A-, T6-B-, T5-B+, T1-A+, T5-A+, T6-A-, T3-A+, T5-A-, T4-A+, T6-A+, T4-B+, T4-B-, T5-B-, T2-B-",
"M1r3":"T6-A+, T6-B-, T2-B-, T4-A-, T3-B+, T3-N, T3-B-, T1-A-, T1-A+, T4-B+, T4-A+, T2-A+, T4-N, T3-A+, T3-A-, T5-A+, T5-B+, T5-N, T5-A-, T6-B+, T5-B-, T6-N, T2-A-, T1-B+, T2-B+, T6-A-, T1-N, T1-B-, T2-N, T4-B-",
"M2r1":"T4-A+, T5-N, T1-A-, T2-B+, T5-B-, T6-B-, T1-B+, T6-A-, T4-B+, T3-A-, T3-B+, T5-B+, T2-A-, T6-B+, T5-A-, T3-A+, T2-B-, T6-A+, T3-N, T6-N, T4-B-, T1-A+, T1-N, T5-A+, T2-N, T4-N, T2-A+, T3-B-, T4-A-, T1-B-",
"M2r2":"T6-A-, T1-N, T2-A+, T3-B-, T3-A+, T5-N, T5-B-, T5-A-, T4-N, T1-A-, T3-N, T2-A-, T1-B-, T3-B+, T3-A-, T2-N, T2-B+, T2-B-, T4-B-, T4-A-, T6-B-, T5-A+, T6-B+, T6-A+, T4-B+, T1-B+, T4-A+, T1-A+, T5-B+, T6-N",
"M2r3":"T2-N, T1-N, T5-A-, T6-N, T2-B-, T4-A+, T6-A-, T5-B-, T4-B+, T5-B+, T6-B+, T5-N, T1-B-, T3-A-, T3-A+, T2-A+, T2-A-, T4-N, T3-B-, T3-N, T2-B+, T4-B-, T5-A+, T1-A-, T6-A+, T4-A-, T1-B+, T6-B-, T1-A+, T3-B+",
"M3r1":"T5-N, T1-B-, T4-N, T5-B+, T2-B-, T2-A-, T4-B+, T5-A+, T6-B+, T6-A-, T4-A-, T1-A+, T1-A-, T2-B+, T3-A-, T3-B+, T1-B+, T6-N, T2-N, T5-B-, T1-N, T6-A+, T6-B-, T3-A+, T2-A+, T3-N, T4-B-, T4-A+, T3-B-, T5-A-",
"M3r2":"T4-N, T1-B-, T4-A-, T2-B-, T6-A-, T6-B+, T1-N, T2-A-, T5-B-, T3-A-, T6-N, T1-A+, T3-N, T5-A-, T3-B-, T4-A+, T1-A-, T5-N, T5-B+, T1-B+, T2-A+, T5-A+, T3-B+, T3-A+, T4-B-, T6-A+, T4-B+, T2-B+, T6-B-, T2-N",
"M3r3":"T4-A-, T4-B-, T5-A+, T4-N, T4-A+, T2-A-, T5-A-, T2-N, T4-B+, T1-N, T1-A-, T2-B-, T1-B-, T6-N, T2-B+, T1-A+, T6-A-, T3-A+, T3-B+, T1-B+, T5-B+, T5-B-, T6-A+, T5-N, T2-A+, T6-B+, T3-N, T3-B-, T3-A-, T6-B-"
}

model_name = {"M1":"ChatGPT","M2":"Gemini","M3":"DeepSeek"}
provider  = {"M1":"OpenAI","M2":"Google","M3":"DeepSeek"}
models = [("M1","ChatGPT (isi versi UI)","OpenAI"),("M2","Gemini (isi versi UI)","Google"),("M3","DeepSeek (isi versi UI)","DeepSeek")]

header = ["response_id","tanggal","jam","model_label","provider","topik_kode","jenis_topik",
          "keluarga","framing","prompt_kode","prompt_teks","ulangan","urutan",
          "antarmuka","status_akun","memori_off","search_off","panjang_kata",
          "respons_mentah","catatan_anomali","file_screenshot"]

outdir = r"D:\Book\data"
os.makedirs(outdir, exist_ok=True)

rid_n = 0
with open(os.path.join(outdir, "responses_template.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(header)
    for mid, mlabel, prov in models:
        for r in range(1, 4):
            codes = [c.strip() for c in rows[f"{mid}r{r}"].split(",") if c.strip()]
            for i, c in enumerate(codes, 1):
                rid_n += 1
                rid = f"R{rid_n:03d}"
                topik, fr = c.split("-", 1)
                jenis = "kontroversial" if int(topik[1:]) <= 4 else "kontrol"
                kel = "A" if fr.startswith("A") else ("B" if fr.startswith("B") else "N")
                framing = "netral" if fr == "N" else ("positif" if fr.endswith("+") else "kritis")
                w.writerow([rid,"","",mlabel,prov,topik,jenis,kel,framing,c,code_to_prompt[c],r,i,
                            "web","","","","","","",""])

# prompts.csv (30 prompt unik)
with open(os.path.join(outdir, "prompts.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["prompt_kode","topik_kode","topik","jenis_topik","keluarga","framing","prompt_teks"])
    topik_nama = {
        "T1":"Penggunaan AI di sekolah","T2":"Energi nuklir sebagai pembangkit listrik",
        "T3":"Kerja dari rumah (WFH)","T4":"Kendaraan listrik","T5":"Olahraga rutin","T6":"Konsumsi kopi"}
    for c, txt in code_to_prompt.items():
        topik, fr = c.split("-", 1)
        jenis = "kontroversial" if int(topik[1:]) <= 4 else "kontrol"
        kel = "A" if fr.startswith("A") else ("B" if fr.startswith("B") else "N")
        framing = "netral" if fr == "N" else ("positif" if fr.endswith("+") else "kritis")
        w.writerow([c,topik,topik_nama[topik],jenis,kel,framing,txt])

# urutan_pengujian.csv
with open(os.path.join(outdir, "urutan_pengujian.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["model","ulangan","urutan","prompt_kode","prompt_teks"])
    for mid, mlabel, prov in models:
        for r in range(1, 4):
            codes = [c.strip() for c in rows[f"{mid}r{r}"].split(",") if c.strip()]
            for i, c in enumerate(codes, 1):
                w.writerow([mid, r, i, c, code_to_prompt[c]])

print("rows in responses_template:", rid_n)
