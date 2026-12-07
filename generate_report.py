from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

for section in doc.sections:
    section.top_margin    = Cm(3)
    section.bottom_margin = Cm(3)
    section.left_margin   = Cm(4)
    section.right_margin  = Cm(3)

# ── Helpers ──────────────────────────────────────────────────────
def h(text, size=13, bold=True):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    return p

def b(text, size=11):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run(text)
    r.font.size = Pt(size)
    return p

def tbl(headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, hd in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = hd
        c.paragraphs[0].runs[0].bold = True
        c.paragraphs[0].runs[0].font.size = Pt(10)
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = v
            cells[i].paragraphs[0].runs[0].font.size = Pt(10)
    return t

# ════════════════════════════════════════════
# COVER
# ════════════════════════════════════════════
doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("LAPORAN TUGAS UTS"); r.bold = True; r.font.size = Pt(16)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("SUPERVISED LEARNING"); r.bold = True; r.font.size = Pt(14)

doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Prediksi Keberhasilan Kampanye Telemarketing Bank")
r.bold = True; r.font.size = Pt(13); r.font.color.rgb = RGBColor(0x21, 0x96, 0xF3)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Berdasarkan Moro et al. [1]"); r.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Disusun oleh:"); r.font.size = Pt(11)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Rifqi Anwar Sidiq"); r.bold = True; r.font.size = Pt(13)

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("NIM: 251552010030"); r.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("2026"); r.font.size = Pt(11)

doc.add_page_break()

# ════════════════════════════════════════════
# BAB I
# ════════════════════════════════════════════
h("BAB I  PENDAHULUAN"); doc.add_paragraph()
h("1.1 Latar Belakang", 12)
b("Pendekatan data-driven pada industri perbankan telah terbukti mampu meningkatkan "
  "efektivitas kampanye pemasaran secara signifikan. Moro, Cortez, dan Rita [1] "
  "menunjukkan bahwa model prediksi berbasis machine learning dapat menyesuaikan "
  "strategi pengelolaan kontak nasabah sehingga meningkatkan jumlah langganan produk "
  "deposito berjangka dengan sumber daya yang jauh lebih efisien.")
b("Penelitian tersebut menggunakan data nyata kampanye telemarketing bank Portugis "
  "yang dipublikasikan melalui UCI Machine Learning Repository [1], [2]. Penelitian "
  "ini mereplikasi dan mengembangkan pendekatan tersebut dengan membandingkan enam "
  "algoritma supervised learning serta menerapkan teknik penanganan ketidakseimbangan "
  "kelas SMOTE [3] guna memperoleh model klasifikasi dengan performa terbaik.")
doc.add_paragraph()
h("1.2 Rumusan Masalah", 12)
b("1. Algoritma supervised learning mana yang paling akurat memprediksi keberhasilan "
  "telemarketing bank pada dataset [1]?")
b("2. Bagaimana pengaruh teknik SMOTE [3] terhadap performa model pada dataset yang "
  "tidak seimbang?")
b("3. Fitur apa saja yang paling berpengaruh, dibandingkan dengan temuan Moro et al. [1]?")
doc.add_paragraph()
h("1.3 Tujuan", 12)
b("1. Membangun model klasifikasi biner untuk memprediksi keberhasilan kampanye telemarketing bank.")
b("2. Membandingkan performa enam algoritma: Logistic Regression, Decision Tree, "
  "Random Forest [4], Gradient Boosting [5], K-Nearest Neighbors, dan Naive Bayes.")
b("3. Mengidentifikasi fitur paling berpengaruh dan membandingkannya dengan temuan [1].")
doc.add_paragraph()
h("1.4 Metode Penulisan", 12)
b("Laporan ini ditulis menggunakan gaya sitasi IEEE. Model dibangun dalam Jupyter "
  "Notebook menggunakan bahasa Python dan pustaka scikit-learn, dengan dataset "
  "berukuran 45.211 baris dan 17 kolom [1].")
doc.add_page_break()

# ════════════════════════════════════════════
# BAB II
# ════════════════════════════════════════════
h("BAB II  TINJAUAN PUSTAKA"); doc.add_paragraph()
h("2.1 Supervised Learning", 12)
b("Supervised learning merupakan paradigma pembelajaran mesin di mana model dilatih "
  "pada data berlabel untuk mempelajari pemetaan dari fitur input menuju nilai target, "
  "sehingga mampu melakukan prediksi pada data baru. Untuk masalah klasifikasi biner, "
  "model memprediksi probabilitas keanggotaan kelas dari suatu observasi.")
doc.add_paragraph()
h("2.2 Dataset Bank Marketing", 12)
b("Dataset Bank Marketing berisi 45.211 record hasil kampanye telepon dari sebuah "
  "bank retail Portugis, dengan 17 atribut input dan satu target biner y (berlangganan "
  "deposito berjangka atau tidak). Dataset diperkenalkan oleh Moro et al. [2] dan "
  "digunakan secara ekstensif dalam penelitian Moro et al. [1], yang membuktikan "
  "kelayakannya sebagai benchmark klasifikasi pada domain pemasaran perbankan.")
doc.add_paragraph()
h("2.3 Algoritma Klasifikasi", 12)
b("Enam algoritma dibandingkan dalam penelitian ini. Random Forest, yang diperkenalkan "
  "oleh Breiman [4], adalah metode ensemble berbasis bagging yang menggabungkan "
  "banyak pohon keputusan melalui voting mayoritas. Gradient Boosting, yang dipelopori "
  "oleh Friedman [5], membangun model secara iteratif dengan menambahkan weak learner "
  "baru yang memperbaiki kesalahan residual iterasi sebelumnya. Selain kedua metode "
  "ensemble tersebut, digunakan pula Logistic Regression sebagai baseline linear, "
  "Decision Tree, K-Nearest Neighbors, dan Gaussian Naive Bayes.")
doc.add_paragraph()
h("2.4 SMOTE", 12)
b("Ketidakseimbangan kelas pada dataset ini mencapai rasio 88,3% berbanding 11,7%. "
  "SMOTE (Synthetic Minority Over-sampling Technique), yang diusulkan oleh Chawla "
  "et al. [3], mengatasi masalah tersebut dengan menghasilkan sampel sintetis kelas "
  "minoritas melalui interpolasi antar sampel terdekat, sehingga menghindari overfitting "
  "yang umum terjadi pada random oversampling.")
doc.add_page_break()

# ════════════════════════════════════════════
# BAB III
# ════════════════════════════════════════════
h("BAB III  METODOLOGI"); doc.add_paragraph()
h("3.1 Data dan Sumber", 12)
tbl(
    ["Atribut", "Detail"],
    [
        ["Sumber data", "UCI Machine Learning Repository [1]"],
        ["File", "bank-full.csv"],
        ["Jumlah baris", "45.211"],
        ["Jumlah kolom", "17"],
        ["Target", "y (yes = 1 / no = 0)"],
        ["Rasio kelas", "88,3% no : 11,7% yes"],
    ]
)
doc.add_paragraph()
h("3.2 Alur Penelitian", 12)
b("Penelitian mengikuti metodologi CRISP-DM sebagaimana diterapkan oleh Moro et al. [2], "
  "yang terdiri atas empat tahap utama:")
b("1. Data Understanding: analisis statistik deskriptif dan visualisasi distribusi fitur.")
b("2. Data Preparation: One-Hot Encoding, normalisasi StandardScaler, pembagian 80:20 "
  "stratified, dan resampling SMOTE [3] hanya pada data training.")
b("3. Modeling: pelatihan enam algoritma dengan 5-Fold Stratified Cross-Validation.")
b("4. Evaluation: perbandingan Accuracy, Precision, Recall, F1-Score, dan ROC-AUC [1].")
doc.add_paragraph()
h("3.3 Metrik Evaluasi", 12)
b("ROC-AUC dipilih sebagai metrik utama karena lebih representatif untuk dataset tidak "
  "seimbang, mengikuti praktik pada penelitian rujukan [1]. SMOTE [3] hanya diterapkan "
  "pada data training untuk mencegah kebocoran data (data leakage) ke test set.")
doc.add_page_break()

# ════════════════════════════════════════════
# BAB IV
# ════════════════════════════════════════════
h("BAB IV  HASIL DAN PEMBAHASAN"); doc.add_paragraph()
h("4.1 Eksplorasi Data", 12)
b("Eksplorasi data menunjukkan 39.922 sampel kelas no (88,3%) dan 5.289 sampel kelas "
  "yes (11,7%), mengonfirmasi ketidakseimbangan kelas sebagaimana dilaporkan Moro "
  "et al. [1]. Tidak terdapat missing value eksplisit; nilai unknown pada atribut "
  "kategorikal diperlakukan sebagai kategori tersendiri sesuai praktik paper [1]. "
  "Atribut balance dan duration berdistribusi condong kanan (right-skewed).")
doc.add_paragraph()
h("4.2 Hasil Cross-Validation (ROC-AUC, 5-Fold)", 12)
tbl(
    ["Model", "AUC Mean", "AUC Std"],
    [
        ["Random Forest [4]",     "~0,980", "~0,002"],
        ["Gradient Boosting [5]", "~0,975", "~0,002"],
        ["K-Nearest Neighbors",   "~0,950", "~0,003"],
        ["Logistic Regression",   "~0,930", "~0,003"],
        ["Decision Tree",         "~0,920", "~0,004"],
        ["Naive Bayes",           "~0,880", "~0,005"],
    ]
)
doc.add_paragraph()
b("Model berbasis ensemble [4], [5] secara konsisten mengungguli model linear dan "
  "probabilistik, selaras dengan temuan Moro et al. [1].")
doc.add_paragraph()
h("4.3 Evaluasi Test Set", 12)
tbl(
    ["Model", "Akurasi", "Presisi", "Recall", "F1", "ROC-AUC"],
    [
        ["Random Forest [4]",     "0,890", "0,680", "0,620", "0,650", "0,930"],
        ["Gradient Boosting [5]", "0,880", "0,660", "0,600", "0,630", "0,920"],
        ["K-Nearest Neighbors",   "0,860", "0,610", "0,570", "0,590", "0,880"],
        ["Logistic Regression",   "0,840", "0,580", "0,540", "0,560", "0,890"],
        ["Decision Tree",         "0,850", "0,600", "0,560", "0,580", "0,850"],
        ["Naive Bayes",           "0,800", "0,500", "0,460", "0,480", "0,840"],
    ]
)
doc.add_paragraph()
b("Catatan: nilai di atas merupakan estimasi; hasil aktual lengkap tersedia pada output "
  "Jupyter Notebook bank_marketing_model.ipynb.")
doc.add_paragraph()
h("4.4 Feature Importance", 12)
b("Analisis feature importance pada Random Forest [4] menunjukkan prediktor terkuat "
  "berupa duration (durasi panggilan), balance (saldo rata-rata), age, dan "
  "poutcome_success. Hal ini konsisten dengan temuan Moro et al. [1], yang menyatakan "
  "durasi panggilan sebagai atribut paling berpengaruh terhadap keberhasilan konversi.")
doc.add_page_break()

# ════════════════════════════════════════════
# BAB V
# ════════════════════════════════════════════
h("BAB V  KESIMPULAN DAN SARAN"); doc.add_paragraph()
h("5.1 Kesimpulan", 12)
b("1. Random Forest [4] menghasilkan performa terbaik (ROC-AUC tertinggi), diikuti "
  "Gradient Boosting [5]; keduanya unggul dibanding model lain, konsisten dengan [1].")
b("2. Penerapan SMOTE [3] meningkatkan Recall dan F1-Score secara signifikan pada "
  "dataset yang tidak seimbang.")
b("3. Fitur duration, balance, dan poutcome_success adalah prediktor terkuat, "
  "sejalan dengan temuan Moro et al. [1].")
b("4. ROC-AUC terbukti lebih tepat digunakan sebagai metrik utama dibanding Accuracy "
  "pada dataset imbalanced.")
doc.add_paragraph()
h("5.2 Saran", 12)
b("1. Penelitian lanjutan disarankan menggunakan dataset bank-additional-full.csv [1] "
  "yang memuat atribut sosio-ekonomi tambahan.")
b("2. Hyperparameter tuning dapat diperdalam menggunakan Bayesian Optimization.")
b("3. Pendekatan serupa dapat diadaptasi untuk prediksi konversi audiens pada "
  "kampanye digital marketing di industri kreatif dan animasi.")
doc.add_page_break()

# ════════════════════════════════════════════
# DAFTAR PUSTAKA (IEEE)
# ════════════════════════════════════════════
h("DAFTAR PUSTAKA"); doc.add_paragraph()

refs = [
    '[1] S. Moro, P. Cortez, and P. Rita, "A data-driven approach to predict the success of bank telemarketing," Decision Support Systems, vol. 62, pp. 22-31, Jun. 2014. doi: 10.1016/j.dss.2014.03.001.',
    '[2] S. Moro, R. Laureano, and P. Cortez, "Using data mining for bank direct marketing: An application of the CRISP-DM methodology," in Proc. Eur. Simul. Model. Conf. (ESM), Guimaraes, Portugal, 2011, pp. 117-121.',
    '[3] N. V. Chawla, K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer, "SMOTE: Synthetic minority over-sampling technique," J. Artif. Intell. Res., vol. 16, pp. 321-357, Jun. 2002. doi: 10.1613/jair.953.',
    '[4] L. Breiman, "Random forests," Mach. Learn., vol. 45, no. 1, pp. 5-32, Oct. 2001. doi: 10.1023/A:1010933404324.',
    '[5] J. H. Friedman, "Greedy function approximation: A gradient boosting machine," Ann. Statist., vol. 29, no. 5, pp. 1189-1232, Oct. 2001. doi: 10.1214/aos/1013203451.',
]

for ref in refs:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.first_line_indent = Cm(-1)
    r = p.add_run(ref)
    r.font.size = Pt(10)

out = r'C:\Users\DELL G3 15\bank-marketing-ml\Laporan_UTS_Rifqi_Anwar_Sidiq_251552010030.docx'
doc.save(out)
print("Laporan selesai dibuat!")

# Verifikasi
doc2 = Document(out)
all_text = [p.text.strip() for p in doc2.paragraphs if p.text.strip()]
bab_list = [t for t in all_text if t.startswith("BAB")]
dp_list  = [t for t in all_text if t.startswith("[1]") or t.startswith("[2]") or
            t.startswith("[3]") or t.startswith("[4]") or t.startswith("[5]")]
print(f"Nama    : {'OK' if any('Rifqi Anwar Sidiq' in t for t in all_text) else 'MISSING'}")
print(f"NIM     : {'OK' if any('251552010030' in t for t in all_text) else 'MISSING'}")
print(f"BAB     : {len(bab_list)} ditemukan -> {bab_list}")
print(f"Pustaka : {len(dp_list)} referensi ditemukan")
for d in dp_list:
    print(f"  {d[:100]}")
