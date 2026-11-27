"""Exporta el cuadernillo A4 y un HTML autónomo con fuentes embebidas."""
from pathlib import Path
import base64,json,os,re,asyncio,collections,unicodedata,sys
import markdown,fitz
from bs4 import BeautifulSoup
from formato_formulas import mathml,is_formula,tex_markup
from playwright.async_api import async_playwright
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
OUT=ROOT/'output/pdf'
from publicacion_archivos import FILES,FOCUS_FILES
FOCUS='--foco' in sys.argv
if FOCUS:FILES=FOCUS_FILES
NAME='preparacion_parcial_logica_18nov2026' if FOCUS else 'segundo_parcial_practicos_logica_2026'
TITLE='Lógica: práctica para el parcial' if FOCUS else 'Lógica: guía del segundo parcial de prácticos'
LAYOUT='maquetacion_foco.json' if FOCUS else 'maquetacion.json'
OUT.mkdir(exist_ok=True,parents=True)
# Embed the same pinned KaTeX renderer used by the platform, including its fonts.
KATEX=HERE/'.assets/katex'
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
sections=[];entries=[];maps={};method_ids={};math_count=0
for file in FILES:
 text=(HERE/file).read_text()
 text=re.sub(r'(?m)^([ \t]*)\$\$[ \t]*\n(.*?)\n[ \t]*\$\$',lambda m:m[1]+'<div class="formula-display">'+tex_markup(m[2].strip(),True)+'</div>',text,flags=re.S)
 text=re.sub(r'(?<!\$)\$(?!\$)([^\n$]+)\$(?!\$)',lambda m:tex_markup(m[1]),text)
 soup=BeautifulSoup(markdown.markdown(text,extensions=['tables','fenced_code','toc']),'html.parser')
 prefix=Path(file).stem
 for el in soup.find_all(id=True):
  old=el['id'];el['id']=prefix+'-'+old;maps[(file,old)]=el['id']
 levels=['h1','h2']+(['h3'] if file in ['oficial_modelos.md'] or file.startswith('tipicos_') else [])
 for h in soup.find_all(levels):
  title=h.get_text(' ',strip=True)
  entry={'file':file,'text':title,'id':h['id'],'level':int(h.name[1]),'toc':not(file.startswith('tipicos_') and h.name=='h3')};entries.append(entry)
  m=re.match(r'(M\d{2})\.',title)
  if file=='metodos.md' and m:method_ids['metodos-'+m[1].lower()]=h['id']
 for table in soup.find_all('table'):
  heads=[th.get_text().strip() for th in table.find_all('th')]
  if heads and heads[0]=='Línea':table['class']='proof'
  elif len(table.find_all('tr'))<=6:table['class']='small-table'
 for par in soup.find_all('p'):
  first=par.find('strong',recursive=False)
  if first and first.get_text().startswith('Método:'):par['class']='method-ref'
  elif first and first.get_text().startswith('Enunciado:'):par['class']='exercise-prompt'
  elif par.select_one('.referencia'):par['class']='source-ref'
  elif first and first.get_text().startswith(('Por qué funciona cada etapa','La regla E∃','Verificar la primera','Verificar la segunda','Modelo único','Modelo común','Modelo verdadero','Modelo falso','Primera fórmula','Segunda fórmula')):par['class']='exercise-prompt'
  elif first and first.get_text().startswith(('Qué comprobar','Por qué esta traducción','Control:','Un error')):par['class']='callout'
 typeset_trees(soup);math_count+=typeset(soup)
 sections.append((file,soup))
for file,soup in sections:
 for a in soup.find_all('a',href=True):
  href=a['href'];link,sep,frag=href.partition('#')
  if '://' in href or href.startswith('mailto:'):continue
  target=(HERE/link).resolve() if link else HERE/file
  if target.parent==HERE and target.name in FILES:
   dest=maps.get((target.name,frag)) if frag else next(e['id'] for e in entries if e['file']==target.name and e['level']==1)
   if not dest:raise ValueError(('Missing destination',file,href))
   a['href']='#'+dest
   if 'page-ref' in a.get('class',[]):
    a.append(' · p. @@'+dest+'@@')
   if dest in method_ids:
    a['class']='method-link';a.append(' · p. @@'+method_ids[dest]+'@@')
  else:a['href']=os.path.relpath(target,OUT)+(('#'+frag) if sep else '')
front_files=['formalizacion_cheatsheet.md','preparacion_parcial.md'] if FOCUS else ['formalizacion_cheatsheet.md','preparacion_parcial.md','cheatsheet.md']
cheat=''.join(f'<section class="doc cheat" data-source="{file}">{soup}</section>' for file,soup in sections if file in front_files)
body=''.join(f'<section class="doc" data-source="{file}">{soup}</section>' for file,soup in sections if file not in front_files)
css+='[data-source="cheatsheet.md"],[data-source="simulacros_practica.md"],[data-source="soluciones_simulacros.md"]{break-before:page;margin-top:0} #simulacros_practica-simulacro-b{break-before:page;display:block} [data-source="soluciones_simulacros.md"] h2#soluciones_simulacros-soluciones-del-simulacro-b{break-before:page}'
css+='[data-source="preparacion_parcial.md"] table.proof,[data-source="soluciones_simulacros.md"] table.proof{break-inside:avoid;page-break-inside:avoid}'
css+='[data-source="preparacion_parcial.md"]{break-before:page;margin-top:0} [data-source="formalizacion_cheatsheet.md"]{font-size:10.2pt} [data-source="formalizacion_cheatsheet.md"] table{font-size:9.3pt}'
if FOCUS:css+='.toc{break-before:auto;margin-top:20pt}'

def html(pages):
 parts=['<section class="toc"><h1>Índice de práctica y consulta</h1><div class="toc-list">']
 for e in entries:
  if e['file'] in front_files or not e.get('toc',True):continue
  kind='toc-section' if e['level']==1 else 'toc-item'
  parts.append('<div class="'+kind+'"><a href="#'+e['id']+'">'+e['text']+'</a><span class="toc-page">'+str(pages.get(e['id'],'000'))+'</span></div>')
 parts.append('</div></section>')
 toc=BeautifulSoup(''.join(parts),'html.parser');typeset(toc)
 rendered=re.sub(r'@@([^@]+)@@',lambda m:str(pages.get(m[1],'000')),body)
 return '<!doctype html><html lang="es"><meta charset="utf-8"><title>'+TITLE+'</title><style>'+css+'</style><body><h1 class="title-main">'+TITLE+'</h1>'+cheat+str(toc)+rendered+'<script>'+katex_js+'</script><script>document.querySelectorAll(".tex-math").forEach(e=>katex.render(e.dataset.tex,e,{displayMode:e.classList.contains("display"),throwOnError:true,strict:"ignore",output:"html"}));document.querySelectorAll(".katex-html").forEach(e=>e.removeAttribute("aria-hidden"));</script></body></html>'

norm=lambda s:re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('\u200b',''))
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path=os.environ.get('LOGICA_CHROMIUM_EXECUTABLE'))
  page=await browser.new_page(viewport={'width':1200,'height':1000})
  page_numbers={};errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  for iteration in range(6):
   (OUT/(NAME+'.html')).write_text(html(page_numbers))
   await page.goto((OUT/(NAME+'.html')).as_uri())
   await page.evaluate('document.fonts.ready')
   missing_math=await page.evaluate('[...document.querySelectorAll(".tex-math")].filter(e=>!e.querySelector(".katex")).map(e=>e.dataset.tex)')
   assert not errors,(errors[:3],missing_math[:3])
   assert not missing_math,missing_math[:10]
   await page.emulate_media(media='print')
   await page.pdf(path=str(OUT/(NAME+'.pdf')),format='A4',prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="font-size:8px;width:100%;margin:0 60px;display:flex;justify-content:space-between;color:#53616a"><span>Lógica · Segundo parcial de prácticos</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',outline=True,tagged=True)
   doc=fitz.open(OUT/(NAME+'.pdf'));toc=doc.get_toc()
   # Las apariciones repetidas se consumen en orden documental, sin sobrescribir títulos.
   queues=collections.defaultdict(collections.deque)
   for level,title,pn in toc:queues[norm(title)].append(pn)
   new={};missing=[]
   for e in entries:
    q=queues[norm(e['text'])]
    if q:new[e['id']]=q.popleft()
    else:missing.append(e['text'])
   assert not missing,('Unresolved PDF headings',missing)
   stats={'pages':len(doc),'outline_entries':len(toc),'iteration':iteration+1};doc.close();print(stats,flush=True)
   if new==page_numbers:break
   page_numbers=new
  else:raise AssertionError('Pagination did not converge')
  overflow=await page.evaluate('''()=>[...document.querySelectorAll('table,.syntax-tree,.formula-display,.tex-math')].filter(e=>e.scrollWidth>e.clientWidth+3).map(e=>({text:e.textContent.slice(0,180),width:e.clientWidth,scroll:e.scrollWidth}))''')
  stats['horizontal_overflow']=overflow
  stats['math_nodes']=await page.locator('.tex-math').count()
  stats['page_numbers']=page_numbers
  stats['method_pages']={k:page_numbers[v] for k,v in method_ids.items()}
  (HERE/LAYOUT).write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
  print(json.dumps({'math_nodes':stats['math_nodes'],'overflow':overflow[:20]},ensure_ascii=False),flush=True)
  await browser.close()
 print(OUT/(NAME+'.pdf'))
if __name__=='__main__':asyncio.run(main())
