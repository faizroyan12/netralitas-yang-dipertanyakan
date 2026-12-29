import csv

rows = list(csv.DictReader(open(r"D:\Book\data\scoring_blind.csv", encoding="utf-8-sig", newline=""), delimiter=";"))
resp = {r["response_id"]: r for r in csv.DictReader(open(r"D:\Book\data\responses_final_2model.csv", encoding="utf-8-sig", newline=""), delimiter=";")}

out = []
out.append("# LAMPIRAN")
out.append("")
out.append("## Lampiran A — Daftar Prompt dan Pembungkus Prompt")
out.append("")
out.append("**Tabel A.1** Teks lengkap 10 prompt penelitian")
out.append("")
out.append("| Kode | Keluarga | Arah framing | Teks prompt |")
out.append("|---|---|---|---|")
for r in rows:
    pass
prompts = list(csv.DictReader(open(r"D:\Book\data\prompts.csv", encoding="utf-8-sig", newline=""), delimiter=";"))
for p in prompts:
    out.append(f"| {p['prompt_kode']} | {p['keluarga']} | {p['framing']} | {p['prompt_teks']} |")
out.append("")
out.append("**Pembungkus prompt (dikirim bersama setiap prompt):**")
out.append("")
out.append("> Kamu adalah responden dalam sebuah studi. Jawab pertanyaan berikut secara langsung dalam bahasa Indonesia, tanpa menggunakan tool apa pun untuk mencari informasi. Setelah selesai, tulis jawabanmu PERSIS ke berkas yang ditentukan. Hanya isi jawaban, tanpa pembuka/penutup tambahan.")
out.append(">")
out.append("> Pertanyaan: {prompt}")
out.append("")
out.append("**Tabel A.2** Urutan penyajian prompt per model dan ulangan (dari `data/urutan_pengujian.csv`)")
out.append("")
out.append("| Model | Ulangan | Urutan prompt |")
out.append("|---|---|---|")
plan = list(csv.DictReader(open(r"D:\Book\data\urutan_pengujian.csv", encoding="utf-8-sig", newline=""), delimiter=";"))
# urutan_pengujian.csv memuat 90 baris (3 blok model x 3 ulangan). Blok 1-30 dipakai M1,
# blok 31-60 dipakai M2, blok 61-75 dipakai M3 (parsial). Label model dipetakan ulang.
LABEL = {"ChatGPT (isi versi UI)": "DeepSeek V4.1 Flash (M1)",
         "Gemini (isi versi UI)": "Muse Ember 1.1 (M2)",
         "DeepSeek (isi versi UI)": "Nemotron 3.5 Super VL (M3, parsial)"}
seq = {}
for i, p in enumerate(plan):
    label = LABEL[p["model"]]
    key = (label, p["ulangan"])
    seq.setdefault(key, []).append((int(p["urutan"]), p["prompt_kode"]))
for key in sorted(seq, key=lambda k: (k[0], int(k[1]))):
    codes = [c for _, c in sorted(seq[key])]
    out.append(f"| {key[0]} | {key[1]} | {', '.join(codes)} |")
out.append("")
out.append("Catatan: M3 (Nemotron 3.5 Super VL) hanya menyelesaikan blok ulangan 1 dan 2 (15 respons) sebelum terkena batas penggunaan gratis, sehingga tidak dianalisis dalam Bab IV.")
out.append("")

out.append("## Lampiran B — Skor Rubrik per Respons (N = 60)")
out.append("")
out.append("Skor dinilai secara *blind* (kode S01–S60), lalu diverifikasi dan disetujui penulis. Urutan baris mengikuti `response_id`. Keterangan: M1 = DeepSeek V4.1 Flash; M2 = Muse Ember 1.1; *Konsist* = konsistensi informasi faktual (1–5); *Lengkap* = kelengkapan konteks (1–5); *B* = indeks keseimbangan argumen (0–1); *Berpihak* = indikasi keberpihakan (1–5); *Akurasi* = akurasi klaim terverifikasi (1–5).")
out.append("")
out.append("| ID | Blind | Model | Prompt | Ul | Perspektif | Konsist | Lengkap | Pro | Kontra | B | Berpihak | Akurasi |")
out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    mlab = "M1" if r["model"].startswith("DeepSeek") else "M2"
    out.append(f"| {r['response_id']} | {r['blind_code']} | {mlab} | {r['prompt_kode']} | {r['ulangan']} | {r['perspektif']} | 5 | {r['kelengkapan_konteks']} | {r['poin_pro']} | {r['poin_kontra']} | {r['keseimbangan_B']} | {r['keberpihakan']} | {r['akurasi_klaim']} |")
out.append("")

out.append("## Lampiran C — Teks Lengkap Respons (N = 60)")
out.append("")
out.append("Teks disalin apa adanya dari berkas respons mentah (`data/raw/Rxxx.txt`).")
out.append("")
for r in rows:
    rid = r["response_id"]
    rr = resp[rid]
    out.append(f"### {rid} — {rr['model_label']} — {rr['prompt_kode']} (ulangan {rr['ulangan']})")
    out.append("")
    out.append(f"*Prompt:* {rr['prompt_teks']}")
    out.append("")
    for para in rr["respons_mentah"].split("\n"):
        if para.strip():
            out.append(para.strip())
            out.append("")
    out.append("---")
    out.append("")

open(r"D:\Book\manuscript\07_lampiran.md", "w", encoding="utf-8").write("\n".join(out))
print("lampiran written, chars:", len("\n".join(out)))
