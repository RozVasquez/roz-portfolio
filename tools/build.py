# Builds the static site (clean URLs) from data.json. Run from the repo root: python3 tools/build.py
import json,os,re,shutil
D=json.load(open('data.json')); MAIL=D['email']; CATS=D['cats']
SITE='https://rozvasquez.xyz'
old=open('index.html').read()
fonts=re.search(r'(<link rel="preconnect".*?family=[^>]*>)',old,re.S).group(1)
about=open('tools/about.html').read()
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;').replace('"','&quot;')
IMG=lambda i,w=900:(i if i.startswith('/') else f'https://lh3.googleusercontent.com/d/{i}=w{w}')
THUMB=lambda i:f'https://drive.google.com/thumbnail?id={i}&sz=w800'
mthumb=lambda m:THUMB(m['id']) if m['t']=='vid' else IMG(m['id'],600)
for d in ['work','about']: shutil.rmtree(d,ignore_errors=True)
THEMES={'waybright':('theme-waybright','<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">'),'inkn':('theme-inkn','<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Condensed:wght@500;600;700&display=swap" rel="stylesheet">'),'reagan':('theme-reagan','<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">')}
def page(path,title,desc,body,theme=''):
    canon=SITE+path
    tcls,tfont=THEMES.get(theme,('',''))
    cur='home' if path=='/' else 'work' if path.startswith('/work') else 'about' if path.startswith('/about') else ''
    def na(key,href,label,extra=''):
        return f'<a href="{href}"{" class=on aria-current=page" if cur==key else ""}{extra}>{label}</a>'
    navhtml=na('home','/','Home')+na('work','/work','Work')+na('about','/about','About')+'<a href="/resume" target="_blank" rel="noopener">Resume</a>'+f'<a href="{MAIL}" target="_blank" rel="noopener noreferrer">Contact</a>'
    h=f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
{fonts}
<link rel="stylesheet" href="/site.css">
{tfont}
<script>try{{var t=localStorage.getItem("theme");if(t==="light")document.documentElement.removeAttribute("data-theme")}}catch(e){{}}</script>
</head>
<body class="{tcls}">
<header class="nav"><div class="wrap">
  <a href="/" class="name">Roz Vasquez</a>
  <nav class="mono">{navhtml}<button class="tt-btn" id="tt" type="button" aria-label="Toggle dark mode">Dark</button></nav>
</div></header>
{body}
<footer><div class="wrap mono"><span>© <span id="yr"></span> Roz Vasquez</span><span class="fl"><a class="anim" href="/resume" target="_blank" rel="noopener">Resume</a><a class="anim" href="https://www.linkedin.com/in/rozvasquez/" target="_blank" rel="noopener">LinkedIn</a><a class="anim" href="{MAIL}" target="_blank" rel="noopener noreferrer">Email me</a></span></div></footer>
<script src="/app.js"></script>
</body>
</html>
'''
    if path=='/': open('index.html','w').write(h); return
    d='.'+path; os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(h)
def rows(items,hrefs,small=False):
    out=f'<ul class="work-list{" sm" if small else ""}">'
    for it,h in zip(items,hrefs):
        p=mthumb(it['cover'])
        out+=f'\n  <li class="rv"><a href="{h}" data-peek="{p}"><img class="rt" loading="lazy" alt="" src="{p}"><span class="t">{esc(it["title"])}</span><span class="lead"></span><span class="arr">→</span></a></li>'
    return out+'\n</ul>'
def fmt_in(x):
    if x.get('id'): return f'<img src="{IMG(x["id"],700)}" alt="{esc(x["name"])} example" style="width:100%;height:100%;object-fit:cover">'
    if x.get('mock'): return f'<img class="lg" src="{IMG(x["logo"],700)}" alt="REAGAN NY logo on the {esc(x["name"]).lower()} layout">'
    return ''
def media_html(media,title,grid=False):
    imgs=[m for m in media if m['t']=='img']; vids=[m for m in media if m['t']=='vid']; out=''
    if imgs:
        out+=f'<div class="gallery{" grid4" if grid else ""}" data-ids=\''+json.dumps([m['id'] for m in imgs])+'\'>'+''.join(f'<figure class="rv"><img src="{IMG(m["id"],1400)}" alt="{esc(title)} {i+1}"></figure>' for i,m in enumerate(imgs))+'</div>'
    for i,m in enumerate(vids):
        out+=f'<div class="vid rv" data-vid="{m["id"]}" data-title="{esc(title)}{" "+str(i+1) if i else ""}"></div>'
    return out
def lum(hexs):
    h=hexs.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c:c/12.92 if c<=.03928 else ((c+.055)/1.055)**2.4
    return .2126*f(r)+.7152*f(g)+.0722*f(b)
def kit_html(it,grid):
    k=it['kit']
    out='<dl class="facts-l rv">'+''.join(f'<div><dt class="mono">{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a,b in k['facts'])+'</dl>'
    for b in k['blocks']:
        t=b['type']; out+=f'<section class="cs kit"><h2 class="rv">{esc(b["h"])}</h2>'
        for para in b.get('p',[]):
            out+=f'<p class="rv">{esc(para)}</p>'
        if t=='logos':
            out+='<div class="kit-logos">'
            for x in b['items']:
                if x.get('bg'):
                    out+=f'<figure class="rv"><div class="tile" style="background:{x["bg"]}"><img src="{IMG(x["id"],700)}" style="width:{x.get("scale",58)}%" alt="{esc(x["label"])}"></div><figcaption class="mono">{esc(x["label"])}</figcaption></figure>'
                else:
                    out+=f'<figure class="rv"><img src="{IMG(x["id"],900)}" alt="{esc(x["label"])}"><figcaption class="mono">{esc(x["label"])}</figcaption></figure>'
            out+='</div>'
        elif t=='swatches':
            out+='<div class="kit-sw">'
            for x in b['items']:
                dark=lum(x['hex'])<.4; col='#fff' if dark else '#1c1a17'
                out+=f'<div class="sw rv" style="background:{x["hex"]};color:{col}"><span class="mono">{esc(x["hex"])}</span><b>{esc(x["name"])}</b><small>{esc(x["role"])}</small>'+(f'<small class="mono">{esc(x["note"])}</small>' if x.get('note') else '')+'</div>'
            out+='</div>'
        elif t=='rows':
            out+='<ul class="kit-rows">'+''.join(f'<li class="rv"><span class="mono">{esc(a)}</span><span>{esc(c)}</span></li>' for a,c in b['items'])+'</ul>'
        elif t=='type':
            out+='<div class="kit-type">'+''.join(f'<div class="rv"><span class="mono">{esc(x["role"])} · {esc(x["font"])}</span><div style="font-family:{x["css"]}">{esc(x["sample"])}</div><small>{esc(x["note"])}</small></div>' for x in b['items'])+'</div>'
        elif t=='formats':
            out+='<div class="kit-fmt">'+''.join(f'<figure class="rv"><div class="box {x.get("mock","")}" style="aspect-ratio:{x["w"]}/{x["h"]}">{fmt_in(x)}</div><figcaption><b>{esc(x["name"])}</b> <span class="mono">{x["w"]} × {x["h"]}</span><br>{esc(x["note"])}</figcaption></figure>' for x in b['items'])+'</div>'
        elif t=='rules':
            out+='<div class="kit-rules rv"><div><h3 class="mono">Do</h3><ul>'+''.join(f'<li>{esc(x)}</li>' for x in b['do'])+'</ul></div><div><h3 class="mono">Don’t</h3><ul>'+''.join(f'<li>{esc(x)}</li>' for x in b['dont'])+'</ul></div></div>'
        elif t=='html':
            out+=b['html']
        elif t=='gallery':
            out+=media_html([{'t':'img','id':i} for i in b['ids']],b['h'],True)
        out+='</section>'
    return out
def case_html(it,grid):
    c=it['case']
    f='<dl class="facts-l rv">'+''.join(f'<div><dt class="mono">{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k,v in c['facts'])+'</dl>'
    out=f
    for sec in c['sections']:
        h,paras=sec[0],sec[1]; media=sec[2] if len(sec)>2 else []; links=sec[3] if len(sec)>3 else []
        out+=f'<section class="cs"><h2 class="rv">{esc(h)}</h2>'+''.join(f'<p class="rv">{esc(p)}</p>' for p in paras)
        if media: out+=media_html(media,h,grid)
        if links: out+='<div class="links">'+''.join(f'<a class="reel anim" href="{u}"'+(' target="_blank" rel="noopener"' if u.startswith('http') else '')+f'>{esc(t)}</a>' for t,u in links)+'</div>'
        out+='</section>'
    return out
urls=['/','/work','/about']
cov=lambda c:{"title":c["title"],"cover":c["items"][0]["cover"]}
page('/','Roz Vasquez — Video Editor & Graphic Designer','Roz Vasquez — video editor and graphic designer who turns raw footage and ideas into content that converts.',f'''<main>
<div class="wrap hero">
  <div class="scene" aria-hidden="true"><svg viewBox="0 0 640 500" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
<g class="ly" data-d="6"><g class="tw"><path d="M60 70l4 10 10 4-10 4-4 10-4-10-10-4 10-4z"/></g><g class="tw t2"><path d="M560 40l3 8 8 3-8 3-3 8-3-8-8-3 8-3z"/></g><g class="tw t3"><path d="M500 210l3 7 7 3-7 3-3 7-3-7-7-3 7-3z"/></g><circle class="tw t2" cx="300" cy="40" r="2"/><circle class="tw" cx="120" cy="200" r="2"/><circle class="tw t3" cx="610" cy="130" r="2"/></g>
<g class="ly" data-d="10"><g class="fl"><path d="M410 70h150a14 14 0 0 1 0 28h-20a14 14 0 0 1 0 28h-130a14 14 0 0 1 0-28a14 14 0 0 1 0-28z" opacity=".55"/></g>
<g class="strip"><rect x="40" y="130" width="190" height="54" rx="4"/><rect x="52" y="146" width="30" height="22"/><rect x="92" y="146" width="30" height="22"/><rect x="132" y="146" width="30" height="22"/><rect x="172" y="146" width="30" height="22"/><path d="M52 138h4M70 138h4M92 138h4M110 138h4M132 138h4M150 138h4M172 138h4M190 138h4M52 176h4M70 176h4M92 176h4M110 176h4M132 176h4M150 176h4M172 176h4M190 176h4"/></g></g>
<g class="ly" data-d="16"><g class="cam"><circle cx="400" cy="205" r="46"/><circle cx="400" cy="205" r="30" opacity=".6"/><circle cx="400" cy="205" r="6"/><path d="M400 159v-0M400 175v8M400 227v8M370 205h8M422 205h8" opacity=".6"/><circle cx="496" cy="215" r="38"/><circle cx="496" cy="215" r="22" opacity=".6"/><circle cx="496" cy="215" r="5"/><rect x="360" y="262" width="170" height="86" rx="10"/><path d="M530 285l52-18v76l-52-18z"/><path d="M380 262v-12M510 262v-12"/><circle cx="388" cy="305" r="6"/></g>
<g class="clap"><rect x="90" y="262" width="130" height="86" rx="4"/><g class="arm"><path d="M90 262l-6-34h130l6 34z"/><path d="M110 262l-4-34M140 262l-4-34M170 262l-4-34M200 262l-4-34" opacity=".7"/></g><path d="M104 296h102M104 316h70" opacity=".6"/></g>
<path d="M300 348l-44 110M330 348l44 110M315 348v110" opacity=".5"/></g>
<g class="ly" data-d="12"><g class="bez"><path d="M44 96C80 20 140 20 170 70S230 110 252 40"/><path d="M44 96L70 60M170 70L146 38M170 70L196 100" opacity=".5" stroke-dasharray="3 4"/><rect x="39" y="91" width="10" height="10" fill="var(--paper)"/><rect x="165" y="65" width="10" height="10" fill="var(--paper)"/><circle cx="70" cy="60" r="4" class="acc"/><circle cx="146" cy="38" r="4" class="acc"/><circle cx="196" cy="100" r="4" class="acc"/><circle cx="252" cy="40" r="4" class="acc"/></g>
<g class="aa"><text x="262" y="214" font-family="Fraunces,Georgia,serif" font-size="64" font-style="italic" fill="currentColor" stroke="none" opacity=".75">Aa</text><path d="M262 226h84M262 236h60" opacity=".5"/></g>
<g class="pal"><circle cx="276" cy="290" r="14" class="acc"/><circle cx="312" cy="290" r="14"/><circle cx="348" cy="290" r="14" opacity=".6"/><path d="M262 322h98" opacity=".35"/></g>
<g class="sel"><rect x="78" y="216" width="156" height="144" stroke-dasharray="4 5" opacity=".7"/><rect x="74" y="212" width="8" height="8" fill="var(--paper)"/><rect x="230" y="212" width="8" height="8" fill="var(--paper)"/><rect x="74" y="356" width="8" height="8" fill="var(--paper)"/><rect x="230" y="356" width="8" height="8" fill="var(--paper)"/></g>
<g class="trio"><circle cx="604" cy="170" r="14"/><rect x="590" y="196" width="28" height="28" rx="2"/><path d="M604 238l16 28h-32z"/></g></g>
<g class="ly" data-d="22"><rect x="40" y="400" width="560" height="80" rx="6" opacity=".7"/><path d="M40 428h560M40 454h560" opacity=".4"/>
<rect x="60" y="408" width="120" height="16" rx="3" class="clip c1"/><rect x="190" y="408" width="80" height="16" rx="3" class="clip c2"/><rect x="280" y="434" width="150" height="16" rx="3" class="clip c3"/><rect x="100" y="460" width="90" height="14" rx="3" class="clip c1"/><rect x="330" y="460" width="140" height="14" rx="3" class="clip c2"/><rect x="450" y="408" width="110" height="16" rx="3" class="clip c3"/>
<g class="head"><path d="M0 392v100" stroke="var(--accent)" stroke-width="2"/><path d="M-7 392h14l-7 10z" fill="var(--accent)" stroke="none"/></g></g>
</svg></div>
  <h1 class="hi-h">Hi, I’m Roz,<br>a <span class="rot" aria-hidden="true"><span class="ghost">Website Developer__</span><span class="line"><span class="tt">Video Editor</span><i class="cur">_</i></span></span></span><span class="sr">Video Editor, Graphic Designer, AI Designer, Website Developer, Shopify Developer</span></h1>
  <p class="lead">I turn raw footage and ideas into content that converts.</p>
  <p class="open"><span class="dot"></span>Open for opportunities</p>
  <a class="btn anim" href="{MAIL}" target="_blank" rel="noopener noreferrer">Email me</a>
</div>
<section><div class="wrap">
  <div class="sec-head rv"><h2>Work</h2></div>
  {rows([cov(c) for c in CATS],["/work/"+c["slug"] for c in CATS])}
</div></section>
<section><div class="wrap">
  <div class="sec-head rv"><h2>About</h2></div>
  <div class="hi">
    <figure class="frame rv"><img src="/img/roz.jpg" width="900" height="1260" alt="Portrait of Roz Vasquez, video editor and graphic designer" loading="lazy"></figure>
    <div class="hi-t rv">
      <p>Hi, I’m Roz. I cut videos and design graphics from Daet, Camarines Norte.</p>
      <p>Most days that means short-form edits, ads, social posts, and the occasional children’s book. I also color grade and do sound design, and my work on student films has won awards at provincial festivals.</p>
      <p>I run Meta ads and manage Shopify for a jewelry brand, so I care about what a piece of content actually does once it is out in the world.</p>
      <p>Want to make something together? Let me know.</p>
      <p class="hi-l mono"><a class="anim" href="/resume" target="_blank" rel="noopener">Resume</a> · <a class="anim" href="https://www.linkedin.com/in/rozvasquez/" target="_blank" rel="noopener">LinkedIn</a> · <a class="anim" href="{MAIL}" target="_blank" rel="noopener noreferrer">Email me</a></p>
      <p><a class="cta" href="/about">More about me <span aria-hidden="true">→</span></a></p>
      <p class="hi-k mono">Tools: DaVinci Resolve · Premiere Pro · Photoshop · Canva · Figma</p>
    </div>
  </div>
  <div class="hi-list rv">
    <h3>Experience</h3>
    <ul>
      <li><b>REAGAN NY</b><span>Website designer</span><em>2026</em></li>
      <li><b>RJP GEMS</b><span>Video Editor, Ads, Designer, Shopify</span><em>Since 2025</em></li>
      <li><b>Tell My Tale</b><span>Book Designer</span><em></em></li>
      <li><b>Anino x Timsi Production</b><span>Production Editor</span><em>2023 – Now</em></li>
      <li><b>AR Prints</b><span>Video Editor</span><em>2025</em></li>
      <li><b>SWR</b><span>Graphic Designer, Video Editor</span><em>2025</em></li>
    </ul>
    <h3>Education</h3>
    <ul><li><b>University of Camarines Norte</b><span>BS Information Technology</span><em>2025</em></li></ul>
  </div>
  </div></section>
</main>''')
page('/work','Work — Roz Vasquez','Selected work and case studies by Roz Vasquez.',f'''<main>
<div class="wrap page-head"><span class="crumb mono"><a href="/">Home</a> / Work</span><h1 class="rv">Work</h1></div>
<section class="pad" style="border-top:0"><div class="wrap">
  {rows([cov(c) for c in CATS],["/work/"+c["slug"] for c in CATS])}
</div></section>
</main>''')
page('/about','About — Roz Vasquez','About Roz Vasquez: experience, awards, education, certifications and skills.',f'''<main>
<div class="wrap page-head"><span class="crumb mono"><a href="/">Home</a> / About</span><h1 class="rv">About</h1></div>
{about}
<section class="contact pad"><div class="wrap"><h2 class="rv">Have a product or service to explain? Let’s talk.</h2><a class="big anim rv" href="{MAIL}" target="_blank" rel="noopener noreferrer">Email me</a></div></section>
</main>''')
for c in CATS:
    items=c['items']; grid=c['slug']=='books'; th=c.get('theme','')
    since=f'<span class="badge-l">{esc(c["since"])}</span>' if c.get('since') else ''
    extra=''.join(f'<a class="reel anim" href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t,u in c.get('extra',[]))
    page('/work/'+c['slug'],f'{c["title"]} — Roz Vasquez',c['intro'],f'''<main>
<div class="wrap page-head"><span class="crumb mono"><a href="/">Home</a> / <a href="/work">Work</a> / {esc(c["title"])}</span><h1 class="rv">{esc(c["title"])}</h1>{since}<p class="rv">{esc(c["intro"])}</p></div>
<section class="pad" style="border-top:0"><div class="wrap">
  {rows(items,["/work/"+c["slug"]+"/"+i["slug"] for i in items],True)}
  <p class="rv" style="margin-top:36px">{extra}</p>
  <div class="pager"><a href="/work" class="anim">← All work</a><span></span></div>
</div></section>
</main>''',th)
    urls.append('/work/'+c['slug'])
    for n,it in enumerate(items):
        g4=grid or it.get('theme')=='inkn'
        if it.get('case') and it.get('kit'):
            body=case_html(it,g4)+'<div class="kit-divider"><h2 class="kit-title rv">Brand style kit</h2></div>'+kit_html(it,g4).split('</dl>',1)[1]
        else:
            body=kit_html(it,g4) if it.get('kit') else case_html(it,g4) if it.get('case') else media_html(it['media'],it['title'],g4)
        links='' if it.get('case') else ''.join(f'<a class="reel anim" href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t,u in it['links'])
        pv=items[n-1] if n>0 else None; nx=items[n+1] if n<len(items)-1 else None
        pvh=(f'<a href="/work/{c["slug"]}/{pv["slug"]}">← {esc(pv["title"])}</a>' if pv else f'<a href="/work/{c["slug"]}">← {esc(c["title"])}</a>')
        nxh=(f'<a href="/work/{c["slug"]}/{nx["slug"]}">{esc(nx["title"])} →</a>' if nx else f'<a href="/work/{c["slug"]}">Back to {esc(c["title"])}</a>')
        badge=f'<span class="badge-l">{esc(it["badge"])}</span>' if it['badge'] else ''
        desc=f'<p class="rv">{esc(it["desc"])}</p>' if it['desc'] else ''
        page(f'/work/{c["slug"]}/{it["slug"]}',f'{it["title"]} — Roz Vasquez',it['desc'] or f'{it["title"]}, {c["title"]} by Roz Vasquez.',f'''<main>
<div class="wrap page-head" style="padding-bottom:20px"><span class="crumb mono"><a href="/">Home</a> / <a href="/work">Work</a> / <a href="/work/{c["slug"]}">{esc(c["title"])}</a> / {esc(it["title"])}</span><h1 class="rv">{esc(it["title"])}</h1>{badge}{desc}</div>
<section class="pad{" casepage" if (it.get("case") or it.get("kit")) else ""}" style="border-top:0;padding-top:30px"><div class="wrap">
  {body}
  <div class="links">{links}</div>
  <div class="pager">{pvh}{nxh}</div>
</div></section>
</main>''',it.get('theme',th))
        urls.append(f'/work/{c["slug"]}/{it["slug"]}')
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{SITE}{u}</loc></url>\n' for u in urls)+'</urlset>\n')
print(len(urls),'pages')
