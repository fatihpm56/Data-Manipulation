# Data Manipulation

Manipulasi dan analisis data karyawan menggunakan Python (pandas) untuk mendukung keputusan HR.

**Penulis:** Fatih Putra Maulana

## Latar belakang bisnis

HR Department membutuhkan gambaran tentang komposisi karyawan, sebaran gaji, dan pola perekrutan sebagai dasar pengambilan keputusan. Dataset berisi 1.350 karyawan dengan enam kolom: ID, nama, departemen, gaji, kota, dan tanggal bergabung (3 Januari 2020 sampai 27 Desember 2024).

## Problem bisnis

HR belum memiliki ringkasan yang menunjukkan apakah gaji sebanding antar departemen dan sejalan dengan masa kerja, serta seberapa cepat jumlah karyawan bertambah.

## Pertanyaan bisnis

1. Departemen mana yang memiliki rata-rata gaji tertinggi?
2. Kota mana yang memiliki total gaji terbesar?
3. Berapa persen karyawan yang termasuk kategori High Salary?
4. Apakah karyawan dengan masa kerja lebih lama cenderung memiliki gaji lebih tinggi?

## Analisis

### Tahapan

1. Eksplorasi awal: struktur data, tipe kolom, dan statistik deskriptif.
2. Seleksi, filtering, dan sorting.
3. Agregasi dengan `groupby()` dan `agg()`.
4. Manipulasi datetime: tahun, bulan, hari, nama bulan, dan masa kerja.
5. Transformasi: Min-Max Scaling, Z-Score, dan pengelompokan level gaji.
6. Feature engineering.

Data tidak memiliki missing value maupun `employee_id` ganda. Rata-rata gaji Rp14,80 juta dengan median Rp14,74 juta, dalam rentang Rp7,50 juta sampai Rp21,98 juta.

### 1. Gaji per departemen

| Departemen | Karyawan | Rata-rata | Median |
|---|---:|---:|---:|
| Sales | 227 | Rp15,24 juta | Rp15,06 juta |
| HR | 225 | Rp14,92 juta | Rp15,37 juta |
| IT | 196 | Rp14,78 juta | Rp14,95 juta |
| Marketing | 237 | Rp14,69 juta | Rp14,60 juta |
| Finance | 228 | Rp14,63 juta | Rp14,53 juta |
| Operations | 237 | Rp14,55 juta | Rp14,22 juta |

### 2. Total gaji per kota

| Kota | Karyawan | Total gaji |
|---|---:|---:|
| Makassar | 191 | Rp2,80 miliar |
| Palembang | 180 | Rp2,63 miliar |
| Yogyakarta | 175 | Rp2,60 miliar |
| Bandung | 168 | Rp2,53 miliar |
| Medan | 167 | Rp2,49 miliar |
| Jakarta | 167 | Rp2,49 miliar |
| Semarang | 155 | Rp2,27 miliar |
| Surabaya | 147 | Rp2,18 miliar |

### 3. Level gaji

| Level | Batas | Karyawan | Persentase |
|---|---|---:|---:|
| High | di atas Rp15 juta | 650 | 48,1% |
| Medium | Rp10 juta sampai Rp15 juta | 471 | 34,9% |
| Low | di bawah Rp10 juta | 229 | 17,0% |

190 karyawan bergaji di atas Rp20 juta, dan tidak ada yang di bawah Rp5 juta.

### 4. Masa kerja dan perekrutan

| Tahun bergabung | Karyawan | Rata-rata gaji |
|---|---:|---:|
| 2020 | 242 | Rp14,90 juta |
| 2021 | 248 | Rp14,96 juta |
| 2022 | 268 | Rp14,59 juta |
| 2023 | 294 | Rp14,47 juta |
| 2024 | 298 | Rp15,10 juta |

Korelasi antara masa kerja (hari) dan gaji sekitar 0,01.

## Insight

- **Sales** memiliki rata-rata gaji tertinggi, tetapi selisihnya dengan Operations hanya sekitar Rp0,70 juta. Perbedaan antar departemen kecil.
- **Makassar** memiliki total gaji terbesar karena karyawannya paling banyak. Rata-rata tertinggi justru di Bandung (Rp15,03 juta).
- Hampir separuh karyawan berada di level **High**.
- **Masa kerja tidak berkaitan dengan gaji.** Karyawan yang bergabung tahun 2024 memiliki rata-rata gaji tertinggi.
- Jumlah karyawan yang bergabung **naik setiap tahun**, dari 242 pada 2020 menjadi 298 pada 2024.

## Rekomendasi action

| Prioritas | Action | Dasar | Ukuran keberhasilan |
|---|---|---|---|
| 1 | Tinjau struktur dan skala gaji, termasuk aturan kenaikan berkala | Masa kerja tidak berkaitan dengan gaji | Skala gaji terdokumentasi dan diterapkan |
| 2 | Periksa kesetaraan gaji karyawan level Low pada peran sebanding | 229 karyawan bergaji di bawah Rp10 juta | Selisih tanpa alasan yang jelas berkurang |
| 3 | Pantau retensi karyawan lama | Risiko ketidakpuasan bila gaji karyawan baru lebih tinggi | Turnover karyawan lama |
| 4 | Sesuaikan kapasitas onboarding | Perekrutan naik setiap tahun | Waktu adaptasi karyawan baru |
| 5 | Lengkapi data jabatan, level, dan kinerja | Gaji belum bisa dijelaskan dengan data yang ada | Data tersedia untuk analisis lanjutan |

## Keterbatasan

- Tidak ada data jabatan, level, pendidikan, atau kinerja.
- Tidak ada data karyawan keluar, sehingga retensi belum bisa diukur.
- Masa kerja dihitung terhadap tahun atau tanggal bergabung terbaru di dataset, bukan tanggal hari ini.

## Isi project

| File | Keterangan |
|---|---|
| [data_manipulation.ipynb](data_manipulation.ipynb) | Notebook beserta hasil eksekusi |
| [data_manipulation.py](data_manipulation.py) | Versi script |
| [employee_data_assignment.csv](employee_data_assignment.csv) | Dataset |
| [requirements.txt](requirements.txt) | Library yang dibutuhkan |

## Cara menjalankan

```bash
pip install -r requirements.txt
jupyter notebook data_manipulation.ipynb
```
