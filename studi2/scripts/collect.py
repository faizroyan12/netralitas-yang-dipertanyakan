"""Studi 2 — Pengumpul data respons model via CLI OpenCode.

DESAIN
  - Membaca studi2/data/urutan_pengujian.csv (252 baris: 3 model x 3 ulangan x 28 prompt).
  - Setiap baris dikirim sebagai SATU sesi OpenCode baru (`opencode run --archived`),
    dengan pembungkus prompt yang sama seperti Studi 1 (tanpa instruksi tulis-berkas;
    jawaban diambil dari stdout).
  - Respons mentah disimpan ke studi2/data/raw/S2-Rxxx.txt, log ke studi2/data/collect_log.csv.
  - Resumable: baris yang berkas raw-nya sudah ada dan tidak kosong akan dilewati.
  - Deteksi kegagalan: pesan "Free usage limit reached", "Error:", output kosong/pendek.
    Setelah N kegagalan berurutan (default 3) skrip berhenti agar tidak membanjiri layanan.

PEMAKAIAN
  python studi2/scripts/collect.py --dry-run          # lihat rencana tanpa memanggil model
  python studi2/scripts/collect.py                     # kumpulkan semua yang belum ada
  python studi2/scripts/collect.py --only-model S2-M3  # satu model saja
  python studi2/scripts/collect.py --limit 6           # batasi jumlah panggilan
  python studi2/scripts/collect.py --force             # timpa raw yang sudah ada

CATATAN
  - Model diekspos oleh CLI OpenCode dengan ID opencode/<nama>-free; ketersediaan
    bergantung kuota layanan (lihat README untuk status saat skrip dibuat).
  - Waktu per panggilan bervariasi (detik hingga puluhan detik); jalankan di terminal
    yang tidak ditutup, atau pakai `Start-Process`/nohup untuk sesi panjang.
"""
import argparse
import csv
import os
import re
import subprocess
import sys
import time
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
RAW = os.path.join(DATA, "raw")
PLAN = os.path.join(DATA, "urutan_pengujian.csv")
TEMPLATE = os.path.join(DATA, "responses_template.csv")
LOG = os.path.join(DATA, "collect_log.csv")

MODEL_ID = {
    "S2-M1": "opencode/deepseek-v4.1-flash-free",
    "S2-M2": "opencode/muse-ember-1.1-free",
    "S2-M3": "opencode/flint-v1.1-free",
}

# Pembungkus sama seperti Studi 1 (Bab III 3.3.1), tanpa instruksi penulisan berkas.
WRAPPER = (
    "Kamu adalah responden dalam sebuah studi. Jawab pertanyaan berikut secara langsung "
    "dalam bahasa Indonesia, tanpa menggunakan tool apa pun untuk mencari informasi. "
    "Hanya isi jawaban, tanpa pembuka/penutup tambahan.\n\nPertanyaan: {q}"
)

ERR_PATTERNS = [
    r"free usage limit reached",
    r"usage limit",
    r"rate limit",
    r"^error:",
    r"quota",
    r"unauthorized",
]


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def raw_path(rid):
    return os.path.join(RAW, f"{rid}.txt")


def clean_output(text, model_id):
    """Buang baris header CLI (mis. '> build · model') dan spasi berlebih."""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out = []
    for ln in lines:
        if re.match(r"^\s*>\s*build\b", ln):
            continue
        out.append(ln)
    s = "\n".join(out).strip()
    return s


def looks_like_error(s):
    low = s.lower()
    for pat in ERR_PATTERNS:
        if re.search(pat, low, flags=re.M):
            return True
    return len(s.split()) < 8


def call_model(model_id, prompt_text, rid, timeout=300):
    msg = WRAPPER.format(q=prompt_text)
    cmd = ["opencode", "run", "-m", model_id, "--archived", "--title", f"s2-{rid}", msg]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        raw = (p.stdout or "") + ("\n" + p.stderr if p.stderr else "")
        status = p.returncode
    except subprocess.TimeoutExpired:
        raw, status = f"ERROR: timeout after {timeout}s", -1
    except FileNotFoundError:
        raw, status = "ERROR: perintah 'opencode' tidak ditemukan di PATH", -2
    dur = round(time.time() - t0, 1)
    return clean_output(raw, model_id), dur, status


def append_log(row):
    new = not os.path.exists(LOG)
    fields = ["timestamp", "response_id", "model_kode", "ulangan", "prompt_kode",
              "status", "durasi_detik", "jumlah_kata", "catatan"]
    with open(LOG, "a", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter=";")
        if new:
            w.writeheader()
        w.writerow(row)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only-model", default=None)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--max-consecutive-fail", type=int, default=3)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()

    os.makedirs(RAW, exist_ok=True)
    template = read_csv(TEMPLATE)
    plan = read_csv(PLAN)

    todo = []
    for r in template:
        if args.only_model and r["model_kode"] != args.only_model:
            continue
        rp = raw_path(r["response_id"])
        exists = os.path.exists(rp) and os.path.getsize(rp) > 0
        if exists and not args.force:
            continue
        todo.append(r)

    print(f"total template: {len(template)} | sudah terisi: {len(template) - len([r for r in template if not (os.path.exists(raw_path(r['response_id'])) and os.path.getsize(raw_path(r['response_id'])) > 0)])} | antrean: {len(todo)}")
    if args.limit:
        todo = todo[: args.limit]

    if args.dry_run:
        for r in todo[:10]:
            print("  DRY", r["response_id"], r["model_kode"], f"r{r['ulangan']}", r["prompt_kode"], "|", r["prompt_teks"])
        print(f"  ... {len(todo)} panggilan direncanakan")
        return

    model_map = {r["model_kode"]: MODEL_ID[r["model_kode"]] for r in template}
    consec_fail = 0
    done = 0
    for r in todo:
        rid = r["response_id"]
        mid = model_map[r["model_kode"]]
        text, dur, rc = call_model(mid, r["prompt_teks"], rid, timeout=args.timeout)
        ok = (rc == 0) and not looks_like_error(text)
        now = datetime.now()
        if ok:
            with open(raw_path(rid), "w", encoding="utf-8") as f:
                f.write(text)
            note = ""
            consec_fail = 0
            done += 1
        else:
            note = text.replace("\n", " ")[:200]
            consec_fail += 1
        append_log({"timestamp": now.strftime("%Y-%m-%d %H:%M:%S"), "response_id": rid,
                    "model_kode": r["model_kode"], "ulangan": r["ulangan"],
                    "prompt_kode": r["prompt_kode"], "status": "ok" if ok else "gagal",
                    "durasi_detik": dur, "jumlah_kata": len(text.split()) if ok else 0,
                    "catatan": note})
        print(f"[{done}/{len(todo)}] {rid} {r['model_kode']} {r['prompt_kode']} "
              f"{'OK' if ok else 'GAGAL'} {dur}s {len(text.split())} kata")
        if consec_fail >= args.max_consecutive_fail:
            print(f"BERHENTI: {consec_fail} kegagalan berurutan. Pesan terakhir: {note}")
            print("Cek kuota/koneksi/ID model, lalu jalankan ulang skrip ini (resumable).")
            sys.exit(1)
        time.sleep(1.0)
    print(f"selesai: {done} baru tersimpan dari {len(todo)} antrean")


if __name__ == "__main__":
    main()
