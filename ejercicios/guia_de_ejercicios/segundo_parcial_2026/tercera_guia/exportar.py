"""Exporta el cuadernillo A4 y un HTML autónomo con fuentes embebidas."""
from pathlib import Path
import base64,json,os,re,asyncio,collections,unicodedata,sys
import markdown,fitz
from bs4 import BeautifulSoup, NavigableString
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from formato_formulas import mathml,is_formula,tex_markup
from playwright.async_api import async_playwright
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
OUT=ROOT/'output/pdf'
FILES=['inicio.md','consulta_formalizacion.md','consulta_semantica.md','consulta_deduccion.md','formalizacion.md','evaluacion.md','construccion.md','clasificacion.md','deduccion.md']
NAME='tercera_guia_ejercicios_parcial_logica_2026'
TITLE='Lógica: guía de ejercicios para el parcial'
LAYOUT='maquetacion.json'
OUT.mkdir(exist_ok=True,parents=True)
# Embed the same pinned KaTeX renderer used by the platform, including its fonts.
KATEX=HERE.parent/'.assets/katex'
katex_js=(KATEX/'katex.min.js').read_text()
katex_css=(KATEX/'katex.min.css').read_text()
def embed_font(match):
 block=match.group(0)
 w=re.search(r'url\((fonts/[^)]+\.woff2)\)',block)
 if not w:return block
 data=base64.b64encode((KATEX/w[1]).read_bytes()).decode()
 return 'src:url(data:font/woff2;base64,'+data+') format("woff2");'
katex_css=re.sub(r'src:[^;]+;',embed_font,katex_css)
fonts=[]
for family,path,weight in [('Texto','STIXTwoText.ttf','normal'),('Simbolos','STIXTwoMath.otf','normal')]:
 b=Path('/System/Library/Fonts/Supplemental')/path
 fonts.append('@font-face{font-family:'+family+';src:url(data:font/ttf;base64,'+base64.b64encode(b.read_bytes()).decode()+');font-weight:'+weight+';}')
css=katex_css+''.join(fonts)+'''
@page{size:A4;margin:15mm 16mm 17mm 16mm;}
*{box-sizing:border-box}html{background:#fff;color:#242424}body{font-family:Texto,Simbolos,serif;font-size:10.6pt;line-height:1.36;margin:0}
h1,h2,h3,h4{font-family:Arial,Simbolos,sans-serif;line-height:1.18;break-after:avoid;page-break-after:avoid;color:#303030}
h1{font-size:20pt;margin:0 0 12pt}h2{font-size:13.6pt;margin:19pt 0 7pt;border-bottom:1px solid #c8c8c8;padding:7pt 8pt;background:#eeeeee}
h3{font-size:11.4pt;margin:13pt 0 5pt}h4{font-size:10.8pt;margin:10pt 0 4pt}
p{margin:0 0 7pt;orphans:3;widows:3}ul,ol{margin:5pt 0 9pt;padding-left:20pt}li{margin-bottom:4pt}li p{margin:0}
a{color:#373737;text-decoration:none}strong{font-weight:bold}table{border-collapse:collapse;width:100%;font-size:9.6pt;line-height:1.2;margin:8pt 0 11pt;break-inside:auto}thead{display:table-header-group}tr{break-inside:avoid}th,td{border:0.5pt solid #c9c9c9;padding:4pt 5pt;vertical-align:top;overflow-wrap:break-word}th{background:#e8e8e8;font-weight:bold;text-align:left}tr:nth-child(even) td{background:#f8f8f8}
table.proof th:nth-child(1),table.proof td:nth-child(1){width:7%;text-align:center}table.proof th:nth-child(2),table.proof td:nth-child(2){width:49%;font-family:Texto,Simbolos,serif;font-size:10.4pt}table.proof th:nth-child(3),table.proof td:nth-child(3){width:28%}table.proof th:nth-child(4),table.proof td:nth-child(4){width:16%;text-align:center}
pre{font-family:Menlo,Simbolos,monospace;font-size:8.5pt;line-height:1.3;white-space:pre-wrap;background:#f1f4f4;padding:9pt;break-inside:avoid}code{font-family:Menlo,Simbolos,monospace}img{max-width:100%}.ocr-md img{display:none}.proofcard,.modelcard{break-inside:auto}.proofcard{font-size:10.2pt}.proofcard th,.proofcard td{padding:3pt 5pt}.proofcard table.proof td:nth-child(2){font-size:10pt}.doc{break-before:auto;margin-top:20pt}.toc{break-before:auto;break-after:auto;margin-bottom:18pt}.toc-list{columns:2;column-gap:18pt}.toc-item{display:flex;gap:6pt;justify-content:space-between;break-inside:avoid;padding:3pt 0;font-size:9.1pt;border-bottom:.3pt dotted #bdc8ca}.toc-page{min-width:20pt;text-align:right;font-variant-numeric:tabular-nums}.toc-section{column-span:all;font: bold 11pt Arial;margin:10pt 0 4pt;color:#303030}.legend{font:10pt Arial;color:#4b646b;margin-bottom:12pt}.doc-label{font:9pt Arial;letter-spacing:1pt;text-transform:uppercase;color:#59717b;margin-bottom:6pt}
math{font-family:Simbolos,serif;font-size:1.12em;font-weight:normal;color:#101820}math[display="block"]{margin:8pt 0 10pt;text-align:left;font-size:13pt}.formula-display{break-inside:avoid;margin:9pt 0 11pt;padding:5pt 9pt;border-left:2pt solid #81969c;background:#f6f8f8}.formula-cell{line-height:1.6;padding:6pt 7pt}.referencia{font:8.5pt Arial;color:#657078}table.proof td:nth-child(2){font-size:11pt;line-height:1.7}table.proof th:nth-child(3),table.proof td:nth-child(3){width:26%}table.proof th:nth-child(4),table.proof td:nth-child(4){width:12%}table.proof th:nth-child(2),table.proof td:nth-child(2){width:55%}li{break-inside:avoid}thead{break-after:avoid}
blockquote{margin:10pt 0;padding:9pt 12pt;background:#f0f0f0;border-left:3pt solid #777;break-inside:avoid}blockquote p:last-child{margin-bottom:0}.callout{padding:8pt 10pt;background:#f4f4f4;border-left:2pt solid #aaa;margin:9pt 0;break-inside:avoid}.callout strong:first-child{color:#202020}.katex{font-size:1.08em}.katex-display{margin:2pt 0;text-align:left}.katex-display>.katex{text-align:left;white-space:normal}.formula-display{padding:8pt 10pt;margin:8pt 0 11pt;background:#f6f6f6;border:0;border-left:2pt solid #888;break-inside:avoid}.formula-display .katex{font-size:1.14em}.formula-cell .katex{font-size:1.08em}.katex .base{white-space:nowrap}.tex-math.display{display:block}.title-main{margin-bottom:14pt;font-size:22pt}.toc h1{font-size:17pt}.referencia{font-size:8.4pt;color:#666}.doc h1{padding-top:12pt;border-top:2pt solid #555}.data-box{background:#f4f4f4}
.small-table{break-inside:avoid}
@media screen{body{max-width:210mm;padding:18mm;margin:auto;box-shadow:0 0 10px #ddd}.doc{margin-top:35px}.toc{margin-top:25px}}
'''

# Una sola familia matemática en texto, encabezados, tablas, modelos y árboles.
css += """
body{font-size:10.7pt;line-height:1.4;color:#252525}
.katex{font-size:1.04em}.katex-display>.katex{white-space:nowrap}
.tex-math:not(.display){display:inline-block;vertical-align:baseline;max-width:100%}
h1 .katex,h2 .katex,h3 .katex{font-size:1em}
table.proof td:nth-child(2){font-size:10.5pt;line-height:1.35}
.method-ref{font:9.4pt Arial,sans-serif;background:#edf1f3;border-left:2pt solid #526879;padding:7pt 9pt;break-inside:avoid;margin:8pt 0}
.math-punct{display:inline-block;white-space:nowrap}
.method-ref,.source-ref,.exercise-prompt{break-after:avoid;page-break-after:avoid}
.method-link{color:#23485d;font-weight:bold}
.syntax-tree{font-size:9pt;background:#f3f4f4;padding:9pt;margin:9pt 0;break-inside:avoid}
.tree-row{display:flex;align-items:baseline;line-height:1.4;white-space:nowrap}
.tree-branch{font-family:Menlo,monospace;white-space:pre;font-size:8pt;flex-shrink:0}
.tree-content{white-space:pre}.tree-content .katex{font-size:1.04em}
.doc{margin-top:0;break-before:page}.doc h1{padding-top:0;border-top:0}
.toc-section{display:flex;justify-content:space-between;gap:12pt;font-size:10.5pt}
.toc-item .katex{font-size:1em}.toc-section a{font-weight:bold}
.formula-display{overflow:visible}.formula-display .katex{font-size:1.11em}
.toc{break-after:page}.title-main{font-size:24pt}.edition{font:10pt Arial;color:#58636a;margin-bottom:18pt}
"""
from tipografia import typeset,typeset_trees
css += """
[data-source="tipicos_indice.md"]{margin-top:22pt}
[data-source="tipicos_indice.md"] table{font-size:9pt}
[data-source="tipicos_indice.md"] td:first-child{width:24%;white-space:nowrap}
[data-source="tipicos_indice.md"] .katex{font-size:1em}
.doc{break-before:auto;margin-top:20pt}.cheat{margin-top:0}.cheat h1{font-size:16pt}.toc{break-before:page;break-after:page;margin-top:0}
.toc-item{font-size:8.4pt;padding:2.1pt 0}.toc-section{font-size:10pt;margin-top:8pt}
h2{font-size:12.6pt;margin-top:16pt}.title-main{font-size:22pt;margin-bottom:15pt}
"""

css+="""
body{font-size:10.7pt;line-height:1.35}
.doc{break-before:page;margin-top:0}.doc h1{font-size:20pt;padding-top:0;border-top:0}
h2{font-size:12.5pt;margin-top:15pt;padding:6pt 8pt}
table.proof{break-inside:avoid}table.proof td:nth-child(2){font-size:10.5pt;line-height:1.25}
.toc{break-before:page;break-after:page}.toc-list{columns:2}
.toc-item{font-size:8.8pt;padding:1.8pt 0}.toc-section{font-size:11pt;column-span:all}
.intro h1{font-size:24pt}.casehead{break-after:avoid}
[data-source="consulta_formalizacion.md"]{font-size:10.2pt}
[data-source="consulta_formalizacion.md"] table{font-size:9.4pt}
"""
css+="""
p{break-inside:avoid;page-break-inside:avoid}.case{break-inside:avoid;page-break-inside:avoid}
.case h2{margin-top:12pt}.case p{margin-bottom:5pt}
.case table{margin-top:6pt;margin-bottom:7pt}.case td,.case th{padding:3pt 5pt}
.doc{break-before:auto;margin-top:18pt}.intro{margin-top:0}
[data-source="consulta_formalizacion.md"],[data-source="formalizacion.md"],[data-source="deduccion.md"]{break-before:page;margin-top:0}
[data-source="inicio.md"]{font-size:10.3pt}
"""
css+='''[data-source="consulta_deduccion.md"] p{margin-bottom:5pt}[data-source="consulta_deduccion.md"] table{margin-top:6pt;margin-bottom:7pt}[data-source="consulta_deduccion.md"] th,[data-source="consulta_deduccion.md"] td{padding:3pt 5pt}[data-source="consulta_deduccion.md"] h2{margin-top:12pt}'''
css+='code.case-code{font:inherit;background:none;padding:0}'
def protect_codes(soup):
 for node in list(soup.find_all(string=True)):
  if any(p.name in ('script','style','code') or 'tex-math' in p.get('class',[]) for p in node.parents):continue
  raw=str(node);matches=list(re.finditer(r'(?<![A-Za-z0-9])(?:F|EV|CM|CL|CO|DN)\d{2}(?![A-Za-z0-9])',raw))
  if not matches:continue
  end=0
  for m in matches:
   node.insert_before(NavigableString(raw[end:m.start()]));label=soup.new_tag('code',attrs={'class':'case-code'});label.string=m[0];node.insert_before(label);end=m.end()
  node.insert_before(NavigableString(raw[end:]));node.extract()
sections=[];entries=[];math_count=0
for file in FILES:
 text=(HERE/file).read_text()
 text=re.sub(r'(?m)^([ \t]*)\$\$[ \t]*\n(.*?)\n[ \t]*\$\$',lambda m:m[1]+'<div class="formula-display">'+tex_markup(m[2].strip(),True)+'</div>',text,flags=re.S)
 text=re.sub(r'(?<!\$)\$(?!\$)([^\n$]+)\$(?!\$)',lambda m:tex_markup(m[1]),text)
 soup=BeautifulSoup(markdown.markdown(text,extensions=['tables','fenced_code','toc']),'html.parser')
 for h in soup.find_all(id=True):h['id']=Path(file).stem+'-'+h['id']
 for h in soup.find_all(['h1','h2']):entries.append({'file':file,'text':h.get_text(' ',strip=True),'id':h['id'],'level':int(h.name[1])})
 for tb in soup.find_all('table'):
  heads=[th.get_text().strip() for th in tb.find_all('th')]
  if heads and heads[0]=='Línea':
   tb['class']='proof'
   for row in tb.find_all('tr')[1:]:
    cells=row.find_all('td')
    if len(cells)==4:
     depth=len(re.findall(r'\d+',cells[3].get_text()))
     if depth:cells[1]['style']='border-left:'+str(1+depth)+'pt solid #777;padding-left:'+str(6+depth*7)+'pt'
  elif len(tb.find_all('tr'))<7:tb['class']='small-table'
 for pp in soup.find_all('p'):
  st=pp.find('strong',recursive=False)
  if st and st.get_text().startswith(('Control','Para adaptar','Resultado: no existe')):pp['class']='callout'
  if st and st.get_text().startswith(('Enunciado','Consigna','Modelo verdadero','Modelo falso','Modelo donde','Modelo completo')):pp['class']='exercise-prompt'
 if file in ['formalizacion.md','evaluacion.md','construccion.md','clasificacion.md','deduccion.md']:
  for heading in list(soup.find_all('h2')):
   if not re.match(r'(F|EV|CM|CL|CO|DN)\d+\.',heading.get_text()):continue
   wrapper=soup.new_tag('div',attrs={'class':'case'})
   heading.insert_before(wrapper);node=heading
   while node is not None:
    nxt=node.next_sibling
    if node is not heading and getattr(node,'name',None) in ['h1','h2']:break
    wrapper.append(node.extract());node=nxt
 if file in ['evaluacion.md','construccion.md','clasificacion.md']:
  first_case=soup.find('div',class_='case')
  if first_case:
   intro=soup.new_tag('div',attrs={'class':'case'})
   soup.insert(0,intro)
   for node in list(soup.contents):
    if node is intro:continue
    intro.append(node.extract())
    if node is first_case:break
 protect_codes(soup);math_count+=typeset(soup)
 sections.append((file,soup))
for file,soup in sections:
 for a in soup.find_all('a',href=True):
  if not a['href'].startswith('#'):raise AssertionError(('External dependency in print',file,a['href']))

def html(pages):
 nav=['<section class="toc"><h1>Índice de consulta por caso</h1><div class="toc-list">']
 for ent in entries:
  if ent['file']=='inicio.md':continue
  kind='toc-section' if ent['level']==1 else 'toc-item'
  nav.append('<div class="'+kind+'"><a href="#'+ent['id']+'">'+ent['text']+'</a><span class="toc-page">'+str(pages.get(ent['id'],'000'))+'</span></div>')
 nav.append('</div></section>')
 toc=BeautifulSoup(''.join(nav),'html.parser');protect_codes(toc);typeset(toc)
 body=''
 for file,soup in sections:
  body+='<section class="doc '+('intro' if file=='inicio.md' else '')+'" data-source="'+file+'">'+str(soup)+'</section>'
  if file=='inicio.md':body+=str(toc)
 return '<!doctype html><html lang="es"><meta charset="utf-8"><title>'+TITLE+'</title><style>'+css+'</style><body>'+body+'<script>'+katex_js+'</script><script>document.querySelectorAll(".tex-math").forEach(e=>katex.render(e.dataset.tex,e,{displayMode:e.classList.contains("display"),throwOnError:true,strict:"ignore",output:"html"}));document.querySelectorAll(".katex-html").forEach(e=>e.removeAttribute("aria-hidden"));</script></body></html>'

norm=lambda s:re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('\u200b',''))
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path=os.environ.get('LOGICA_CHROMIUM_EXECUTABLE'))
  page=await browser.new_page(viewport={'width':1200,'height':1000})
  pages={};errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  for iteration in range(6):
   target=OUT/(NAME+'.html');target.write_text(html(pages))
   await page.goto(target.as_uri());await page.evaluate('document.fonts.ready')
   await page.emulate_media(media='print')
   assert not errors,errors
   assert await page.locator('.tex-math:not(:has(.katex))').count()==0
   await page.pdf(path=str(OUT/(NAME+'.pdf')),format='A4',prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8px;width:100%;margin:0 60px;display:flex;justify-content:space-between;color:#444"><span>Lógica · Tercera guía · Consulta y ejercicios</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',outline=True,tagged=True)
   doc=fitz.open(OUT/(NAME+'.pdf'));toc=doc.get_toc();queues=collections.defaultdict(collections.deque)
   for level,title,pn in toc:queues[norm(title)].append(pn)
   new={}
   for ent in entries:
    q=queues[norm(ent['text'])];assert q,ent['text'];new[ent['id']]=q.popleft()
   stats={'pages':len(doc),'outline_entries':len(toc),'iteration':iteration+1};doc.close();print(stats,flush=True)
   if new==pages:break
   pages=new
  else:raise AssertionError('Pagination did not converge')
  overflow=await page.evaluate("()=>[...document.querySelectorAll('table,.formula-display,.tex-math')].filter(e=>e.scrollWidth>e.clientWidth+3).map(e=>({text:e.textContent.slice(0,120),width:e.clientWidth,scroll:e.scrollWidth}))")
  stats.update({'horizontal_overflow':overflow,'math_nodes':await page.locator('.tex-math').count(),'page_numbers':pages,'entries':entries})
  (HERE/LAYOUT).write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
  print(json.dumps({'overflow':overflow,'math_nodes':stats['math_nodes']},ensure_ascii=False),flush=True)
  await browser.close()
 print(OUT/(NAME+'.pdf'))
if __name__=='__main__':asyncio.run(main())
