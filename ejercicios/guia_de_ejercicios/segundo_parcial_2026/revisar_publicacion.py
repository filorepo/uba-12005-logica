"""Audita la edición autónoma; no navega ni modifica la aplicación compartida."""
from pathlib import Path
import re,json,hashlib,unicodedata,sys
import fitz,markdown
from bs4 import BeautifulSoup
from PIL import Image,ImageDraw
from verificar import tables
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
from publicacion_archivos import FILES,FOCUS_FILES
FOCUS='--foco' in sys.argv
if FOCUS:FILES=FOCUS_FILES
PDF=ROOT/'output/pdf'/('preparacion_parcial_logica_18nov2026.pdf' if FOCUS else 'segundo_parcial_practicos_logica_2026.pdf')
HTML=PDF.with_suffix('.html')
OUT=ROOT/'output/playwright'/('logica_preparacion_20261114' if FOCUS else 'logica_segundo_practico_2026')
OUT.mkdir(parents=True,exist_ok=True)
norm=lambda s:re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('\u200b',''))
# Regresiones de prosa: reglas y fórmulas no deben absorber palabras vecinas.
from tipografia import convert_text
for phrase,required in [
 ('Fx: filósofo y Lx: lee','filósofo y '),
 ('Cx: ciudad, Hy: persona y Vxy: visitó','ciudad, '),
 ('Aplicá E∀ a la premisa y E∧ al resultado.',' a la premisa y '),
 ('Al introducir ∃x','Al introducir '),
 ('Un ∃x encerrado','Un '),
 ('Vₘ(Rca)=1 y Vₘ(∃yRya)=1',' y ')]:
 plain=''.join(piece for piece in convert_text(phrase) if isinstance(piece,str))
 assert required in plain,(phrase,plain)
report={'source_checks':{},'broken_links':[],'pdf_missing_formulas':[],'pdf_out_of_bounds':[],'page_reference_errors':[]}
for name in FILES:
 text=(HERE/name).read_text()
 assert not [(ord(c),i) for i,c in enumerate(text) if ord(c)<32 and c!='\n'],name
 assert text.count('$$')%2==0,name
 for line in text.splitlines():assert line.count('$')%2==0,(name,line)
 report['source_checks'][name]={'sha256':hashlib.sha256(text.encode()).hexdigest(),'math_blocks':text.count('$$')//2,'headings':len(re.findall(r'^#{1,4} ',text,re.M))}
 link_text=re.sub(r'\$\$.*?\$\$', '',text,flags=re.S)
 link_text=re.sub(r'\$[^\n$]+\$', '',link_text)
 soup=BeautifulSoup(markdown.markdown(link_text,extensions=['tables','toc']),'html.parser')
 assert len(soup.find_all('h2'))==len(re.findall(r'^## ',text,re.M)),name
 for a in soup.find_all('a',href=True):
  href=a['href'];file,_,fragment=href.partition('#')
  if '://' in href:continue
  dest=(HERE/file).resolve() if file else HERE/name
  if not dest.exists():report['broken_links'].append([name,href])
  if fragment and dest.parent==HERE and dest.suffix=='.md':
   other=BeautifulSoup(markdown.markdown(dest.read_text(),extensions=['tables','toc']),'html.parser')
   if not other.find(id=fragment):report['broken_links'].append([name,href])
assert not report['broken_links'],report['broken_links']
assert len(re.findall(r'^\*\*Enunciado:\*\*',(HERE/'oficial_formalizacion.md').read_text(),re.M))==51
stats=json.loads((HERE/('maquetacion_foco.json' if FOCUS else 'maquetacion.json')).read_text())
assert not stats['horizontal_overflow'],stats['horizontal_overflow']
soup=BeautifulSoup(HTML.read_text(),'html.parser')
assert '@@' not in soup.get_text()
ids={e['id'] for e in soup.find_all(id=True)}
method_count=0
for a in soup.select('a[href^="#"]'):
 assert a['href'][1:] in ids,a
 if 'page-ref' in a.get('class',[]):
  assert int(re.search(r'p\. (\d+)',a.get_text())[1])==stats['page_numbers'][a['href'][1:]],a
 if 'method-link' in a.get('class',[]):
  method_count+=1
  assert int(re.search(r'p\. (\d+)',a.get_text())[1])==stats['method_pages'][a['href'][1:]],a
for item in soup.select('.toc-item,.toc-section'):
 a=item.find('a');pn=item.select_one('.toc-page')
 assert int(pn.get_text())==stats['page_numbers'][a['href'][1:]],item
report['method_references']=method_count
report['typical_index_page_references']=len(soup.select('a.page-ref'))
assert report['typical_index_page_references']==(0 if FOCUS else 188),report['typical_index_page_references']
report['html_math']=stats['math_nodes']
doc=fitz.open(PDF);pdftext=norm(''.join(pg.get_text() for pg in doc));count=0
for name in FILES:
 if name in ['oficial_modelos.md','aumentada_modelos.md','tipicos_evaluacion.md']:continue
 for _,rows in tables((HERE/name).read_text()):
  for n,formula,rule,opened in rows:
   count+=1
   if norm(formula) not in pdftext:report['pdf_missing_formulas'].append([name,n,formula])
assert not report['pdf_missing_formulas'],report['pdf_missing_formulas'][:10]
link_count=0;method_pdf_count=0;method_labels={}
for i,pg in enumerate(doc):
 words=pg.get_text('words')
 assert '\ufffd' not in pg.get_text(),('replacement glyph',i+1)
 assert '\x00' not in pg.get_text(),('missing glyph',i+1)
 for link in pg.get_links():
  dest=link.get('nameddest')
  if not dest:continue
  link_count+=1
  want=stats['page_numbers'].get(dest,stats['method_pages'].get(dest))
  if want is not None and link.get('page',-1)+1!=want:report['page_reference_errors'].append([i+1,dest,link.get('page'),want])
  if dest in stats['method_pages']:
   rect=link['from']
   label=' '.join(w[4] for w in words if rect.x0-.5 <= (w[0]+w[2])/2 <= rect.x1+.5 and rect.y0-.5 <= (w[1]+w[3])/2 <= rect.y1+.5)
   method_labels.setdefault((i+1,dest),[]).append(label)
 for block in pg.get_text('dict')['blocks']:
  for line in block.get('lines',[]):
   for span in line['spans']:
    x0,y0,x1,y1=span['bbox']
    if x0<37 or x1>pg.rect.width-37 or y0<27 or y1>pg.rect.height-7:report['pdf_out_of_bounds'].append([i+1,span['text'],span['bbox']])
assert not report['pdf_out_of_bounds'],report['pdf_out_of_bounds'][:5]
assert not report['page_reference_errors'],report['page_reference_errors'][:5]
for (pn,dest),labels in method_labels.items():
 numbers=re.findall(r'p\.\s*(\d+)', ' '.join(labels))
 assert numbers and all(int(n)==stats['method_pages'][dest] for n in numbers),(pn,dest,labels)
 method_pdf_count+=len(numbers)
assert method_pdf_count==method_count,(method_pdf_count,method_count)
report.update(pdf_pages=len(doc),pdf_sha256=hashlib.sha256(PDF.read_bytes()).hexdigest(),proof_formulas_found_in_pdf=count,pdf_internal_links=link_count,pdf_method_references=method_pdf_count)
for base in range(0,len(doc),20):
 canvas=Image.new('RGB',(1000,1440),'#ddd');draw=ImageDraw.Draw(canvas)
 for j,i in enumerate(range(base,min(base+20,len(doc)))):
  pix=doc[i].get_pixmap(matrix=fitz.Matrix(.4,.4));im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples);im.thumbnail((230,266));x=j%4*250+10;y=j//4*288+16;canvas.paste(im,(x,y));draw.text((x,y-12),str(i+1),fill='black')
 canvas.save(OUT/f'contacto-{base+1}.png')
for pn in (list(range(1,len(doc)+1)) if FOCUS else [1,5,12,24,29,30,33,34,35,39,43,46,50,71,99,106,113,115,125,131,133,len(doc)]):
 if pn<=len(doc):doc[pn-1].get_pixmap(matrix=fitz.Matrix(1.25,1.25)).save(OUT/f'pagina-{pn}.png')
report['limits']=['La semántica infinita y el significado del castellano se revisan editorialmente; no los certifica la enumeración finita.','Las variantes son ejercicios de práctica basados en las operaciones de la guía; no son predicciones verificadas del examen.','Esta auditoría no abre ni cambia el viewer compartido.']
(HERE/('qa_preparacion.json' if FOCUS else 'qa_publicacion.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['pdf_pages','proof_formulas_found_in_pdf','html_math','method_references','pdf_internal_links','pdf_sha256']},ensure_ascii=False))
