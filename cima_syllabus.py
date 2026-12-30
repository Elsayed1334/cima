# -*- coding: utf-8 -*-
"""هيكل مؤهل CIMA الرسمي (AICPA & CIMA)."""

SITE_URL = 'https://www.aicpa-cima.com/'
SYLLABUS_URL = 'https://www.aicpa-cima.com/resources/landing/cgma-syllabus-and-exam-blueprints'
EXAMS_URL = 'https://www.aicpa-cima.com/resources/landing/exams/'
CERT_URL = 'https://myfuture.cimaglobal.com/the-cima-certificate-in-business-accounting/'

LEVELS = {
 'ba': ('شهادة الأعمال','Certificate in Business Accounting','مدخل المؤهل: أربع مواد أساسية، كل مادة امتحان موضوعي من ساعتين.'),
 'operational': ('Operational','Operational level','مستوى القرارات قصيرة الأجل: ثلاث مواد موضوعية (٩٠ دقيقة لكل مادة) ثم Case Study من ٣ ساعات.'),
 'management': ('Management','Management level','مستوى تحويل القرارات طويلة الأجل إلى خطط متوسطة: ثلاث مواد ثم Case Study.'),
 'strategic': ('Strategic','Strategic level','مستوى القرار الاستراتيجي طويل الأجل: ثلاث مواد ثم Case Study.'),
}

# slug: (level, code, ar, en, exam_ar, exam_en, areas[(ar,en,weight|None)])
SUBJECTS = {
 'ba1': ('ba','BA1','أساسيات اقتصاد الأعمال','Fundamentals of Business Economics',
   'امتحان موضوعي من ساعتين · ٦٠ سؤالًا','Objective test, 2 hours, 60 questions',
   [('اقتصاد كلي','Macroeconomics',25),('اقتصاد جزئي','Microeconomics',30),
    ('السياق المعلوماتي للأعمال','Informational context of business',20),('السياق المالي للأعمال','Financial context of business',25)]),
 'ba2': ('ba','BA2','أساسيات المحاسبة الإدارية','Fundamentals of Management Accounting',
   'امتحان موضوعي من ساعتين · ٦٠ سؤالًا','Objective test, 2 hours, 60 questions',
   [('المحاسبة الإدارية','Management accounting',10),('التكاليف','Costing',25),
    ('التخطيط والرقابة','Planning and control',30),('قرارات استراتيجية','Strategic decision making',35)]),
 'ba3': ('ba','BA3','أساسيات المحاسبة المالية','Fundamentals of Financial Accounting',
   'امتحان موضوعي من ساعتين · ٦٠ سؤالًا','Objective test, 2 hours, 60 questions',
   [('المبادئ والمفاهيم واللوائح المحاسبية','Accounting principles, concepts and regulations',10),
    ('تسجيل المعاملات المحاسبية','Recording accounting transactions',50),
    ('إعداد حسابات المنشآت الفردية','Preparation of accounts for single entities',30),
    ('تحليل القوائم المالية','Analysis of financial statements',10)]),
 'ba4': ('ba','BA4','أساسيات الأخلاقيات وحوكمة الشركات وقانون الأعمال','Fundamentals of Ethics, Corporate Governance and Business Law',
   'امتحان موضوعي من ساعتين · ٨٥ سؤالًا','Objective test, 2 hours, 85 questions',
   [('أخلاقيات الأعمال والصراع الأخلاقي','Business ethics and ethical conflict',30),
    ('حوكمة الشركات والضوابط والمسؤولية الاجتماعية','Corporate governance, controls and corporate social responsibility',45),
    ('أساسيات النظام القانوني وعقود العمل','General principles of the legal system, contract and employment law',15),
    ('إدارة الشركات','Company administration',10)]),
 'e1': ('operational','E1','إدارة التمويل في عالم رقمي','Managing Finance in a Digital World',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('دور وظيفة التمويل','Role of the finance function',20),('التقنية في عالم رقمي','Technology in a digital world',20),
    ('البيانات والمعلومات في عالم رقمي','Data and information in a digital world',20),
    ('شكل وبنية وظيفة التمويل','Shape and structure of the finance function',20),
    ('تفاعل التمويل مع المنشأة','Finance interacting with the organisation',20)]),
 'p1': ('operational','P1','المحاسبة الإدارية','Management Accounting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('إعداد معلومات التكلفة','Prepare costing information','١٢–١٨٪'),('إعداد معلومات الموازنة','Prepare budget information','١٧–٢٥٪'),
    ('تحليل الأداء','Analyse performance','١٧–٢٥٪'),('تطبيق معايير التقارير والحوكمة والضرائب','Apply reporting standards, governance and tax principles','١٢–١٨٪'),
    ('معلومات القرارات قصيرة الأجل','Support short-term decision making','١٧–٢٥٪'),('إدارة رأس المال العامل','Manage working capital','٧–١٣٪')]),
 'f1': ('operational','F1','التقارير المالية','Financial Reporting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'e2': ('management','E2','إدارة الأداء','Managing Performance',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'p2': ('management','P2','المحاسبة الإدارية المتقدمة','Advanced Management Accounting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'f2': ('management','F2','التقارير المالية المتقدمة','Advanced Financial Reporting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'e3': ('strategic','E3','الإدارة الاستراتيجية','Strategic Management',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'p3': ('strategic','P3','إدارة المخاطر','Risk Management',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'f3': ('strategic','F3','الاستراتيجية المالية','Financial Strategy',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',[]),
 'cs-op': ('operational','OCS','Case Study — Operational','Operational Case Study',
   '٣ ساعات · محاكاة دور · ٤ نوافذ سنويًا','3 hours, role simulation, four windows a year',[]),
 'cs-mg': ('management','MCS','Case Study — Management','Management Case Study',
   '٣ ساعات · محاكاة دور · ٤ نوافذ سنويًا','3 hours, role simulation, four windows a year',[]),
 'cs-st': ('strategic','SCS','Case Study — Strategic','Strategic Case Study',
   '٣ ساعات · محاكاة دور · ٤ نوافذ سنويًا','3 hours, role simulation, four windows a year',[]),
}

ORDER = ['ba1','ba2','ba3','ba4','e1','p1','f1','cs-op','e2','p2','f2','cs-mg','e3','p3','f3','cs-st']

def ar_num(x):
    return str(x).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

def syllabus_html(slug):
    rec = SUBJECTS.get(slug)
    if not rec:
        return ''
    level, code, ar, en, ex_ar, ex_en, areas = rec
    lv_ar, lv_en, _ = LEVELS[level]
    rows = ''
    if areas:
        rows = '<div class="tw"><table><thead><tr><th><span class="ar">منطقة المنهج</span><span class="en">Syllabus area</span></th><th><span class="ar">الوزن</span><span class="en">Weight</span></th></tr></thead><tbody>' + ''.join(
            '<tr><td><span class="ar">%s</span><span class="en">%s</span></td><td>%s</td></tr>' % (a, e, (w if isinstance(w,str) else ar_num(w)+'٪')) for a, e, w in areas) + '</tbody></table></div>'
    return ('<section class="sec" id="syl"><h2><span class="ar">المنهج الرسمي</span><span class="en">Official syllabus</span></h2>'
            '<p><span class="ar"><b>%s — %s</b> · %s · %s.</span><span class="en"><b>%s — %s</b> · %s · %s.</span></p>%s'
            '<p style="font-size:13.5px;color:#4a5b6c"><span class="ar">المصدر: AICPA &amp; CIMA — <a href="%s" target="_blank" rel="noopener">المنهج وblueprints الامتحانات</a> و<a href="%s" target="_blank" rel="noopener">صيغ الامتحانات</a>.</span>'
            '<span class="en">Source: AICPA &amp; CIMA — <a href="%s" target="_blank" rel="noopener">syllabus and exam blueprints</a> and <a href="%s" target="_blank" rel="noopener">exam formats</a>.</span></p></section>') % (
            code, ar, lv_ar, ex_ar, code, en, lv_en, ex_en, rows, SYLLABUS_URL, EXAMS_URL, SYLLABUS_URL, EXAMS_URL)
