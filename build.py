import json,os,html
from PIL import Image
e=html.escape
P=json.load(open('projects.json'))
os.makedirs('site/shots',exist_ok=True)
have={}
for p in P:
    f=f"shots/{p['slug']}.jpg"
    if os.path.exists(f):
        Image.open(f).convert('RGB').resize((1280,800),Image.LANCZOS).save(f"site/shots/{p['slug']}.webp",'WEBP',quality=80,method=6);have[p['slug']]=1
EMAIL="abdallahel7asany@gmail.com";PHONE="+20 102 732 7960"
LI="https://www.linkedin.com/in/abdallahel7asany";GH="https://github.com/abdallahelhasany"
POS="Full-Stack Developer | Backend-Focused (Laravel & PHP)"
F=[
 dict(id="beam",no="01",name="BEAM",sub="Educational LMS & AI-Powered Learning Platform",url="https://beamstudy.org",host="beamstudy.org",tag="",
  stack="Laravel, MySQL, Redis, Docker, n8n",
  intro="Architected and deployed an end-to-end LMS for Egyptian high school students: authentication, course enrollments, interactive quizzes and structured video streaming.",
  pts=["Integrated n8n workflows with MySQL to power a 24/7 AI student-support agent that answers inquiries and streamlines support.","Designed a normalized MySQL schema and added Redis caching to keep response times reliable during peak exam traffic.","Run a Linux production VPS (Nginx, PHP-FPM, Docker) behind Cloudflare DNS/SSL for availability and DDoS resilience."]),
 dict(id="rox",no="02",name="Ro-X",sub="CRM for a Performance Marketing Agency",url="",host="",tag="Client project, in development",
  stack="Laravel, Next.js, MySQL, Redis, Docker",
  intro="Analyzed the agency's sales, onboarding and campaign-tracking workflows and am building a custom CRM with a Laravel REST API and a Next.js interface.",
  pts=["Role-based access with 5 roles and assignment-based visibility (owner, sales, account manager, media buyer, designer), plus a read-only client portal.","Sales pipeline synced one-way from the sales spreadsheet, with deal handover workflow, client onboarding checklists and a task and creative review workflow.","Rule-based alert engine (ROAS, stock, overdue follow-ups and invoices), monthly billing cycles and a full audit log of all changes."]),
 dict(id="tabe3",no="03",name="Tabe3",sub="Education Center Management SaaS",url="https://tabe3.electroagency.net",host="tabe3.electroagency.net",tag="",
  stack="Laravel, Next.js, MySQL, Redis",
  intro="Designed a platform for tutoring centers with QR-based attendance and Telegram/email notifications.",
  pts=["Modeled a 26+ table database schema and an encrypted HLS video delivery pipeline with multi-role access control."]),
 dict(id="electro",no="04",name="Electro Agency Website",sub="Next.js, React Three Fiber, GSAP",url="https://electroagency.net",host="electroagency.net",tag="",
  stack="Next.js, React Three Fiber, GSAP",
  intro="Led the redesign under the Electro rebrand, including a scroll-driven 3D hero experience, with detailed design and animation handoff documentation.",pts=[]),
]
NAV=[("work.html","Work"),("systems.html","Systems"),("about.html","About"),("contact.html","Contact")]
def head(title,desc):
    return """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>@T@</title><meta name="description" content="@D@"><meta name="theme-color" content="#F2EFE7">
<link rel="icon" href="favicon.svg"><link rel="stylesheet" href="style.css">
<script>(function(d){var r=d.documentElement;if(!matchMedia('(prefers-reduced-motion: reduce)').matches){r.classList.add('js');try{if(sessionStorage.getItem('pt')==='1'){r.classList.add('pt-in');sessionStorage.removeItem('pt')}if(sessionStorage.getItem('intro')==='1')r.classList.add('noint')}catch(e){}setTimeout(function(){if(!window.__ok)r.classList.remove('js')},5000)}})(document)</script></head><body>
<a class="skip" href="#main">Skip to content</a>""".replace('@T@',e(title)).replace('@D@',e(desc))
def hdr(cur):
    AC=' aria-current="page"'
    n=''.join('<a href="%s"%s>%s</a>'%(h,AC if h==cur else '',t) for h,t in NAV)
    s=''.join(f'<a href="{h}">{t}</a>' for h,t in [("index.html","Home")]+NAV)
    return f'''<header class="hdr"><a class="mark" href="index.html" aria-label="Abdallah Elhasany, home">Abdallah Elhasany <span class="sep" aria-hidden="true">|</span> <b lang="ar" dir="rtl">عبدالله الحسني</b></a>
<nav class="nav" aria-label="Main">{n}</nav><button class="menu" aria-expanded="false" aria-controls="sheet">Menu</button></header>
<div class="sheet" id="sheet">{s}<small>{POS}</small></div><div class="curtain" aria-hidden="true"></div><div class="cur" aria-hidden="true"></div>'''
def foot():
    return f'''<footer class="dark cta"><p class="eyebrow">Contact</p><a class="big" href="mailto:{EMAIL}" style="margin-top:22px">Have a system to build? <em>Let's talk.</em></a>
<div class="ftr"><span>Abdallah Elhasany | <span class="ar" lang="ar" dir="rtl">عبدالله الحسني</span></span><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="{GH}" target="_blank" rel="noopener">GitHub</a></li></ul></div></footer>
<script src="js/gsap.min.js"></script><script src="js/ScrollTrigger.min.js"></script><script src="js/main.js"></script></body></html>'''
def pagehead(eb,h1,lede):
    return f'<section class="ph"><p class="eyebrow fade">{eb}</p><h1 data-split>{h1}</h1><p class="fade">{lede}</p></section>'
def write(name,body): open('site/'+name,'w').write(body)

# ---------- home
feat=''.join(f'<a href="work.html#{f["id"]}" data-img="flag/{f["id"]}-d.webp" data-cursor="Open"><span class="no">{f["no"]}</span><h3>{e(f["name"])}</h3><p>{e(f["sub"])}.<br>{e(f["stack"])}.</p><span class="go" aria-hidden="true">&#8599;</span></a>' for f in F)
chap=[];seen=[]
for p in P:
    if p['group'] not in seen: seen.append(p['group'])
chl=''.join(f'<li><a href="systems.html#c{i+1}"><span>{e(g)}</span><em>{sum(1 for p in P if p["group"]==g)}</em></a></li>' for i,g in enumerate(seen))
marq=''.join(f'<span>{e(w)}</span>' for w in ["PHP","Laravel","REST APIs","Sanctum","RBAC","MySQL","Redis","Next.js","React","Docker","Nginx","Cloudflare","n8n"])
home=head("Abdallah Elhasany | عبدالله الحسني, Full-Stack Developer","Full-Stack Developer, backend-focused (Laravel & PHP). Founder of Electro. Selected work and thirty working Laravel systems.")+f'''
<div class="intro" aria-hidden="true"><div><span class="n">Abdallah Elhasany</span><span class="a" lang="ar" dir="rtl">عبدالله الحسني</span><span class="bar"></span></div></div>
{hdr("index.html")}<main id="main">
<section class="hero"><div class="glow" aria-hidden="true"></div>
<p class="eyebrow fade">{e(POS)}</p>
<div><h1 data-split>Abdallah Elhasany <span class="rule" aria-hidden="true"></span> <span class="ar" lang="ar" dir="rtl">عبدالله الحسني</span></h1>
<p class="lede fade">I build scalable Laravel REST APIs and Next.js frontends with modular architecture and role-based access control.</p></div>
<div class="row fade"><span>Samanoud, Egypt &nbsp;/&nbsp; Founder, Electro</span><span class="scroll"><i></i>Scroll</span></div></section>
<div class="marq" aria-hidden="true"><div class="t">{marq}</div></div>
<section class="dark stmt"><p class="eyebrow">Profile</p><p>Full-stack developer with a strong backend focus and founder of Electro, a digital agency. I build scalable Laravel REST APIs and Next.js frontends with modular architecture and role-based access control, and deploy them on Linux with Docker, Nginx and Cloudflare.</p></section>
<section class="sec"><div class="sec-h"><h2 data-split>Selected work</h2><a class="btn fade" href="work.html">All case studies <span aria-hidden="true">&#8599;</span></a></div>
<div class="feat">{feat}<div class="peek" aria-hidden="true"><img src="flag/beam-d.webp" alt="" width="1440" height="900"></div></div></section>
<section class="dark sec"><div class="depth"><div class="big" data-count="30" aria-label="30">30</div><div><p class="fade">Behind these four sit thirty working Laravel systems. Each is deployed with a live demo and public source, and grouped by the business problem it removes.</p><a class="btn fade" href="systems.html">See the thirty systems <span aria-hidden="true">&#8599;</span></a></div></div>
<ul class="chapters">{chl}</ul></section>
</main>'''+foot()
write('index.html',home)

# ---------- work
cases=''
for f in F:
    links=(f'<p class="links"><a class="live lnk" href="{f["url"]}" target="_blank" rel="noopener">Open {f["host"]} <span aria-hidden="true">&#8599;</span></a></p>' if f['url'] else '<p class="note">A private client system. The screen shown is its sign-in page; there is no public demo.</p>')
    tag=f'<span class="eyebrow">{e(f["tag"])}</span>' if f['tag'] else ''
    pts=''.join(f'<li>{e(x)}</li>' for x in f['pts'])
    cases+=f'''<section class="case" id="{f["id"]}"><div class="top"><span class="eyebrow">{f["no"]} / 04</span>{tag}</div>
<h2 data-split>{e(f["name"])}</h2><p class="sub fade">{e(f["sub"])}</p>
<div class="stage"><div class="media" data-cursor="{'Open' if f['url'] else ''}"><img src="flag/{f["id"]}-d.webp" width="1440" height="900" loading="lazy" alt="{e(f["name"])} on desktop"></div><div class="phone"><img src="flag/{f["id"]}-m.webp" width="390" height="844" loading="lazy" alt="{e(f["name"])} on a phone"></div></div>
<div class="facts"><div class="fade"><p class="sub" style="margin-top:0;max-width:24em">{e(f["intro"])}</p><dl style="margin-top:28px"><dt>Stack</dt><dd>{e(f["stack"])}</dd></dl>{links}</div>{f'<ul class="fade">{pts}</ul>' if pts else '<div></div>'}</div></section>'''
write('work.html',head("Work | Abdallah Elhasany","Four products by Abdallah Elhasany: BEAM, Ro-X, Tabe3 and the Electro Agency website.")+hdr("work.html")+'<main id="main">'+pagehead("Selected work","Four products, <em>in detail.</em>","BEAM, Ro-X, Tabe3 and the Electro website. What each one is, what I built, and the stack under it.")+cases+'</main>'+foot())

# ---------- systems
INTRO={"Workflow and approvals":"Work that has to move in order, be signed off, and leave a record of who did what.","Access, tenancy and trust":"Who can see what, who changed it, and how a company proves it afterwards.","Revenue and sales operations":"Leads, billing, campaigns and stock: the places where small mistakes cost money.","Intake and integrations":"Getting data in and out of a system safely, from spreadsheets to webhooks to a QR scan.","Service and knowledge":"Support teams and the knowledge they depend on, with AI used where it is honest about its limits.","Reliability and engineering quality":"The unglamorous work that keeps software running, measured and testable."}
ROM=["I","II","III","IV","V","VI"]
def login(p):
    if p['email'] and p['pw']: return f'<dt>Demo login</dt><dd class="mono">{e(p["email"])}<br>{e(p["pw"])}</dd>'
    m={'production-readiness-kit':'None needed','test-case-generator':'Create a free account on the sign-in page','audit-log-package':'See the repository README'}
    return f'<dt>Demo login</dt><dd>{m.get(p["slug"],"Shown on the sign-in page")}</dd>'
def proj(p):
    img=(f'<img src="shots/{p["slug"]}.webp" width="1280" height="800" loading="lazy" alt="Screenshot of {e(p["title"])}, captured from the live demo">' if p['slug'] in have else f'<div class="pending" aria-hidden="true"><span>{p["n"]:02d}</span></div>')
    return f'''<article class="proj" id="{p['slug']}"><header><span class="num">{p['n']:02d}</span><h3>{e(p['title'])}</h3></header>
<a class="media" href="{e(p['url'])}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true" data-cursor="Open">{img}</a>
<div class="body"><p class="problem">{e(p['problem'])}</p><dl><dt>Stack</dt><dd>{' / '.join(e(s) for s in p['stack'])}</dd>{login(p)}</dl>
<p class="links"><a class="live lnk" href="{e(p['url'])}" target="_blank" rel="noopener">Open live demo <span aria-hidden="true">&#8599;</span></a><a class="lnk" href="{e(p['repo'])}" target="_blank" rel="noopener">Source</a></p></div></article>'''
secs=''
for i,g in enumerate(seen):
    secs+=f'<section class="chap" id="c{i+1}"><div class="chead"><span class="rom">{ROM[i]}</span><h2>{e(g)}</h2><p>{e(INTRO[g])}</p></div><div class="plist">{"".join(proj(p) for p in P if p["group"]==g)}</div></section>'
write('systems.html',head("Systems | Abdallah Elhasany","Thirty working Laravel systems with live demos, grouped by the business problem each removes.")+hdr("systems.html")+'<main id="main">'+pagehead("Depth","Thirty systems, <em>one standard.</em>","Each is a working Laravel application with a live demo, public source and a demo login where it needs one. They are grouped by the problem they remove for a business, not by technology.")+secs+'</main>'+foot())

# ---------- about
skills=[("Backend","PHP, Laravel, REST API design, Sanctum authentication, RBAC, OOP, MVC, modular monolith, Livewire"),("Databases","MySQL, Redis, schema design and normalization, data modeling, query optimization"),("Frontend","JavaScript (ES6+), React, Next.js, Tailwind CSS, Bootstrap, SASS, HTML5, CSS3, Axios"),("DevOps & Tools","Linux (VPS administration), Nginx, Docker, Cloudflare, Git, GitHub, Postman, Pest, Pint"),("Automation & AI","AI-assisted development, AI coding agents, prompt engineering, LLM integration, n8n workflow automation"),("Business Systems","Systems analysis and design, requirements documentation, business process modeling, ERD and database design, CRM and ERP concepts"),("Practices","Clean architecture, system analysis and design, requirements documentation, Agile delivery")]
sk=''.join(f'<div><b>{e(a)}</b><p>{e(b)}</p></div>' for a,b in skills)
jobs=["Lead architecture and end-to-end delivery of client and internal web systems, from database design and APIs to UI.","Build modular Laravel backends with REST APIs, Sanctum authentication and role-based access control.","Developing a custom CRM system for the client company Ro-X using Laravel, MySQL and Next.js.","Design and build custom portfolio websites for clients, from UI direction to deployment.","Use AI tools, LLMs and coding agents in daily delivery (requirements analysis, specs, code generation, review, debugging and documentation).","Gather and analyze business requirements, then translate them into technical specs, workflows and phased delivery plans."]
about=head("About | Abdallah Elhasany","Full-stack developer with a backend focus, founder of Electro. Experience, skills and education.")+hdr("about.html")+f'''<main id="main">{pagehead("About","Backend first, <em>full stack</em> in practice.",e(POS))}
<section class="ab"><h2>Profile</h2><p class="sum fade">Full-stack developer with a strong backend focus and founder of Electro, a digital agency. I build scalable Laravel REST APIs and Next.js frontends with modular architecture and role-based access control, and deploy them on Linux with Docker, Nginx and Cloudflare. I use AI tools and coding agents across the whole development workflow, from analysis and specs to implementation and review, to deliver faster. Business Information Systems student with hands-on experience in requirements analysis, business process modeling and database design.</p></section>
<section class="ab"><h2>Experience</h2><div class="job fade"><h3>Founder &amp; Full-Stack Developer, Electro</h3><p class="meta">El-Mansoura, Egypt &nbsp;/&nbsp; April 2025 to Present</p><ul>{"".join(f"<li>{e(j)}</li>" for j in jobs)}</ul></div></section>
<section class="ab"><h2>Technical skills</h2><div class="skills fade">{sk}</div></section>
<section class="ab"><h2>Education</h2><div class="edu fade"><h3>B.Sc. in Business Information Systems</h3><p>Egyptian Higher Institute for Commerce and Computers, Mansoura. Sep 2024 to Expected 2028.</p><p>Focus: information systems analysis and design, database systems, business process management, enterprise systems.</p>
<div class="cert"><span>Web Development, Microsoft (Dec 2025)</span><span>Full Stack Development Path, T-Square (Mar 2025)</span><span>Languages: Arabic (Native), English (Conversational)</span></div></div></section></main>'''+foot()
write('about.html',about)

# ---------- contact
contact=head("Contact | Abdallah Elhasany","Contact Abdallah Elhasany, full-stack developer in Samanoud, Egypt.")+hdr("contact.html")+f'''<main id="main">{pagehead("Contact","Let's <em>talk.</em>","For a new system, a CRM or a platform that needs a backend that holds up. Email is the quickest way.")}
<section class="ct"><a class="mail fade" href="mailto:{EMAIL}">{EMAIL}</a>
<div class="grid"><div class="fade"><b>Phone</b><a href="tel:+201027327960">{PHONE}</a></div><div class="fade"><b>Location</b><span>Samanoud, Egypt</span></div><div class="fade"><b>LinkedIn</b><a href="{LI}" target="_blank" rel="noopener">linkedin.com/in/abdallahel7asany</a></div><div class="fade"><b>GitHub</b><a href="{GH}" target="_blank" rel="noopener">github.com/abdallahelhasany</a></div></div></section></main>'''+foot()
write('contact.html',contact)
print('built',len(have),'system shots')
