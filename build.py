import json,os,html
from PIL import Image
P=json.load(open('projects.json'))
os.makedirs('site/shots',exist_ok=True)
have={}
for p in P:
    f=f"shots/{p['slug']}.jpg"
    if os.path.exists(f):
        im=Image.open(f).convert('RGB'); im=im.resize((1280,800),Image.LANCZOS)
        im.save(f"site/shots/{p['slug']}.webp",'WEBP',quality=80,method=6); have[p['slug']]=True
groups=[]
for p in P:
    if not groups or groups[-1][0]!=p['group']: groups.append((p['group'],[]))
    groups[-1][1].append(p)
INTRO={
"Workflow and approvals":"Work that has to move in order, be signed off, and leave a record of who did what.",
"Access, tenancy and trust":"Who can see what, who changed it, and how a company proves it afterwards.",
"Revenue and sales operations":"Leads, billing, campaigns and stock: the places where small mistakes cost money.",
"Intake and integrations":"Getting data in and out of a system safely, from spreadsheets to webhooks to a QR scan.",
"Service and knowledge":"Support teams and the knowledge they depend on, with AI used where it is honest about its limits.",
"Reliability and engineering quality":"The unglamorous work that keeps software running, measured and testable.",
}
ROM=["I","II","III","IV","V","VI"]
e=html.escape
def login(p):
    if p['email'] and p['pw']:
        return f'<dt>Demo login</dt><dd class="mono">{e(p["email"])}<br>{e(p["pw"])}</dd>'
    if p['slug']=='production-readiness-kit': return '<dt>Demo login</dt><dd>None needed</dd>'
    if p['slug']=='test-case-generator': return '<dt>Demo login</dt><dd>Create a free account on the sign-in page</dd>'
    if p['slug']=='audit-log-package': return '<dt>Demo login</dt><dd>See the repository README</dd>'
    return '<dt>Demo login</dt><dd>Shown on the sign-in page</dd>'
def proj(p):
    img=(f'<img src="shots/{p["slug"]}.webp" width="1280" height="800" loading="lazy" alt="Screenshot of {e(p["title"])}, captured from the live demo">'
         if p['slug'] in have else f'<div class="pending" aria-hidden="true"><span>{p["n"]:02d}</span></div>')
    live=(f'<a class="live" href="{e(p["url"])}" target="_blank" rel="noopener">Open live demo<i aria-hidden="true"> &#8599;</i></a>')
    return f'''<article class="proj reveal" id="{p['slug']}">
<header><span class="num">{p['n']:02d}</span><h3>{e(p['title'])}</h3></header>
<a class="shot" href="{e(p['url'])}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true">{img}</a>
<div class="body"><p class="problem">{e(p['problem'])}</p>
<dl><dt>Stack</dt><dd>{' / '.join(e(s) for s in p['stack'])}</dd>{login(p)}</dl>
<p class="links">{live}<a href="{e(p['repo'])}" target="_blank" rel="noopener">Source</a></p></div></article>'''
secs=''; idx=''
for i,(g,ps) in enumerate(groups):
    secs+=f'''<section class="chapter" id="c{i+1}"><div class="chead"><span class="rom">{ROM[i]}</span><h2>{e(g)}</h2><p>{e(INTRO[g])}</p></div><div class="plist">{''.join(proj(p) for p in ps)}</div></section>'''
    idx+=f'<li><a href="#c{i+1}"><span>{ROM[i]}</span>{e(g)}<em>{len(ps)}</em></a></li>'
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Abdallah Elhasany | عبدالله الحسني, Laravel work</title>
<meta name="description" content="Thirty working Laravel systems, each with a live demo, grouped by the business problem it removes. By Abdallah Elhasany.">
<meta name="theme-color" content="#F2EFE7"><link rel="icon" href="favicon.svg"><link rel="stylesheet" href="style.css"></head><body>
<a class="skip" href="#work">Skip to the work</a>
<header class="top"><span class="mark">Abdallah Elhasany <b lang="ar" dir="rtl">عبدالله الحسني</b></span><span class="yr">Selected work, 2026</span></header>
<main><section class="hero"><p class="eyebrow">Laravel / Backend / Full stack</p>
<h1>Thirty systems that run a business <em>quietly.</em></h1>
<div class="hero2"><p class="lede">Each project below is deployed and can be opened now. They are grouped by the problem they remove for a business, not by technology. Every one has its source public, a demo login where it needs one, and a line on what it is for.</p>
<ol class="index" aria-label="Chapters">{idx}</ol></div>
<p class="ar" lang="ar" dir="rtl">عبدالله الحسني</p></section>
<div id="work">{secs}</div></main>
<footer><div><p class="fname">Abdallah Elhasany</p><p class="far" lang="ar" dir="rtl">عبدالله الحسني</p></div>
<ul><li><a href="mailto:abdallahel7asany@gmail.com">abdallahel7asany@gmail.com</a></li><li><a href="https://github.com/abdallahelhasany" target="_blank" rel="noopener">github.com/abdallahelhasany</a></li><li><a href="https://www.linkedin.com/in/abdallahel7asany" target="_blank" rel="noopener">linkedin.com/in/abdallahel7asany</a></li></ul></footer>
<script src="app.js"></script></body></html>'''
open('site/index.html','w').write(page)
print(len(have),'screenshots')
