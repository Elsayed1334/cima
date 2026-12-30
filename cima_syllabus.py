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
   [('محاسبة التكاليف للقرار والرقابة','Cost accounting for decision and control',30),
    ('الموازنات والرقابة بالموازنة','Budgeting and budgetary control',25),
    ('القرارات التجارية قصيرة الأجل','Short-term commercial decision making',30),
    ('التعامل مع عدم التأكد في المدى القصير','Dealing with uncertainty in the short term',15)]),
 'f1': ('operational','F1','التقارير المالية','Financial Reporting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('بيئة التقارير المالية التنظيمية','The regulatory environment of financial reporting',10),
    ('القوائم المالية','Financial statements',45),
    ('مبادئ الضرائب','Principles of taxation',20),
    ('إدارة النقد ورأس المال العامل','Managing cash and working capital',25)]),
 'e2': ('management','E2','إدارة الأداء','Managing Performance',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('نماذج الأعمال وخلق القيمة','Business models and value creation',30),
    ('إدارة أداء الأفراد','Managing people performance',40),
    ('إدارة المشروعات','Managing projects',30)]),
 'p2': ('management','P2','المحاسبة الإدارية المتقدمة','Advanced Management Accounting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('إدارة تكاليف خلق القيمة','Managing the costs of creating value',20),
    ('قرارات الاستثمار الرأسمالي','Capital investment decision making',35),
    ('إدارة ورقابة أداء الوحدات','Managing and controlling the performance of organisational units',30),
    ('المخاطر والرقابة','Risk and control',15)]),
 'f2': ('management','F2','التقارير المالية المتقدمة','Advanced Financial Reporting',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('تمويل المشروعات الرأسمالية','Financing capital projects',15),
    ('معايير التقارير المالية','Financial reporting standards',25),
    ('حسابات المجموعة','Group accounts',25),
    ('التقرير المتكامل وتقارير الاستدامة','Integrated reporting and sustainability reporting',10),
    ('العمل بالقوائم المالية','Working with financial statements',25)]),
 'e3': ('strategic','E3','الإدارة الاستراتيجية','Strategic Management',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('عملية الاستراتيجية','The strategy process',15),('تحليل منظومة المنشأة','Analysing the organisational ecosystem',20),
    ('توليد البدائل الاستراتيجية','Generating strategic options',15),('الاختيارات الاستراتيجية','Making strategic choices',15),
    ('الرقابة الاستراتيجية','Strategic control',20),('الاستراتيجية الرقمية','Digital strategy',15)]),
 'p3': ('strategic','P3','إدارة المخاطر','Risk Management',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('مخاطر المؤسسة','Enterprise risk',25),('المخاطر الاستراتيجية','Strategic risk',25),
    ('الضوابط الداخلية','Internal controls',25),('المخاطر السيبرانية','Cyber risk',25)]),
 'f3': ('strategic','F3','الاستراتيجية المالية','Financial Strategy',
   'امتحان موضوعي · ٩٠ دقيقة','Objective test, 90 minutes',
   [('قرارات السياسة المالية','Financial policy decisions',15),('مصادر التمويل طويلة الأجل','Sources of long-term funds',25),
    ('المخاطر المالية','Financial risks',20),('تقييم الأعمال','Business valuation',40)]),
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
