# Netflix Movies & TV Shows Data Cleaning

Pembersihan dataset Netflix Movies and TV Shows menggunakan Python dan Pandas di Jupyter Notebook.

## Ringkasan Proses

- Inspeksi data awal menggunakan `.info()`, `.describe()`, dan `.head()`
- Mengisi nilai kosong pada kolom teks (`director`, `cast`, `country`, `rating`) dengan `'Unknown'`
- Mengubah `date_added` ke format `datetime` (`NaT` untuk nilai kosong)
- Memisahkan kolom `duration` menjadi `duration_value` (`Int64`) dan `duration_unit` (`min` / `Season`)
- Menyimpan hasil bersih ke `cleaned_netflix_titles.csv`
https://roadmap.sh/projects/cleaning-netflix-dataset
## Instalasi

```bash
pip install pandas jupyter
```

## Cara Menjalankan

```bash
jupyter notebook
```

Buka `Analyst_netflix.ipynb` lalu jalankan seluruh cell secara berurutan.
