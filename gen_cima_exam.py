#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني امتحانًا تجريبيًا بالوقت لقسم CIMA من بنك الأسئلة المتاح."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_cima as B, cima_syllabus as C
ROOT = os.path.dirname(os.path.abspath(__file__)); SITE = 'https://cima.itqan-ifrs.com'
esc = B.esc

GROUPS = {'ba': (['ba1','ba2','ba3','ba4'], 120, 60, 'شهادة الأعمال — ساعتان / ٦٠ سؤالًا'),
          'op': (['e1','p1','f1'], 90, 60, 'Operational — ٩٠ دقيقة / ٦٠ سؤالًا'),
          'mg': (['e2','p2','f2'], 90, 60, 'Management — ٩٠ دقيقة / ٦٠ سؤالًا'),
          'st': (['e3','p3','f3'], 90, 60, 'Strategic — ٩٠ دقيقة / ٦٠ سؤالًا')}

def load(slugs):
    qs = []
    for slug in slugs:
        p = os.path.join(ROOT, 'data', slug + '.json')
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding='utf-8'))
        for qa, qe in zip(d['ar']['mcq'], d['en']['mcq']):
            qs.append({'code': C.SUBJECTS[slug][1], 'q_ar': qa['q'], 'q_en': qe['q'], 'a': qa['a'],
                       'o_ar': qa['opts'], 'o_en': qe['opts'], 'why_ar': qa['why'], 'why_en': qe['why']})
    return qs

def build():
    body = ['<h1><span class="ar">الامتحان التجريبي بالوقت</span><span class="en">Timed mock exam</span></h1>',
            '<p class="sub"><span class="ar">اختر الامتحان: شهادة الأعمال (ساعتان / ٦٠ سؤالًا)، أو Operational أو Management أو Strategic (٩٠ دقيقة / ٦٠ سؤالًا لكل منها). الأسئلة تُسحب من بنك الموقع لكل المواد المتاحة، والتصحيح آلي مع تفسير كل إجابة.</span>'
            '<span class="en">Choose the exam: Certificate (two hours, 60 questions), or Operational, Management or Strategic (90 minutes, 60 questions each). Questions are drawn from the site bank across the subjects available, marked automatically with an explanation for every answer.</span></p>']
    blocks = {}
    for key, (slugs, mins, count, label) in GROUPS.items():
        qs = load(slugs)
        items = []
        for i, q in enumerate(qs, 1):
            opts = ''.join('<label class="o"><input type="radio" name="%s-q%d" value="%d"> <span class="ar">%s) %s</span><span class="en">%s) %s</span></label>'
                           % (key, i, k, 'ABCD'[k], esc(q['o_ar'][k]), 'ABCD'[k], esc(q['o_en'][k])) for k in range(4))
            items.append('<div class="q" data-i="%d" data-key="%s"><p class="qn">%d. <span class="tag">%s</span> <span class="ar">%s</span><span class="en">%s</span></p>%s</div>'
                         % (i, key, i, q['code'], esc(q['q_ar']), esc(q['q_en']), opts))
        bank = json.dumps([{'a': q['a'], 'why_ar': q['why_ar'], 'why_en': q['why_en']} for q in qs], ensure_ascii=False)
        blocks[key] = ('<section class="sec ex" id="ex-%s" style="display:none"><h2>%s</h2>'
                       '<div class="bar"><span class="clock" id="clock-%s">%02d:00:00</span>'
                       '<button class="b" id="submit-%s" style="margin-inline-start:auto"><span class="ar">سلّم</span><span class="en">Submit</span></button></div>'
                       '%s<div class="out" id="out-%s"></div><script>var BANK_%s=%s;</script></section>'
                       % (key, esc(label), key, mins // 60, key, ''.join(items), key, key, bank))
    body.append('<p><button class="b" data-start="ba" data-mins="120"><span class="ar">ابدأ شهادة الأعمال</span><span class="en">Start Certificate</span></button>'
                '<button class="b" data-start="op" data-mins="90"><span class="ar">ابدأ Operational</span><span class="en">Start Operational</span></button>'
                '<button class="b" data-start="mg" data-mins="90"><span class="ar">ابدأ Management</span><span class="en">Start Management</span></button>'
                '<button class="b" data-start="st" data-mins="90"><span class="ar">ابدأ Strategic</span><span class="en">Start Strategic</span></button></p>')
    body.extend(blocks.values())
    body.append('''<style>.q{padding:14px 0;border-bottom:1px solid #e6edf3}.qn{font-weight:700;margin:0 0 6px;line-height:1.8}
.o{display:block;padding:4px 0;cursor:pointer}.tag{font-size:12px;color:#6b7a8d;font-weight:700;border:1px solid #dbe4ee;border-radius:6px;padding:1px 6px}
.bar{position:sticky;top:0;background:#fff;border-bottom:1px solid #e6edf3;padding:10px 0;display:flex;gap:14px;align-items:center;flex-wrap:wrap;z-index:5}
.clock{font-weight:800;font-size:20px;font-variant-numeric:tabular-nums}
.b{font:inherit;font-weight:800;padding:10px 18px;border-radius:10px;border:1px solid #0b6b4f;background:#0b6b4f;color:#fff;cursor:pointer;margin:6px 8px 6px 0}
.res{padding:10px 0;border-bottom:1px solid #eef2f6}</style>''')
    body.append('''<script>
(function(){
  var timers={};
  function fmt(s){var h=Math.floor(s/3600),m=Math.floor((s%3600)/60),x=s%60;function p(n){return (n<10?'0':'')+n}return p(h)+':'+p(m)+':'+p(x);}
  function start(key,mins){
    var sec=document.getElementById('ex-'+key); sec.style.display='';
    var left=mins*60, el=document.getElementById('clock-'+key);
    if(timers[key]) return;
    timers[key]=setInterval(function(){left--;el.textContent=fmt(Math.max(0,left));if(left<=0){clearInterval(timers[key]);grade(key);}},1000);
    sec.scrollIntoView();
  }
  document.querySelectorAll('[data-start]').forEach(function(b){b.addEventListener('click',function(){start(b.getAttribute('data-start'), +(b.getAttribute('data-mins')||90));});});
  function grade(key){
    var bank=window['BANK_'+key], right=0, sec=document.getElementById('ex-'+key), out=document.getElementById('out-'+key);
    bank.forEach(function(q,i){
      var el=document.querySelector('input[name="'+key+'-q'+(i+1)+'"]:checked');
      var ok=el && (+el.value===q.a); if(ok) right++;
      if(!ok){
        var box=sec.querySelector('.q[data-i="'+(i+1)+'"]');
        var d=document.createElement('div'); d.className='res';
        d.innerHTML='<b>'+(i+1)+'.</b> <span class="ar">الصحيح: '+'ABCD'[q.a]+') '+(q.why_ar||'')+'</span><span class="en">Correct: '+'ABCD'[q.a]+') '+(q.why_en||'')+'</span>';
        box.appendChild(d);
      }
    });
    var pct=Math.round(right*100/bank.length);
    out.innerHTML='<h3><span class="ar">النتيجة: </span><span class="en">Result: </span>'+right+' / '+bank.length+' — '+pct+'%</h3>';
    out.scrollIntoView();
  }
  document.querySelectorAll('[id^="submit-"]').forEach(function(b){b.addEventListener('click',function(){grade(b.id.replace('submit-',''));});});
})();
</script>''')
    html = B.page('الامتحان التجريبي — إتقان CIMA', 'امتحان تجريبي بالوقت لشهادة الأعمال وOperational في CIMA، تصحيح آلي وتفسير كل إجابة.',
                  SITE + '/exam.html', ''.join(body))
    open(os.path.join(ROOT, 'exam.html'), 'w', encoding='utf-8').write(html)
    print('built exam.html', len(html))

if __name__ == '__main__':
    build()
