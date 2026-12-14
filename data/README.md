# Dataset Bank Marketing

## Kartu Data

| Atribut | Detail |
|---|---|
| Nama Dataset | Bank Marketing Dataset |
| Sumber | UCI Machine Learning Repository |
| URL | https://archive.ics.uci.edu/dataset/222/bank+marketing |
| Peneliti | S. Moro, P. Cortez, P. Rita (2014) |
| Jumlah Baris | 45.211 (bank-full.csv) / 4.521 (bank.csv) |
| Jumlah Kolom | 17 |
| Tipe Masalah | Binary Classification |
| Target | `y` — berlangganan deposito berjangka (yes/no) |
| Rasio Kelas | 88,3% no : 11,7% yes |

## Cara Mengunduh Dataset

Dataset tersedia secara publik di UCI Machine Learning Repository. Gunakan salah satu cara berikut:

### Cara 1 — Unduh manual
1. Buka https://archive.ics.uci.edu/dataset/222/bank+marketing
2. Klik tombol **Download**
3. Ekstrak file ZIP
4. Salin `bank-full.csv` dan `bank.csv` ke folder `data/`

### Cara 2 — Unduh via terminal
```bash
# Menggunakan wget
wget https://archive.ics.uci.edu/static/public/222/bank+marketing.zip -O bank_marketing.zip
unzip bank_marketing.zip -d data/

# Atau menggunakan curl
curl -L "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip" -o bank_marketing.zip
unzip bank_marketing.zip -d data/
```

## Daftar File

| File | Keterangan | Baris |
|---|---|---|
| `bank-full.csv` | Dataset lengkap — digunakan dalam eksperimen | 45.211 |
| `bank.csv` | Dataset subset untuk eksplorasi cepat | 4.521 |
| `bank-names.txt` | Deskripsi lengkap setiap atribut dataset | — |

## Format Data

- Pemisah kolom: titik koma (`;`)
- Encoding: UTF-8
- Tipe masalah: Binary Classification
- Jumlah kelas target: 2 (`yes` / `no`)

## Atribut Dataset

| Kolom | Tipe | Deskripsi |
|---|---|---|
| `age` | Numerik | Usia nasabah |
| `job` | Kategorikal | Jenis pekerjaan |
| `marital` | Kategorikal | Status pernikahan |
| `education` | Kategorikal | Tingkat pendidikan |
| `default` | Biner | Memiliki kredit macet? |
| `balance` | Numerik | Saldo rekening rata-rata (euro) |
| `housing` | Biner | Memiliki KPR? |
| `loan` | Biner | Memiliki pinjaman pribadi? |
| `contact` | Kategorikal | Jenis kontak komunikasi |
| `day` | Numerik | Hari terakhir dihubungi (dalam bulan) |
| `month` | Kategorikal | Bulan terakhir dihubungi |
| `duration` | Numerik | Durasi panggilan terakhir (detik) |
| `campaign` | Numerik | Jumlah kontak selama kampanye ini |
| `pdays` | Numerik | Hari sejak kontak kampanye sebelumnya (-1 = belum pernah) |
| `previous` | Numerik | Jumlah kontak sebelum kampanye ini |
| `poutcome` | Kategorikal | Hasil kampanye sebelumnya |
| `y` | Biner | **Target** — berlangganan deposito (yes/no) |

## Hash Integritas File (SHA-256)

| File | SHA-256 |
|---|---|
| `bank-full.csv` | `ADA45D7C04AC65E4BF1A0A27996E73510848C28095DD40DF9F5D4C153AF67931` |
| `bank.csv` | `809288F2221D024B3E03AF633DECB5C677A4157DF8FC5D64E1D96F35B8378571` |
| `bank-names.txt` | `3899A77082573ED676A7DFCE3765A5307915C7F11B1FE2F6F55FD3C5467C12F7` |

Verifikasi hash di terminal:
```bash
# Linux/macOS
sha256sum data/bank-full.csv

# Windows PowerShell
Get-FileHash data\bank-full.csv -Algorithm SHA256
```

## Lisensi

Dataset ini bersumber dari UCI Machine Learning Repository dan bebas digunakan untuk keperluan **akademik dan penelitian non-komersial**.

Kutipan wajib:
> S. Moro, P. Cortez, and P. Rita, "A data-driven approach to predict the success of bank telemarketing," *Decision Support Systems*, vol. 62, pp. 22–31, Jun. 2014. DOI: 10.1016/j.dss.2014.03.001
