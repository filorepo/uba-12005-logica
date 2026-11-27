"""Build the self-contained print HTML; paginate with maquetar.js afterwards."""
from pathlib import Path
import re, base64, json, html
import markdown
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = REPO / 'output/pdf'
TMP = REPO / 'tmp/pdfs/guia_parcial'
OUT.mkdir(parents=True, exist_ok=True)
TMP.mkdir(parents=True, exist_ok=True)

def parse(path):
    result=[]; group=''; current=None
    for line in path.read_text().splitlines():
        if line.startswith('## '):
            group=line[3:]
        elif line.startswith('### '):
            ident,title,ref = [x.strip() for x in line[4:].split('|',2)]
            current={'id':ident,'title':title,'ref':ref,'group':group,'body':[]}
            result.append(current)
        elif current is not None:
            current['body'].append(line)
    return result

front=parse(HERE/'00_inicio.md')
construction=parse(HERE/'04_construcciones.md')
cards=(front[:4]+parse(HERE/'00_indice.md')+front[4:]+parse(HERE/'01_argumentos.md')+
 parse(HERE/'02_sintaxis.md')+parse(HERE/'02_arboles.md')+
 parse(HERE/'03_formalizacion.md')+parse(HERE/'04_tablas.md')+construction[:2]+
 parse(HERE/'04_validez.md')+construction[2:]+parse(HERE/'05_metateoria.md')+
 parse(HERE/'06_deducciones.md')+parse(HERE/'07_sistemas.md')+parse(HERE/'08_practica.md'))
from enunciados import augment
cards=augment(cards)
ids={c['id'] for c in cards}
assert len(ids)==len(cards)

def render_card(c):
    body=markdown.markdown('\n'.join(c['body']),extensions=['tables','fenced_code'])
    soup=BeautifulSoup(body,'html.parser')
    for pre in soup.find_all('pre'):
        rows=[]
        for line in pre.get_text().strip().splitlines():
            m=re.match(r'^(\d+)\s+(.*?)\s{2,}(\S+)(?:\s+(.*))?$',line)
            if not m:raise ValueError((c['id'],line))
            n,formula,rule,refs=m.groups()
            depth=formula.count('│');formula=formula.replace('│','').strip()
            guides='<span class="rail"></span>'*depth
            rows.append(f'<tr><td>{n}</td><td><span class="proof-formula">{guides}<code>{html.escape(formula)}</code></span></td><td>{html.escape(rule)} {html.escape(refs or "")}</td></tr>')
        table=BeautifulSoup('<table class="proof"><thead><tr><th>Nº</th><th>Fórmula</th><th>Justificación</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table>','html.parser')
        pre.replace_with(table)
    body=str(soup)
    def ref(m):
        ident=m.group(1)
        if ident not in ids:raise ValueError(ident)
        return f'<a class="xref" href="#{ident}" data-ref="{ident}">00</a>'
    body=re.sub(r'@([a-z][a-z0-9-]*)',ref,body)
    return f'''<article class="card" id="{c['id']}" data-group="{html.escape(c['group'])}">
      <div class="eyebrow">{html.escape(c['group'])}</div>
      <h2>{html.escape(c['title'])}</h2><div class="source">{html.escape(c['ref'])}</div>
      <div class="body">{body}</div></article>'''

font_files=[('Text','Arial.ttf',400),('Text','Arial Bold.ttf',700),('Math','STIXGeneral.otf',400),('Mono','Courier New.ttf',400)]
fonts=''
for name,file,weight in font_files:
    data=base64.b64encode((Path('/System/Library/Fonts/Supplemental')/file).read_bytes()).decode()
    fmt='opentype' if file.endswith('otf') else 'truetype'
    fonts+=f'@font-face{{font-family:{name};font-style:normal;font-weight:{weight};src:url(data:font/{fmt};base64,{data}) format("{fmt}")}}\n'

css=fonts+'''
:root {--ink:#171b1e;--accent:#244c54;--line:#a6b2b4;--muted:#414b50;--soft:#f0f3f3}
*{box-sizing:border-box}
html{font-size:9.3pt;background:#e5e8e9}
body{margin:0;color:var(--ink);font-family:Text,Arial,sans-serif;line-height:1.28}
.toolbar{position:sticky;top:0;z-index:4;display:flex;justify-content:space-between;align-items:center;gap:12px;background:#17383f;color:#fff;padding:11px 24px;font-size:13px}
.toolbar button{border:1px solid #91a9ad;background:#fff;color:#17383f;border-radius:4px;padding:7px 14px;cursor:pointer;font:inherit;font-weight:700}
.toolbar small{display:block;color:#e5eeee;margin-top:4px;font-size:12px}
.page{width:210mm;height:297mm;background:#fff;margin:18px auto;padding:9mm 10mm 9mm;display:flex;flex-direction:column;box-shadow:0 2px 14px #20303822;overflow:hidden;break-after:page}
.page-header{height:10mm;flex:none;border-bottom:1.1pt solid var(--accent);display:flex;align-items:flex-start;justify-content:space-between;gap:10px;margin-bottom:4mm;font-size:7.6pt;line-height:1.2}
.brand{font-size:9pt;font-weight:700;letter-spacing:.4px;color:var(--accent)}
.running{max-width:65%;text-align:right;color:var(--muted)}
.columns{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:7mm;flex:1;min-height:0;position:relative}
.columns:before{content:"";position:absolute;width:.3pt;left:50%;height:100%;background:#cbd2d3}
.column{min-width:0;min-height:0}
.page-footer{height:7mm;flex:none;border-top:.5pt solid var(--line);margin-top:4mm;padding-top:2mm;display:flex;justify-content:space-between;color:var(--muted);font-size:7.5pt}
.card{margin:0 0 4mm;break-inside:avoid}
.eyebrow{font-size:6.9pt;text-transform:uppercase;letter-spacing:.5px;color:var(--accent);font-weight:700;border-top:.6pt solid var(--line);padding-top:2mm;margin-bottom:1.1mm}
h2{font-size:11.1pt;line-height:1.16;letter-spacing:-.12px;color:var(--accent);margin:0 0 1mm;font-weight:700}
.source{font-size:7.6pt;line-height:1.2;color:var(--muted);margin:0 0 2mm}
p{margin:0 0 1.8mm;orphans:3;widows:3}
p:last-child{margin-bottom:0}
strong{font-weight:700}
em{font-style:italic}
code{font-family:Math,Text,serif;font-size:1.12em;line-height:1.05;background:none;white-space:normal;overflow-wrap:anywhere}
pre{margin:2mm 0;padding:2.2mm 1.8mm;border:.5pt solid var(--line);border-left:2pt solid var(--accent);background:#f7f8f8;font-family:Mono,Math,monospace;font-size:8.2pt;line-height:1.37;white-space:pre;break-inside:avoid}
pre code{font:inherit;white-space:pre;overflow-wrap:normal}
table{width:100%;border-collapse:collapse;margin:2mm 0;font-size:8.25pt;line-height:1.22;table-layout:auto}
thead{display:table-header-group}tr{break-inside:avoid}
th{font-weight:700;background:var(--soft);color:var(--ink);text-align:left;border-top:.7pt solid var(--accent);border-bottom:.7pt solid var(--accent)}
th,td{padding:1.3mm 1.2mm;vertical-align:top;border-bottom:.35pt solid #c8d0d1}
table code{font-size:1.1em}
.proof{font-size:8.2pt;line-height:1.18;border:.5pt solid var(--line);margin:2mm 0}
.proof th{font-size:7.6pt;padding:.8mm 1mm}
.proof td{padding:.4mm 1mm;border-bottom:0;vertical-align:middle}
.proof tr:nth-child(even) td{background:#f7f8f8}
.proof td:first-child{width:6mm;color:#3c484d;font-variant-numeric:tabular-nums}
.proof td:nth-child(3){white-space:nowrap;width:23mm}
.proof code{font-size:10.3pt;line-height:1.1;white-space:normal;overflow-wrap:anywhere}
.proof-formula{display:flex;align-items:center;min-height:4mm}
.proof-formula code{min-width:0}
.argument{margin:2mm 0 3mm 3mm;display:table;min-width:40mm;line-height:1.4}.arg-conclusion{border-top:.8pt solid var(--accent);margin-top:1mm;padding-top:1mm}
.syntax-tree{list-style:none;padding-left:0}.syntax-tree ul{list-style:none;border-left:.7pt solid #78898d;margin:0 0 0 2mm;padding-left:4mm}.syntax-tree li{position:relative;margin:1.2mm 0}.syntax-tree li:before{content:"";position:absolute;top:1.7mm;left:-4mm;width:3mm;border-top:.7pt solid #78898d}.syntax-tree>li:before{display:none}.syntax-tree code{font-size:10pt}
.rail{display:inline-block;flex:none;width:2mm;height:4mm;border-left:.7pt solid #58676c}
td:first-child{font-weight:400}
ul,ol{margin:1mm 0 2mm;padding-left:4.5mm}li{margin:.7mm 0}
a{color:var(--accent);text-decoration:none}
.xref{display:inline-block;min-width:1.4em;text-align:right;font-variant-numeric:tabular-nums;font-weight:700}
#source{width:92mm;margin:0 auto;background:white}
#measure{position:absolute;left:-10000px;width:91.5mm}
.card[id^="indice-p"] td:last-child{width:10mm;text-align:right}
.card[id^="indice"] td:last-child{width:10mm;text-align:right}
@page{size:A4;margin:0}
@media print{
 html{background:white}
 .toolbar{display:none!important}
 .page{margin:0;box-shadow:none;break-after:page}
 .page:last-child{break-after:auto}
 *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
 h2,.brand,.eyebrow,a{color:#172d32}
}
@media screen and (max-width:820px){.toolbar{position:static}.page{margin:12px 0}body{min-width:210mm}}
'''
markup='\n'.join(render_card(c) for c in cards)
doc=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Guía resuelta · Primer parcial · páginas 3–16</title><style>{css}</style></head><body>
<div class="toolbar"><div><b>Lógica · Guía resuelta del primer parcial</b><small>A4 · Escala 100 % · Desactivar encabezados y pies del navegador · Impresión a doble faz por borde largo</small></div><button type="button" onclick="window.print()">Imprimir</button></div>
<main id="source">{markup}</main>
</body></html>'''
doc=doc.replace('–','-').replace('—','-').replace('‑','-')
(TMP/'sin_paginar.html').write_text(doc)
(TMP/'manifest.json').write_text(json.dumps([{k:v for k,v in c.items() if k!='body'} for c in cards],ensure_ascii=False,indent=2))
print(json.dumps({'cards':len(cards),'words':sum(len(' '.join(c['body']).split()) for c in cards),'input':str(TMP/'sin_paginar.html')},ensure_ascii=False))
