import re,pathlib,json,sys
from playwright.sync_api import sync_playwright
R=pathlib.Path('.');bad=[]
ps=[p for p in R.rglob('*.html') if '_build' not in p.parts]
for p in ps:
    t=p.read_text()
    for u in re.findall(r'(?:href|src)="(/[^"]*)"',t):
        q=R/u.strip('/'); q=q/'index.html' if u.endswith('/') else q
        if not q.exists(): bad.append((str(p),u))
    ti=re.search('<title>(.*?)</title>',t)[1]; 
    if len(ti)>62: bad.append((str(p),'long title',len(ti)))
    if t.count('<h1')!=1: bad.append((str(p),'h1'))
    for j in re.findall(r'ld\+json">(.*?)</script>',t): json.loads(j)
print(len(ps),'files; problems:',bad)
out=sys.argv[1]
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='chrome')
    pg=b.new_page()
    for n in (48,96,144,192):
        pg.set_viewport_size({'width':n,'height':n}); pg.set_content(f'<body style="margin:0">{(R/"assets/favicon.svg").read_text()}'); pg.screenshot(path=f'assets/favicon-{n}.png',omit_background=True)
    for w in (1280,390):
        pg.set_viewport_size({'width':w,'height':900})
        for n,u in (('home','/'),('tool','/reviews/pianoforall/'),('guide','/guides/chicken-coop-nz/')):
            pg.goto('http://localhost:8792'+u); pg.wait_for_timeout(500)
            print(w,u,'overflow',pg.evaluate('document.documentElement.scrollWidth-innerWidth'))
            pg.screenshot(path=f'{out}/rr_{n}_{w}.png',full_page=(n!='tool'))
    b.close()
