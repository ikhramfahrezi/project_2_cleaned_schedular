Project 2: Automated Transaction Data Cleaning

Deskripsi
Script ini secara otomatis membersihkan data transaksi harian dan menyimpannya ke folder baru. Task Scheduler akan menjalankannya tiap hari jam 07:00 pagi.

Struktur

project_2_clean_transaksi/
│── data/
│ └── transactions.csv
│── cleaned/
│ └── transactions_cleaned_2025xxxx.csv
│── clean_transactions.py

Rules Cleaning
- Hapus data duplikat
- Hapus baris kosong di kolom penting
- Format tanggal dan angka
- Rapikan kolom status

Otomatisasi
Gunakan **Task Scheduler** (Windows) untuk menjadwalkan script ini berjalan otomatis tiap hari jam 07:00.

Output
File bersih disimpan di folder `/cleaned/` dengan timestamp otomatis.
