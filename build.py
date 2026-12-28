#!/usr/bin/env python3
"""Builds styles/<slug>/index.html, prompt.md, assets/styles.js and styles.json from src/*.txt.
Block format:  @@ slug | Name | Family | Era | sort year | reference URL
then d: t: u: x: c: p: lines, then '%% css' and '%% html' parts."""
import json,re,glob,os,html
R=os.path.dirname(os.path.abspath(__file__))
F={k.lower():(k,v) for k,v in json.load(open(R+'/src/fonts.json')).items()}
WD={'archivo':'62% 125%','roboto flex':'25% 151%'}
FAM=json.load(open(R+'/src/families.json'))
def faces(css):
    o='';used=[]
    names=[]
    for m in re.finditer(r'["\']([A-Z][A-Za-z0-9 ]+)["\']',css):
        n=m.group(1)
        if n.lower() in F and n not in names: names.append(n)
    for n in names:
        used.append(n)
        for f,w,s,_ in F[n.lower()][1]:
            if s=='italic' and 'italic' not in css and '<em' not in css and '<i>' not in css: continue
            st=f'font-stretch:{WD[n.lower()]};' if n.lower() in WD and s=='normal' else ''
            o+=f'@font-face{{font-family:"{n}";src:url(../../assets/fonts/{f}) format("woff2");font-weight:{w};font-style:{s};{st}font-display:swap}}\n'
    return o,used
def prompt(s):
    cols='\n'.join(f'- {n}: `{h}`' for n,h in s['colors'])
    tr='\n'.join('- '+t for t in s['traits'])
    av='\n'.join('- '+t for t in s['avoid'])
    return f"""# {s['name']}: web design prompt

Design and build a responsive landing page for **[YOUR PRODUCT: what it is, who it is for]** in the **{s['name']}** style ({s['era']}).

## Art direction
{s['prompt']}

## Must be visible at first glance
{tr}

## Colour
{cols}

## Type
{', '.join(s['fonts'])} (open licence, self-hosted). If you swap a font, keep its character.

## Avoid
{av}

## Build rules
- One HTML file with inline CSS. Draw the artwork in CSS or SVG, no stock photos.
- Write real copy for the product. No lorem ipsum.
- Works from 360px to 1600px wide, with no sideways scrolling.
- Body text has at least 4.5:1 contrast, keyboard focus is visible, and motion stops under `prefers-reduced-motion`.
"""
def short(s):
    return (f"Landing page for [YOUR PRODUCT: what it is, who it is for] in the {s['name']} style ({s['era']}). "+'; '.join(s['traits'])+'. Colours: '+', '.join(f'{n} {h}' for n,h in s['colors'])+'. Type: '+', '.join(s['fonts'])+'. Avoid: '+'; '.join(s['avoid'])+'.')
TAGS=json.load(open(R+'/src/tags.json'))
S=[]
for fn in sorted(glob.glob(R+'/src/*.txt')):
    for b in re.split(r'^@@ ',open(fn).read(),flags=re.M)[1:]:
        head,rest=b.split('\n',1)
        slug,name,fam,era,yr,ref=[x.strip() for x in head.split('|')]
        meta,rest=rest.split('%% css\n',1); css,body=rest.split('%% html\n',1)
        m=dict(re.findall(r'^([dtuxcp]): (.*)$',meta,flags=re.M))
        ff,used=faces(css+body)
        s=dict(slug=slug,name=name,family=fam,era=era,year=int(yr),ref=ref,desc=m['d'],traits=[x.strip() for x in m['t'].split(';')],use=m['u'],
          avoid=[x.strip() for x in m['x'].split(';')],colors=[re.match(r'(.*) (#\w+)$',x.strip()).groups() for x in m['c'].split(',')],fonts=used,prompt=m['p'])
        assert fam in FAM,fam
        s['full']=prompt(s); s['short']=short(s); s['tags']=' '.join(k for k,v in TAGS.items() if slug in v.split()); S.append(s)
        d=f'{R}/styles/{slug}'; os.makedirs(d,exist_ok=True)
        open(d+'/prompt.md','w').write(s['full'])
        open(d+'/index.html','w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(name)} web design example</title>
<meta name="description" content="{html.escape(s['desc'],quote=True)}">
<style>
{ff}*,*::before,*::after{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%;overflow-x:clip}}
body{{margin:0;overflow-x:clip}}
h1,h2,h3,h4,p,ul,ol,dl,dd,figure,blockquote,pre{{margin:0;padding:0}}
ul,ol{{list-style:none}} img,svg{{max-width:100%}} a{{color:inherit}} button,input{{font:inherit;color:inherit}}
:focus-visible{{outline:3px solid currentColor;outline-offset:3px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
/* {name} */
{css.strip()}
</style>
</head>
<body>
{body.strip()}
<script src="../../assets/styles.js" defer></script>
<script src="../../assets/bar.js" defer></script>
</body>
</html>
''')
S.sort(key=lambda s:(FAM.index(s['family']),s['year']))
assert len({s['slug'] for s in S})==len(S)
assert not {x for v in TAGS.values() for x in v.split()}-{s['slug'] for s in S}, 'unknown name in tags.json'
json.dump(S,open(R+'/styles.json','w'),indent=1,ensure_ascii=False)
open(R+'/assets/styles.js','w').write('window.FAMILIES='+json.dumps(FAM)+';window.STYLES='+json.dumps(S,ensure_ascii=False)+';')
def card(i,s):
    e=lambda x:html.escape(str(x),quote=True)
    sw=''.join(f'<button style="background:{h}" data-hex="{h}" aria-label="Copy {e(n)} {h}" title="{e(n)} {h}"></button>' for n,h in s['colors'])
    return f'''<article class="card" id="{s['slug']}" data-family="{e(s['family'])}" data-year="{s['year']}" data-i="{i}" data-q="{e((s['name']+' '+s['desc']+' '+s['use']+' '+s['era']+' '+' '.join(s['traits'])).lower())}">
<a class="shot" href="styles/{s['slug']}/index.html" tabindex="-1" aria-hidden="true"><img src="assets/thumbs/{s['slug']}.webp" width="800" height="500" loading="{'eager' if i<4 else 'lazy'}" alt=""></a>
<button class="sv" data-save="{s['slug']}" aria-pressed="false" aria-label="Save {e(s['name'])}"><svg viewBox="0 0 24 24"><path d="M6 3h12v18l-6-5-6 5z"/></svg></button><h3><a href="styles/{s['slug']}/index.html">{e(s['name'])}</a></h3><p class="era">{e(s['era'])}</p><p>{e(s['desc'])}</p>
<div class="sw">{sw}</div>
<div class="act"><a href="styles/{s['slug']}/index.html">Open page</a><button data-prompt="{s['slug']}">See prompt</button></div></article>'''
T=open(R+'/src/index.template.html').read()
sec='';nav='';chips=''
for f in FAM:
    L=[(i,s) for i,s in enumerate(S) if s['family']==f]
    fid=f.lower().replace(' ','-')
    chips+=f'<button data-fam="{f}" aria-pressed="false">{f} <span>{len(L)}</span></button>'
    sec+=f'<section class="fam" id="{fid}"><h2>{f}</h2><div class="grid">'+''.join(card(i,s) for i,s in L)+'</div></section>'
    nav+=f'<li><a href="#{fid}">{f}</a><ul>'+''.join(f'<li><a href="#{s["slug"]}">{html.escape(s["name"])}</a></li>' for i,s in L)+'</ul></li>'
ff,_=faces(T)
open(R+'/index.html','w').write(T.replace('/*FONTS*/',ff.replace('../../','')).replace('<!--CARDS-->',sec).replace('<!--NAV-->',nav).replace('<!--CHIPS-->',chips).replace('{{N}}',str(len(S))))
rl='\n'.join(f'### {f}\n\n'+'\n'.join(f"- [{s['name']}](styles/{s['slug']}/index.html) ([prompt](styles/{s['slug']}/prompt.md)): {s['desc']}" for s in S if s['family']==f)+'\n' for f in FAM)
open(R+'/README.md','w').write(open(R+'/src/README.template.md').read().replace('{{N}}',str(len(S))).replace('{{LIST}}',rl.strip()))
P='# All prompts\n\nOne prompt per style. Replace the text in square brackets, then paste it into your AI tool.\n\n'+'\n---\n\n'.join(s['full'] for s in S)
open(R+'/PROMPTS.md','w').write(P)
print(len(S),'styles')
