# Turns index.html into mayank.1, so the web page and the manual page never drift apart.
import re
from bs4 import BeautifulSoup, NavigableString
s=BeautifulSoup(open('index.html',encoding='utf-8'),'html.parser')
def esc(x): return x.replace('\\','\\e').replace('-','\\-').replace("'",'\\(aq')
def inline(n):
    out=''
    for c in n.children:
        if isinstance(c,NavigableString): out+=esc(re.sub(r'\s+',' ',str(c)))
        elif c.name=='br': out+='\n.br\n'
        elif c.name=='b': out+='\\fB'+inline(c)+'\\fR'
        elif c.name in ('var','em'): out+='\\fI'+inline(c)+'\\fR'
        elif c.name=='a':
            h=c['href'].replace('mailto:',''); w=c.get_text()
            out+=inline(c) if '.' in w and w in h else inline(c)+' <'+esc(h)+'>'
        else: out+=inline(c)
    return out
def para(x): return '\n'.join(('\\&'+l if l[:1] in "'" or (l[:1]=='.' and l!='.br') else l) for l in (y.strip() for y in x.strip().split('\n')))
o=['.\\" Generated from index.html','.TH MAYANK 1 "2026-12-25" "NCR" "User Commands"']
for sec in s.main.find_all('section'):
    name=sec.h2.get_text(); o.append('.SH "'+name+'"'); first=True
    for e in sec.find_all(recursive=False):
        if e.name=='h2': continue
        c=e.get('class') or []
        if 'sr' in c or 'tall' in c: continue
        if e.name=='div': o.append(para(inline(e.h1))); first=False
        elif e.name=='p':
            if not first: o.append('.PP')
            o.append(para(inline(e))); first=False
        elif e.name=='pre':
            o+=['.PP','.nf']+['\\&'+esc(l) for l in e.get_text().strip('\n').split('\n')]+['.fi']; first=False
            if o[-len(e.get_text().strip(chr(10)).split(chr(10)))-4].startswith('.SH'): o.pop(-len(e.get_text().strip(chr(10)).split(chr(10)))-3)
        elif e.name=='dl':
            for dt in e.find_all('dt',recursive=False):
                o+=['.TP','.B '+esc(dt.get_text())]
                dd=dt.find_next_sibling('dd'); ps=dd.find_all('p',recursive=False) or [dd]
                for i,p in enumerate(ps):
                    if i: o.append('.IP')
                    o.append(para(inline(p)))
        elif e.name=='table':
            for tr in e.find_all('tr'): o+=['.TP 8','.B '+tr.th.get_text(),para(inline(tr.td))]
        elif e.name=='ul':
            for li in e.find_all('li'):
                o+=([] if first else ['.PP'])+[para(inline(li))]; first=False
open('mayank.1','w',encoding='utf-8').write('\n'.join(o)+'\n')
