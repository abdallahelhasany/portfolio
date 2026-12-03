import json,os,html,re
from PIL import Image
e=html.escape
P=json.load(open('projects.json'))
os.makedirs('site/ar',exist_ok=True)
EMAIL="abdallahel7asany@gmail.com";PHONE="+20 102 732 7960"
IG="https://www.instagram.com/abdallahelhasany_/";IGH="abdallahelhasany_"
REELS=json.load(open("reels.json"))
LI="https://www.linkedin.com/in/abdallahel7asany";GH="https://github.com/abdallahelhasany"

# ---------- Arabic helpers: wrap Latin runs in bdi, Arabic-Indic digits outside them
LAT=re.compile(r'[A-Za-z][A-Za-z0-9.+#&/_-]*(?: ?[A-Za-z0-9][A-Za-z0-9.+#&/_-]*)*(?<![ ])')
DIG=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')
def _seg(t):
    out='';pos=0
    for m in LAT.finditer(t):
        out+=t[pos:m.start()].translate(DIG)+'<bdi dir="ltr">'+m.group(0)+'</bdi>';pos=m.end()
    return out+t[pos:].translate(DIG)
def ar(s):
    s=e(s,quote=False)
    parts=re.split(r'(<[^>]+>)',s.replace('&lt;em&gt;','<em>').replace('&lt;/em&gt;','</em>'))
    return ''.join(x if x.startswith('<') else _seg(x) for x in parts)
def en(s): return e(s,quote=False).replace('&lt;em&gt;','<em>').replace('&lt;/em&gt;','</em>')

# ---------- content
POS={'en':"Full-Stack Developer | Backend-Focused (Laravel & PHP)",'ar':"مطوّر Full-Stack | تركيز على Backend (Laravel و PHP)"}
NAME={'en':"Abdallah Elhasany",'ar':"عبدالله الحسني"}
T={
'en':dict(nav=[("work.html","Work"),("systems.html","Systems"),("about.html","About"),("contact.html","Contact")],home="Home",menu="Menu",close="Close",skip="Skip to content",
 switch="عربي",switch_label="Switch to Arabic",
 lede="I build scalable Laravel REST APIs and Next.js frontends with modular architecture and role-based access control.",
 row="Samanoud, Egypt &nbsp;/&nbsp; Founder, Electro",scroll="Scroll",profile="Profile",
 stmt="Full-stack developer with a strong backend focus and founder of Electro, a digital agency. I build scalable Laravel REST APIs and Next.js frontends with modular architecture and role-based access control, and deploy them on Linux with Docker, Nginx and Cloudflare.",
 selwork="Selected work",allcases="All case studies",
 depth="Behind these four sit thirty working Laravel systems. Each is deployed with a live demo and public source, and grouped by the business problem it removes.",seethirty="See the thirty systems",
 cta_eb="Contact",cta="Have a system to build? <em>Let's talk.</em>",
 w_eb="Selected work",w_h1="Four products, <em>in detail.</em>",w_lede="BEAM, Ro-X, Tabe3 and the Electro website. What each one is, what I built, and the stack under it.",
 stack="Stack",open_="Open ",private="Image to follow.",
 s_eb="Depth",s_h1="Thirty systems, <em>one standard.</em>",s_lede="Each is a working Laravel application with a live demo, public source and a demo login where it needs one. They are grouped by the problem they remove for a business, not by technology.",
 demo="Demo login",live="Open live demo",src="Source",nolog="None needed",reglog="Create a free account on the sign-in page",readme="See the repository README",shown="Shown on the sign-in page",
 a_eb="About",a_h1="Backend first, <em>full stack</em> in practice.",a_prof="Profile",a_exp="Experience",a_sk="Technical skills",a_edu="Education",
 summary="Full-stack developer with a strong backend focus and founder of Electro, a digital agency. I build scalable Laravel REST APIs and Next.js frontends with modular architecture and role-based access control, and deploy them on Linux with Docker, Nginx and Cloudflare. I use AI tools and coding agents across the whole development workflow, from analysis and specs to implementation and review, to deliver faster. Business Information Systems student with hands-on experience in requirements analysis, business process modeling and database design.",
 job_h="Founder &amp; Full-Stack Developer, Electro",job_m="El-Mansoura, Egypt &nbsp;/&nbsp; April 2025 to Present",
 jobs=["Lead architecture and end-to-end delivery of client and internal web systems, from database design and APIs to UI.","Build modular Laravel backends with REST APIs, Sanctum authentication and role-based access control.","Developing a custom CRM system for the client company Ro-X using Laravel, MySQL and Next.js.","Design and build custom portfolio websites for clients, from UI direction to deployment.","Use AI tools, LLMs and coding agents in daily delivery (requirements analysis, specs, code generation, review, debugging and documentation).","Gather and analyze business requirements, then translate them into technical specs, workflows and phased delivery plans."],
 skills=[("Backend","PHP, Laravel, REST API design, Sanctum authentication, RBAC, OOP, MVC, modular monolith, Livewire"),("Databases","MySQL, Redis, schema design and normalization, data modeling, query optimization"),("Frontend","JavaScript (ES6+), React, Next.js, Tailwind CSS, Bootstrap, SASS, HTML5, CSS3, Axios"),("DevOps & Tools","Linux (VPS administration), Nginx, Docker, Cloudflare, Git, GitHub, Postman, Pest, Pint"),("Automation & AI","AI-assisted development, AI coding agents, prompt engineering, LLM integration, n8n workflow automation"),("Business Systems","Systems analysis and design, requirements documentation, business process modeling, ERD and database design, CRM and ERP concepts"),("Practices","Clean architecture, system analysis and design, requirements documentation, Agile delivery")],
 edu_h="B.Sc. in Business Information Systems",edu_p="Egyptian Higher Institute for Commerce and Computers, Mansoura. Sep 2024 to Expected 2028.",edu_f="Focus: information systems analysis and design, database systems, business process management, enterprise systems.",
 certs=["Web Development, Microsoft (Dec 2025)","Full Stack Development Path, T-Square (Mar 2025)","Languages: Arabic (Native), English (Conversational)"],
 c_eb="Contact",c_h1="Let's <em>talk.</em>",c_lede="For a new system, a CRM or a platform that needs a backend that holds up. Email is the quickest way.",
 phone="Phone",loc="Location",locv="Samanoud, Egypt",
 chapters=["Workflow and approvals","Access, tenancy and trust","Revenue and sales operations","Intake and integrations","Service and knowledge","Reliability and engineering quality"],
 intros=["Work that has to move in order, be signed off, and leave a record of who did what.","Who can see what, who changed it, and how a company proves it afterwards.","Leads, billing, campaigns and stock: the places where small mistakes cost money.","Getting data in and out of a system safely, from spreadsheets to webhooks to a QR scan.","Service teams and the knowledge they depend on, with AI used where it is honest about its limits.","The unglamorous work that keeps software running, measured and testable."],
 titles=("Abdallah Elhasany | Full-Stack Developer","Work | Abdallah Elhasany","Systems | Abdallah Elhasany","About | Abdallah Elhasany","Contact | Abdallah Elhasany"),
 descs=("Full-Stack Developer, backend-focused (Laravel & PHP). Founder of Electro. Selected work and thirty working Laravel systems.","Four products by Abdallah Elhasany: BEAM, Ro-X, Tabe3 and the Electro Agency website.","Thirty working Laravel systems with live demos, grouped by the business problem each removes.","Full-stack developer with a backend focus, founder of Electro. Experience, skills and education.","Contact Abdallah Elhasany, full-stack developer in Samanoud, Egypt."),
 F=[dict(sub="Educational LMS & AI-Powered Learning Platform",tag="",intro="Architected and deployed an end-to-end LMS for Egyptian high school students: authentication, course enrollments, interactive quizzes and structured video streaming.",pts=["Integrated n8n workflows with MySQL to power a 24/7 AI student-support agent that answers inquiries and streamlines support.","Designed a normalized MySQL schema and added Redis caching to keep response times reliable during peak exam traffic.","Run a Linux production VPS (Nginx, PHP-FPM, Docker) behind Cloudflare DNS/SSL for availability and DDoS resilience."]),
   dict(sub="CRM for a Performance Marketing Agency",tag="Client project, in development",intro="Analyzed the agency's sales, onboarding and campaign-tracking workflows and am building a custom CRM with a Laravel REST API and a Next.js interface.",pts=["Role-based access with 5 roles and assignment-based visibility (owner, sales, account manager, media buyer, designer), plus a read-only client portal.","Sales pipeline synced one-way from the sales spreadsheet, with deal handover workflow, client onboarding checklists and a task and creative review workflow.","Rule-based alert engine (ROAS, stock, overdue follow-ups and invoices), monthly billing cycles and a full audit log of all changes."]),
   dict(sub="Education Center Management SaaS",tag="Co-Founder",intro="Designed a platform for tutoring centers with QR-based attendance and Telegram/email notifications.",pts=["Modeled a 26+ table database schema and an encrypted HLS video delivery pipeline with multi-role access control."]),
   dict(sub="Next.js, React Three Fiber, GSAP",tag="",intro="Led the redesign under the Electro rebrand, including a scroll-driven 3D hero experience, with detailed design and animation handoff documentation.",pts=[])],
 names=["BEAM","Ro-X","Tabe3","Electro Agency Website"],
 problems=None),
'ar':dict(nav=[("work.html","العمل"),("systems.html","الأنظمة"),("about.html","نبذة"),("contact.html","تواصل")],home="الرئيسية",menu="القائمة",close="إغلاق",skip="تخطَّ إلى المحتوى",
 switch="EN",switch_label="التبديل إلى الإنجليزية",
 lede="أبني واجهات Laravel REST API قابلة للتوسع وواجهات أمامية بـ Next.js، بمعمارية معيارية وتحكم في الصلاحيات قائم على الأدوار.",
 row="سمنود، مصر &nbsp;/&nbsp; مؤسس Electro",scroll="مرّر",profile="نبذة",
 stmt="مطوّر Full-Stack بتركيز قوي على الـ Backend، ومؤسس Electro، وكالة رقمية. أبني واجهات Laravel REST API قابلة للتوسع وواجهات Next.js بمعمارية معيارية وتحكم في الصلاحيات قائم على الأدوار، وأنشرها على Linux باستخدام Docker وNginx وCloudflare.",
 selwork="أعمال مختارة",allcases="كل دراسات الحالة",
 depth="وراء هذه الأعمال الأربعة ثلاثون نظام Laravel يعمل فعلاً. كل نظام منشور بنسخة تجريبية حيّة وكود مفتوح، ومصنّف حسب المشكلة التجارية التي يحلّها.",seethirty="شاهد الأنظمة الثلاثين",
 cta_eb="تواصل",cta="هل لديك نظام تبنيه؟ <em>لنتحدث.</em>",
 w_eb="أعمال مختارة",w_h1="أربعة منتجات، <em>بالتفصيل.</em>",w_lede="BEAM وRo-X وTabe3 وموقع Electro. ما هو كل منها، وما الذي بنيته، وما التقنيات التي تقوم عليها.",
 stack="التقنيات",open_="افتح ",private="الصورة قريباً.",
 s_eb="العمق",s_h1="ثلاثون نظاماً، <em>بمعيار واحد.</em>",s_lede="كل نظام تطبيق Laravel يعمل، بنسخة تجريبية حيّة وكود مصدري مفتوح وبيانات دخول تجريبية عند الحاجة. مصنّفة حسب المشكلة التي تحلّها للأعمال، لا حسب التقنية.",
 demo="دخول تجريبي",live="افتح النسخة الحيّة",src="الكود",nolog="لا حاجة له",reglog="أنشئ حساباً مجانياً من صفحة الدخول",readme="راجع ملف README في المستودع",shown="تظهر في صفحة الدخول",
 a_eb="نبذة",a_h1="الـ Backend أولاً، <em>وFull Stack</em> عملياً.",a_prof="النبذة",a_exp="الخبرة",a_sk="المهارات التقنية",a_edu="التعليم",
 summary="مطوّر Full-Stack بتركيز قوي على الـ Backend، ومؤسس Electro، وكالة رقمية. أبني واجهات Laravel REST API قابلة للتوسع وواجهات Next.js بمعمارية معيارية وتحكم في الصلاحيات قائم على الأدوار، وأنشرها على Linux باستخدام Docker وNginx وCloudflare. أستخدم أدوات الذكاء الاصطناعي ووكلاء البرمجة في كامل مسار التطوير، من التحليل والمواصفات إلى التنفيذ والمراجعة، لأُنجز أسرع. طالب نظم معلومات الأعمال بخبرة عملية في تحليل المتطلبات ونمذجة العمليات التجارية وتصميم قواعد البيانات.",
 job_h="مؤسس ومطوّر Full-Stack، Electro",job_m="المنصورة، مصر &nbsp;/&nbsp; أبريل 2025 إلى الآن",
 jobs=["أقود التصميم المعماري والتنفيذ الشامل لأنظمة ويب للعملاء وللاستخدام الداخلي، من تصميم قاعدة البيانات وواجهات API إلى الواجهة.","أبني خلفيات Laravel معيارية بواجهات REST API ومصادقة Sanctum وتحكم في الصلاحيات قائم على الأدوار.","أطوّر نظام CRM مخصصاً لشركة العميل Ro-X باستخدام Laravel وMySQL وNext.js.","أصمّم وأبني مواقع بورتفوليو مخصصة للعملاء، من توجيه الواجهة حتى النشر.","أستخدم أدوات الذكاء الاصطناعي ونماذج اللغة ووكلاء البرمجة في التسليم اليومي (تحليل المتطلبات، المواصفات، توليد الكود، المراجعة، تصحيح الأخطاء، التوثيق).","أجمع متطلبات العمل وأحلّلها، ثم أحوّلها إلى مواصفات تقنية وسير عمل وخطط تسليم على مراحل."],
 skills=[("Backend","PHP، Laravel، تصميم واجهات REST API، مصادقة Sanctum، RBAC، OOP، MVC، modular monolith، Livewire"),("قواعد البيانات","MySQL، Redis، تصميم المخططات والتطبيع، نمذجة البيانات، تحسين الاستعلامات"),("الواجهة الأمامية","JavaScript (ES6+)، React، Next.js، Tailwind CSS، Bootstrap، SASS، HTML5، CSS3، Axios"),("DevOps والأدوات","Linux (إدارة VPS)، Nginx، Docker، Cloudflare، Git، GitHub، Postman، Pest، Pint"),("الأتمتة والذكاء الاصطناعي","التطوير بمساعدة الذكاء الاصطناعي، وكلاء البرمجة، هندسة الأوامر، دمج LLM، أتمتة n8n"),("أنظمة الأعمال","تحليل النظم وتصميمها، توثيق المتطلبات، نمذجة العمليات التجارية، ERD وتصميم قواعد البيانات، مفاهيم CRM وERP"),("الممارسات","العمارة النظيفة، تحليل النظم وتصميمها، توثيق المتطلبات، التسليم بمنهجية Agile")],
 edu_h="بكالوريوس نظم معلومات الأعمال",edu_p="المعهد المصري العالي للتجارة والحاسبات، المنصورة. من سبتمبر 2024 إلى التخرج المتوقع 2028.",edu_f="التركيز: تحليل وتصميم نظم المعلومات، وأنظمة قواعد البيانات، وإدارة العمليات التجارية، ونظم المؤسسات.",
 certs=["تطوير الويب، Microsoft (ديسمبر 2025)","مسار Full Stack Development، T-Square (مارس 2025)","اللغات: العربية (لغة أم)، الإنجليزية (محادثة)"],
 c_eb="تواصل",c_h1="<em>لنتحدث.</em>",c_lede="لنظام جديد، أو CRM، أو منصة تحتاج إلى Backend يصمد. البريد الإلكتروني أسرع وسيلة.",
 phone="الهاتف",loc="الموقع",locv="سمنود، مصر",
 chapters=["سير العمل والموافقات","الصلاحيات والعزل والثقة","الإيرادات وعمليات المبيعات","استقبال البيانات والتكامل","الدعم والمعرفة","الاعتمادية وجودة الهندسة"],
 intros=["عمل يجب أن يمضي بترتيب، ويُعتمد، ويترك سجلاً بمن فعل ماذا.","من يرى ماذا، ومن غيّر ماذا، وكيف تثبت الشركة ذلك لاحقاً.","العملاء المحتملون والفوترة والحملات والمخزون: الأماكن التي تكلّف فيها الأخطاء الصغيرة مالاً.","إدخال البيانات وإخراجها بأمان، من جداول البيانات إلى الـ Webhooks إلى مسح رمز QR.","فرق الدعم والمعرفة التي تعتمد عليها، مع استخدام الذكاء الاصطناعي حيث يكون صادقاً بشأن حدوده.","العمل غير اللامع الذي يُبقي البرمجيات تعمل ومقيسة وقابلة للاختبار."],
 titles=("عبدالله الحسني | مطوّر Full-Stack","العمل | عبدالله الحسني","الأنظمة | عبدالله الحسني","نبذة | عبدالله الحسني","تواصل | عبدالله الحسني"),
 descs=("مطوّر Full-Stack بتركيز على Backend (Laravel و PHP). مؤسس Electro. أعمال مختارة وثلاثون نظام Laravel يعمل.","أربعة منتجات لعبدالله الحسني: BEAM وRo-X وTabe3 وموقع Electro.","ثلاثون نظام Laravel يعمل بنسخ تجريبية حيّة، مصنّفة حسب المشكلة التجارية التي يحلّها كل منها.","مطوّر Full-Stack بتركيز على Backend ومؤسس Electro. الخبرة والمهارات والتعليم.","تواصل مع عبدالله الحسني، مطوّر Full-Stack في سمنود، مصر."),
 F=[dict(sub="نظام إدارة تعلّم (LMS) ومنصة تعلّم مدعومة بالذكاء الاصطناعي",tag="",intro="صمّمت ونشرت منصة LMS متكاملة لطلاب المرحلة الثانوية في مصر: تسجيل الدخول، والاشتراك في الدورات، واختبارات تفاعلية، وبث فيديو منظّم.",pts=["دمجت مسارات n8n مع MySQL لتشغيل وكيل دعم طلابي بالذكاء الاصطناعي يعمل على مدار الساعة، يجيب عن الاستفسارات ويبسّط الدعم.","صمّمت مخطط MySQL مُطبَّعاً وأضفت التخزين المؤقت بـ Redis للحفاظ على زمن استجابة ثابت وقت ذروة الامتحانات.","أدير خادم VPS إنتاجياً على Linux (Nginx وPHP-FPM وDocker) خلف Cloudflare DNS/SSL لضمان التوافر والمقاومة لهجمات DDoS."]),
   dict(sub="نظام CRM لوكالة تسويق قائمة على الأداء",tag="مشروع عميل، قيد التطوير",intro="حلّلت مسارات المبيعات والتهيئة وتتبّع الحملات لدى الوكالة، وأبني الآن نظام CRM مخصصاً بواجهة Laravel REST API وواجهة Next.js.",pts=["صلاحيات قائمة على 5 أدوار ورؤية مبنية على التكليف (المالك، المبيعات، مدير الحساب، مشتري الإعلانات، المصمّم)، إضافة إلى بوابة عميل للقراءة فقط.","ربط خط المبيعات باتجاه واحد من جدول المبيعات، مع مسار تسليم الصفقات، وقوائم تهيئة العملاء، ومسار للمهام ومراجعة الإبداعات.","محرّك تنبيهات قائم على القواعد (ROAS والمخزون والمتابعات والفواتير المتأخرة)، ودورات فوترة شهرية، وسجل تدقيق كامل لكل التغييرات."]),
   dict(sub="نظام SaaS لإدارة المراكز التعليمية",tag="شريك مؤسس",intro="صمّمت منصة لمراكز الدروس الخصوصية مع حضور بالـ QR وإشعارات عبر Telegram والبريد الإلكتروني.",pts=["صمّمت مخطط قاعدة بيانات من أكثر من 26 جدولاً، وخط توصيل فيديو HLS مشفّراً مع تحكم متعدد الأدوار في الصلاحيات."]),
   dict(sub="Next.js وReact Three Fiber وGSAP",tag="",intro="قدت إعادة تصميم الموقع ضمن هوية Electro الجديدة، بما فيها واجهة رئيسية ثلاثية الأبعاد تتحرك مع التمرير، مع وثائق تسليم تفصيلية للتصميم والحركة.",pts=[])],
 names=["BEAM","Ro-X","Tabe3","موقع وكالة Electro"],
)}
PROB_AR=["تتحرك الطلبات فقط عبر الانتقالات التي حدّدها العمل، ويُسجَّل كل انتقال، فلا يستطيع أحد تخطّي خطوة أو إعادة كتابة التاريخ.","يحوّل العميل الموقّع إلى مسار تهيئة من ست مراحل يُتتبَّع بمسؤولين واعتماديات وتنبيهات تأخير، فلا يتعطّل شيء بعد العقد.","المصروفات والإجازات والمشتريات تمرّ عبر سلسلة موافقات مرتّبة، معتمِد واحد في كل مرة، مع إصدارات وتفويض وجدول زمني كامل.","يصف الموظفون العملية بالعربية أو الإنجليزية العادية فيحصلون على سير عمل قابل للتعديل والمعاينة والحفظ، بدلاً من نموذج فارغ.","يكشف أين تتراكم العملية قبل إنفاق المال عليها: يحاكي الحالات ويحدّد عنق الزجاجة ويقارن سيناريو بخادم إضافي.","أساس SaaS تُرى فيه كل شركة بياناتها فقط، مع أدوار ودعوات لكل مؤسسة.","يشرح كل قرار سماح أو منع عبر الأدوار والخصائص والملكية والسياق، ليتمكن غير المطوّر من مراجعة قواعد الوصول.","سجل مقاوم للتلاعب لمن غيّر ماذا ومتى، بالقيم القديمة والجديدة وسلسلة تجزئة تكشف أي تعديل على التاريخ.","مستندات خاصة بصلاحيات لكل ملف وروابط مشاركة تنتهي وتحمل حدّاً للتنزيل وكلمة مرور، مع تسجيل كل وصول.","أطلق الكود مخفياً، ثم افتحه لنسبة من المستخدمين أو لمستأجر واحد، وأوقف أي إصدار سيئ بمفتاح إيقاف، مع تدقيق كل تغيير.","يوجّه كل عميل محتمل وارد إلى المندوب المناسب بقواعد مرتّبة وحدود وتوفّر، ويصعّد عند تفويت اتفاقية أول تواصل، ويشرح كل قرار.","خطط وفترات تجريبية وتناسب نسبي وفوترة غير مكرّرة ومتابعة تحصيل، فتُفوتر الإيرادات المتكررة مرة واحدة وبشكل صحيح وتُلاحَق عند الفشل.","يراقب إنفاق الإعلانات وتكلفة العميل المحتمل والعائد مقابل حدود، ويُطلق تنبيهاً واحداً غير مكرّر مع إشعار تعافٍ عند زواله.","يجد العميل نفسه المُدخَل مرتين، بما في ذلك أسماء الشركات بالعربية والإنجليزية والهواتف المكتوبة بطرق مختلفة، ويدمج مع سجل تدقيق.","يحجز المخزون أثناء الدفع حتى لا تُباع الوحدة الأخيرة مرتين، ثم يحرّره عند انتهاء المهلة أو يثبّته عند الدفع.","يتيح للموظفين تحميل ملفات CSV وExcel كبيرة مع ربط الأعمدة وتقارير أخطاء لكل صف وتشغيل يُستأنف بعد الفشل.","يُبقي جدول البيانات والنظام المرجعي متطابقين في الاتجاهين، ويُظهر التعارضات ولا يحذف بالخطأ أبداً.","يستقبل Webhooks المزوّدين بأمان: توقيع مُتحقَّق منه، ومعالجة مرة واحدة فقط، وإعادة محاولة بتراجع، وقائمة رسائل ميتة قابلة لإعادة التشغيل.","يحمي واجهة API بحدود لكل خطة ولكل مجموعة نقاط نهاية وعقد 429 صحيح، ويُري المشغّلين من يستهلك أو يسيء الاستخدام.","يسجّل حضور الحصص برموز QR موقّعة متغيّرة، مرة لكل طالب، مع اكتشاف التأخر وسجل بكل مسح مرفوض.","يتتبّع ساعتي الاستجابة الأولى والحل بساعات العمل، وينبّه قبل الإخلال بالاتفاقية وعند حدوثه.","يجيب العملاء من قاعدة معرفة الشركة فقط، ويذكر مصادره، ويقيّم ثقته، ويفتح تذكرة بدلاً من التخمين.","بحث يصل إلى الفقرة نفسها: نتائج مرتّبة ومقتطفات مظلّلة واستشهادات تفتح المقال عند المقطع.","يصنّف التذاكر الواردة حسب الفئة والأولوية والفريق بدرجة ثقة، ويضع المشكوك فيها في طابور مراجعة، ويتعلّم من التصحيحات.","يحوّل محضر الاجتماع إلى مهام بمسؤولين ومواعيد، وقرارات، وأسئلة مفتوحة، كلٌّ مرتبط بالسطر الذي جاء منه.","يقيّم التطبيق من 100 مقابل خمسة عشر فحصاً حقيقياً، ويضيف نقطة فحص صحة ونسخاً احتياطية مُتحقَّقاً منها، ويصلح بوابةً للنشر في CI.","يجمّع أخطاء التطبيق في مشكلات، ويتتبّع p50 وp95 ونسبة الخطأ لكل نقطة نهاية، وينبّه عند تجاوز الحدود، ذاتي الاستضافة.","يعرض ما شغّله المجدوِل وكم استغرق ومن يفشل مراراً وما لم يعمل إطلاقاً، مع تشغيل فوري للمشرفين.","يحاسب كل استدعاء لنموذج، ويسعّره من جدول إصدارات، ويتتبّع جودة الإجابات، وينبّه عند ارتفاع التكلفة أو انخفاض الجودة.","يحوّل تعريف نقطة نهاية أو نموذج إلى حالات صالحة وحدّية وغير صالحة وناقصة، تُصدَّر بصيغة Markdown أو CSV أو هيكل PHPUnit."]
assert len(PROB_AR)==30
URLS=["https://beamstudy.org","","https://tabe3.electroagency.net","https://electroagency.net"]
IDS=["beam","rox","tabe3","electro"]
PAGES=["index","work","systems","about","contact"]

def build(L):
    t=T[L];R=(L=='ar');pre='../' if R else ''
    X=ar if R else en
    def num(n): return ar(f"{n:02d}") if R else f"{n:02d}"
    def stackh(s): return f'<span dir="ltr">{e(s)}</span>' if R else e(s)
    def head(i):
        return ('<!doctype html><html lang="%s"%s><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>%s</title><meta name="description" content="%s"><meta name="theme-color" content="#F2EFE7">'
        '<link rel="icon" href="%sfavicon.svg"><link rel="stylesheet" href="%sstyle.css">'
        '<script>(function(d){var r=d.documentElement,L="%s",pg="%s.html";try{var pref=localStorage.getItem("lang");if(!pref&&!sessionStorage.getItem("langset")){if((navigator.language||"").indexOf("ar")===0&&L==="en")pref="ar";}'
        'if(pref&&pref!==L&&!sessionStorage.getItem("noredir")){if(pref==="ar"&&L==="en"){location.replace("ar/"+pg);return}if(pref==="en"&&L==="ar"){location.replace("../"+pg);return}}}catch(e){}'
        'if(!matchMedia("(prefers-reduced-motion: reduce)").matches){r.classList.add("js");try{if(sessionStorage.getItem("pt")==="1"){r.classList.add("pt-in");sessionStorage.removeItem("pt")}if(sessionStorage.getItem("intro")==="1")r.classList.add("noint")}catch(e){}setTimeout(function(){if(!window.__ok)r.classList.remove("js")},5000)}})(document)</script></head><body>'
        '<a class="skip" href="#main">%s</a>')%(L,' dir="rtl"' if R else '',e(t['titles'][i]),e(t['descs'][i]),pre,pre,L,PAGES[i],e(t['skip']))
    def hdr(cur):
        AC=' aria-current="page"'
        n=''.join('<a href="%s"%s>%s</a>'%(h,AC if h==cur else '',x) for h,x in t['nav'])
        s=''.join(f'<a href="{h}">{x}</a>' for h,x in [("index.html",t['home'])]+t['nav'])
        other=("../" if R else "ar/")+(cur if cur else "index.html")
        return (f'<header class="hdr"><a class="mark" href="index.html" aria-label="{NAME[L]}">{NAME[L]}</a>'
        f'<nav class="nav" aria-label="Main">{n}<a class="lang" href="{other}" data-lang="{"en" if R else "ar"}" lang="{"en" if R else "ar"}" hreflang="{"en" if R else "ar"}" aria-label="{t["switch_label"]}">{t["switch"]}</a></nav>'
        f'<button class="menu" aria-expanded="false" aria-controls="sheet" data-open="{t["menu"]}" data-close="{t["close"]}">{t["menu"]}</button></header>'
        f'<div class="sheet" id="sheet">{s}<a class="lang" href="{other}" data-lang="{"en" if R else "ar"}" lang="{"en" if R else "ar"}" style="font-size:22px;margin-top:14px">{t["switch"]}</a><small>{X(POS[L])}</small></div><div class="curtain" aria-hidden="true"></div><div class="cur" aria-hidden="true"></div>')
    def foot():
        return (f'<footer class="dark cta"><p class="eyebrow">{t["cta_eb"]}</p><a class="big" href="mailto:{EMAIL}" style="margin-top:22px">{X(t["cta"])}</a>'
        f'<div class="ftr"><span>{NAME[L]}</span><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="{GH}" target="_blank" rel="noopener">GitHub</a></li><li><a href="{IG}" target="_blank" rel="noopener">{"إنستجرام" if R else "Instagram"}</a></li></ul></div></footer>'
        f'<script src="{pre}js/gsap.min.js"></script><script src="{pre}js/ScrollTrigger.min.js"></script><script src="{pre}js/main.js"></script></body></html>')
    def ph(eb,h1,lede): return f'<section class="ph"><p class="eyebrow fade">{eb}</p><h1 data-split>{X(h1)}</h1><p class="fade">{X(lede)}</p></section>'
    def w(name,body): open(('site/ar/' if R else 'site/')+name+'.html','w').write(body)
    F=t['F']
    # home
    def fdesc(i):
        if i==3: return FEATDESC[bool(R)][3].replace('3D','<bdi dir="ltr">3D</bdi>')
        return X(F[i]['sub'])
    FEATDESC={False:{3:'Agency site with real-time 3D scenes and scroll-driven motion'},True:{3:'موقع الوكالة بمشاهد 3D حقيقية وحركة مبنية على السكرول'}}
    FEATDESC={k:{i:v for i,v in d.items()} for k,d in FEATDESC.items()}
    feat=''.join(f'<a href="work.html#{IDS[i]}" data-img="{pre}flag/{IDS[i]}-d.webp" data-cursor="{"افتح" if R else "Open"}"><span class="no">{num(i+1)}</span><h3>{X(t["names"][i])}</h3><p>{fdesc(i)}.<br>{stackh(["Laravel, MySQL, Redis, Docker, n8n","Laravel, Next.js, MySQL, Redis, Docker","Laravel, Next.js, MySQL, Redis","Next.js, React Three Fiber, GSAP"][i])}</p><span class="go" aria-hidden="true">{"&#8598;" if R else "&#8599;"}</span></a>' for i in range(4))
    groups=[];[groups.append(p['group']) for p in P if p['group'] not in groups]
    chl=''.join(f'<li><a href="systems.html#c{i+1}"><span>{t["chapters"][i]}</span><em>{num(sum(1 for p in P if p["group"]==g)).lstrip("٠0") or num(0)}</em></a></li>' for i,g in enumerate(groups))
    marq=''.join(f'<span>{w_}</span>' for w_ in ["PHP","Laravel","REST APIs","Sanctum","RBAC","MySQL","Redis","Next.js","React","Docker","Nginx","Cloudflare","n8n"])
    arrow="&#8598;" if R else "&#8599;"
    def reels_sec():
        if not REELS: return ''
        if R: eb,h,sub,btn,play,by,close,openig="المحتوى","التقنية، <em>أمام الكاميرا.</em>","فيديوهات قصيرة بالعربي عن البرمجة والذكاء الاصطناعي وبناء المنتجات.","تابعني على إنستجرام","تشغيل","من Electro","إغلاق","افتح على إنستجرام"
        else: eb,h,sub,btn,play,by,close,openig="Content","Tech, <em>on camera.</em>","Short videos in Arabic on software, AI and building products.","Follow on Instagram","Play","From Electro","Close","Open on Instagram"
        cards=''.join(f'<button class="reel" type="button" data-reel="{e(r["url"])}" aria-label="{play}: {e(r["title"])}"><span class="rthumb"><img src="{pre}{r["thumb"]}" alt="" loading="lazy" width="360" height="640"><span class="rplay" aria-hidden="true"></span></span><span class="rcap" dir="rtl" lang="ar">{e(r["title"])}</span>'+(f'<span class="rby">{by}</span>' if r.get("by") else '')+'</button>' for r in REELS)
        return (f'<section class="sec reels" id="content"><div class="sec-h"><div><p class="eyebrow fade">{eb}</p><h2 data-split>{h}</h2><p class="rsub fade">{sub}</p></div><a class="btn fade" href="{IG}" target="_blank" rel="noopener">{btn} <span aria-hidden="true">{arrow}</span></a></div>'
         f'<div class="rrow{" few" if len(REELS)<=4 else ""}" role="list">{cards}</div></section>'
         f'<div class="rbox" id="rbox" hidden role="dialog" aria-modal="true" aria-label="Instagram"><div class="rin"><button class="rclose" type="button" aria-label="{close}">&times;</button><iframe title="Instagram" allow="autoplay; encrypted-media; fullscreen" allowfullscreen loading="lazy"></iframe><a class="ropen" href="{IG}" target="_blank" rel="noopener">{openig} <span aria-hidden="true">{arrow}</span></a></div></div>')
    home=head(0)+f'''<div class="intro" aria-hidden="true"><div><span class="n">{NAME[L]}</span><span class="bar"></span></div></div>
{hdr("index.html")}<main id="main">
<section class="hero"><div class="glow" aria-hidden="true"></div><p class="eyebrow fade">{X(POS[L])}</p>
<div><h1 data-split>{NAME[L]}</h1><p class="lede fade">{X(t["lede"])}</p></div>
<div class="row fade"><span>{t["row"] if not R else ar(t["row"].replace("&nbsp;"," ")).replace("  "," ")}</span><span class="scroll"><i></i>{t["scroll"]}</span></div></section>
<div class="marq" aria-hidden="true"><div class="t">{marq}</div></div>
<section class="dark stmt"><p class="eyebrow">{t["profile"]}</p><p>{X(t["stmt"])}</p></section>
<section class="sec"><div class="sec-h"><h2 data-split>{t["selwork"]}</h2><a class="btn fade" href="work.html">{t["allcases"]} <span aria-hidden="true">{arrow}</span></a></div>
<div class="featwrap"><div class="feat">{feat}</div><div class="peek" aria-hidden="true"><img src="{pre}flag/beam-d.webp" alt="" width="1440" height="900"></div></div></section>
<section class="dark sec"><div class="depth"><div class="big" data-count="30" aria-label="30">{ar("30") if R else "30"}</div><div><p class="fade">{X(t["depth"])}</p><a class="btn fade" href="systems.html">{t["seethirty"]} <span aria-hidden="true">{arrow}</span></a></div></div>
<ul class="chapters">{chl}</ul></section>{reels_sec()}</main>'''+foot()
    w('index',home)
    # work
    cases=''
    for i in range(4):
        f=F[i];url=URLS[i];host=url.replace("https://","")
        links=(f'<p class="links"><a class="live lnk" href="{url}" target="_blank" rel="noopener">{t["open_"]}<bdi dir="ltr">{host}</bdi> <span aria-hidden="true">{arrow}</span></a></p>' if url else '')
        tag=f'<span class="eyebrow">{X(f["tag"])}</span>' if f['tag'] else ''
        pts=''.join(f'<li>{X(x)}</li>' for x in f['pts'])
        if IDS[i]=='rox':
            stage=f'<div class="stage"><div class="media logo"><img src="{pre}flag/rox-logo.webp" width="800" height="648" loading="lazy" alt="Ro-X logo"></div></div>'
        else:
            stage=f'<div class="stage"><div class="media" data-cursor="{"افتح" if R else "Open"}"><img src="{pre}flag/{IDS[i]}-d.webp" width="1440" height="900" loading="lazy" alt="{e(t["names"][i])}"></div><div class="phone"><img src="{pre}flag/{IDS[i]}-m.webp" width="390" height="844" loading="lazy" alt=""></div></div>'
        stk=["Laravel, MySQL, Redis, Docker, n8n","Laravel, Next.js, MySQL, Redis, Docker","Laravel, Next.js, MySQL, Redis","Next.js, React Three Fiber, GSAP"][i]
        cases+=f'''<section class="case" id="{IDS[i]}"><div class="top"><span class="eyebrow">{num(i+1)} / {num(4)}</span>{tag}</div>
<h2 data-split>{X(t["names"][i])}</h2><p class="sub fade">{X(f["sub"])}</p>{stage}
<div class="facts"><div class="fade"><p class="sub" style="margin-top:0;max-width:24em">{X(f["intro"])}</p><dl style="margin-top:28px"><dt>{t["stack"]}</dt><dd>{stackh(stk)}</dd></dl>{links}</div>{f'<ul class="fade">{pts}</ul>' if pts else '<div></div>'}</div></section>'''
    w('work',head(1)+hdr("work.html")+'<main id="main">'+ph(t['w_eb'],t['w_h1'],t['w_lede'])+cases+'</main>'+foot())
    # systems
    def login(p):
        if p['email'] and p['pw']: return f'<dt>{t["demo"]}</dt><dd class="mono" dir="ltr">{e(p["email"])}<br>{e(p["pw"])}</dd>'
        if p['slug'] in ('test-case-generator','mini-observability-platform'): return ''
        m={'production-readiness-kit':t['nolog']}
        return f'<dt>{t["demo"]}</dt><dd>{m.get(p["slug"],t["shown"])}</dd>'
    def proj(p):
        gi=groups.index(p['group'])+1
        img=(f'<div class="cover g{gi}" aria-hidden="true"><span class="c-top"><i>{num(p["n"])}</i><b>{t["chapters"][gi-1]}</b></span><span class="c-name" dir="ltr">{e(p["title"])}</span><span class="c-stack" dir="ltr">{e(" · ".join(p["stack"]))}</span></div>')
        prob=ar(PROB_AR[p['n']-1]) if R else e(p['problem'])
        stk=' / '.join(e(s) for s in p['stack'])
        return f'''<article class="proj" id="{p['slug']}"><header><span class="num">{num(p['n'])}</span><h3 dir="ltr">{e(p['title'])}</h3></header>
<a class="media" href="{e(p['url'])}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true" data-cursor="{"افتح" if R else "Open"}">{img}</a>
<div class="body"><p class="problem">{prob}</p><dl><dt>{t["stack"]}</dt><dd>{stackh(" / ".join(p["stack"]))}</dd>{login(p)}</dl>
<p class="links"><a class="live lnk" href="{e(p['url'])}" target="_blank" rel="noopener">{t["live"]} <span aria-hidden="true">{arrow}</span></a><a class="lnk" href="{e(p['repo'])}" target="_blank" rel="noopener">{t["src"]}</a></p></div></article>'''
    ROMS=["I","II","III","IV","V","VI"] if not R else ["١","٢","٣","٤","٥","٦"]
    secs=''.join(f'<section class="chap" id="c{i+1}"><div class="chead"><span class="rom">{ROMS[i]}</span><h2>{t["chapters"][i]}</h2><p>{t["intros"][i]}</p></div><div class="plist">{"".join(proj(p) for p in P if p["group"]==g)}</div></section>' for i,g in enumerate(groups))
    w('systems',head(2)+hdr("systems.html")+'<main id="main">'+ph(t['s_eb'],t['s_h1'],t['s_lede'])+secs+'</main>'+foot())
    # about
    sk=''.join(f'<div><b>{X(a)}</b><p>{X(b)}</p></div>' for a,b in t['skills'])
    certs=''.join(f'<span>{X(c)}</span>' for c in t['certs'])
    about=head(3)+hdr("about.html")+f'''<main id="main">{ph(t["a_eb"],t["a_h1"],POS[L])}
<section class="ab"><h2>{t["a_prof"]}</h2><p class="sum fade">{X(t["summary"])}</p></section>
<section class="ab"><h2>{t["a_exp"]}</h2><div class="job fade"><h3>{X(t["job_h"].replace("&amp;","&"))}</h3><p class="meta">{X(t["job_m"].replace("&nbsp;"," "))}</p><ul>{"".join(f"<li>{X(j)}</li>" for j in t["jobs"])}</ul></div></section>
<section class="ab"><h2>{t["a_sk"]}</h2><div class="skills fade">{sk}</div></section>
<section class="ab"><h2>{t["a_edu"]}</h2><div class="edu fade"><h3>{X(t["edu_h"])}</h3><p>{X(t["edu_p"])}</p><p>{X(t["edu_f"])}</p><div class="cert">{certs}</div></div></section></main>'''+foot()
    w('about',about)
    contact=head(4)+hdr("contact.html")+f'''<main id="main">{ph(t["c_eb"],t["c_h1"],t["c_lede"])}
<section class="ct"><a class="mail fade" href="mailto:{EMAIL}" dir="ltr">{EMAIL}</a>
<div class="grid"><div class="fade"><b>{t["phone"]}</b><a href="tel:+201027327960" dir="ltr">{PHONE}</a></div><div class="fade"><b>{t["loc"]}</b><span>{t["locv"]}</span></div><div class="fade"><b>LinkedIn</b><a href="{LI}" target="_blank" rel="noopener" dir="ltr">linkedin.com/in/abdallahel7asany</a></div><div class="fade"><b>GitHub</b><a href="{GH}" target="_blank" rel="noopener" dir="ltr">github.com/abdallahelhasany</a></div><div class="fade"><b>{"إنستجرام" if R else "Instagram"}</b><a href="{IG}" target="_blank" rel="noopener" dir="ltr">instagram.com/{IGH}</a></div></div></section></main>'''+foot()
    w('contact',contact)
build('en');build('ar')
print('built')
