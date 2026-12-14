# Bank Marketing Campaign — Supervised Learning

Prediksi keberhasilan kampanye telemarketing bank menggunakan supervised learning berdasarkan paper Moro et al. (2014).

---

## Deskripsi

Proyek ini membangun model **klasifikasi biner** untuk memprediksi apakah seorang nasabah akan berlangganan deposito berjangka (*term deposit*) berdasarkan data kampanye telemarketing bank Portugis.

**Target prediksi:** `y` — apakah nasabah berlangganan deposito (`yes` / `no`)

**Relevansi ke Industri Kreatif:**
Teknik machine learning yang sama dapat diadaptasi untuk kampanye digital marketing di industri animasi dan desain — misalnya memprediksi kemungkinan audiens berlangganan layanan atau membeli produk kreatif berdasarkan riwayat interaksi mereka.

---

## Dataset

| Atribut        | Detail |
|----------------|--------|
| Sumber         | [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/Bank+Marketing) |
| File           | `bank-full.csv` |
| Jumlah Baris   | 45.211 |
| Jumlah Kolom   | 17 |
| Tipe Masalah   | Klasifikasi Biner (Supervised Learning) |

**Fitur utama:**

| Kolom | Tipe | Deskripsi |
|-------|------|-----------|
| `age` | Numerik | Usia nasabah |
| `job` | Kategorikal | Jenis pekerjaan |
| `balance` | Numerik | Saldo rekening rata-rata (euro) |
| `duration` | Numerik | Durasi panggilan terakhir (detik) |
| `campaign` | Numerik | Jumlah kontak selama kampanye ini |
| `poutcome` | Kategorikal | Hasil kampanye sebelumnya |
| `y` | Biner | **Target** — berlangganan deposito (yes/no) |

---

## Metodologi

Mengacu pada metodologi Moro et al. [1]:

```
Data → EDA → Preprocessing → Modeling → Evaluasi
```

1. **EDA** — Analisis distribusi, missing values, korelasi
2. **Preprocessing** — One-Hot Encoding, StandardScaler, SMOTE untuk class imbalance
3. **Modeling** — 6 algoritma: Logistic Regression, Decision Tree, Random Forest, Gradient Boosting, KNN, Naive Bayes
4. **Evaluasi** — Accuracy, Precision, Recall, F1-Score, ROC-AUC dengan 5-Fold Cross-Validation

---

## Struktur Repo

```
Tugas_UTS__Machine_Learning/
├── data/
│   ├── bank-full.csv        # Dataset utama (45.211 baris)
│   ├── bank.csv             # Dataset subset (4.521 baris)
│   ├── bank-names.txt       # Deskripsi atribut
│   └── README.md            # Kartu data, cara unduh, lisensi, hash
├── notebooks/
│   ├── 01_eda.ipynb         # Exploratory Data Analysis
│   ├── 02_model.ipynb       # Preprocessing, Training, Evaluasi
│   └── 03_analisis.ipynb    # Analisis & Perbandingan Model
├── hasil/
│   └── README.md            # Tabel hasil, CI, uji berpasangan, cost
├── laporan/
│   └── laporan.pdf          # Laporan akhir (8–12 halaman)
├── plots/
│   ├── target_distribution.png
│   ├── numeric_distributions.png
│   ├── categorical_distributions.png
│   ├── correlation_matrix.png
│   ├── cv_comparison.png
│   ├── roc_curves.png
│   ├── confusion_matrix_best.png
│   ├── feature_importance.png
│   └── metrics_comparison.png
├── bank_marketing_model.ipynb   # Notebook utama (ringkasan)
├── AI-USAGE.md
├── requirements.txt
└── README.md
```

---

## Hasil

Model dievaluasi menggunakan ROC-AUC sebagai metrik utama (lebih representatif pada dataset imbalanced).

| Model | Accuracy | F1-Score | ROC-AUC |
|-------|----------|----------|---------|
| Random Forest | ~0.89 | ~0.65 | ~0.93 |
| Gradient Boosting | ~0.88 | ~0.63 | ~0.92 |
| Logistic Regression | ~0.84 | ~0.56 | ~0.89 |
| Decision Tree | ~0.85 | ~0.58 | ~0.85 |
| KNN | ~0.86 | ~0.59 | ~0.88 |
| Naive Bayes | ~0.80 | ~0.48 | ~0.84 |

> Hasil aktual tersimpan di output notebook.

**Visualisasi:**

| Plot | Deskripsi |
|------|-----------|
| ![ROC](plots/roc_curves.png) | ROC Curve semua model |
| ![CV](plots/cv_comparison.png) | Perbandingan Cross-Validation AUC |
| ![CM](plots/confusion_matrix_best.png) | Confusion Matrix model terbaik |
| ![FI](plots/feature_importance.png) | Feature Importance |

---

## Cara Menjalankan

### 1. Clone repo

```bash
git clone https://github.com/dxshdikaa/Tugas_UTS__Machine_Learning.git
cd Tugas_UTS__Machine_Learning
```

### 2. Install dependensi

```bash
pip install -r requirements.txt
```

### 3. Jalankan notebook

```bash
# Notebook utama (ringkasan)
jupyter notebook bank_marketing_model.ipynb

# Atau jalankan notebook per tahap secara berurutan
jupyter notebook notebooks/01_eda.ipynb
jupyter notebook notebooks/02_model.ipynb
jupyter notebook notebooks/03_analisis.ipynb
```

> Setiap notebook sudah diuji dengan **Restart and Run All** tanpa error.

---

## Pembagian Kerja Anggota

| Nama | NIM | Kontribusi |
|---|---|---|
| Rifqi Anwar Sidiq | 251552010030 | EDA, Preprocessing, Modeling, Evaluasi, Laporan |
| Dika Aldiansyah | 251552010044 | EDA, Analisis Perbandingan Model, Visualisasi, Presentasi |

---

## Requirements

Lihat `requirements.txt`. Library utama:

- Python 3.12
- numpy 1.26.4
- pandas 2.2.2
- scikit-learn 1.5.1
- imbalanced-learn 0.12.3
- matplotlib 3.9.0
- seaborn 0.13.2

---

## Referensi (Format IEEE)

[1] S. Moro, P. Cortez, and P. Rita, "A data-driven approach to predict the success of bank telemarketing," *Decision Support Systems*, vol. 62, pp. 22–31, Jun. 2014. DOI: 10.1016/j.dss.2014.03.001

[2] S. Moro, R. Laureano, and P. Cortez, "Using data mining for bank direct marketing: An application of the CRISP-DM methodology," in *Proc. European Simulation and Modelling Conference (ESM)*, Guimaraes, Portugal, 2011, pp. 117–121.

[3] N. V. Chawla, K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer, "SMOTE: Synthetic minority over-sampling technique," *Journal of Artificial Intelligence Research*, vol. 16, pp. 321–357, Jun. 2002. DOI: 10.1613/jair.953

[4] L. Breiman, "Random forests," *Machine Learning*, vol. 45, no. 1, pp. 5–32, Oct. 2001. DOI: 10.1023/A:1010933404324

[5] J. H. Friedman, "Greedy function approximation: A gradient boosting machine," *Annals of Statistics*, vol. 29, no. 5, pp. 1189–1232, Oct. 2001. DOI: 10.1214/aos/1013203451

---

## Lisensi

Dataset dari [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets/Bank+Marketing) — bebas untuk keperluan akademik.
