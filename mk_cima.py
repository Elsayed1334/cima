# -*- coding: utf-8 -*-
import json, sys
def P(t): return {'type':'p','t':t}
def H(t): return {'type':'h','t':t}
def UL(i): return {'type':'ul','items':i}
def TB(h,r,title=''): return {'type':'table','head':h,'rows':r,'title':title}
def CALC(t,l): return {'type':'calc','title':t,'lines':l}
def Q(q,o,a,w,wo): return {'q':q,'opts':o,'a':a,'why':w,'whyopt':wo}
CHIPS=[['الفكرة','Idea'],['التفاصيل','Detail'],['التطبيق','Practice'],['مثال رقمي','Worked example'],['نقاط للحفظ','Key points'],['ملخص','Summary'],['المعادلات','Formulas']]
def save(slug, crumb, title_ar, sub_ar, title_en, sub_en, tree_ar, tree_en, secs_ar, secs_en, mcq_ar, mcq_en, essay_ar, essay_en):
    heads=[('١) الفكرة ببساطة','1) The idea in plain words'),('٢) التفاصيل بند بند','2) Detail, item by item'),
           ('٣) التطبيق العملي','3) In practice'),('٤) مثال رقمي موسّع','4) Worked example'),
           ('٥) نقاط للحفظ وأخطاء شائعة','5) Key points and common errors'),('٦) ملخص الفصل','6) Chapter summary'),
           ('٧) المعادلات والقوانين','7) Equations and rules')]
    d={'slug':slug,'crumb_ar':crumb[0],'crumb_en':crumb[1],'chips':CHIPS,
       'sections':[{'h_ar':a,'h_en':b,'ar':sa,'en':se} for (a,b),sa,se in zip(heads,secs_ar,secs_en)],
       'ar':{'title':title_ar,'sub':sub_ar,'tree':tree_ar,'mcq':mcq_ar,'essay':essay_ar},
       'en':{'title':title_en,'sub':sub_en,'tree':tree_en,'mcq':mcq_en,'essay':essay_en}}
    json.dump(d, open('data/%s.json'%slug,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
    print('saved', slug, len(mcq_ar),'mcq')
