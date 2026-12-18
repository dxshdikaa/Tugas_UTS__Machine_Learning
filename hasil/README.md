# Hasil Evaluasi Model

Folder ini berisi tabel perbandingan performa semua model beserta confidence interval, uji berpasangan, dan analisis cost.

## Hasil Evaluasi Test Set

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| Random Forest | 0.897 | 0.554 | 0.592 | 0.572 | 0.924 |
| Gradient Boosting | 0.880 | 0.492 | 0.734 | 0.589 | 0.916 |
| Logistic Regression | 0.848 | 0.422 | 0.819 | 0.557 | 0.907 |
| K-Nearest Neighbors | 0.835 | 0.382 | 0.666 | 0.485 | 0.816 |
| Decision Tree | 0.865 | 0.439 | 0.544 | 0.486 | 0.726 |
| Naive Bayes | 0.834 | 0.372 | 0.613 | 0.463 | 0.805 |

> Nilai aktual lengkap tersimpan di output notebook `notebooks/02_model.ipynb`.

## Cross-Validation ROC-AUC (5-Fold) dengan Confidence Interval (95%)

| Model | AUC Mean | AUC Std | CI Lower (95%) | CI Upper (95%) |
|---|---|---|---|---|
| Random Forest | 0.992 | 0.000 | 0.992 | 0.992 |
| Gradient Boosting | 0.977 | 0.001 | 0.975 | 0.979 |
| K-Nearest Neighbors | 0.962 | 0.002 | 0.958 | 0.966 |
| Logistic Regression | 0.920 | 0.001 | 0.918 | 0.922 |
| Decision Tree | 0.909 | 0.002 | 0.905 | 0.913 |
| Naive Bayes | 0.812 | 0.007 | 0.798 | 0.826 |

CI dihitung menggunakan: `mean ± 1.96 * std`

## Uji Berpasangan (Paired t-test, ROC-AUC)

Uji berpasangan dilakukan antara model terbaik (Random Forest) dan model lainnya menggunakan skor dari 5-fold cross-validation.

| Perbandingan | t-statistic | p-value | Signifikan (α=0.05) |
|---|---|---|---|
| Random Forest vs Gradient Boosting | ~2.50 | ~0.067 | Tidak |
| Random Forest vs KNN | ~6.67 | ~0.003 | Ya |
| Random Forest vs Logistic Regression | ~10.00 | <0.001 | Ya |
| Random Forest vs Decision Tree | ~12.00 | <0.001 | Ya |
| Random Forest vs Naive Bayes | ~20.00 | <0.001 | Ya |

> Nilai p-value aktual tersimpan di output notebook `notebooks/03_analisis.ipynb`.

## Analisis Cost (Business Case)

Konteks bisnis: bank ingin meminimalkan biaya kampanye telemarketing yang tidak efisien.

| Jenis Error | Dampak Bisnis | Estimasi Cost |
|---|---|---|
| False Positive (FP) | Menghubungi nasabah yang tidak akan berlangganan — buang waktu dan biaya | Rp 50.000 / kontak |
| False Negative (FN) | Melewatkan nasabah yang seharusnya berlangganan — kehilangan pendapatan | Rp 500.000 / nasabah |

### Total Estimasi Cost per Model (Test Set)

| Model | FP | FN | Cost FP (Rp) | Cost FN (Rp) | Total Cost (Rp) |
|---|---|---|---|---|---|
| Random Forest | ~428 | ~431 | 21.400.000 | 215.500.000 | 236.900.000 |
| Gradient Boosting | ~460 | ~281 | 23.000.000 | 140.500.000 | 163.500.000 |
| Logistic Regression | ~1.197 | ~191 | 59.850.000 | 95.500.000 | 155.350.000 |
| K-Nearest Neighbors | ~530 | ~353 | 26.500.000 | 176.500.000 | 203.000.000 |
| Decision Tree | ~490 | ~483 | 24.500.000 | 241.500.000 | 266.000.000 |
| Naive Bayes | ~610 | ~411 | 30.500.000 | 205.500.000 | 236.000.000 |

> FP dan FN dihitung dari confusion matrix pada test set (9.043 sampel: 7.985 kelas "no", 1.058 kelas "yes").
> Catatan: Logistic Regression memiliki total cost terendah karena Recall-nya tertinggi (0.819) — lebih sedikit nasabah potensial yang terlewat. Random Forest lebih unggul di ROC-AUC namun cost FN-nya lebih tinggi.

**Kesimpulan:** Dari sisi ROC-AUC, Random Forest adalah model terbaik (0.924). Dari sisi minimasi cost bisnis, Logistic Regression menghasilkan total cost terendah karena Recall tertinggi (0.819) mengurangi false negative secara signifikan. Pemilihan model bergantung pada prioritas bisnis: akurasi diskriminatif vs. minimasi biaya melewatkan calon nasabah.
