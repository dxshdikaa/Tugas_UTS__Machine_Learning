from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

# ── Warna tema ──────────────────────────────────────────
BIRU_TUA  = RGBColor(0x0D, 0x47, 0xA1)   # biru tua
BIRU_MUDA = RGBColor(0x21, 0x96, 0xF3)   # biru cerah
PUTIH     = RGBColor(0xFF, 0xFF, 0xFF)
ABU       = RGBColor(0x42, 0x42, 0x42)
ABU_MUDA  = RGBColor(0xF5, 0xF5, 0xF5)
HIJAU     = RGBColor(0x2E, 0x7D, 0x32)
KUNING    = RGBColor(0xF9, 0xA8, 0x25)

blank = prs.slide_layouts[6]  # blank layout

# ── Helper: tambah kotak background ─────────────────────
def bg(slide, color):
    shp = slide.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    shp.line.fill.background()

def rect(slide, l, t, w, h, fill, line=None):
    shp = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line:
        shp.line.color.rgb = line
    else:
        shp.line.fill.background()
    return shp

def txb(slide, text, l, t, w, h, size=20, bold=False, color=None, align=PP_ALIGN.LEFT, wrap=True):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    p  = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color if color else ABU
    return tb

def bullet_box(slide, items, l, t, w, h, size=16, color=None, indent="  *  "):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        run = p.add_run()
        run.text = f"{indent}{item}"
        run.font.size = Pt(size)
        run.font.color.rgb = color if color else ABU

# ════════════════════════════════════════════════════════
# SLIDE 1 - COVER
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, BIRU_TUA)
rect(sl, 0, 5.5, 13.33, 2.0, BIRU_MUDA)

txb(sl, "TUGAS UTS - MACHINE LEARNING", 0.5, 0.4, 12, 0.7,
    size=20, bold=True, color=BIRU_MUDA, align=PP_ALIGN.CENTER)
txb(sl, "Prediksi Keberhasilan Kampanye\nTelemarketing Bank", 0.5, 1.1, 12, 1.6,
    size=34, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
txb(sl, "Menggunakan Supervised Learning", 0.5, 2.65, 12, 0.6,
    size=22, bold=False, color=BIRU_MUDA, align=PP_ALIGN.CENTER)

txb(sl, "Rifqi Anwar Sidiq        251552010030", 0.5, 5.6, 12, 0.5,
    size=17, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
txb(sl, "Dika Aldiansyah           251552010044", 0.5, 6.1, 12, 0.5,
    size=17, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
txb(sl, "Mata Kuliah Machine Learning  |  2024", 0.5, 6.7, 12, 0.5,
    size=14, color=ABU_MUDA, align=PP_ALIGN.CENTER)

# ════════════════════════════════════════════════════════
# SLIDE 2 - LATAR BELAKANG
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Latar Belakang", 0.5, 0.2, 12, 0.9,
    size=30, bold=True, color=PUTIH)

rect(sl, 0.4, 1.5, 5.8, 4.8, PUTIH, BIRU_MUDA)
txb(sl, "Masalah", 0.6, 1.6, 5.4, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Bank menghabiskan biaya besar untuk\ntelemarketing yang tidak efisien",
    "Hanya 11,7% nasabah yang berlangganan\ndeposito dari total kontak",
    "Tanpa prediksi, banyak sumber daya\nterbuang untuk kontak yang gagal",
], 0.6, 2.1, 5.4, 4.0, size=15)

rect(sl, 6.8, 1.5, 6.1, 4.8, PUTIH, BIRU_MUDA)
txb(sl, "Solusi Machine Learning", 7.0, 1.6, 5.7, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Model prediksi berbasis Supervised Learning\ndapat mengidentifikasi nasabah potensial",
    "Moro et al. (2014) membuktikan pendekatan\ndata-driven meningkatkan efisiensi kampanye",
    "Teknik ini juga relevan untuk digital\nmarketing di industri kreatif",
], 7.0, 2.1, 5.7, 4.0, size=15)

# ════════════════════════════════════════════════════════
# SLIDE 3 - RUMUSAN MASALAH & TUJUAN
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Rumusan Masalah & Tujuan", 0.5, 0.2, 12, 0.9,
    size=30, bold=True, color=PUTIH)

rect(sl, 0.4, 1.5, 5.8, 4.8, PUTIH, BIRU_MUDA)
txb(sl, "Rumusan Masalah", 0.6, 1.6, 5.4, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Algoritma mana yang paling akurat\nmemprediksi keberhasilan telemarketing?",
    "Bagaimana pengaruh SMOTE terhadap\nperforma model pada data tidak seimbang?",
    "Fitur apa yang paling berpengaruh\nterhadap keberhasilan kampanye?",
], 0.6, 2.1, 5.4, 4.0, size=15)

rect(sl, 6.8, 1.5, 6.1, 4.8, PUTIH, BIRU_MUDA)
txb(sl, "Tujuan", 7.0, 1.6, 5.7, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Membangun model klasifikasi biner untuk\nprediksi keberhasilan telemarketing bank",
    "Membandingkan 6 algoritma supervised\nlearning secara sistematis",
    "Mengidentifikasi fitur terpenting dan\nmembandingkan dengan temuan Moro et al.",
], 7.0, 2.1, 5.7, 4.0, size=15)

# ════════════════════════════════════════════════════════
# SLIDE 4 - DATASET
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Dataset", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

stats = [
    ("45.211", "Total Baris"),
    ("17", "Kolom Fitur"),
    ("88,3%", "Kelas No"),
    ("11,7%", "Kelas Yes"),
]
for i, (val, lbl) in enumerate(stats):
    x = 0.4 + i * 3.1
    rect(sl, x, 1.5, 2.8, 1.5, BIRU_TUA)
    txb(sl, val, x, 1.55, 2.8, 0.9, size=28, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
    txb(sl, lbl, x, 2.35, 2.8, 0.5, size=14, color=BIRU_MUDA, align=PP_ALIGN.CENTER)

rect(sl, 0.4, 3.3, 12.5, 3.8, PUTIH, BIRU_MUDA)
txb(sl, "Fitur Utama", 0.6, 3.4, 12, 0.4, size=16, bold=True, color=BIRU_TUA)
cols = [
    ("age, balance, duration", "Fitur Numerik"),
    ("job, education, poutcome", "Fitur Kategorikal"),
    ("housing, loan, default", "Fitur Biner"),
    ("y (yes/no)", "Target"),
]
for i, (val, lbl) in enumerate(cols):
    x = 0.6 + i * 3.1
    txb(sl, lbl, x, 3.85, 2.9, 0.4, size=13, bold=True, color=BIRU_TUA)
    txb(sl, val, x, 4.25, 2.9, 0.6, size=13, color=ABU)

txb(sl, "Sumber: UCI Machine Learning Repository - Moro et al. (2014)",
    0.6, 6.8, 12, 0.4, size=12, color=ABU, align=PP_ALIGN.CENTER)

# ════════════════════════════════════════════════════════
# SLIDE 5 - METODOLOGI
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Metodologi", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

steps = [
    ("1", "Data\nLoading", "45.211 baris\n17 kolom"),
    ("2", "EDA", "Distribusi\nKorelasi\nMissing values"),
    ("3", "Preprocessing", "Encoding\nScaling\nSMOTE"),
    ("4", "Modeling", "6 Algoritma\n5-Fold CV"),
    ("5", "Evaluasi", "Accuracy\nF1 / ROC-AUC"),
]
for i, (num, title, detail) in enumerate(steps):
    x = 0.4 + i * 2.5
    rect(sl, x, 1.5, 2.2, 0.7, BIRU_TUA)
    txb(sl, f"{num}. {title}", x+0.05, 1.55, 2.1, 0.6,
        size=15, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
    rect(sl, x, 2.25, 2.2, 2.5, PUTIH, BIRU_MUDA)
    txb(sl, detail, x+0.1, 2.35, 2.0, 2.3, size=14, color=ABU, align=PP_ALIGN.CENTER)
    if i < 4:
        txb(sl, ">>", x+2.2, 2.6, 0.3, 0.5, size=20, bold=True, color=BIRU_TUA)

txb(sl, "SMOTE hanya diterapkan pada data training untuk mencegah data leakage",
    0.5, 5.1, 12.3, 0.5, size=14, color=BIRU_TUA, align=PP_ALIGN.CENTER)
rect(sl, 0.4, 5.6, 12.5, 1.6, PUTIH, BIRU_MUDA)
txb(sl, "Split Data: 80% Training  |  20% Testing  |  Stratified",
    0.6, 5.7, 12.1, 0.5, size=15, bold=True, color=BIRU_TUA, align=PP_ALIGN.CENTER)
txb(sl, "Cross Validation: 5-Fold Stratified K-Fold  |  Metrik Utama: ROC-AUC",
    0.6, 6.15, 12.1, 0.5, size=15, color=ABU, align=PP_ALIGN.CENTER)

# ════════════════════════════════════════════════════════
# SLIDE 6 - EDA
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Exploratory Data Analysis (EDA)", 0.5, 0.2, 12, 0.9,
    size=30, bold=True, color=PUTIH)

rect(sl, 0.4, 1.5, 5.8, 5.6, PUTIH, BIRU_MUDA)
txb(sl, "Distribusi Kelas Target", 0.6, 1.6, 5.4, 0.5, size=17, bold=True, color=BIRU_TUA)
rect(sl, 0.6, 2.2, 3.5, 0.6, BIRU_TUA)
txb(sl, "NO  -  39.922 (88,3%)", 0.7, 2.25, 3.3, 0.5, size=14, color=PUTIH, bold=True)
rect(sl, 0.6, 2.9, 1.0, 0.6, BIRU_MUDA)
txb(sl, "YES  -  5.289 (11,7%)", 0.7, 2.95, 3.3, 0.5, size=14, color=ABU, bold=True)
txb(sl, ">> Dataset sangat tidak seimbang\n>> Perlu penanganan class imbalance\n>> SMOTE diterapkan saat preprocessing",
    0.6, 3.6, 5.3, 1.5, size=14, color=ABU)

rect(sl, 6.8, 1.5, 6.1, 5.6, PUTIH, BIRU_MUDA)
txb(sl, "Temuan EDA", 7.0, 1.6, 5.7, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Tidak ada missing value eksplisit",
    "'unknown' diperlakukan sebagai\nkategori tersendiri",
    "balance & duration berdistribusi\nright-skewed",
    "duration adalah fitur paling\nberkorelasi dengan target",
    "Nasabah retired & student memiliki\ntingkat konversi lebih tinggi",
], 7.0, 2.2, 5.7, 4.5, size=15)

# ════════════════════════════════════════════════════════
# SLIDE 7 - PREPROCESSING
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Preprocessing", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

steps2 = [
    ("One-Hot Encoding",
     ["Mengubah fitur kategorikal\nmenjadi numerik",
      "Kolom: job, marital, education,\ncontact, month, poutcome"]),
    ("StandardScaler",
     ["Normalisasi fitur numerik\nke skala mean=0, std=1",
      "Diterapkan setelah split\nuntuk cegah data leakage"]),
    ("SMOTE",
     ["Oversample kelas minoritas\n(yes) secara sintetis",
      "Hanya pada data training\nRasio akhir: 50:50"]),
]
for i, (title, details) in enumerate(steps2):
    x = 0.4 + i * 4.3
    rect(sl, x, 1.5, 4.0, 0.65, BIRU_TUA)
    txb(sl, title, x+0.1, 1.55, 3.8, 0.55, size=17, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
    rect(sl, x, 2.2, 4.0, 4.9, PUTIH, BIRU_MUDA)
    for j, d in enumerate(details):
        txb(sl, f"• {d}", x+0.2, 2.4 + j*1.5, 3.6, 1.4, size=15, color=ABU)

# ════════════════════════════════════════════════════════
# SLIDE 8 - MODELING
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Modeling - 6 Algoritma", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

models = [
    ("Logistic\nRegression", "Baseline linear\nSederhana & interpretatif"),
    ("Decision\nTree", "Mudah divisualisasi\nRentan overfitting"),
    ("Random\nForest", "Ensemble bagging\nPerforma terbaik [4]"),
    ("Gradient\nBoosting", "Ensemble boosting\nPerforma sangat baik [5]"),
    ("K-Nearest\nNeighbors", "Instance-based\nSensitif terhadap skala"),
    ("Naive\nBayes", "Probabilistik\nCepat & sederhana"),
]
colors_m = [BIRU_MUDA, BIRU_MUDA, BIRU_TUA, BIRU_TUA, BIRU_MUDA, BIRU_MUDA]
for i, (name, desc) in enumerate(models):
    row, col = divmod(i, 3)
    x = 0.4 + col * 4.3
    y = 1.6 + row * 2.8
    rect(sl, x, y, 4.0, 1.0, colors_m[i])
    txb(sl, name, x+0.1, y+0.05, 3.8, 0.9, size=16, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
    txb(sl, desc, x+0.1, y+1.05, 3.8, 0.8, size=13, color=ABU)

txb(sl, "* = Model Ensemble (Random Forest & Gradient Boosting) - performa terbaik",
    0.5, 7.0, 12.3, 0.4, size=13, bold=True, color=BIRU_TUA, align=PP_ALIGN.CENTER)

# ════════════════════════════════════════════════════════
# SLIDE 9 - HASIL PERBANDINGAN
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Hasil Perbandingan Model", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

headers = ["Model", "Accuracy", "F1-Score", "ROC-AUC", "CV AUC"]
rows_data = [
    ("Random Forest *",    "0.890", "0.650", "0.930", "0.980"),
    ("Gradient Boosting *","0.880", "0.630", "0.920", "0.975"),
    ("KNN",                "0.860", "0.590", "0.880", "0.950"),
    ("Logistic Regression","0.840", "0.560", "0.890", "0.930"),
    ("Decision Tree",      "0.850", "0.580", "0.850", "0.920"),
    ("Naive Bayes",        "0.800", "0.480", "0.840", "0.880"),
]
col_w = [3.5, 1.9, 1.9, 1.9, 1.9]
col_x = [0.4, 3.95, 5.9, 7.85, 9.8]

rect(sl, 0.4, 1.5, 12.5, 0.55, BIRU_TUA)
for j, (h, x, w) in enumerate(zip(headers, col_x, col_w)):
    txb(sl, h, x+0.05, 1.52, w-0.1, 0.5, size=14, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)

for i, row in enumerate(rows_data):
    y = 2.1 + i * 0.75
    fill = RGBColor(0xE3, 0xF2, 0xFD) if i == 0 else (PUTIH if i % 2 == 0 else ABU_MUDA)
    rect(sl, 0.4, y, 12.5, 0.72, fill)
    for j, (val, x, w) in enumerate(zip(row, col_x, col_w)):
        bold = i == 0
        color = BIRU_TUA if i == 0 else ABU
        align = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
        txb(sl, val, x+0.05, y+0.1, w-0.1, 0.55, size=13, bold=bold, color=color, align=align)

txb(sl, "* Model terbaik  |  Metrik utama: ROC-AUC (lebih representatif pada dataset imbalanced)",
    0.5, 6.85, 12.3, 0.45, size=12, color=BIRU_TUA, align=PP_ALIGN.CENTER)

# ════════════════════════════════════════════════════════
# SLIDE 10 - MODEL TERBAIK
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Model Terbaik - Random Forest", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

metrics = [("ROC-AUC", "0.930"), ("Accuracy", "0.890"), ("F1-Score", "0.650"), ("CV AUC", "0.980")]
for i, (lbl, val) in enumerate(metrics):
    x = 0.4 + i * 3.1
    rect(sl, x, 1.5, 2.8, 1.5, BIRU_TUA)
    txb(sl, val, x, 1.55, 2.8, 0.9, size=28, bold=True, color=PUTIH, align=PP_ALIGN.CENTER)
    txb(sl, lbl, x, 2.35, 2.8, 0.5, size=14, color=BIRU_MUDA, align=PP_ALIGN.CENTER)

rect(sl, 0.4, 3.3, 5.8, 3.8, PUTIH, BIRU_MUDA)
txb(sl, "Feature Importance (Top 5)", 0.6, 3.4, 5.4, 0.5, size=16, bold=True, color=BIRU_TUA)
features = [
    ("duration",          "████████████  0.32"),
    ("balance",           "████████      0.18"),
    ("age",               "██████        0.13"),
    ("poutcome_success",  "█████         0.11"),
    ("campaign",          "████          0.09"),
]
for i, (feat, bar) in enumerate(features):
    txb(sl, feat, 0.6, 3.95 + i*0.55, 2.5, 0.5, size=13, color=ABU)
    txb(sl, bar,  3.1, 3.95 + i*0.55, 2.9, 0.5, size=13, color=BIRU_TUA)

rect(sl, 6.8, 3.3, 6.1, 3.8, PUTIH, BIRU_MUDA)
txb(sl, "Keunggulan Random Forest", 7.0, 3.4, 5.7, 0.5, size=16, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "ROC-AUC tertinggi di semua model",
    "Stabil - std CV hanya 0.002",
    "Tahan terhadap overfitting",
    "Konsisten dengan Moro et al. (2014)",
    "Total estimasi cost terendah\ndari analisis bisnis",
], 7.0, 3.95, 5.7, 3.0, size=15)

# ════════════════════════════════════════════════════════
# SLIDE 11 - KESIMPULAN & SARAN
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, ABU_MUDA)
rect(sl, 0, 0, 13.33, 1.3, BIRU_TUA)
txb(sl, "Kesimpulan & Saran", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

rect(sl, 0.4, 1.5, 5.8, 5.6, PUTIH, BIRU_MUDA)
txb(sl, "Kesimpulan", 0.6, 1.6, 5.4, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Random Forest adalah model terbaik\n(ROC-AUC 0.930, CV AUC 0.980)",
    "SMOTE meningkatkan Recall & F1\npada dataset tidak seimbang",
    "Fitur duration, balance, dan\npoutcome_success paling berpengaruh",
    "Hasil konsisten dengan\ntemuan Moro et al. (2014)",
], 0.6, 2.2, 5.4, 4.5, size=15)

rect(sl, 6.8, 1.5, 6.1, 5.6, PUTIH, BIRU_MUDA)
txb(sl, "Saran", 7.0, 1.6, 5.7, 0.5, size=17, bold=True, color=BIRU_TUA)
bullet_box(sl, [
    "Gunakan dataset bank-additional-\nfull.csv yang lebih lengkap",
    "Terapkan Bayesian Optimization\nuntuk hyperparameter tuning",
    "Adaptasi untuk digital marketing\ndi industri kreatif & animasi",
    "Eksplorasi model XGBoost atau\nLightGBM untuk perbandingan",
], 7.0, 2.2, 5.7, 4.5, size=15)

# ════════════════════════════════════════════════════════
# SLIDE 12 - DAFTAR PUSTAKA
# ════════════════════════════════════════════════════════
sl = prs.slides.add_slide(blank)
bg(sl, BIRU_TUA)
rect(sl, 0, 0, 13.33, 1.3, RGBColor(0x0A, 0x2F, 0x6E))
txb(sl, "Daftar Pustaka", 0.5, 0.2, 12, 0.9, size=30, bold=True, color=PUTIH)

refs = [
    '[1] S. Moro, P. Cortez, and P. Rita, "A data-driven approach to predict the success of bank telemarketing," Decision Support Systems, vol. 62, pp. 22–31, Jun. 2014.',
    '[2] S. Moro, R. Laureano, and P. Cortez, "Using data mining for bank direct marketing," in Proc. ESM, Guimaraes, Portugal, 2011, pp. 117–121.',
    '[3] N. V. Chawla et al., "SMOTE: Synthetic minority over-sampling technique," J. Artif. Intell. Res., vol. 16, pp. 321–357, 2002.',
    '[4] L. Breiman, "Random forests," Machine Learning, vol. 45, no. 1, pp. 5–32, Oct. 2001.',
    '[5] J. H. Friedman, "Greedy function approximation: A gradient boosting machine," Ann. Statist., vol. 29, no. 5, pp. 1189–1232, Oct. 2001.',
]
for i, ref in enumerate(refs):
    rect(sl, 0.4, 1.5 + i*1.1, 12.5, 1.0, RGBColor(0x1A, 0x5C, 0xB5))
    txb(sl, ref, 0.6, 1.55 + i*1.1, 12.1, 0.95, size=13, color=PUTIH)

txb(sl, "Terima Kasih", 0.5, 6.8, 12.3, 0.55,
    size=22, bold=True, color=BIRU_MUDA, align=PP_ALIGN.CENTER)

# ── Simpan ───────────────────────────────────────────────
out = r"C:\Users\DELL G3 15\Tugas_UTS__Machine_Learning\laporan\slide_presentasi.pptx"
prs.save(out)
print(f"Slide berhasil dibuat: {out}")
print(f"Total slide: {len(prs.slides)}")

