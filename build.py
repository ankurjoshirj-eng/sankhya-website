import os,json,glob,shutil,re
from PIL import Image
shutil.rmtree('site',1);os.makedirs('site/assets')
BASE='https://ankurjoshirj-eng.github.io/sankhya-website/';MAIL='ankurjoshirj@gmail.com'
im=Image.open(sorted(glob.glob('/mnt/user-data/uploads/logo*'))[-1]).convert('RGB').resize((600,600))
m=im.crop((140,105,460,305));m.save('site/assets/mark.jpg');m.resize((180,112)).save('site/assets/icon.png');im.crop((50,105,550,450)).save('site/assets/logo.jpg')
# name|organisation|level (10th,12th,Graduate,Check)|syllabus key b,s,t,v
RAW={'banking':'''SBI PO|SBI|Graduate|b
SBI Clerk|SBI|Graduate|b
SBI SO|SBI|Check|v
SBI CBO|SBI|Graduate|v
IBPS PO|IBPS|Graduate|b
IBPS Clerk|IBPS|Graduate|b
IBPS SO|IBPS|Check|v
IBPS RRB PO|IBPS|Graduate|b
IBPS RRB Officer Scale II|IBPS|Check|v
IBPS RRB Officer Scale III|IBPS|Check|v
IBPS RRB Clerk|IBPS|Graduate|b
RBI Grade B|RBI|Graduate|v
RBI Assistant|RBI|Graduate|b''',
'ssc':'''SSC CGL|SSC|Graduate|s
SSC CHSL|SSC|12th|s
SSC CPO|SSC|Graduate|s
SSC MTS|SSC|10th|s
SSC GD|SSC|10th|s
SSC Stenographer|SSC|12th|v
SSC JE|SSC|Check|t
SSC Selection Post|SSC|Check|v
SSC Hindi Translator|SSC|Check|v''',
'railways':'''RRB NTPC Graduate|RRB|Graduate|s
RRB NTPC Undergraduate|RRB|12th|s
RRB Group D|RRB|10th|s
RRB ALP|RRB|Check|t
RRB Technician|RRB|Check|t
RRB JE|RRB|Check|t
RRB Section Controller|RRB|Check|v
RPF SI|RPF|Graduate|s
RPF Constable|RPF|10th|s''',
'insurance':'''LIC AAO|LIC|Graduate|b
LIC ADO|LIC|Graduate|v
LIC Assistant|LIC|Check|b
NIACL AO|NIACL|Check|b
NIACL Assistant|NIACL|Check|b
NICL AO|NICL|Check|b
NICL Assistant|NICL|Check|b
UIIC AO|UIIC|Check|b
UIIC Assistant|UIIC|Check|b
OICL AO|OICL|Check|b
GIC Assistant Manager|GIC|Check|v''',
'regulatory':'''SEBI Grade A|SEBI|Check|v
NABARD Grade A|NABARD|Graduate|v
NABARD Grade B|NABARD|Check|v
IRDAI Assistant Manager|IRDAI|Check|v
PFRDA Grade A|PFRDA|Check|v
IFSCA Grade A|IFSCA|Check|v
SIDBI Grade A|SIDBI|Check|v'''}
URL=dict(SBI='sbi.co.in',IBPS='ibps.in',RBI='rbi.org.in',SSC='ssc.gov.in',RRB='indianrailways.gov.in',RPF='rpf.indianrailways.gov.in',LIC='licindia.in',NIACL='newindia.co.in',NICL='nationalinsurance.nic.co.in',UIIC='uiic.co.in',OICL='orientalinsurance.org.in',GIC='gicre.in',SEBI='sebi.gov.in',NABARD='nabard.org',IRDAI='irdai.gov.in',PFRDA='pfrda.org.in',IFSCA='ifsca.gov.in',SIDBI='sidbi.in')
CN=dict(banking='Banking',ssc='SSC',railways='Railways',insurance='Insurance',regulatory='Regulatory')
EX=[]
for c,v in RAW.items():
    for l in v.split('\n'):
        n,o,q,k=l.split('|');EX.append(dict(n=n,o=o,q=q,k=k,c=c,u=f'exams/{c}/{n.lower().replace(" ","-")}/'))
SUB={'Quantitative Aptitude':'Number System, Simplification, Percentage, Profit and Loss, Simple Interest, Compound Interest, Ratio and Proportion, Average, Mixture and Alligation, Time and Work, Pipes and Cisterns, Time Speed and Distance, Permutation and Combination, Probability, Data Interpretation','Reasoning Ability':'Puzzles, Seating Arrangement, Syllogism, Inequality, Coding-Decoding, Blood Relations, Direction Sense, Order and Ranking, Alphanumeric Series, Input-Output','English Language':'Reading Comprehension, Cloze Test, Error Detection, Sentence Improvement, Para Jumbles, Fill in the Blanks, Vocabulary, Grammar','General Awareness':'Current Affairs, Banking Awareness, Financial Awareness, Static GK, Indian Economy, General Studies, Reports and Indices, Government Schemes','Computer Awareness':'Computer Fundamentals, Hardware and Software, Operating Systems, Computer Networks, Internet, MS Office, Cyber Security, Database Fundamentals'}
pages=[]
def acc(t,b,o=''):return f'<details {o}><summary>{t}</summary><p>{b}</p></details>'
def card(u,t,s,r):return f'<a class="card reveal" data-c="{s}" href="{r}{u}"><h3>{t}</h3><p>{s}</p><span>Explore →</span></a>'
def page(u,title,desc,body):
    r='../'*u.count('/');pages.append(u)
    drop=''.join(f'<a href="{r}exams/{c}/">{n}</a>' for c,n in CN.items())
    nav=''.join(f'<a href="{r}{a}">{b}</a>' for a,b in [('previous-year-papers/','Previous Year Papers'),('exam-analysis/','Exam Analysis'),('study-material/','Study Material'),('practice/','Practice'),('latest-updates/','Latest Updates'),('about-us/','About Us')])
    os.makedirs('site/'+u,exist_ok=True)
    open('site/'+u+'index.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | SANKHYA</title><meta name="description" content="{desc}"><link rel="canonical" href="{BASE}{u}"><meta property="og:title" content="{title} | SANKHYA"><meta property="og:description" content="{desc}"><meta property="og:image" content="{BASE}assets/logo.jpg"><meta name="twitter:card" content="summary"><link rel="icon" href="{r}assets/icon.png"><link rel="stylesheet" href="{r}assets/style.css"></head><body data-root="{r}">
<header><a class="brand" href="{r}"><img src="{r}assets/mark.jpg" alt="">SANKHYA</a><button id="menu" aria-expanded="false">☰ Menu</button><nav><a href="{r}">Home</a><details class="drop"><summary>Exams</summary><div><a href="{r}exams/">All exams</a>{drop}</div></details>{nav}</nav><div class="search"><input type="search" placeholder="Search exams and topics" aria-label="Search"><ul></ul></div></header>
<main>{body}</main><footer><img src="{r}assets/logo.jpg" alt="SANKHYA"><p>An Infinite Learning Solution. Free examination information and learning resources.</p><p>{drop} <a href="{r}study-material/">Study material</a> <a href="{r}about-us/">About</a> <a href="{r}contact-us/">Contact</a> <a href="{r}privacy-policy/">Privacy</a> <a href="{r}disclaimer/">Disclaimer</a> <a href="{r}sitemap/">Sitemap</a></p><p><a href="mailto:{MAIL}">{MAIL}</a><br>© 2026 SANKHYA. Independent platform, not affiliated with any recruiting authority.</p></footer><button id="top" hidden>↑ Top</button><script src="{r}assets/search.js"></script><script src="{r}assets/app.js"></script></body></html>''')
def head(t,s):return f'<section class="hero small"><div><h1>{t}</h1><p>{s}</p></div></section>'
def sec(t,b):return f'<section class="reveal"><h2>{t}</h2>{b}</section>'
cats=lambda r:'<div class="grid">'+''.join(card(f'exams/{c}/',n,f'{sum(e["c"]==c for e in EX)} examinations',r) for c,n in CN.items())+'</div>'
pop=['SBI PO','IBPS PO','RBI Grade B','SBI Clerk','IBPS RRB PO','SSC CGL','SSC CHSL','RRB NTPC Graduate','SEBI Grade A','NABARD Grade A']
ABOUT="At SANKHYA, we believe that the right knowledge, proper guidance and consistent learning can transform aspirations into achievements."
page('','Competitive Exams and Free Learning','Explore Banking, SSC, Railway, Insurance and Regulatory exams with free learning resources.','<section class="hero"><div><h1>Your Journey to Success Starts with the Right Knowledge.</h1><p>Explore competitive examinations, access previous year papers, understand exam trends and prepare smarter with free learning resources.</p><a class="btn" href="exams/">Explore Examinations</a> <a class="btn alt" href="study-material/">Start Learning</a></div><div class="art" aria-hidden="true"><img src="assets/mark.jpg" alt=""><i>π</i><i>√</i><i>%</i><i>∑</i><i>∞</i></div></section>'
 +sec('Find Your Examination','<div class="search big"><input type="search" placeholder="Try SBI PO, SSC CGL or PO" aria-label="Find your examination"><ul></ul></div>')+sec('Explore categories',cats(''))
 +sec('Popular examinations','<div class="grid">'+''.join(card(e['u'],e['n'],e['o'],'') for n in pop for e in EX if e['n']==n)+'</div>')
 +sec('Learn and practise','<div class="grid">'+''.join(card(u,t,s,'') for u,t,s in [('previous-year-papers/','PYQ Library','Previous year papers'),('exam-analysis/','Exam Analysis','Understand before you prepare'),('study-material/','Study Material','Five subjects'),('practice/','Quiz','Sample practice questions'),('latest-updates/','Latest Updates','Official sources')])+'</div>')
 +sec('About SANKHYA',f'<p>{ABOUT}</p><a class="btn" href="about-us/">Explore About Us</a>'))
def listing(u,items):
    r='../'*u.count('/')
    opt=lambda i,l,v:f'<select data-f="{i}" aria-label="{l}"><option value="">{l}</option>'+''.join(f'<option>{x}</option>' for x in sorted(set(v)))+'</select>'
    return '<div class="filters"><input data-f="n" placeholder="Name or abbreviation" aria-label="Name">'+opt('c','Category',[CN[e['c']] for e in items])+opt('o','Organisation',[e['o'] for e in items])+opt('q','Qualification',[e['q'] for e in items])+'</div><p id="count"></p><div class="grid">'+''.join(f'<a class="card" data-n="{e["n"].lower()}" data-c="{CN[e["c"]]}" data-o="{e["o"]}" data-q="{e["q"]}" href="{r}{e["u"]}"><h3>{e["n"]}</h3><p>{e["o"]}</p><span>View details →</span></a>' for e in sorted(items,key=lambda e:e['n']))+'</div><p><small>Qualification levels are indicative. Recruitment happens only when notified; verify every detail officially.</small></p>'
page('exams/','All Examinations','Searchable directory of government competitive examinations.',head('Examination directory','One platform. Multiple opportunities.')+sec('Browse',listing('exams/',EX)))
for c,n in CN.items():
    items=[e for e in EX if e['c']==c]
    extra=sec('Other public sector banks','<p>Bank of Baroda, Punjab National Bank, Canara Bank, Union Bank of India, Bank of India, Indian Bank, Central Bank of India, UCO Bank, Bank of Maharashtra and Indian Overseas Bank recruit when vacancies are notified. Check each bank’s official careers page.</p>') if c=='banking' else ''
    page(f'exams/{c}/',f'{n} Examinations',f'{n} recruitment examinations by organisation.',head(f'{n} Examinations','Choose an organisation or examination.')+sec('Examinations',listing(f'exams/{c}/',items))+extra)
TBV='<p class="tbv">Information to be verified against the official notification.</p>'
KEY={'b':['Quantitative Aptitude','Reasoning Ability','English Language','General Awareness','Computer Awareness'],'s':['Quantitative Aptitude','Reasoning Ability','General Awareness']}
for e in EX:
    n=e['n'];link=f'<a href="https://{URL[e["o"]]}" target="_blank" rel="noopener">Official {e["o"]} website ↗</a>'
    syl=''.join(acc(s,SUB[s]) for s in KEY.get(e['k'],[])) or ('<p>Includes technical or post-specific papers.</p>' if e['k']=='t' else '')
    syl=(syl+'<p><small>Indicative topics only. Subjects differ by stage.</small></p>' if e['k'] in KEY else syl)+TBV
    secs=[('Overview',f'<p>{n} is a recruitment route under {e["o"]} in the {CN[e["c"]]} category. Job profile, responsibilities and career growth are being researched.</p>'),('Eligibility',f'<p>Indicative qualification: {e["q"]}. Age, nationality, relaxation and experience:</p>{TBV}'),('Selection',TBV),('Pattern',TBV),('Syllabus',syl),('PYQs','<p>Not Available yet.</p>'),('Cut-offs',TBV),('Analysis','<p>Coming Soon.</p>'),('Preparation',f'<ol class="time"><li>Read the latest {n} notification.</li><li>Map its syllabus.</li><li>Build concepts topic by topic.</li><li>Practise against the clock and review errors.</li></ol><a class="btn" href="../../../practice/">Practise now</a>'),('Links and updates',f'<p>{link}. No verified updates listed yet.</p>'),('FAQs',acc(f'Is {n} held every year?','Do not assume so. Recruitment depends on the vacancies notified.')+acc(f'Where do I apply for {n}?',f'Only through the channel named in the official {e["o"]} notification.'))]
    page(e['u'],f'{n}: Eligibility, Pattern and Syllabus',f'{n} information: eligibility, syllabus, preparation and official {e["o"]} link.',f'<p class="crumbs"><a href="../../../">Home</a> / <a href="../../">Exams</a> / <a href="../">{CN[e["c"]]}</a> / {n}</p>'+head(n,f'{e["o"]} · {link}')+'<div class="tabs">'+''.join(f'<a href="#s{i}">{t}</a>' for i,(t,_) in enumerate(secs))+'</div>'+''.join(f'<section id="s{i}"><h2>{t}</h2>{b}</section>' for i,(t,b) in enumerate(secs)))
page('study-material/','Free Study Material','Topic lists for aptitude, reasoning, English, awareness and computers.',head('Free Study Material','Build strong concepts.')+sec('Subjects and topics',''.join(acc(s,t+'<br><em>Lessons coming soon.</em>') for s,t in SUB.items()))+sec('Key formulas',acc('Percentage and profit','Profit % = profit ÷ cost price × 100','open')+acc('Simple and compound interest','SI = PRT/100. Amount with annual compounding = P(1 + R/100)^T')+acc('Speed','Speed = distance ÷ time')))
page('practice/','Practice Quizzes','Sample practice questions with instant explanations.',head('Practice. Improve. Succeed.','Sample questions. These are not previous year questions.')+sec('Quiz','<select id="subj" aria-label="Subject"></select><div id="quiz" aria-live="polite"></div>'))
for u,t,s,b in [('previous-year-papers/','Previous Year Question Papers','Practise real papers and understand trends.','Coming Soon. Papers will be listed only when genuine files are available.'),('exam-analysis/','Examination Analysis and Trends','Difficulty, topics and trends.','Coming Soon. Charts will use verified data only.'),('latest-updates/','Latest Updates','Notifications from official sources.','No verified updates published yet. Use the official website linked on each examination page.'),('contact-us/','Contact Us','We welcome corrections and suggestions.',f'<a class="btn" href="mailto:{MAIL}">Email {MAIL}</a>'),('privacy-policy/','Privacy Policy','How this site handles information.','This site has no accounts, forms, analytics or advertising cookies. If you email us, we receive what you send and use it to reply. The host, GitHub Pages, may log technical data such as IP addresses. External sites have their own policies.'),('disclaimer/','Disclaimer','Please read.','SANKHYA is an independent educational information platform, not an official government recruitment website. Information can change. Verify with official notifications; recruiting authorities are the final source.')]:
    page(u,t,s,head(t,s)+sec(t,f'<p>{b}</p>'))
page('about-us/','About Us','SANKHYA’s mission, vision and approach.',head('About SANKHYA','Empower minds. Expand possibilities. Inspire success.')+sec('Who we are',f'<p>{ABOUT}</p><p>Learning should have no limits, and every aspirant deserves the opportunity to grow.</p>')+'<div class="grid pad">'+''.join(f'<div class="card reveal"><h3>{a}</h3><p>{b}</p></div>' for a,b in [('Our Mission','Simplify the journey with structured, reliable information.'),('Our Vision','To become a trusted destination where quality education, authentic exam information and effective resources are accessible to everyone.'),('Our Approach','Conceptual clarity and consistent practice.'),('Free Learning','Educational resources without a price tag.')])+'</div>')
page('sitemap/','Sitemap','All pages.',head('Sitemap','All pages')+sec('Pages','<ul>'+''.join(f'<li><a href="../{u}">{u or "home"}</a></li>' for u in pages)+'</ul>'))
idx=[[e['n'],e['u'],f'{e["o"]} {CN[e["c"]]} {e["q"]} level'] for e in EX]+[[s,'study-material/',t] for s,t in SUB.items()]+[[t,u,t] for u,t in [('previous-year-papers/','Previous year papers'),('exam-analysis/','Exam analysis'),('latest-updates/','Latest updates')]]
open('site/assets/search.js','w').write('const INDEX='+json.dumps(idx)+';')
open('site/assets/style.css','w').write('''*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:150px}body{margin:0;font:16px/1.6 system-ui,sans-serif;color:#261b55;background:#faf8fd}a{color:#8f1f6b}h1,h2,h3{font-family:'Trebuchet MS',sans-serif;line-height:1.15}h1{font-size:clamp(2rem,5vw,3.8rem)}img{max-width:100%}[hidden]{display:none!important}
header{position:sticky;top:0;z-index:9;display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:8px 4%;background:#fff;box-shadow:0 2px 16px #35207a18}.brand{display:flex;align-items:center;gap:8px;font-weight:800;text-decoration:none;color:#35207a}.brand img{width:54px}nav{display:flex;flex-wrap:wrap;gap:14px;flex:1;font-size:.9rem}nav a{text-decoration:none;color:#261b55}.drop{position:relative}.drop summary{cursor:pointer}.drop div{position:absolute;background:#fff;box-shadow:0 8px 24px #0002;padding:12px;display:grid;min-width:150px;border-radius:12px}#menu{display:none;margin-left:auto}
input,select,button{font:inherit;padding:10px 14px;border:1px solid #d9d3ee;border-radius:10px;background:#fff;color:inherit}button{cursor:pointer}.search{position:relative}.search.big input{width:100%;padding:18px}.search ul{position:absolute;right:0;min-width:100%;margin:0;padding:0;list-style:none;background:#fff;box-shadow:0 8px 24px #0002;z-index:10}.search li a{display:block;padding:8px 14px;white-space:nowrap}
section,.pad{padding:44px 6%}.hero{display:grid;grid-template-columns:1.3fr 1fr;gap:30px;align-items:center;color:#fff;background:linear-gradient(125deg,#261462,#6b217d 65%,#c02a80);overflow:hidden;animation:up .7s}.hero a{color:#ffd08a}.hero.small{display:block}.hero .btn{color:#261462}.art{position:relative;text-align:center;min-height:260px}.art img{width:80%;border-radius:40px;margin-top:40px}.art i{position:absolute;font-size:3rem;color:#ffb347;animation:float 5s ease-in-out infinite alternate}i:nth-of-type(1){left:0;top:0}i:nth-of-type(2){right:0;top:10px;animation-delay:1s}i:nth-of-type(3){left:8%;bottom:0;animation-delay:2s}i:nth-of-type(4){right:12%;bottom:0}i:nth-of-type(5){left:45%;top:-10px;animation-delay:3s}
.btn{display:inline-block;padding:11px 22px;border-radius:30px;background:#ff9a1f;color:#261462;text-decoration:none;font-weight:700;margin:4px 0;transition:.2s}.btn:hover{transform:translateY(-3px)}.btn.alt{background:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:18px}.card{background:#fff;padding:18px;border-radius:6px 30px 6px 6px;border-top:4px solid #c02a80;box-shadow:0 6px 20px #35207a14;text-decoration:none;color:inherit;transition:.25s}.card:hover{transform:translateY(-6px)}
.filters{display:flex;flex-wrap:wrap;gap:10px}.tabs{position:sticky;top:var(--h,70px);display:flex;overflow-x:auto;gap:18px;padding:12px 6%;background:#fff3e4;white-space:nowrap;z-index:5}.crumbs{padding:0 6%}.tbv{border-left:4px solid #ff9a1f;padding:8px 12px;background:#fff6ea}details{margin:8px 0}summary{font-weight:700;cursor:pointer}.time{border-left:3px solid #c02a80}#quiz button{display:block;margin:8px 0}progress{width:100%;accent-color:#c02a80}footer{padding:40px 6%;background:#1d1248;color:#fff}footer a{color:#ffd08a;margin-right:12px}footer img{width:150px;border-radius:12px}#top{position:fixed;right:14px;bottom:14px}
.js .reveal{opacity:0;transform:translateY(24px);transition:.6s}.js .reveal.in{opacity:1;transform:none}@keyframes up{from{opacity:0;transform:translateY(20px)}}@keyframes float{to{transform:translateY(22px) rotate(12deg)}}
@media(max-width:900px){#menu{display:block}nav{display:none;width:100%;flex-direction:column}nav.open{display:flex}.hero{grid-template-columns:1fr}header .search{width:100%}header .search input{width:100%}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}.js .reveal{opacity:1;transform:none}}''')
open('site/assets/app.js','w').write('''const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],root=document.body.dataset.root;
document.documentElement.classList.add('js');
const io=new IntersectionObserver(a=>a.forEach(x=>x.isIntersecting&&x.target.classList.add('in')));$$('.reveal').forEach(x=>io.observe(x));
$('#menu').onclick=()=>$('#menu').setAttribute('aria-expanded',$('nav').classList.toggle('open'));
document.documentElement.style.setProperty('--h',$('header').offsetHeight+'px');
$$('.search').forEach(b=>{const i=b.querySelector('input'),u=b.querySelector('ul');i.oninput=()=>{const words=i.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);const hit=INDEX.filter(x=>words.every(w=>(x[0]+' '+x[2]).toLowerCase().includes(w))).slice(0,12);u.innerHTML=!words.length?'':hit.map(x=>`<li><a href="${root}${x[1]}">${x[0]}</a></li>`).join('')||'<li><a>No results</a></li>'};i.onkeydown=e=>{const a=u.querySelector('a[href]');if(e.key==='Enter'&&a)location=a.href;if(e.key==='Escape'){i.value='';u.innerHTML=''}}});
const F=$$('[data-f]');if(F.length){const run=()=>{let n=0;$$('.card[data-n]').forEach(c=>{const ok=F.every(f=>!f.value||(f.dataset.f==='n'?c.dataset.n.includes(f.value.toLowerCase()):c.dataset[f.dataset.f]===f.value));c.hidden=!ok;n+=ok});$('#count').textContent=n+' examinations'};F.forEach(f=>f.oninput=run);run()}
addEventListener('scroll',()=>$('#top').hidden=scrollY<500);$('#top').onclick=()=>scrollTo(0,0);
if($('#quiz')){const Q=[['Quantitative','20% of 450 is',['80','90','100'],1,'450 × 0.20 = 90.'],['Quantitative','A does a job in 10 days, B in 15. Together?',['5 days','6 days','12.5 days'],1,'1/10 + 1/15 = 1/6.'],['Reasoning','Next: 2, 6, 12, 20, ?',['28','30','32'],1,'Differences are 4, 6, 8, 10.'],['Reasoning','All cats are animals. All animals are living. So:',['All cats are living','All living are cats','No cat is living'],0,'The relation carries through.'],['English','Choose the correct sentence.',['He do not know.','He does not knows.','He does not know.'],2,'“Does” takes the base verb.'],['Computer','Which is an operating system?',['Linux','HTTP','Excel'],0,'Linux manages hardware and programs.']];
const s=$('#subj');['All subjects',...new Set(Q.map(q=>q[0]))].forEach(x=>s.add(new Option(x)));let L,n,A;
const start=()=>{L=Q.filter(q=>!s.selectedIndex||q[0]===s.value);n=0;A=[];show()};
const show=()=>{const box=$('#quiz');if(n===L.length){box.innerHTML=`<h3>Score: ${L.filter((q,i)=>A[i]===q[3]).length}/${L.length}</h3>`+L.map((q,i)=>`<p>${A[i]===q[3]?'✓':'✗'} ${q[1]} — ${q[4]}</p>`).join('')+'<button id="re">Restart</button>';$('#re').onclick=start;return}
const q=L[n],done=A[n]!==undefined;box.innerHTML=`<p>Question ${n+1} of ${L.length}</p><progress max="${L.length}" value="${n+1}"></progress><h3>${q[1]}</h3>`+q[2].map((o,i)=>`<button data-i="${i}" ${done?'disabled':''}>${o}</button>`).join('')+(done?`<p>${A[n]===q[3]?'Correct.':'Incorrect. Answer: '+q[2][q[3]]+'.'} ${q[4]}</p>`:'')+`<button id="pv" ${n?'':'disabled'}>Previous</button><button id="nx" ${done?'':'disabled'}>Next</button>`;
box.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{A[n]=+b.dataset.i;show()});$('#pv').onclick=()=>{n--;show()};$('#nx').onclick=()=>{n++;show()}};s.onchange=start;start()}''')
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in pages)+'</urlset>')
open('site/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open('site/404.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><title>Page not found | SANKHYA</title><h1>Page not found</h1><a href="/sankhya-website/">Go to SANKHYA</a>')
shutil.copy('build.py','site/build.py')
open('site/README.md','w').write('# SANKHYA\nPublish: upload everything in this folder to the repository root (on a computer, drag files and folders together). Settings > Pages > Deploy from branch > main, root.\n\nPreview locally: run `python -m http.server` in this folder and open localhost:8000.\n\nEdit: exams and topics are in build.py (needs Python and Pillow; set the logo path, then run it; output goes to site/).\n')
bad=[(p,h) for p in glob.glob('site/**/index.html',recursive=True) for h in re.findall(r'(?:href|src)="([^"#:]+)"',open(p).read()) if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p),h)))]
print(len(EX),'exams',len(pages),'pages; broken:',bad[:5])
