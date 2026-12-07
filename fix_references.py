from docx import Document
from docx.shared import Pt, Cm

doc = Document(r'C:\Users\DELL G3 15\bank-marketing-ml\Laporan_UTS_Rifqi_Anwar_Sidiq_251552010030.docx')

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
    run = p.add_run(ref)
    run.font.size = Pt(10)

out = r'C:\Users\DELL G3 15\bank-marketing-ml\Laporan_UTS_Rifqi_Anwar_Sidiq_251552010030.docx'
doc.save(out)
print('Daftar pustaka berhasil ditambahkan.')
print('Total referensi:', len(refs))
