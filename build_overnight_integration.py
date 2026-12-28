#!/usr/bin/env python3
# Integrate overnight original content JSONs into app as normalized sections + freemium gates.
import json, os, re
SRC=os.path.expanduser('~/workspace/your_files/german-train-app/')
APP=os.path.dirname(os.path.abspath(__file__))
def load(f): return json.load(open(SRC+f))
def ex_norm(e):
    q=e.get('question_de') or e.get('prompt') or e.get('prompt_de') or e.get('question') or e.get('statement_de') or ''
    opts=e.get('options') or e.get('options_de') or []
    ans=e.get('answer')
    if isinstance(e.get('correct_index'),int): ai=e['correct_index']
    elif isinstance(ans,str) and ans in opts: ai=opts.index(ans)
    elif isinstance(ans,int): ai=ans
    elif ans in ('richtig','falsch'): opts=['richtig','falsch']; ai=0 if ans=='richtig' else 1
    elif isinstance(ans,str) and ans and not opts:
        return [q,[],ans,e.get('explanation_fa') or e.get('why_fa') or '']  # typed recall
    else: return None
    if not q or len(opts)<2 or not (0<=ai<len(opts)): return None
    return [q,opts,ai,e.get('explanation_fa') or e.get('why_fa') or '']
def exs(lst):
    out=[]
    for e in lst or []:
        n=ex_norm(e)
        if n: out.append(n)
    return out
def B(t,title,data): return {'t':t,'title':title,'data':data}
def vocab_block(v,title='واژه‌ها'):
    return B('vocab',title,[[x.get('de',''),x.get('fa',''),x.get('example_de',''),x.get('example_fa',''),x.get('form','')] for x in v])
def phrases_block(v,title='عبارت‌های کلیدی'):
    return B('examples',title,[[x.get('de',''),x.get('fa','')] for x in v])

sections=[]
# A1/A2
d=load('berliner-a1a2-content.json'); items=[]
for i,L in enumerate(d['lessons']):
    blocks=[B('fa','هدف درس',L['domain_fa']),B('list_fa','بعد از این درس می‌توانم',L['can_do_fa']),vocab_block(L['vocab_core'])]
    for g in L['grammar']:
        blocks.append(B('fa','گرامر: '+g.get('title_fa',''),g.get('explanation_fa','') or g.get('rule_fa','')))
        if g.get('pattern_de'): blocks.append(B('de','الگو',g['pattern_de']))
        if g.get('example_de'): blocks.append(B('examples','مثال',[[g['example_de'],g.get('example_fa','')]]))
    blocks.append(phrases_block(L['phrases']))
    blocks.append(B('dialogue','گفت‌وگو',[[x['speaker'],x['de'],x.get('fa','')] for x in L['dialogue_original']]))
    r=L['reading_original']; blocks.append(B('de','خواندن: '+r.get('title_de',''),r['text_de']))
    li=L['listening_original']; blocks.append(B('listen','شنیدن: '+li.get('title_de',''),li['script_de']))
    blocks.append(B('fa','صحبت‌کردن',L['speaking_task_fa'])); blocks.append(B('fa','نوشتن',L['writing_task_fa']))
    blocks.append(B('fa','تلفظ',L['pronunciation_focus_fa'])); blocks.append(B('fa','مرور',L['review_plan_fa']))
    e=exs(L['exercises'])+exs(r.get('questions'))+exs(li.get('questions'))
    items.append({'id':L['id'],'level':L['level'],'title_fa':L['title_fa'],'title_de':L['title_de'],'free':(i<4 or 12<=i<14),'blocks':blocks,'exercises':e})
sections.append({'id':'a1a2','title_fa':'درس‌های کامل A1 و A2','title_de':'Deutsch A1–A2','desc_fa':'۲۴ درس اصل: واژه، گرامر، گفت‌وگو، خواندن، شنیدن، گفتن و نوشتن. ۴ درس اول A1 و ۲ درس اول A2 رایگان است.','items':items})
# B1
d=load('berliner-b1-content.json'); items=[]
for i,L in enumerate(d['lessons']):
    blocks=[B('list_fa','بعد از این درس می‌توانم',L['can_do_fa']),vocab_block(L['vocab'])]
    for g in L['grammar']:
        blocks.append(B('fa','گرامر: '+g.get('title_fa',''),g.get('rule_fa','') or g.get('explanation_fa','')))
        ex=g.get('examples') or []
        if ex: blocks.append(B('examples','مثال گرامر',[[x.get('de',''),x.get('fa','')] if isinstance(x,dict) else [x,''] for x in ex]))
    blocks.append(phrases_block(L['phrases']))
    blocks.append(B('dialogue','گفت‌وگو',[[x['speaker'],x['de'],x.get('fa','')] for x in L['dialogue']]))
    r=L['reading']; blocks.append(B('de','خواندن: '+r.get('title_de',''),r['text_de']))
    li=L['listening']; blocks.append(B('listen','شنیدن: '+li.get('title_de',''),li['script_de']))
    blocks.append(B('list_fa','صحبت‌کردن',L['speaking_fa']))
    w=L['writing']; blocks.append(B('fa','نوشتن',w['task_fa'])); blocks.append(B('list_fa','چک‌لیست نوشتن',w.get('checklist_fa',[])))
    if w.get('model_de'): blocks.append(B('template','نمونه اصل (بعد از نوشتن خودت ببین)',w['model_de']))
    blocks.append(B('fa','تلفظ',L['pronunciation_fa'])); blocks.append(B('list_fa','مرور',L['review_fa']))
    e=exs(L['exercises'])+exs(r.get('questions'))+exs(li.get('questions'))
    items.append({'id':L['id'],'level':'B1','title_fa':L['title_fa'],'title_de':L['title_de'],'free':i==0,'blocks':blocks,'exercises':e})
sections.append({'id':'b1','title_fa':'درس‌های کامل B1','title_de':'Deutsch B1','desc_fa':'۱۲ درس اصل B1 با هر چهار مهارت؛ درس اول کامل رایگان است.','items':items})
# Grammatik Aktiv
d=load('grammatik-aktiv-content.json'); items=[]
for i,m in enumerate(d['modules']):
    blocks=[B('fa','هدف',m['goal_fa']),B('list_fa','قاعده',m['rule_fa']),B('table','جدول',m['table']),
      B('examples','مثال‌ها',[[x['de'],x.get('fa','')] for x in m['examples']]),
      B('list_fa','خطاهای رایج فارسی‌زبان‌ها',m['pitfalls_fa']),
      B('fa','گفت‌وگوی دونفره',m['speaking'].get('partner_a_fa','')+' | '+m['speaking'].get('partner_b_fa','')),
      B('de','جمله شروع گفت‌وگو',m['speaking'].get('prompt_de',''))]
    items.append({'id':m['id'],'level':m['level'],'title_fa':m['title_fa'],'title_de':m['title_de'],'free':i<4,'blocks':blocks,'exercises':exs(m['exercises'])})
sections.append({'id':'grammatik','title_fa':'گرامر A1 تا B1','title_de':'Grammatik A1–B1','desc_fa':'۲۵ ماژول اصل با جدول، مثال، خطای رایج و تمرین پلکانی؛ ۴ ماژول اول رایگان است.','items':items})
# Briefe/Bilder
d=load('briefe-bilder-content.json'); items=[]
for i,t in enumerate(d['writing_tasks']):
    blocks=[B('fa','موقعیت',t.get('scenario_fa','')),B('de','Aufgabe',t.get('scenario_de','')),
      B('examples','نکته‌های راهنما',[[x['de'],x.get('fa','')] for x in t.get('leitpunkte',[])]),
      B('fa','هدف تمرینی',f"حدود {t['word_target'][0]} تا {t['word_target'][1]} واژه · {t['time_min']} دقیقه"),
      B('write','متن خودت را بنویس',''),B('template','نمونه اصل (بعد از نوشتن ببین)',t.get('model_de',''))]
    if t.get('checklist_fa'): blocks.append(B('list_fa','چک‌لیست',t['checklist_fa']))
    items.append({'id':'bb-'+t['id'],'level':t['level'],'title_fa':'نامه: '+t['title_fa'],'title_de':t['title_de'],'free':i<2,'blocks':blocks,'exercises':[]})
for i,t in enumerate(d['picture_tasks']):
    sp=t.get('scene_spec',{})
    scene=sp.get('setting_de','')+'. '+'; '.join(sp.get('people_de',[]))+'. '+'; '.join(sp.get('objects_de',[]))+'. '+sp.get('mood_de','')
    blocks=[B('de','صحنه تصویر (توصیفش کن)',scene),B('fa','راهنما','اول کلی بگو کجا و چه می‌بینی، بعد آدم‌ها و اشیا با مکانشان، آخر حدس و نظر خودت.'),
      B('write','توصیف خودت را بنویس یا بلند بگو',''),B('template','نمونه اصل (بعد از تلاش ببین)',t.get('model_de',''))]
    if t.get('phrases'): blocks.append(phrases_block(t['phrases'],'عبارت‌های توصیف'))
    items.append({'id':'bb-'+t['id'],'level':t['level'],'title_fa':'توصیف تصویر: '+t['title_fa'],'title_de':t['title_de'],'free':i==0,'blocks':blocks,'exercises':exs(t.get('exercises'))})
# drills as one item
drill_ex=[]
for key,dr in d['drills'].items():
    for it in dr.get('items',[]):
        q=it.get('to_fa') or it.get('sentence_de') or it.get('prompt_fa') or 'گزینه درست را انتخاب کن'
        n=ex_norm({'question_de':q,'options_de':it.get('options_de'),'answer':it.get('answer'),'why_fa':it.get('why_fa')})
        if n: drill_ex.append(n)
items.append({'id':'bb-drills','level':'A2-B1','title_fa':'تمرین‌های نامه و تصویر','title_de':'Übungen','free':True,'blocks':[B('fa','راهنما','خطاب درست، پیونددهنده، مکان و اصلاح خطا.')],'exercises':drill_ex})
sections.append({'id':'briefe','title_fa':'نامه‌نویسی و توصیف تصویر A2–B1','title_de':'Briefe & Bilder','desc_fa':'۲۴ تکلیف نامه، ۱۶ توصیف تصویر و تمرین؛ نمونه‌های اول رایگان است.','items':items})
# telc B2
d=load('telc-b2-content.json'); items=[]
for si,s in enumerate(d['listening']['sets']):
    blocks=[]; e=[]
    for teil in ['teil1_news','teil2_interview','teil3_announcements']:
        part=s.get(teil,{})
        if part.get('instruction_fa'): blocks.append(B('fa',teil,part['instruction_fa']))
        inner=part.get('interview',part)
        if inner.get('script_de'): blocks.append(B('listen','متن شنیداری مصاحبه',inner['script_de']))
        for it in inner.get('items',[]):
            if it.get('script_de'): blocks.append(B('listen','بشنو: '+it.get('topic_de',''),it['script_de']))
            n=ex_norm(it)
            if n: e.append(n)
    items.append({'id':s['id'],'level':'B2','title_fa':'شنیداری '+s['title_fa'],'title_de':'Hörverstehen','free':si==0,'blocks':blocks,'exercises':e})
for si,s in enumerate(d['reading']['sets']):
    blocks=[]; e=[]
    t1=s.get('teil1_headlines',{})
    if t1:
        blocks.append(B('fa','تطبیق تیتر',t1.get('instruction_fa','')))
        blocks.append(B('list_de','تیترها',t1.get('headlines_de',[])))
        for t in t1.get('texts',[]):
            blocks.append(B('de','متن',t['text_de']))
            if t.get('answer') is not None:
                e.append(['تیتر مناسب این متن کدام است؟',t1['headlines_de'],t['answer'] if isinstance(t['answer'],int) else t1['headlines_de'].index(t['answer']),''])
    for key in ['teil2_long_text','teil3_situations']:
        part=s.get(key,{})
        if part.get('instruction_fa'): blocks.append(B('fa',key,part['instruction_fa']))
        if part.get('text_de'): blocks.append(B('de','متن بلند',part['text_de']))
        for q in part.get('questions',[]):
            n=ex_norm(q)
            if n: e.append(n)
        ads=part.get('ads_de') or part.get('ads') or []
        if ads: blocks.append(B('list_de','آگهی‌ها',[a if isinstance(a,str) else a.get('text_de','') for a in ads]))
        for idx,sit in enumerate(part.get('situations_de',[])):
            ans=(part.get('answers') or [None]*99)[idx]
            if ads and isinstance(ans,int): e.append([sit,ads,ans,''])
            elif ads and isinstance(ans,str):
                letters='abcdefghijkl'
                if ans.lower() in letters: e.append([sit,ads,letters.index(ans.lower()),''])
    items.append({'id':s['id'],'level':'B2','title_fa':'خواندن '+s['title_fa'],'title_de':'Leseverstehen','free':si==0,'blocks':blocks,'exercises':e})
for si,s in enumerate(d['sprachbausteine']['sets']):
    blocks=[]; e=[]
    for key in ['teil1','teil2']:
        part=s.get(key,{})
        if part.get('instruction_fa'): blocks.append(B('fa',part.get('title_de',key),part['instruction_fa']))
        if part.get('text_with_gaps_de'): blocks.append(B('de','متن با جای خالی',part['text_with_gaps_de']))
        if part.get('word_bank_de'): blocks.append(B('list_de','بانک واژه',part['word_bank_de']))
        for g in part.get('gaps',[]):
            opts=g.get('options') or g.get('options_de') or part.get('word_bank_de') or []
            ans=g.get('answer') or g.get('correct_de')
            ai=g['correct_index'] if isinstance(g.get('correct_index'),int) else (opts.index(ans) if isinstance(ans,str) and ans in opts else ans)
            if isinstance(ai,int) and opts and 0<=ai<len(opts): e.append([f"جای خالی {g.get('n',g.get('id',''))}",opts,ai,g.get('explanation_fa','')])
    items.append({'id':s['id'],'level':'B2','title_fa':'ساختار زبان '+(s.get('title_fa') or str(si+1)),'title_de':'Sprachbausteine','free':si==0,'blocks':blocks,'exercises':e})
for i,t in enumerate(d['writing']['tasks']):
    blocks=[B('fa','دستور',t['instruction_fa']),B('de','Situation',t['situation_de']),B('list_de','نکته‌ها',t['points_de']),
      B('write','نامه خودت را بنویس (حدود ۱۵۰ واژه)','')]
    if t.get('model_de'): blocks.append(B('template','نمونه اصل (بعد از نوشتن ببین)',t['model_de']))
    if t.get('useful_phrases'): blocks.append(phrases_block(t['useful_phrases'],'عبارت‌های مفید'))
    items.append({'id':'telc-w-'+t['id'],'level':'B2','title_fa':'نوشتن B2: '+t['type_fa'],'title_de':t['type_de'],'free':i==0,'blocks':blocks,'exercises':[]})
sp=d['speaking']
for key,title in [('teil1_presentation','ارائه گفتاری'),('teil2_discussion','بحث گفتاری'),('teil3_problem','حل مسئله گفتاری')]:
    part=sp.get(key,{})
    blocks=[B('fa','راهنما',part.get('instruction_fa',''))]
    if part.get('structure_fa'): blocks.append(B('list_fa','ساختار',part['structure_fa']))
    topics=part.get('topics') or part.get('tasks') or []
    for t in topics:
        blocks.append(B('de',t.get('topic_de') or t.get('title_de','موضوع'),'\n'.join(t.get('prompts_de',[])) or t.get('situation_de','')))
    items.append({'id':'telc-'+key,'level':'B2','title_fa':title+' B2','title_de':'Mündliche Prüfung','free':key=='teil1_presentation','blocks':blocks,'exercises':[]})
sections.append({'id':'telc','title_fa':'تمرین آزمون telc B2','title_de':'telc B2 Training','desc_fa':'شنیداری، خواندن، ساختار زبان، نوشتن و گفتاری با تمرین اصل؛ نمونه اول هر مهارت رایگان است.','items':items})

out='window.CONTENT_SECTIONS='+json.dumps(sections,ensure_ascii=False,separators=(',',':'))+';\n'
open(os.path.join(APP,'content-data.js'),'w').write(out)
for s in sections:
    print(s['id'],len(s['items']),'free',sum(1 for i in s['items'] if i['free']),'exercises',sum(len(i['exercises']) for i in s['items']))
print('bytes',len(out.encode()))
