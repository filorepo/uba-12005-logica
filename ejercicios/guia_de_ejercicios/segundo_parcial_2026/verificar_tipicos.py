"""Comprueba cobertura, datos publicados, semántica finita y las pruebas de la clase."""
from pathlib import Path
import re,json,hashlib,itertools
from bs4 import BeautifulSoup
import markdown
from verificar import parse,ev,tables,validate
from formato_formulas import unicode_formula
H=Path(__file__).resolve().parent

def decode(I):return {k:set(tuple(x) if isinstance(x,list) else x for x in v) if isinstance(v,list) else v for k,v in I.items()}
def published_models(text):
 out=[]
 for tex in re.findall(r'\$\$\n(.*?)\n\$\$',text,re.S):
  if not re.search(r'\bD\s*&=',tex):continue
  tex=tex.replace(r'\begin{aligned}','').replace(r'\end{aligned}','')
  parts=re.split(r'\\\\(?:\[3pt\])?',tex);values={};key=None
  for part in parts:
   m=re.search(r'(D|I\(([^)]+)\))\s*&=\s*(.*)',part,re.S)
   if m:key='D' if m[1]=='D' else m[2];values[key]=m[3]
   elif key:values[key]+=' '+part.replace(r'\quad','').replace('&','')
  I={};D=[]
  for k,v in values.items():
   k=k.replace('a_{1}','a').replace('a_{2}','b').replace('a_{3}','c')
   if k=='D':D=list(map(int,re.findall(r'\d+',v)))
   elif k.islower():I[k]=int(v.strip())
   elif r'\langle' in v:I[k]=set(tuple(map(int,m)) for m in re.findall(r'\\langle\s*(\d+)\s*,\s*(\d+)\s*\\rangle',v))
   else:I[k]=set(map(int,re.findall(r'\d+',v)))
  assert D,(tex,values);out.append((D,I))
 return out

def run():
 manifest=json.loads((H/'tipicos_manifest.json').read_text());files={f.name:f.read_text() for f in H.glob('tipicos_*.md')};joined='\n'.join(files.values())
 for key,n in [('formalization',25),('evaluation_sets',25),('classification',25),('sets',25),('paired_models',50)]:assert manifest[key]==n
 for prefix,n in [('F',25),('EV',25),('CL',25),('CO',25),('CM',50)]:
  for i in range(1,n+1):
   code=f'{prefix}{i:02}';assert len(re.findall(r'^### (?:extra-\d+\) )?'+code+r' · ',joined,re.M))==1,code
 assert len(manifest['index'])==181
 for fn,n in [('tipicos_clasificacion.md',31),('tipicos_conjuntos.md',30)]:
  assert list(map(int,re.findall(r'^### extra-(\d+)\)',files[fn],re.M)))==list(range(1,n+1)),fn
 # Original source groups and all old extras occur exactly once in exported content.
 from publicacion_archivos import FILES
 published='\n'.join((H/f).read_text() for f in FILES)
 for code in ['M3'+x for x in 'abcdefghijkl']+['M4'+x for x in 'abc']:
  assert published.count('data-original="'+code+'"')==1,code
 assert '## Verdad en un modelo · Ejercicio 3 ' not in (H/'aumentada_modelos.md').read_text()
 assert '## Verdad en un modelo · Ejercicio 4 ' not in (H/'aumentada_modelos.md').read_text()
 # Every index entry has a real target heading in its delivered Markdown.
 for e in manifest['index']:
  soup=BeautifulSoup(markdown.markdown(files[e['file']],extensions=['tables','toc']),'html.parser')
  assert soup.find(id=e['id']),e
 checks=[]
 for row in manifest['checks']:
  code=re.match(r'(EV-base|EV\d+|CL\d+|CO\d+|CM\d+)',row['id'])[0]
  e=next(e for e in manifest['index'] if e['code']==code);text=files[e['file']]
  section=next(x for x in re.split(r'^### ',text,flags=re.M)[1:] if re.match(r'(?:extra-\d+\) )?'+code+r' · ',x))
  D=row['D'];I=decode(row['I']);assert any(d==D and v==I for d,v in published_models(section)),('Published model differs',row['id'])
  actual=ev(parse(row['formula']),D,I);assert actual==row['expected'],row['id']
  # Independently expand quantifiers by substituting assignments and use truth tables.
  def independent(a,g):
   op=a[0]
   if op=='atom':
    terms=[g[t] if t in g else I[t] for t in a[2]];return int((terms[0] if len(terms)==1 else tuple(terms)) in I[a[1]])
   if op=='¬':return 1-independent(a[1],g)
   if op in ['∀','∃']:
    result=[independent(a[2],dict(g,**{a[1]:d})) for d in D]
    return min(result) if op=='∀' else max(result)
   truth={'∧':(0,0,0,1),'∨':(0,1,1,1),'→':(1,1,0,1),'↔':(1,0,0,1)}
   return truth[op][2*independent(a[1],g)+independent(a[2],g)]
  assert independent(parse(row['formula']),{})==int(row['expected']),row['id']
  checks.append(row['id'])
 # Verify the three exact formulas and values transcribed from EJ1P.png.
 base=[c for c in manifest['checks'] if c['id'].startswith('EV-base')]
 assert [c['formula'] for c in base]==['¬∃x∀yRxy','∃x(Px→∀y¬Rxy)','∃xRxb']
 assert [c['expected'] for c in base]==[False,True,True]
 assert decode(base[0]['I'])==dict(a=1,b=2,c=3,P={2},R={(1,1),(1,2),(1,3),(3,2)})
 # Check actual result labels of the 50 paired constructions, not a separate answer list.
 for sec in re.split(r'^### ',files['tipicos_construccion.md'],flags=re.M)[1:]:
  assert re.findall(r'\*\*Resultado: (verdadera|falsa)\.\*\*',sec)==['verdadera','falsa'],sec.split('\n')[0]
 for sec in re.split(r'^### ',files['tipicos_evaluacion.md'],flags=re.M)[1:]:
  code=sec.split(' · ',1)[0];wanted=['verdadera' if r['expected'] else 'falsa' for r in manifest['checks'] if re.match(re.escape(code)+r'-\d+$',r['id'])]
  assert re.findall(r'\*\*Resultado: (verdadera|falsa)\.\*\*',sec)==wanted,code
 proofs=list(tables(files['tipicos_deduccion.md']));assert [len(p[1]) for p in proofs]==[7,8]
 for _,rows in proofs:validate(rows)
 # Both freshness failures discussed in the explanation are genuine counterexamples.
 D=[1,2];I=dict(A={1},B={1},a=2)
 assert ev(parse('∀x(Ax→Bx)'),D,I) and ev(parse('∃xAx'),D,I)
 assert not ev(parse('Ba'),D,I) and not ev(parse('∀xBx'),D,I)
 # Each translation is a well-formed argument; validity tested on all 1/2-object interpretations.
 from tipicos_datos import FORM
 from generar_tipicos import find_model
 for title,en,di,ps,c,decision in FORM:
  assert find_model(ps+[c],[True]*len(ps)+[False]) is None,title
 # Mathematical macros, delimiters and absence of accidental Markdown substitution links.
 for name,text in files.items():
  assert not re.search(r'[\x00-\x09\x0b-\x1f]',text),name
  assert not re.search(r'^\$\$[ \t]+[^\n \t]',text,re.M),('Block delimiter with trailing prose',name)
  assert not re.search(r'\[[a-z]/[a-z]\]\(',text),name
 report={'new_exercises':150,'index_entries':181,'semantic_checks':len(checks),'evaluations':78,'paired_models':50,'class_proofs':2,'class_proof_lines':15,'relocated_source_groups':['m3','m4'],'source_image_values':[False,True,True],'hashes':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in files.items()},'limits':'La búsqueda finita verifica modelos concretos y ejemplos; las clasificaciones universales y las traducciones requieren además revisión editorial.'}
 (H/'verificacion_tipicos.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ['hashes','limits']}))
if __name__=='__main__':run()
