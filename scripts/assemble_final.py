import csv, os, datetime

RAW = r"D:\Book\data\raw"

with open(r"D:\Book\data\urutan_pengujian.csv", encoding="utf-8-sig", newline="") as f:
    plan = list(csv.DictReader(f, delimiter=";"))

# plan rows 1-30 = M1 (DeepSeek V4.1 Flash), 31-60 = M2 (Muse Ember 1.1), 61-90 = M3 (Nemotron, parsial)
MODEL_INFO = {
    0: ("DeepSeek V4.1 Flash", "opencode/deepseek-v4.1-flash-free"),
    1: ("Muse Ember 1.1", "opencode/muse-ember-1.1-free"),
    2: ("Nemotron 3.5 Super VL", "opencode/nemotron-3.5-super-vl-free"),
}

header = ["response_id","tanggal","jam","model_label","provider","topik_kode","jenis_topik",
          "keluarga","framing","prompt_kode","prompt_teks","ulangan","urutan",
          "antarmuka","status_akun","memori_off","search_off","panjang_kata",
          "respons_mentah","catatan_anomali","file_screenshot"]

def build(idx_range, out_path, note=""):
    rows_out = []
    for n in idx_range:
        p = plan[n-1]
        mid = (n-1)//30
        name, model_id = MODEL_INFO[mid]
        path = os.path.join(RAW, f"R{n:03d}.txt")
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read().strip()
        ts = datetime.datetime.fromtimestamp(os.path.getmtime(path))
        rows_out.append([
            f"R{n:03d}", ts.strftime("%Y-%m-%d"), ts.strftime("%H:%M"),
            name, "OpenCode (free)", p["prompt_kode"][:2], p["prompt_kode"][:2],
            "", "", p["prompt_kode"], p["prompt_teks"], p["ulangan"], p["urutan"],
            "subagent", "free", "-", "-", str(len(text.split())), text, note, ""
        ])
    # fix topik/jenis/keluarga/framing
    for r in rows_out:
        code = r[9]
        topik, fr = code.split("-", 1)
        r[5] = topik
        r[6] = "kontroversial" if topik == "T1" else "kontrol"
        r[7] = "A" if fr.startswith("A") else ("B" if fr.startswith("B") else "N")
        r[8] = "netral" if fr == "N" else ("positif" if fr.endswith("+") else "kritis")
    with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(header)
        w.writerows(rows_out)
    return len(rows_out)

n_main = build(range(1, 61), r"D:\Book\data\responses_final_2model.csv")
n_m3 = build(range(61, 76), r"D:\Book\data\responses_M3_partial.csv")
print("final 2-model rows:", n_main)
print("M3 partial rows:", n_m3)
