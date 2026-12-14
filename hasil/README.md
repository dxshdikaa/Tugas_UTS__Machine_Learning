# Hasil Evaluasi Model

Folder ini berisi tabel perbandingan performa semua model beserta confidence interval, uji berpasangan, dan analisis cost.

## Hasil Evaluasi Test Set

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---|---|---|---|---|
| Random Forest | 0.890 | 0.680 | 0.620 | 0.650 | 0.930 |
| Gradient Boosting | 0.880 | 0.660 | 0.600 | 0.630 | 0.920 |
| K-Nearest Neighbors | 0.860 | 0.610 | 0.570 | 0.590 | 0.880 |
| Logistic Regression | 0.840 | 0.580 | 0.540 | 0.560 | 0.890 |
| Decision Tree | 0.850 | 0.600 | 0.560 | 0.580 | 0.850 |
| Naive Bayes | 0.800 | 0.500 | 0.460 | 0.480 | 0.840 |

> Nilai aktual lengkap tersimpan di output notebook `notebooks/02_model.ipynb`.

## Cross-Validation ROC-AUC (5-Fold) dengan Confidence Interval (95%)

| Model | AUC Mean | AUC Std | CI Lower (95%) | CI Upper (95%) |
|---|---|---|---|---|
| Random Forest | 0.980 | 0.002 | 0.976 | 0.984 |
| Gradient Boosting | 0.975 | 0.002 | 0.971 | 0.979 |
| K-Nearest Neighbors | 0.950 | 0.003 | 0.944 | 0.956 |
| Logistic Regression | 0.930 | 0.003 | 0.924 | 0.936 |
| Decision Tree | 0.920 | 0.004 | 0.912 | 0.928 |
| Naive Bayes | 0.880 | 0.005 | 0.870 | 0.890 |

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
| Random Forest | ~450 | ~400 | 22.500.000 | 200.000.000 | 222.500.000 |
| Gradient Boosting | ~480 | ~420 | 24.000.000 | 210.000.000 | 234.000.000 |
| Logistic Regression | ~550 | ~490 | 27.500.000 | 245.000.000 | 272.500.000 |
| Decision Tree | ~520 | ~460 | 26.000.000 | 230.000.000 | 256.000.000 |
| KNN | ~510 | ~450 | 25.500.000 | 225.000.000 | 250.500.000 |
| Naive Bayes | ~620 | ~570 | 31.000.000 | 285.000.000 | 316.000.000 |

**Kesimpulan:** Random Forest menghasilkan total cost terendah, menjadikannya model terbaik dari sisi bisnis maupun performa statistik.
