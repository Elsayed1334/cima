#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""صفحات إتقان CIMA العامة: الرئيسية وصفحات المستويات."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_cima as B
import cima_syllabus as C
ROOT = os.path.dirname(os.path.abspath(__file__)); SITE = 'https://cima.itqan-ifrs.com'
esc = B.esc
A = C.ar_num

def card(ar, en, href, note_ar='', note_en=''):
    return ('<a class="card" href="%s"><b><span class="ar">%s</span><span class="en">%s</span></b>'
            '<span><span class="ar">%s</span><span class="en">%s</span></span></a>' % (href, ar, en, note_ar, note_en))

def published(slug):
    return os.path.exists(os.path.join(ROOT, slug + '.html'))

def gen_index():
    body = []
    body.append('<h1><span class="ar">إتقان CIMA — مؤهل CGMA</span><span class="en">Itqan CIMA — the CGMA qualification</span></h1>')
    body.append('<p class="sub"><span class="ar">موقع مجاني لدراسة مؤهل CIMA من AICPA &amp; CIMA: شهادة الأعمال بأربع مواد، ثم ثلاثة مستويات (Operational وManagement وStrategic) كل مستوى ثلاث مواد موضوعية وCase Study. شرح عربي وإنجليزي، أمثلة بالأرقام، بنك أسئلة مشروح، محاكاة بالوقت، وPDF لكل صفحة.</span>'
                '<span class="en">A free study site for the CIMA qualification from AICPA &amp; CIMA: the Certificate in Business Accounting with four subjects, then three levels (Operational, Management, Strategic), each with three objective tests and a case study. Arabic and English explanations, worked numbers, explained question banks, timed mocks and a PDF per page.</span></p>')
    body.append('<section class="sec" id="what"><h2><span class="ar">كيف يترتب المؤهل</span><span class="en">How the qualification is structured</span></h2>'
      '<div class="tw"><table><thead><tr><th><span class="ar">المرحلة</span><span class="en">Stage</span></th><th><span class="ar">الامتحانات</span><span class="en">Exams</span></th><th><span class="ar">الشهادة المرحلية</span><span class="en">Award</span></th></tr></thead><tbody>'
      '<tr><td><span class="ar">شهادة الأعمال</span><span class="en">Certificate in Business Accounting</span></td><td><span class="ar">٤ امتحانات موضوعية من ساعتين: BA1 وBA2 وBA3 (٦٠ سؤالًا) وBA4 (٨٥ سؤالًا)</span><span class="en">Four objective tests of two hours: BA1, BA2, BA3 with 60 questions and BA4 with 85</span></td><td><span class="ar">شهادة الأعمال</span><span class="en">Certificate in Business Accounting</span></td></tr>'
      '<tr><td>Operational</td><td><span class="ar">E1 وP1 وF1 (٩٠ دقيقة لكل مادة) + Case Study ٣ ساعات</span><span class="en">E1, P1, F1 at 90 minutes each plus a three-hour case study</span></td><td><span class="ar">CIMA Diploma in Management Accounting</span><span class="en">CIMA Diploma in Management Accounting</span></td></tr>'
      '<tr><td>Management</td><td><span class="ar">E2 وP2 وF2 (٩٠ دقيقة) + Case Study ٣ ساعات</span><span class="en">E2, P2, F2 at 90 minutes plus a three-hour case study</span></td><td><span class="ar">CIMA Advanced Diploma in Management Accounting</span><span class="en">CIMA Advanced Diploma in Management Accounting</span></td></tr>'
      '<tr><td>Strategic</td><td><span class="ar">E3 وP3 وF3 (٩٠ دقيقة) + Case Study ٣ ساعات</span><span class="en">E3, P3, F3 at 90 minutes plus a three-hour case study</span></td><td><span class="ar">CGMA بعد استكمال متطلبات الخبرة العملية</span><span class="en">CGMA after the practical experience requirement</span></td></tr>'
      '</tbody></table></div>'
      '<p><span class="ar">القواعد الرسمية: الامتحانات الموضوعية متاحة على مدار السنة في مراكز Pearson VUE أو أونلاين، والمواد الثلاثة في المستوى تُؤدى بأي ترتيب بشرط النجاح في الثلاثة قبل الـCase Study. والـCase Study ٣ ساعات في أربع نوافذ سنويًا، ويُنشر لها pre-seen قبل الامتحان بنحو ٦ أسابيع، ونتيجتها تظهر بعد ٦–٨ أسابيع. والنتيجة المبدئية للامتحانات الموضوعية فورية ثم تُؤكد خلال ٤٨ ساعة.</span>'
      '<span class="en">Official rules: objective tests run year round at Pearson VUE centres or online, and the three subjects of a level may be taken in any order provided all three are passed before the case study. The case study is three hours in four windows a year, with pre-seen material released about six weeks ahead and results after six to eight weeks. Objective test provisional results are immediate and confirmed within 48 hours.</span></p></section>')

    body.append('<section class="sec" id="ba"><h2><span class="ar">شهادة الأعمال — أربع مواد</span><span class="en">Certificate in Business Accounting — four subjects</span></h2><div class="cards">%s</div></section>'
                % ''.join(card(C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][2], C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][3],
                               s + '.html' if published(s) else 'ba.html',
                               C.SUBJECTS[s][4], C.SUBJECTS[s][5]) for s in ['ba1','ba2','ba3','ba4']))
    for lv in ['operational','management','strategic']:
        subs = [s for s in C.ORDER if C.SUBJECTS[s][0] == lv]
        body.append('<section class="sec" id="%s"><h2><span class="ar">%s</span><span class="en">%s</span></h2><p><span class="ar">%s</span><span class="en">%s</span></p><div class="cards">%s</div></section>'
                    % (lv, C.LEVELS[lv][0], C.LEVELS[lv][1], C.LEVELS[lv][2], C.LEVELS[lv][2],
                       ''.join(card(C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][2], C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][3],
                                     s + '.html' if published(s) else lv + '.html',
                                     C.SUBJECTS[s][4], C.SUBJECTS[s][5]) for s in subs)))
    body.append('<section class="sec" id="money"><h2><span class="ar">التسجيل والرسوم والمذاكرة</span><span class="en">Registration, fees and study time</span></h2>'
      '<ul><li><span class="ar">رسوم تسجيل لمرة واحدة £٩٩، وتشمل اشتراك السنة الأولى في عضوية CIMA.</span><span class="en">A one-time registration fee of £99, including the first year CIMA subscription.</span></li>'
      '<li><span class="ar">المذاكرة الموصى بها: نحو ٥٥٠ ساعة لكل مستوى — ١٥٠ ساعة لكل مادة موضوعية و١٠٠ ساعة للـCase Study.</span><span class="en">Recommended study: about 550 hours per level, 150 per objective test and 100 for the case study.</span></li>'
      '<li><span class="ar">المسار الذاتي يستغرق في المتوسط نحو أربع سنوات لإكمال المؤهل.</span><span class="en">The self-tailored pathway takes about four years on average to complete.</span></li>'
      '<li><span class="ar">الدورات عن بعد من CIMA Study بين £١٨٠ و£٢٧٢، والكتب والمواد تُشترى منفصلة.</span><span class="en">CIMA Study distance courses run from £180 to £272, with books and materials bought separately.</span></li></ul>'
      '<p class="fine"><span class="ar">الرسوم والمواعيد تتغير؛ راجع صفحة CIMA الرسمية قبل الدفع.</span><span class="en">Fees and windows change; check the official CIMA page before paying.</span></p></section>')
    body.append('<section class="sec" id="cma"><h2><span class="ar">CIMA وCMA</span><span class="en">CIMA and CMA</span></h2>'
      '<p><span class="ar">CMA من IMA تركيزها المحاسبة الإدارية والتحليل المالي في جزئين. وCIMA مؤهل من AICPA &amp; CIMA يبدأ من الأساس ويصل إلى المستوى الاستراتيجي في ثلاثة مستويات، وينتهي بلقب CGMA. والموقعان مرتبطان: <a href="https://cma.itqan-ifrs.com/">إتقان CMA</a> فيه ٤١ موضوعًا للمحاسبة الإدارية والتقارير والتحليل.</span>'
      '<span class="en">The IMA CMA focuses on management accounting and financial analysis in two parts. The CIMA qualification starts from fundamentals and climbs three levels to the strategic stage, ending in the CGMA designation. The two sites are linked: <a href="https://cma.itqan-ifrs.com/">Itqan CMA</a> carries 41 topics across management accounting, reporting and analysis.</span></p></section>')
    body.append('<section class="sec" id="src"><h2><span class="ar">المصادر الرسمية</span><span class="en">Official sources</span></h2><ul>'
      '<li><a href="https://www.aicpa-cima.com/resources/landing/cgma-syllabus-and-exam-blueprints" target="_blank" rel="noopener">AICPA &amp; CIMA — syllabus and exam blueprints</a></li>'
      '<li><a href="https://www.aicpa-cima.com/resources/landing/exams/" target="_blank" rel="noopener">AICPA &amp; CIMA — exams, formats and results</a></li>'
      '<li><a href="https://myfuture.cimaglobal.com/the-cima-certificate-in-business-accounting/" target="_blank" rel="noopener">CIMA — Certificate in Business Accounting (weights, fees)</a></li>'
      '<li><a href="https://myfuture.cimaglobal.com/study-routes/the-self-tailored-learning-pathway/" target="_blank" rel="noopener">CIMA — self-tailored learning pathway (levels and awards)</a></li></ul></section>')
    return B.page('إتقان CIMA — مؤهل CGMA', 'موقع مجاني لدراسة مؤهل CIMA: شهادة الأعمال بأربع مواد، وثلاثة مستويات بموادها والـCase Study، بشرح عربي وإنجليزي وأمثلة وأسئلة ومحاكاة.', SITE + '/', ''.join(body))

def gen_level(lv):
    subs = [s for s in C.ORDER if C.SUBJECTS[s][0] == lv]
    body = ['<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (C.LEVELS[lv][0], C.LEVELS[lv][1]),
            '<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (C.LEVELS[lv][2], C.LEVELS[lv][2]),
            '<div class="cards">%s</div>' % ''.join(card(C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][2], C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][3],
                                                         s + '.html' if published(s) else lv + '.html', C.SUBJECTS[s][4], C.SUBJECTS[s][5]) for s in subs)]
    return B.page('%s — إتقان CIMA' % C.LEVELS[lv][1], C.LEVELS[lv][2], '%s/%s.html' % (SITE, lv), ''.join(body))

def gen_ba():
    subs = ['ba1','ba2','ba3','ba4']
    body = ['<h1><span class="ar">شهادة الأعمال — CIMA</span><span class="en">Certificate in Business Accounting</span></h1>',
            '<p class="sub"><span class="ar">أربع مواد، كل مادة امتحان موضوعي من ساعتين، وتُؤدى بأي ترتيب. ومتوسط إكمال المواد الأربع نحو ستة أشهر.</span>'
            '<span class="en">Four subjects, each a two-hour objective test, taken in any order, with the four typically completed in about six months.</span></p>',
            '<div class="cards">%s</div>' % ''.join(card(C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][2], C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][3],
                                                         s + '.html' if published(s) else '#', C.SUBJECTS[s][4], C.SUBJECTS[s][5]) for s in subs)]
    return B.page('شهادة الأعمال — إتقان CIMA', 'شهادة الأعمال من CIMA: BA1 وBA2 وBA3 وBA4 بشرح كامل وأمثلة وأسئلة.', SITE + '/ba.html', ''.join(body))

def gen_case():
    subs = ['cs-op','cs-mg','cs-st']
    body = ['<h1><span class="ar">امتحانات Case Study</span><span class="en">Case Study exams</span></h1>',
            '<p class="sub"><span class="ar">ثلاثة امتحانات حالة، واحد بعد كل مستوى: ٣ ساعات، محاكاة دور، أربع نوافذ سنويًا، مع pre-seen يُنشر قبل الامتحان بنحو ٦ أسابيع، والنتيجة بعد ٦–٨ أسابيع. ولازم النجاح في المواد الثلاثة للمستوى قبل دخول الـCase Study.</span>'
            '<span class="en">Three case study exams, one after each level: three hours, a role simulation, four windows a year, pre-seen material about six weeks ahead and results after six to eight weeks. All three objective tests of the level must be passed first.</span></p>',
            '<div class="cards">%s</div>' % ''.join(card(C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][2], C.SUBJECTS[s][1] + ' — ' + C.SUBJECTS[s][3],
                                                         s + '.html' if published(s) else 'case-studies.html', C.SUBJECTS[s][4], C.SUBJECTS[s][5]) for s in subs)]
    return B.page('Case Studies — إتقان CIMA', 'امتحانات Case Study في مؤهل CIMA: التنسيق، النوافذ، والتحضير.', SITE + '/case-studies.html', ''.join(body))

if __name__ == '__main__':
    open(os.path.join(ROOT,'index.html'),'w',encoding='utf-8').write(gen_index())
    for lv in ['ba','operational','management','strategic']:
        open(os.path.join(ROOT, lv + '.html'),'w',encoding='utf-8').write(gen_ba() if lv=='ba' else gen_level(lv))
    open(os.path.join(ROOT,'case-studies.html'),'w',encoding='utf-8').write(gen_case())
    print('pages written')
