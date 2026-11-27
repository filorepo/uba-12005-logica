"""Render the edited print manuscripts; preserve all their text during pagination."""
from pathlib import Path
import re, json, html, base64, hashlib
import markdown
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent
ROOT = HERE.parents[3]
TMP = ROOT / 'tmp/pdfs/segundo_parcial'
TMP.mkdir(parents=True, exist_ok=True)
KATEX = Path('/Users/jcancela/Documents/personal/sk/lecture-remotion/node_modules/katex/dist')
sources = [('consulta_rapida.md','A · Consulta rápida'), ('extra_clase_0211.md','B · Respuestas y procedimientos'), ('guia.md','C · Guía integral'), ('practica.md','D · Práctica resuelta')]
chapters = []
manifest = []
for name, label in sources:
    p = HERE/'impresion'/name
    if not p.exists(): continue
    raw = p.read_text()
    manifest.append({'source':str(p.relative_to(ROOT)), 'sha256':hashlib.sha256(p.read_bytes()).hexdigest(), 'words':len(raw.split())})
    formulas=[]
    def protect(m):
        n=len(formulas); formulas.append((m.group(1) is not None, m.group(1) if m.group(1) is not None else m.group(2)))
        return f'MATHPLACEHOLDER{n}END'
    protected=re.sub(r'\$\$(.*?)\$\$|\$([^$\n]+)\$', protect, raw, flags=re.S)
    rendered=markdown.markdown(protected,extensions=['tables','fenced_code'])
    for n,(display,tex) in enumerate(formulas):
        tag='div' if display else 'span'
        rendered=rendered.replace(f'MATHPLACEHOLDER{n}END', f'<{tag} class="math" data-display="{int(display)}" data-tex="{html.escape(tex,quote=True)}"></{tag}>')
    soup=BeautifulSoup(rendered,'html.parser')
    # A display formula must be a sibling block, never an invalid div inside p.
    for div in list(soup.select('p > div.math')):
        if div.parent.get_text(strip=True)=='': div.parent.replace_with(div)
    for img in soup.find_all('img'): img.decompose()
    for a in soup.find_all('a'):
        href=a.get('href','')
        if not href.startswith(('http','#')): a['href']='http://127.0.0.1:8765/#/12005/'+str((p.parent/href.split('#')[0]).resolve().relative_to(ROOT))+('#'+href.split('#',1)[1] if '#' in href else '')
    split_level='h3' if name in ('guia.md','practica.md') else 'h2'
    current=None
    for el in list(soup.children):
        if not getattr(el,'name',None): continue
        if current is None or el.name==split_level:
            ident=f'{label[0].lower()}-{sum(c["group"]==label for c in chapters):02d}'
            current={'id':ident,'group':label,'title':el.get_text(' ',strip=True) if el.name.startswith('h') else label, 'nodes':[]}
            chapters.append(current)
            if el.name.startswith('h'):continue
        if el.name in ('h1','h2','h3','h4'): el.name='h3'
        current['nodes'].append(str(el))

# Join source metadata to the first real chapter, preserving all body nodes.
for _,label in sources:
    group=[c for c in chapters if c['group']==label]
    if len(group)>1:
        group[1]['nodes']=group[0]['nodes']+group[1]['nodes']
        chapters.remove(group[0])
css=KATEX.joinpath('katex.min.css').read_text()
def fonturl(m):
    f=KATEX/m.group(1)
    return 'url(data:font/woff2;base64,'+base64.b64encode(f.read_bytes()).decode()+')' if f.exists() else m.group(0)
css=re.sub(r'url\((fonts/[^)]+)\)',fonturl,css)
css+='''
*{box-sizing:border-box}html{background:#ddd}body{margin:0;color:#161616;font-family:Arial,sans-serif;font-size:11pt;line-height:1.38}
.page{width:210mm;height:297mm;margin:12px auto;background:white;padding:14mm 17mm 12mm 20mm;display:flex;flex-direction:column;break-after:page;box-shadow:0 2px 9px #999}
.page:nth-child(even){padding-left:17mm;padding-right:20mm}.page-header{height:11mm;flex:none;border-bottom:1pt solid #333;font-size:8pt;display:flex;justify-content:space-between;gap:10mm;margin-bottom:5mm;padding-top:1mm}.page-header span:last-child{text-align:right;max-width:115mm}
.content{flex:1;min-height:0}.page-footer{flex:none;height:8mm;margin-top:4mm;padding-top:2mm;border-top:.5pt solid #888;font-size:8pt;display:flex;justify-content:space-between}
.chapter{margin:0}.kicker{font-size:8pt;font-weight:bold;letter-spacing:.5px;text-transform:uppercase;color:#444;margin-bottom:2mm}
h2{font-size:18pt;line-height:1.15;margin:0 0 5mm}h3{font-size:12.5pt;line-height:1.25;margin:5mm 0 2mm;border-bottom:.4pt solid #aaa;padding-bottom:1mm}p{margin:0 0 3mm}ul,ol{margin:2mm 0 3mm;padding-left:7mm}li{margin:1.4mm 0}
table{border-collapse:collapse;width:100%;font-size:10pt;line-height:1.28;margin:3mm 0;table-layout:auto}th,td{text-align:left;vertical-align:top;border-bottom:.4pt solid #bbb;padding:2mm 1.8mm}th{background:#eee;border-top:1pt solid #444;border-bottom:.7pt solid #555}tr{break-inside:avoid}th{font-weight:bold}
blockquote{margin:3mm 0;padding:2mm 3mm;border-left:2pt solid #444;background:#f4f4f4}blockquote p:last-child{margin-bottom:0}pre{white-space:pre-wrap;font-size:9pt;border:.5pt solid #aaa;padding:3mm}a{color:inherit;text-decoration:none}.katex{font-size:1.06em}.katex-display{margin:2mm 0;text-align:left}.katex-display>.katex{text-align:left;white-space:normal}.katex-display>.katex>.katex-html{white-space:normal}.math[data-display="1"]{margin:2mm 0 3mm;max-width:100%}td .katex{font-size:1.02em}
.toc-grid{display:grid;grid-template-columns:1fr 1fr;gap:7mm}.toc-row{display:flex;gap:2mm;font-size:10pt;line-height:1.25;padding:2mm 0;border-bottom:.4pt dotted #aaa}.toc-row a{flex:1}.toc-row b{min-width:9mm;text-align:right}.cover h1{font-size:38pt;line-height:1.06;margin:14mm 0 7mm}.cover .subtitle{font-size:20pt;line-height:1.2}.cover .edition{font-size:12pt;border-top:2pt solid #111;border-bottom:1pt solid #111;padding:5mm 0;margin:10mm 0}.cover p{font-size:12pt;line-height:1.5}.cover .small{font-size:10pt}.navigation{font-weight:bold;border:1pt solid #444;padding:4mm;margin-top:8mm}.continuation{font-size:10pt;color:#444}

.concept-map{border:1pt solid #444;padding:4mm;margin:4mm 0 5mm;break-inside:avoid;background:#fafafa;font-size:10pt;line-height:1.3}.map-title{font-size:10pt;font-weight:bold;letter-spacing:.2px;margin-bottom:3mm}.map-row{display:flex;align-items:stretch;gap:3mm;margin:2mm 0}.map-box{flex:1;min-width:0;border:1pt solid #555;padding:3mm 2mm;background:white;text-align:center;display:flex;flex-direction:column;justify-content:center;gap:1.5mm}.map-box strong{display:block}.map-box small{display:block;font-size:9.5pt}.map-arrow{flex:none;align-self:center;font-size:20pt;width:8mm;text-align:center}.map-bridge{width:35mm;flex:none;align-self:center;display:flex;flex-direction:column;gap:4mm;text-align:center;font-size:10pt}.map-note{font-size:9.5pt;margin-top:3mm;border-top:.5pt solid #aaa;padding-top:2mm}.map-connectors{margin:0}.map-connectors>div{flex:1;text-align:center;font-size:19pt;line-height:1}.map-down{text-align:right;padding:1mm 3mm;font-size:10pt;font-weight:bold}
#source{width:173mm;margin:auto;background:white}#source .chapter{margin-bottom:10mm}
@page{size:A4;margin:0}@media print{html{background:white}.page{margin:0;box-shadow:none}.page:last-child{break-after:auto}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''
articles=''.join(f'<article class="chapter" id="{c["id"]}" data-group="{html.escape(c["group"])}"><div class="kicker">{html.escape(c["group"])}</div><h2>{html.escape(c["title"])}</h2><div class="body">{"".join(c["nodes"])}</div></article>' for c in chapters)
doc='<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Cuadernillo · Parcial teórico de Lógica · 4/11/2026</title><style>'+css+'</style><script>'+KATEX.joinpath('katex.min.js').read_text()+'</script></head><body><main id="source">'+articles+'</main><script>document.querySelectorAll(".math").forEach(e=>katex.render(e.dataset.tex,e,{displayMode:e.dataset.display==="1",throwOnError:true,strict:"ignore"}));</script></body></html>'
(TMP/'master.html').write_text(doc)
(TMP/'sources.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
(TMP/'chapters.json').write_text(json.dumps([{k:v for k,v in c.items() if k!='nodes'} for c in chapters],ensure_ascii=False,indent=2))
print(json.dumps({'chapters':len(chapters),'sources':manifest},ensure_ascii=False))
