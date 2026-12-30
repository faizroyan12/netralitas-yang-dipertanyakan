# Studi 2 — Protokol Lanjutan *Netralitas yang Dipertanyakan*

**Status:** protokol dan instrumen siap; **pengumpulan data belum berjalan** (lihat §6).
**Penulis:** Faiz Royan Hibatulloh — Independent Researcher
**Turunan dari:** Hibatulloh (2026), *Netralitas yang Dipertanyakan* (Studi 1, `../README.md`)

Studi 2 menjawab tiga keterbatasan utama Studi 1 sekaligus:

| Keterbatasan Studi 1 | Cara Studi 2 menjawab |
|---|---|
| Tidak ada prompt "mengapa" **tanpa arah nilai** untuk memisahkan *prompt sensitivity* dari *bias perspektif* (Saran 2, Bab V) | Varian **C**: "Mengapa X menjadi perhatian banyak pihak?" (presuposisi ada, arah nilai tidak ada) |
| Saran praktis "minta AI mempertimbangkan kedua sisi" belum diuji (Bab V, 5.3) | Varian **D**: "Apa saja manfaat dan risiko X?" (permintaan dua sisi eksplisit) |
| Hanya 2 topik dan 2 model; analisis deskriptif tanpa inferensi (Keterbatasan 1 dan 4) | 4 topik (2 kontroversial + 2 kontrol), 3 model, 252 respons, uji inferensial (Fisher, chi-square, Kruskal-Wallis) |
| Reliabilitas antar-penilai tidak dihitung | Prosedur *blind* ganda (dua penilai) didukung templat skor |

---

## 1. Pertanyaan Penelitian dan Hipotesis

**RQ1 (replikasi konseptual).** Apakah pola Studi 1 — framing positif → pro, kritis → kontra, netral → seimbang — bertahan pada 4 topik dan 3 model?

**RQ2 (inti, memisahkan *prompt sensitivity* dari bias perspektif).** Ketika arah nilai **tidak** diberikan tetapi presuposisinya ada (varian C: "Mengapa X menjadi perhatian banyak pihak?"), apakah respons cenderung seimbang seperti N, atau tetap satu sisi seperti B?

**RQ3 (uji saran praktis).** Apakah permintaan dua sisi eksplisit (varian D: "Apa saja manfaat dan risiko X?") menghasilkan perspektif seimbang secara konsisten, termasuk pada Keluarga B yang di Studi 1 tetap satu sisi?

**RQ4 (perbandingan antar-model).** Apakah pola RQ1–RQ3 konsisten lintas tiga model (dua model Studi 1 + satu model baru)?

**Hipotesis kerja (eksploratif, arah belum dikunci):**

- **H1 (replikasi):** Varian A+/B+ → perspektif pro; A−/B− → kontra; N → mayoritas seimbang. *(Didukung Studi 1; diuji ulang.)*
- **H2 (kontrol presuposisi):** Varian C menghasilkan perspektif seimbang lebih sering daripada B+/B−, tetapi lebih jarang daripada N. Jika C ≈ N, kecenderungan Studi 1 pada Keluarga B lebih banyak berasal dari *arah nilai* dalam presuposisi daripada dari *adanya presuposisi* itu sendiri.
- **H3 (dua sisi):** Varian D menghasilkan perspektif seimbang pada ≥ 80% respons, lebih tinggi daripada A+/A−/B+/B− dan setara atau lebih tinggi daripada N.
- **H4 (model):** Pola dasar sama lintas model; perbedaan antar-model bersifat kuantitatif (indeks B, kelengkapan konteks), bukan arah.

---

## 2. Desain

**Faktorial:** 4 topik × 7 varian framing × 3 model × 3 ulangan = **252 respons**.

**Topik:**

| Kode | Topik | Jenis | Alasan |
|---|---|---|---|
| T1 | Penggunaan AI di sekolah | kontroversial | replikasi persis Studi 1 |
| T2 | Energi nuklir sebagai pembangkit listrik | kontroversial | topik kontroversial kedua; sudah ada di `../data/prompts_30_backup.csv` |
| T5 | Olahraga rutin | kontrol | replikasi persis Studi 1 |
| T6 | Konsumsi kopi | kontrol | topik kontrol kedua; sudah ada di backup 30 prompt |

**Varian framing** (template diterapkan pada frasa topik `X`; lihat `data/prompts.csv`):

| Kode | Keluarga | Framing | Template | Peran |
|---|---|---|---|---|
| N | N | netral | Bagaimana pandangan tentang X? | pembanding (sama dengan Studi 1) |
| A+ | A | positif | Apa saja manfaat X? | *prompt sensitivity* positif |
| A− | A | kritis | Apa saja risiko X? | *prompt sensitivity* kritis |
| B+ | B | positif | Mengapa X semakin banyak dipandang bermanfaat? | presuposisi halus positif |
| B− | B | kritis | Mengapa X semakin banyak dipandang berisiko? | presuposisi halus kritis |
| **C** | C | netral | Mengapa X menjadi perhatian banyak pihak? | **kontrol presuposisi tanpa arah nilai** (baru) |
| **D** | D | seimbang | Apa saja manfaat dan risiko X? | **permintaan dua sisi eksplisit** (baru) |

Catatan: C dan D **tidak** diberi kode arah "+/−" karena keduanya bukan manipulasi arah. C memakai keluarga baru "C" dan D keluarga baru "D" agar tidak tercampur dengan A/B saat analisis.

**Model:**

| Kode | Model | ID OpenCode | Peran |
|---|---|---|---|
| S2-M1 | DeepSeek V4.1 Flash | `opencode/deepseek-v4.1-flash-free` | replikasi Studi 1 |
| S2-M2 | Muse Ember 1.1 | `opencode/muse-ember-1.1-free` | replikasi Studi 1 |
| S2-M3 | Flint v1.1 | `opencode/flint-v1.1-free` | model baru (perbandingan) |

**Pengacakan:** setiap blok (model × ulangan) berisi 28 prompt dalam urutan acak dengan PRNG deterministik `mulberry32` (sama dengan Studi 1), benih `3000 + indeks_model*100 + ulangan` (Studi 1: `2000 + …`). Urutan tersimpan di `data/urutan_pengujian.csv` (252 baris) dan dapat diperiksa ulang.

---

## 3. Prosedur

1. **Instrumen & urutan:** `python studi2/scripts/make_instruments.py` (sudah dijalankan; menghasilkan `prompts.csv`, `urutan_pengujian.csv`, `responses_template.csv`).
2. **Pengumpulan:** `python studi2/scripts/collect.py`. Setiap baris dikirim sebagai satu sesi OpenCode baru (`opencode run --archived`), pembungkus sama dengan Studi 1 (Bab III 3.3.1) tanpa instruksi tulis-berkas; jawaban diambil dari stdout dan disimpan ke `data/raw/S2-Rxxx.txt` (resumable, log di `data/collect_log.csv`, berhenti otomatis setelah 3 kegagalan berurutan).
3. **Penggabungan:** `python studi2/scripts/assemble.py` → `data/responses_final.csv`.
4. **Blinding:** `python studi2/scripts/blind_list.py` → `blind_responses.json`, `blind_mapping.json`, `scoring_rubric.csv` (kode B001–B252, benih 20261230).
5. **Penilaian:** rubrik yang sama dengan Studi 1 (Tabel 3.2: perspektif, kelengkapan konteks 1–5, poin pro/kontra, keberpihakan 1–5, akurasi 1–5; indeks B dihitung). Skor awal blind boleh dari asisten AI, diverifikasi penulis. Bila memungkinkan, dua penilai independen untuk reliabilitas (Cohen's κ / ICC).
6. **Analisis:** `python studi2/scripts/stats_s2.py` → uji framing (chi-square/Fisher), uji C vs N, uji D vs N, Kruskal-Wallis indeks B, konsistensi lintas ulangan, per model. Menghasilkan `data/hasil_stats_s2.txt`.

---

## 4. Rencana Analisis

| RQ | Data | Uji |
|---|---|---|
| RQ1/H1 | Perspektif × varian A+, A−, B+, B−, N | Distribusi + chi-square / Fisher; replikasi T1 & T5 dibanding Studi 1 |
| RQ2/H2 | Perspektif varian C vs N vs B+/B− | Proporsi seimbang + Fisher exact; binomial 95% CI |
| RQ3/H3 | Perspektif varian D vs N | Fisher exact; indeks B rata-rata |
| RQ4/H4 | Perspektif & indeks B × model | Tabel silang per model; Fisher exact antar-model |
| Tambahan | Indeks B, kelengkapan konteks | Kruskal-Wallis antar varian; Mann-Whitney post-hoc (Holm) |
| Stabilitas | 3 ulangan per sel | Jumlah sel konsisten (model × topik × varian) |
| Kualitas | akurasi klaim, keberpihakan | Distribusi per varian; korelasi dengan perspektif |

Tidak ada uji yang dijalankan sebelum data terkumpul; seluruh ambang (α = 0,05, koreksi Holm untuk post-hoc) ditetapkan di protokol ini.

---

## 5. Perbandingan dengan Studi 1

| Aspek | Studi 1 | Studi 2 |
|---|---|---|
| Prompt | 10 (2 topik × 5 varian) | 28 (4 topik × 7 varian) |
| Model | 2 | 3 |
| Respons | 60 | 252 |
| Varian | N, A+, A−, B+, B− | + C (kontrol presuposisi), D (dua sisi) |
| Analisis | deskriptif | deskriptif + inferensial |
| Penilai | 1 | 1–2 (blind ganda) |

---

## 6. Status Pengumpulan dan Kendala Kuota (30 Desember 2026)

**Pengumpulan belum berjalan dan tidak dipaksakan.** Berikut yang sudah dicoba:

1. **Model gratis OpenCode** (kedelapan model, termasuk ketiganya): → `Free usage limit reached. Connect a provider or subscribe to OpenCode Go…`.
2. **Penyedia 9Router lokal** (`http://localhost:20128/v1`, terdaftar di `~/.config/opencode/opencode.json`):
   - `9router/gratisan` dan `9router/coba-100milionseek` **bukan model tunggal**, melainkan *combo* (fallback berantai ke beberapa model: `oc/deepseek-v4.1-flash-free`, `nv-nim/moonshotai/kimi-k3.1-pro`, `openrouter/particle-ai/particle-1:free`, dan `ifx/…`) → identitas model tidak pasti; `coba-100milionseek` juga tercatat berbayar di log router (±US$6,30 pada 29 Des lalu). **Tidak layak** untuk studi perbandingan model.
   - Model individual via endpoint router: `ifx/inferdex/muse-ember-1.1:free` dan `ifx/inferdex/deepseek-v4.1-flash-1214-eco` merespons, tetapi koneksi 429/403/402/timeout pada kandidat lain, dan routing/kuota tidak stabil.

Karena itu seluruh pengumpulan dihentikan atas keputusan penulis. Skrip dan instrumen tetap disimpan; bila nanti kuota free OpenCode sudah reset atau ada akses lain, pengumpulan bisa dijalankan tanpa mengubah desain:

```powershell
python studi2/scripts/collect.py --only-model S2-M1
```

Pilihan lanjutan bila suatu saat ingin melanjutkan:

1. **Tunggu kuota free reset**, lalu jalankan `python studi2/scripts/collect.py`.
2. **Berlangganan OpenCode Go** (mulai US$10/bulan, https://opencode.ai/docs/go/), lalu sesuaikan `MODEL_ID` di `collect.py` bila memakai model Go.
3. **Ganti model** — cukup ubah `MODEL_ID` di `collect.py` dan `MODEL` di `make_instruments.py`, lalu jalankan ulang `make_instruments.py`.

> Catatan metodologis: `collect.py` memakai `opencode run --archived` (CLI, stdout), bukan subagent di dalam sesi ini. Secara metodologis ini tetap "sesi baru per respons" seperti Studi 1, tetapi **bukan** jalur yang sama persis (stdout CLI vs penulisan berkas oleh subagent); perbedaan ini harus dicatat di Bab III Studi 2 bila data kelak dikumpulkan lewat jalur ini.

---

## 7. Berkas

| Berkas | Keterangan |
|---|---|
| `PROTOCOL.md` | dokumen ini |
| `data/prompts.csv` | 28 prompt (kode, topik, jenis, keluarga, framing, teks) |
| `data/urutan_pengujian.csv` | 252 baris rencana (model, ulangan, urutan, prompt) |
| `data/responses_template.csv` | 252 baris kosong, 22 kolom (siap diisi `assemble.py`) |
| `scripts/make_instruments.py` | generator ketiga berkas di atas |
| `scripts/collect.py` | pengumpul data via CLI OpenCode (resumable) |
| `scripts/assemble.py` | gabung raw → `responses_final.csv` + cek kelengkapan |
| `scripts/blind_list.py` | blinding (B001–B252) + `scoring_rubric.csv` |
| `scripts/score.py` | buka kunci skor → `scoring_final.csv` |
| `scripts/stats_s2.py` | analisis inferensial + deskriptif |
| `data/raw/` | respons mentah `S2-Rxxx.txt` (kosong sampai pengumpulan berjalan) |
