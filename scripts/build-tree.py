#!/usr/bin/env python3
"""Build assets/site-tree.json: link-hierarchy of local pages per archive."""
import json,re,sys,os
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote,urljoin
from collections import deque
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARC=os.path.join(ROOT,'archives')
exec(open(os.path.join(ROOT,'scripts','entries.py')).read()) if False else None
def entries():
    js=open(os.path.join(ROOT,'app.js'),encoding='utf-8').read()
    return re.findall(r"\{id:'([^']+)'(?:,icon:'[^']*')?,name:'[^']*'.*?entry:'([^']*)'",js)
class P(HTMLParser):
    def __init__(s):super().__init__();s.links=[];s.title='';s._t=False
    def handle_starttag(s,t,a):
        a=dict(a)
        if t=='title':s._t=True
        if t in('a','area') and a.get('href'):s.links.append(a['href'])
        if t in('frame','iframe') and a.get('src'):s.links.append(a['src'])
    def handle_endtag(s,t):
        if t=='title':s._t=False
    def handle_data(s,d):
        if s._t:s.title+=d
def read(p):
    b=open(p,'rb').read()
    m=re.search(rb'charset=["\']?([\w-]+)',b[:3000],re.I)
    for enc in['utf-8']+([m.group(1).decode()]if m else[])+['cp949','big5']:
        try:return b.decode(enc)
        except Exception:pass
    return b.decode('utf-8','replace')
def norm(site,rel):
    u=urlsplit(rel);return os.path.normpath(unquote(u.path)).replace('\\','/'),u
NO_ORPHANS={'english','e2'}
def build(site,entry):
    base=os.path.join(ARC,site);ents=urlsplit(entry)
    start=os.path.normpath(unquote(ents.path)).replace('\\','/')
    seen={start};nodes={}
    def info(path,full):
        fp=os.path.join(base,path)
        t=''
        try:
            p=P();p.feed(read(fp));t=re.sub(r'\s+',' ',p.title).strip();t='' if '\ufffd' in t else t;links=p.links
        except Exception:links=[]
        return{'path':full,'title':'' if t.lower() in('untitled','제목없음') or t==os.path.basename(path) else t,'file':os.path.basename(path),'children':[]},links
    root,links=info(start,entry);nodes[start]=(root,links);q=deque([start])
    while q:
        cur=q.popleft();node,links=nodes[cur]
        for l in links:
            if re.match(r'^(?:[a-z]+:|#|//|javascript)',l,re.I):continue
            u=urlsplit(l);
            if not u.path or not re.search(r'\.html?$',u.path,re.I):continue
            tgt=os.path.normpath(os.path.join(os.path.dirname(cur),unquote(u.path))).replace('\\','/')
            if tgt.startswith('..') or tgt in seen or not os.path.isfile(os.path.join(base,tgt)):continue
            seen.add(tgt);full=tgt+('?'+u.query if u.query and not u.query.startswith('v=') else '')
            child,cl=info(tgt,full);node['children'].append(child);nodes[tgt]=(child,cl);q.append(tgt)
    allp=[os.path.relpath(os.path.join(d,f),base).replace('\\','/') for d,_,fs in os.walk(base) for f in fs if re.search(r'\.html?$',f,re.I)]
    orphans=sorted(p for p in allp if p not in seen)
    if orphans and site not in NO_ORPHANS:
        grp={'path':None,'title':'','orphans':True,'children':[info(p,p)[0] for p in orphans]};root['children'].append(grp)
    return root,len(allp)
CURATED={'abalonet':('Abalon Studio',None,[
 ('Abalon','eng/main.htm?page=news.htm',[('News','eng/news.htm',[]),('About','eng/about.htm',[]),('Support','eng/support.htm',[]),('Links','eng/link0.htm',[('Links 2','eng/link1.htm',[]),('Links 3','eng/link2.htm',[])]),('Games','eng/games.htm',[])]),
 ('Dispel','eng/dispel/dispel.htm',[('News','eng/dispel/news.htm',[]),('Story',None,[('Dawn','eng/dispel/di_story1.htm',[]),('Establishment of the Holy See','eng/dispel/di_story2.htm',[]),("Becoming the Hero's Pope",'eng/dispel/di_story3.htm',[])]),('Features','eng/dispel/di_features.htm',[]),('Characters','eng/dispel/di_character.htm',[]),('Screenshots','eng/dispel/di_screenshot.htm',[('Screenshot 1','eng/dispel/img/screenshots/scr01.htm',[]),('Screenshot 2','eng/dispel/img/screenshots/scr02.htm',[]),('Screenshot 3','eng/dispel/img/screenshots/scr04.htm',[]),('Screenshot 4','eng/dispel/img/screenshots/scr05.htm',[])]),('Animation','eng/dispel/di_animation.htm',[]),('FAQ','eng/dispel/di_faq.htm',[])]),
 ('Colosseum','eng/dispel_multi/dispel_multi.htm',[('News','eng/dispel_multi/news.htm',[]),('Screenshots','eng/dispel/screenshot_multi.htm',[]),('Animation','eng/dispel/animation_multi.htm',[])])])}
CURATED['abalon-old']=('Abalon · Early Archive',None,[
 ('News','news.htm',[]),
 ('Company','intro.htm',[]),
 ('Game info 0','game.htm',[]),
 ('Game info 1','game_sub1.htm',[]),
 ('Game info 2','game_sub2.htm',[]),
 ('Screenshots','game_sub3.htm',[]),
])
def curated(site,spec,top=True):
    title,path,kids=spec
    if path:
        assert os.path.isfile(os.path.join(ARC,site,urlsplit(path).path)),path
    if path and 'main.htm' not in path:
        src=read(os.path.join(ARC,site,urlsplit(path).path))
        m=re.search(r'<script src="[^"]*site-shell\.js"([^>]*)>',src)
        if m:
            at=dict(re.findall(r'data-(\w+)="([^"]*)"',m.group(1)))
            from urllib.parse import quote
            path='eng/main.htm?page='+at['page']+('&sub='+quote(at['sub'],safe='') if at.get('sub') else '')
    n={'path':path,'title':title,'file':'','plain':True,'children':[curated(site,k,False) for k in kids]}
    if top or kids and not path or len(spec)==3 and kids and path and title in('Abalon','Dispel','Colosseum'):n['open']=True
    return n
out={}
for sid,entry in entries():
    if sid in CURATED:out[sid]=curated(sid,CURATED[sid]);print(sid,'curated');continue
    out[sid],n=build(sid,entry);print(sid,n,'pages')
    if sid=='english':out[sid]['title']='Basic Information - Dispel'
    if sid=='e2':
        home=out[sid];story=[]
        def flat(n):
            for c in n['children']:
                if c['path'] and c['path'].startswith('story of dispel'):story.append(c)
                flat(c)
        flat(home)
        for c in story:c['children']=[]
        home['children']=[c for c in home['children'] if c not in story]
        story.sort(key=lambda c:c['path'])
        for i,c in enumerate(story,1):c['title']='story of dispel %d'%i
        for c in home['children']:
            if c['path'] and c['path'].startswith('patch/'):c['title']='patch ver 1.31'
        def nosym(n):
            if n['path']:n['path']=unquote(n['path'].split('?')[0])
            for k in n['children']:nosym(k)
        nosym(home)
        home['children'][1:1]=story
        # E2 Soft pages from outside the Dispel site: nothing links to them, so they are listed here
        for title,path in (('Dispel Multi beta test','event/beta3.htm'),('E2 Soft games','games/games.htm'),('E2 Soft games 2001','games/games2001.htm'),('E2 Soft history 2000','company/history_2000.htm'),('E2 Soft history 2001','company/history_2001.htm'),('Dispel FAQ','faq/faq.htm'),('E2 Soft shop','shop/shop.htm')):
            assert os.path.isfile(os.path.join(ARC,sid,path)),path
            home['children'].append({'path':path,'title':title,'file':os.path.basename(path),'children':[]})
    if sid=='ttime':
        # Each page once: the Chinese originals (index.html, disbuy.htm) open with the language button.
        # The promotion page opens in a script pop-up, which the link search does not see.
        page=lambda title,path:{'path':path,'title':title,'file':path,'children':[]}
        home=out[sid];home['children']=[page('T-TIME promotion','disbuy-english.htm'),page('T-TIME release list','release/release.htm')]
json.dump(out,open(os.path.join(ROOT,'assets','site-tree.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
