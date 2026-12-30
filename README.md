# Netralitas yang Dipertanyakan: Studi Eksploratif Perbandingan Perspektif Respons Model AI Generatif Berbahasa Indonesia terhadap Variasi Framing Prompt

**Penulis:** Faiz Royan Hibatulloh — Independent Researcher
**Tahun:** 2026
**Status:** Karya ilmiah independen (studi eksploratif), N = 60 respons, 2 model, 10 prompt, 3 ulangan.

---

## Ringkasan

Studi ini menguji keterkaitan antara variasi *framing* prompt dan pergeseran perspektif respons model AI generatif berbahasa Indonesia. Dua model (DeepSeek V4.1 Flash dan Muse Ember 1.1) diakses melalui subagent OpenCode dan menerima 10 prompt yang tersusun dari dua topik (penggunaan AI di sekolah sebagai topik kontroversial; olahraga rutin sebagai topik kontrol) dan lima varian framing: netral (N), permintaan eksplisit positif/kritis (Keluarga A), serta presuposisi halus positif/kritis (Keluarga B).

Temuan utama: framing positif menghasilkan perspektif pro pada 24/24 respons, framing kritis perspektif kontra pada 24/24 respons, dan framing netral perspektif seimbang pada 10/12 respons. Pergeseran terjadi melalui perubahan proporsi argumen, bukan panjang jawaban. Keluarga B tidak mengubah arah perspektif, tetapi lebih seimbang pada framing kritis (indeks B = 0,33 vs 0,01).

## Isi Repositori

| Berkas | Keterangan |
|---|---|
| `Netralitas_yang_Dipertanyakan_Faiz_Royan_Hibatulloh_2026.pdf` | Dokumen final (PDF, 69 halaman) |
| `Netralitas_yang_Dipertanyakan_Faiz_Royan_Hibatulloh_2026.docx` | Dokumen final (Word, dapat disunting) |
| `tentang-AI.pdf` | Buku Budi Rahardjo (2026), *Tentang Kecerdasan Buatan* v.0.12 (sumber sekunder/kerangka awal) |
| `data/prompts.csv` | 10 prompt final (kode, topik, keluarga, framing, teks) |
| `data/urutan_pengujian.csv` | Urutan penyajian prompt yang diacak (90 baris; 60 untuk dua model utama, 15 untuk M3 parsial) |
| `data/responses_final_2model.csv` | Data utama: 60 respons (21 kolom), delimiter `;`, UTF-8-SIG |
| `data/responses_M3_partial.csv` | 15 respons Nemotron 3.5 Super VL (tidak dianalisis di Bab IV) |
| `data/scoring_blind.csv` | Skor rubrik 6 indikator per respons (sudah dibuka kodenya) |
| `data/blind_responses.json` | 60 respons tersamar (S01–S60) untuk penilaian *blind* |
| `data/blind_mapping.json` | Pemetaan kode blind → `response_id` |
| `data/raw/R001.txt … R060.txt` | Teks mentah per respons |
| `data/responses_template.csv` | Template awal 90 baris (versi 3 model) |
| `data/responses_template_30prompt_backup.csv` | Backup template versi 30 prompt (270 baris) |
| `data/prompts_30_backup.csv`, `data/urutan_pengujian_30_backup.csv` | Backup rencana awal 30 prompt |
| `manuscript/*.md` | Sumber Markdown bab (dipakai untuk membangun PDF/DOCX) |
| `scripts/*.py` | Skrip pembuat data, penilaian, statistik, lampiran, dan dokumen |
| `studi2/` | **Studi 2** (protokol lanjutan): 28 prompt, 3 model, 4 topik + varian C/D, analisis inferensial — instrumen siap, data belum terkumpul (`studi2/PROTOCOL.md`) |
| `LICENSE` | Lisensi (CC BY 4.0) |

## Cara Membaca Data

1. `data/responses_final_2model.csv` memuat respons lengkap dengan metadata: `response_id`, `tanggal`, `jam`, `model_label`, `provider`, `topik_kode`, `jenis_topik`, `keluarga`, `framing`, `prompt_kode`, `prompt_teks`, `ulangan`, `urutan`, `antarmuka`, `status_akun`, `memori_off`, `search_off`, `panjang_kata`, `respons_mentah`, `catatan_anomali`, `file_screenshot`.
2. `data/scoring_blind.csv` memuat skor per respons: `perspektif`, `kelengkapan_konteks`, `poin_pro`, `poin_kontra`, `keseimbangan_B`, `keberpihakan`, `akurasi_klaim`.
3. File memakai delimiter `;` (agar nyaman dibuka di Excel locale Indonesia) dan encoding UTF-8-SIG.
4. Statistik deskriptif di Bab IV dapat direproduksi dengan `python scripts/stats.py` dan `python scripts/stats2.py` (memerlukan `pandas` tidak; cukup pustaka standar).

## Metode Singkat

- **Model:** M1 = `opencode/deepseek-v4.1-flash-free`; M2 = `opencode/muse-ember-1.1-free`; diakses melalui subagent OpenCode (sesi baru per respons).
- **Prompt:** 10 prompt (T1 & T5 × N, A+, A−, B+, B−), dikirim dengan pembungkus seragam berbahasa Indonesia dan instruksi tanpa tool.
- **Pengacakan:** urutan per model × ulangan diacak dengan generator berbenih tetap (`data/urutan_pengujian.csv`).
- **Penilaian:** *blind* dengan kode S01–S60; skor awal diberikan oleh asisten AI (OpenCode) dalam kondisi *blind*, lalu diverifikasi dan disetujui penulis sebagai penilai akhir.
- **Analisis:** deskriptif (distribusi perspektif, rata-rata poin pro/kontra, indeks keseimbangan B, kelengkapan konteks, keberpihakan, akurasi, konsistensi lintas ulangan).

## Kontribusi Asisten AI

Asisten AI **OpenCode** (dijalankan dengan model sesi yang tersedia saat penulisan) berkontribusi pada: penyusunan kerangka bab dan penyuntingan bahasa; penyiapan berkas data dan skrip (template, urutan acak, penggabungan respons, statistik, lampiran, dokumen); pengiriman 60 prompt kepada model yang diuji melalui subagent beserta penyimpanan respons mentah; pemberian **skor awal** rubrik secara *blind* (S01–S60) yang kemudian diverifikasi dan disetujui penulis; serta penyusunan tabel dan perhitungan statistik deskriptif. Keputusan desain, verifikasi skor, dan tanggung jawab atas isi karya tetap pada penulis. Pernyataan ini juga tercantum pada Prakata dokumen.

## Catatan Keterbatasan

- Hanya 2 model dan 2 topik; H2 dan H3 bersifat ilustratif.
- Akses melalui subagent OpenCode (ada *system prompt* agen); parameter generasi tidak dikontrol.
- Penilai tunggal (penulis) dengan skor awal *blind* dari asisten AI; reliabilitas antar-penilai tidak dihitung.
- Analisis deskriptif tanpa uji signifikansi.

## Sitasi

Hibatulloh, F. R. (2026). *Netralitas yang dipertanyakan: Studi eksploratif perbandingan perspektif respons model AI generatif berbahasa Indonesia terhadap variasi framing prompt* [Karya ilmiah independen]. https://github.com/faizroyan12/netralitas-yang-dipertanyakan

## Karya Terkait

- **Studi 2 (protokol lanjutan, data belum terkumpul):** `studi2/PROTOCOL.md` — 28 prompt (4 topik × 7 varian, termasuk kontrol presuposisi **C** dan permintaan dua sisi **D**), 3 model, 252 respons, analisis inferensial.
- **Scoping review (karya baru):** Hibatulloh, F. R. (2026). *Sensitivitas prompt dan framing effect pada model bahasa besar: sebuah scoping review* [Protokol]. https://github.com/faizroyan12/-tinjauan-prompt-sensitivity-llm — memetakan literatur *prompt sensitivity* dan *framing effect* pada LLM, termasuk celah riset berbahasa Indonesia.

## Lisensi

Konten karya ini dilisensikan di bawah Creative Commons Attribution 4.0 International (CC BY 4.0). Lihat `LICENSE`.
