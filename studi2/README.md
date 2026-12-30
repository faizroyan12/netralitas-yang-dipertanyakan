# Studi 2 — Lanjutan *Netralitas yang Dipertanyakan*

Folder ini berisi protokol, instrumen, dan skrip untuk Studi 2: perluasan Studi 1
(`../Netralitas_yang_Dipertanyakan_Faiz_Royan_Hibatulloh_2026.pdf`) dengan tambahan
varian framing **C** (kontrol presuposisi tanpa arah nilai) dan **D** (permintaan dua
sisi eksplisit), 4 topik, 3 model, dan analisis inferensial (252 respons).

**Status:** instrumen siap, data **belum terkumpul** — seluruh model gratis OpenCode
sedang terkena batas penggunaan pada 30 Desember 2026, dan opsi ganti model via router
lokal 9Router sudah dicek tetapi tidak layak/tidak stabil. Detail di
[`PROTOCOL.md`](PROTOCOL.md) §6.

## Alur kerja

```powershell
# 1. (sudah dijalankan) buat / regenerasi instrumen, urutan acak, templat
python studi2/scripts/make_instruments.py

# 2. kumpulkan respons (butuh kuota model; resumable)
python studi2/scripts/collect.py --dry-run
python studi2/scripts/collect.py --only-model S2-M1

# 3. gabungkan dan cek kelengkapan
python studi2/scripts/assemble.py

# 4. blinding, isi scoring_rubric.csv, buka kunci
python studi2/scripts/blind_list.py
python studi2/scripts/score.py

# 5. analisis
python studi2/scripts/stats_s2.py
```

## Isi folder

| Berkas | Keterangan |
|---|---|
| `PROTOCOL.md` | protokol lengkap: RQ, hipotesis, desain, rencana analisis, status kuota |
| `data/prompts.csv` | 28 prompt |
| `data/urutan_pengujian.csv` | 252 baris rencana pengujian (acak, fixed seed) |
| `data/responses_template.csv` | 252 baris kosong, 22 kolom |
| `scripts/*.py` | generator instrumen, pengumpul, penggabung, blinding, skor, statistik |
