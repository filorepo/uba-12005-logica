from pathlib import Path
import re,json,hashlib,sys,itertools,ast
import fitz
from PIL import Image,ImageDraw
from bs4 import BeautifulSoup
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3]
sys.path.insert(0,str(HERE.parent))
from verificar import tables,validate,parse,ev
from datos_semantica import E,C,K,O
from datos_formalizacion import F
from datos_deduccion import N
out=ROOT/'output/pdf';name='tercera_guia_ejercicios_parcial_logica_2026'
pdf=out/(name+'.pdf');doc=fitz.open(pdf);layout=json.loads((HERE/'maquetacion.json').read_text())
report={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(doc),'proofs':[],'semantic_certificates':[],'source_hashes':{},'limits':['La evaluación finita certifica los modelos concretos publicados; no demuestra validez o imposibilidad generales. Estas llevan justificación editorial.','La correspondencia castellano/fórmula requiere revisión editorial, no se certifica sólo con un parser.']}
for p in HERE.glob('*.md'):
 if p.name=='README.md':continue
 report['source_hashes'][p.name]=hashlib.sha256(p.read_bytes()).hexdigest()
 if p.name in ['deduccion.md','consulta_deduccion.md']:
  for title,rows in tables(p.read_text()):report['proofs'].append({'file':p.name,'title':title,'lines':validate(rows)})
# Verify literal formula/value rows actually printed in each semantic block.
def blocks(file,pattern):return re.split(pattern,(HERE/file).read_text(),flags=re.M)[1:]
def cert(label,s,forms,D,I,g=None):
 # Parse the model actually printed in the Markdown; data-file agreement alone is not enough.
 literal=lambda z:set() if z=='∅' else ast.literal_eval(z)
 match=re.search(r'\*\*Modelo:\*\* M=⟨D,I⟩; D=(.*?)\.',s)
 assert match,(label,'missing printed model')
 assert set(literal(match[1]))==set(D),(label,'domain')
 printed={}
 for k,v in re.findall(r'I\(([a-z])\)=(\d+)',s):printed[k]=int(v)
 for k,v in re.findall(r'\*\*Extensión ([A-Z]):\*\* I\([A-Z]\)=(.*?)\.\n',s):printed[k]=literal(v)
 assert printed==I,(label,'printed interpretation',printed,I)
 if g:
  pg={k:int(v) for k,v in re.findall(r'g\(([a-z])\)=(\d+)',re.search(r'\*\*Asignación dada:\*\* (.*?)\n',s)[1])}
  assert pg==g,(label,'assignment',pg,g)
 rows=re.findall(r'^\| (.*?) \| ([VF]) \([01]\) \|$',s,re.M)
 assert len(rows)==len(forms),(label,len(rows),len(forms))
 for (f,v),expected in zip(rows,forms):
  assert parse(f)==parse(expected),(label,f,expected)
  actual=ev(parse(f),D,I,g);assert actual==(v=='V'),(label,f,v,actual)
  report['semantic_certificates'].append({'case':label,'formula':f,'value':v})
for b,data in zip(blocks('evaluacion.md',r'^## EV\d+\. '),E):
 t,f,v,why,D,I,g=data;cert(t,b,[f],D,I,g)
for b,data in zip(blocks('construccion.md',r'^## CM\d+\. '),C):
 t,a,c,D,I,why=data
 if D:cert(t,b,[a,c],D,I)
for b,data in zip(blocks('clasificacion.md',r'^## CL\d+\. '),K):
 t,f,V,Ff,why=data
 b=b.split('\n## CO.')[0]
 for val,mm in [('verdadero',V),('falso',Ff)]:
  if mm:
   part=b.split('**Modelo '+val+':**')[1].split('**Modelo falso:**')[0]
   cert(t+' '+val,part,[f],*mm)
for b,data in zip(blocks('clasificacion.md',r'^## CO\d+\. '),O):
 t,forms,yes,no,why=data
 if yes:cert(t+' all',b.split('**Modelo donde todas son V:**')[1].split('**Modelo donde al menos')[0],forms,*yes)
 cert(t+' some F',b.split('**Modelo donde al menos una es F:**')[1],forms,*no)
# All formalizations have consistent arity and closed variables; equality item checked editorially.
def walk(a,bound=frozenset(),arity=None):
 if arity is None:arity={}
 if a[0]=='atom':
  assert a[1] not in arity or arity[a[1]]==len(a[2]);arity[a[1]]=len(a[2])
  assert not (set(a[2])&set('xyz')-bound),(a,bound)
 elif a[0] in ['∀','∃']:walk(a[2],bound|{a[1]},arity)
 elif a[0]!='⊥':
  for z in a[1:]:walk(z,bound,arity)
 return arity
for row in F[:-1]:
 ar={}
 for f in row[3]+[row[4]]:walk(parse(f),arity=ar)
# Independent semantic countercheck for impossible pairs, domains 1 and 2; explanatory proofs remain necessary.
def sig(a,d=None):
 d={} if d is None else d
 if a[0]=='atom':d[a[1]]=len(a[2])
 elif a[0] in ['∀','∃']:sig(a[2],d)
 elif a[0]!='⊥':
  for x in a[1:]:sig(x,d)
 return d
for title,A,B,D,I,why in C:
 if D:continue
 aa,bb=parse(A),parse(B);s=sig(aa);sig(bb,s)
 for size in [1,2]:
  ds=list(range(1,size+1));choices=[]
  for pred,arity in s.items():
   seq=ds if arity==1 else list(itertools.product(ds,repeat=arity))
   choices.append((pred,[{z for j,z in enumerate(seq) if bits>>j&1} for bits in range(1<<len(seq))]))
  for vals in itertools.product(*[v for _,v in choices]):
   ii={k:v for (k,_),v in zip(choices,vals)};ii['a']=1
   assert not (ev(aa,ds,ii) and not ev(bb,ds,ii)),title
assert not layout['horizontal_overflow']
html=BeautifulSoup((out/(name+'.html')).read_text(),'html.parser');ids=[e['id'] for e in html.find_all(id=True)];assert len(ids)==len(set(ids))
for a in html.find_all('a',href=True):assert a['href'][1:] in ids,a
# Physical text bounds, missing glyphs, navigation destinations, and pages with very little content.
errors=[];sparse=[]
for i,page in enumerate(doc):
 txt=page.get_text();assert '\x00' not in txt and '\ufffd' not in txt,(i+1,'glyph')
 if len(txt)<350:sparse.append({'page':i+1,'chars':len(txt)})
 for block in page.get_text('dict')['blocks']:
  for line in block.get('lines',[]):
   for span in line['spans']:
    x0,y0,x1,y1=span['bbox']
    if x0<20 or x1>page.rect.width-20 or y0<10 or y1>page.rect.height-10:errors.append((i+1,span['text'],span['bbox']))
assert not errors,errors[:10]
# TOC links must resolve to actual page numbers printed in the index.
for ent in layout['entries']:
 assert 1<=layout['page_numbers'][ent['id']]<=len(doc)
# TOC PDF destinations: every link should reach its heading's mapped page.
toc_links=[]
for pg in doc:
 for link in pg.get_links():
  if link.get('nameddest'):toc_links.append(link)
assert {l['nameddest'] for l in toc_links}=={a['href'][1:] for a in html.find_all('a',href=True)}
for link in toc_links:
 assert link['page']+1==layout['page_numbers'][link['nameddest']],link
report['layout']={'horizontal_overflow' :0,'text_outside_page':0,'missing_glyphs':0,'sparse_pages':sparse,'math_nodes':layout['math_nodes'],'internal_links':len(html.find_all('a',href=True))}
render=ROOT/'tmp/pdfs/tercera_guia';render.mkdir(parents=True,exist_ok=True)
for i,p in enumerate(doc):p.get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(render/f'pagina_{i+1:03}.png')
for start in range(0,len(doc),16):
 canvas=Image.new('RGB',(1400,2080),'#d8d8d8');draw=ImageDraw.Draw(canvas)
 for j in range(16):
  i=start+j
  if i>=len(doc):break
  im=Image.open(render/f'pagina_{i+1:03}.png');im.thumbnail((340,480))
  x=(j%4)*350+5;y=(j//4)*520+25;canvas.paste(im,(x,y));draw.text((x,y-18),f'PÁGINA {i+1}',fill='black')
 canvas.save(render/f'contacto_{start+1:03}.png')
report['summary']={'cases':115,'proof_tables':len(report['proofs']),'proof_lines':sum(p['lines'] for p in report['proofs']),'semantic_formula_checks':len(report['semantic_certificates']),'formalizations_syntax_checked':27,'identity_formalization_editorial':1}
(HERE/'qa.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'summary':report['summary'],'layout':report['layout'],'render':str(render)},ensure_ascii=False))
