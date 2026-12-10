# TheSee — Search Engine

**TheSee** Merupakan program Mini Search Engine berbasis Command Line Interface (CLI) yang dikembangkan menggunakan Python. Program ini dirancang untuk mencari berita bertema bencana alam di Indonesia berdasarkan relevansi kata kunci yang dimasukkan pengguna.

TheSee menerapkan Text Preprocessing, Inverted Index, Cosine Similarity, dan BM25 untuk melakukan pencarian serta pemeringkatan dokumen berdasarkan relevansi.

Perhitungan matematis dan algoritma pengolahan teks diimplementasikan secara manual sebagai bagian dari pembelajaran Information Retrieval.

## Fitur

- **Text Preprocessing** — Mengolah teks berita dan query pengguna agar dapat digunakan dalam proses pencarian.
- **Inverted Index** — Membuat pemetaan antara kata dan daftar ID dokumen yang mengandung kata tersebut.
- **Term Frequency (TF)** — Menghitung frekuensi kemunculan kata dalam teks.
- **Document Frequency (DF)** — Menghitung jumlah dokumen yang mengandung suatu kata.
- **Inverse Document Frequency (IDF)** — Menghitung tingkat kepentingan kata dalam keseluruhan koleksi dokumen.
- **TF-IDF** — Memberikan bobot pada kata berdasarkan frekuensi dan tingkat kepentingannya.
- **Cosine Similarity** — Mengukur kemiripan antara vektor query dan dokumen.
- **BM25** — Menghitung relevansi dokumen berdasarkan frekuensi kata dan panjang dokumen.
- **Search Result Ranking** — Mengurutkan hasil pencarian berdasarkan skor relevansi.

## Teknologi yang Digunakan

| Teknologi | Keterangan |
|---|---|
| Python | Bahasa pemrograman utama |
| CLI | Antarmuka program berbasis terminal |


## Konfigurasi dan Persyaratan

Sebelum menjalankan TheSee, pastikan perangkat telah memenuhi persyaratan berikut:

- Python 3.x
- Git (opsional, jika melakukan cloning repository)
- Terminal atau Command Prompt
- Visual Studio Code (opsional, untuk pengembangan)

## Instalasi

### 1. Clone repository

```bash
git clone https://github.com/UbayCloud/Search-Engine.git
```

### 2. Masuk ke direktori proyek

```bash
cd Search-Engine
```

### 3. Pastikan Python telah terinstal

```bash
python --version
```

Jika perintah tersebut tidak tersedia, coba:

```bash
py --version
```

## Cara Menjalankan Program

Jalankan program melalui terminal dari direktori utama proyek.

```bash
python main.py
```

Jika menggunakan Windows dan perintah `python` tidak tersedia, gunakan:

```bash
py main.py
```

Setelah program dijalankan, ikuti instruksi yang ditampilkan pada terminal dan masukkan kata kunci pencarian yang ingin dicari.

## Struktur Proyek

```text
TugasAkhirAlpro/
│
├── database/
│   └── berita.py
│
├── engine/
│   │── funtions.py
│   ├── preprocessing.py
│   ├── cosine.py
│   ├── bm25.py
│   └── invertedIndex.py
|
├── main.py
└── README.md
```



## Alur Pencarian

## Alur Pencarian

1. Pengguna memasukkan kata kunci pencarian.
2. Query pengguna melalui tahap Text Preprocessing.
3. Seluruh dokumen berita melalui tahap Text Preprocessing.
4. Program membangun Inverted Index berdasarkan token setiap dokumen.
5. Program mengambil kandidat dokumen berdasarkan kata-kata dalam query menggunakan Inverted Index.
6. ID kandidat dicocokkan dengan dokumen asli untuk mendapatkan data dokumen yang akan diproses.
7. Cosine Similarity dan BM25 menghitung skor relevansi terhadap dokumen kandidat.
8. Program mengurutkan dokumen berdasarkan skor relevansi.
9. Hasil pencarian ditampilkan berdasarkan peringkat tertinggi.

## Tujuan Proyek

Proyek ini dikembangkan sebagai implementasi pembelajaran algoritma dan pemrograman, khususnya dalam memahami pengolahan teks, struktur data, algoritma pencarian, dan penerapan perhitungan matematis dalam Information Retrieval.

## Developer

- **Ubay**
- **Lyra**

---

*TheSee — Finding Information Through Algorithm.*
