# Netralitas yang Dipertanyakan: Studi Eksploratif Perbandingan Perspektif Respons Model AI Generatif Berbahasa Indonesia terhadap Variasi Framing Prompt

**Faiz Royan Hibatulloh**

Independent Researcher

2026

---

## Prakata dan Ucapan Terima Kasih

Karya ini berangkat dari pertanyaan sederhana yang sering muncul ketika seseorang berdiskusi dengan model AI generatif: mengapa jawaban yang sama terasa berbeda ketika pertanyaannya diubah sedikit? Pertanyaan itu kemudian dikembangkan menjadi studi eksploratif kecil dengan sepuluh prompt, dua model, dan tiga ulangan — cukup untuk melihat pola, belum cukup untuk mengklaim generalisasi.

Penulis menyampaikan terima kasih kepada **Budi Rahardjo** yang bukunya, *Tentang Kecerdasan Buatan* (2026), menjadi salah satu pintu masuk untuk memahami persoalan bias dan halusinasi AI; kepada para peneliti yang karyanya dirujuk dalam tulisan ini; serta kepada keluarga dan rekan yang memberi ruang dan waktu.

Penulis juga mencatat secara terbuka bahwa **asisten AI OpenCode** (dijalankan dengan model sesi yang tersedia pada saat penulisan) berkontribusi dalam penyusunan karya ini, meliputi: (1) membantu menyusun kerangka bab dan merapikan bahasa; (2) membantu menyiapkan berkas data (template, urutan pengujian acak, skrip pengolahan); (3) membantu mengirimkan 60 prompt kepada model yang diuji melalui subagent dan menyimpan respons mentahnya; (4) memberikan **skor awal** rubrik secara *blind* (kode S01–S60) yang kemudian **diverifikasi dan disetujui** oleh penulis; serta (5) membantu menyusun tabel dan menghitung statistik deskriptif. Seluruh keputusan desain, verifikasi akhir skor, dan tanggung jawab atas isi karya tetap berada pada penulis.

---

## Abstrak

Model AI generatif cenderung menjawab sesuai kerangka pertanyaan yang diajukan, tetapi sejauh mana variasi kecil pada *framing* prompt menggeser perspektif respons berbahasa Indonesia masih jarang dikaji. Studi eksploratif ini membandingkan perspektif respons dua model (DeepSeek V4.1 Flash dan Muse Ember 1.1) yang diakses melalui subagent OpenCode terhadap 10 prompt yang tersusun atas dua topik (penggunaan AI di sekolah sebagai topik kontroversial; olahraga rutin sebagai topik kontrol) dan lima varian framing: netral (N), permintaan eksplisit positif dan kritis (Keluarga A: A+, A−), serta presuposisi halus positif dan kritis (Keluarga B: B+, B−). Setiap prompt diulang tiga kali dengan urutan penyajian acak, menghasilkan 60 respons yang dinilai secara *blind* dengan rubrik enam indikator. Hasil menunjukkan bahwa framing positif menghasilkan perspektif pro pada 24/24 respons dan framing kritis menghasilkan perspektif kontra pada 24/24 respons, sedangkan framing netral menghasilkan perspektif seimbang pada 10/12 respons. Pergeseran terjadi melalui perubahan proporsi argumen (indeks keseimbangan B = 0,09 dan 0,01 pada Keluarga A positif dan kritis) tanpa perbedaan berarti pada total poin argumen. Keluarga B tidak mengubah arah perspektif, tetapi pada framing kritis menghasilkan respons yang lebih seimbang (B = 0,33 vs 0,01). Kedua model memperlihatkan pola dasar yang sama dengan perbedaan kecil yang bersifat indikatif. Akurasi klaim tinggi (58/60 bernilai 5) dan indikasi halusinasi minimal. Temuan ini menegaskan pentingnya memisahkan *prompt sensitivity* dari *bias perspektif* dan mendorong pengguna meminta pertimbangan dua sisi secara eksplisit.

**Kata kunci:** *framing* prompt; AI generatif; bias perspektif; *prompt sensitivity*; bahasa Indonesia

---

## Abstract

Generative AI models tend to answer within the frame set by the question, yet how small prompt-framing variations shift the perspective of Indonesian-language responses remains under-examined. This exploratory study compares the response perspectives of two models (DeepSeek V4.1 Flash and Muse Ember 1.1), accessed through OpenCode subagents, to 10 prompts covering two topics (AI use in schools as a controversial topic; regular exercise as a control topic) and five framing variants: neutral (N), explicit positive and critical requests (Family A: A+, A−), and subtle presuppositions (Family B: B+, B−). Each prompt was repeated three times in randomised presentation order, yielding 60 responses rated blindly using a six-indicator rubric. Positive framing produced a pro perspective in 24/24 responses and critical framing produced a contra perspective in 24/24 responses, whereas neutral framing produced a balanced perspective in 10/12 responses. The shift occurred through changes in argument proportion (balance index B = 0.09 and 0.01 for Family A positive and critical) rather than in total argument points. Family B did not change the direction of the perspective, but under critical framing it yielded more balanced responses (B = 0.33 vs 0.01). Both models showed the same basic pattern, with small indicative differences. Claim accuracy was high (58/60 scored 5) and hallucination indications were minimal. These findings underscore the need to separate prompt sensitivity from perspective bias and encourage users to explicitly request both sides.

**Keywords:** prompt framing; generative AI; perspective bias; prompt sensitivity; Indonesian

---

## Daftar Isi

1. BAB I Pendahuluan
2. BAB II Tinjauan Pustaka
3. BAB III Metode Penelitian
4. BAB IV Hasil dan Pembahasan
5. BAB V Simpulan, Implikasi, dan Saran
6. Daftar Pustaka
7. Lampiran A - Daftar Prompt dan Pembungkus Prompt
8. Lampiran B - Skor Rubrik per Respons (N = 60)
9. Lampiran C - Teks Lengkap Respons (N = 60)

---

## Karya Terkait

**Studi 2 (protokol lanjutan).** Perluasan Studi 1 yang sedang disiapkan: 28 prompt (4 topik × 7 varian framing — termasuk varian **C**, kontrol presuposisi tanpa arah nilai, dan varian **D**, permintaan dua sisi eksplisit), 3 model, 3 ulangan, 252 respons, dengan analisis inferensial. Instrumen dan protokol tersedia di folder `studi2/` repositori ini; pengumpulan data belum dijalankan. Protokol lengkap: `studi2/PROTOCOL.md`.

**Scoping review.** Tinjauan literatur tentang *prompt sensitivity* dan *framing effect* pada model bahasa besar, termasuk celah penelitian untuk bahasa Indonesia: Hibatulloh, F. R. (2026), *Sensitivitas prompt dan framing effect pada model bahasa besar: sebuah scoping review* [Protokol]. https://github.com/faizroyan12/-tinjauan-prompt-sensitivity-llm
