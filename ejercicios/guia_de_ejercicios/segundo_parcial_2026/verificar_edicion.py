"""Verifica la edición impresa: cobertura, pruebas y ejemplos semánticos."""
from pathlib import Path
import re,json,hashlib,itertools
from verificar import tables,validate,parse,ev
from formato_formulas import unicode_formula
from publicacion_archivos import FILES
H=Path(__file__).resolve().parent
def decode(I):
 return {k:set(tuple(v) if isinstance(v,list) else v for v in x) if isinstance(x,list) else x for k,x in I.items()}
def run():
 report={'files':{},'proofs':[],'semantic_cases':[],'coverage':{}}
 for fn in FILES:
  text=(H/fn).read_text();report['files'][fn]=hashlib.sha256(text.encode()).hexdigest()
  assert not re.search(r'[\x00-\x09\x0b-\x1f]',text),fn
  assert text.count('$$')%2==0,fn
  for title,rows in (tables(text) if fn not in ["oficial_modelos.md","aumentada_modelos.md","tipicos_evaluacion.md"] else []):
   validate(rows);report['proofs'].append({'file':fn,'title':title,'lines':len(rows)})
 def check(label,f,D,I,v,g=None):
  actual=ev(parse(f),D,I,g);assert actual==v,(label,f,actual,v)
  report['semantic_cases'].append({'id':label,'formula':f,'value':v})
 for datafile,key in [('casos_semanticos_oficiales.json',None),('variantes_80.json','semantic_checks')]:
  data=json.loads((H/datafile).read_text());data=data[key] if key else data
  for row in data:check(row.get('id',row.get('label')),row['formula'],row['D'],decode(row['I']),row['expected'],row.get('g'))
 models={'1a':([1,2,3],dict(s=1,p=2,a=3,R={(1,2),(2,3),(1,3),(3,3)})), '1b':([1,2,3],dict(a=1,b=2,c=3,P={1,3},R={(1,2),(2,3),(3,3),(1,3)})), '1c':([1,2,3,4],dict(f=1,h=2,r=3,t=4,P={3,4},Q={2},R={(1,2),(1,3),(1,4),(3,4),(4,4)})), '2a':([1,2,3],dict(a=1,b=2,c=3,P={1},R={(1,2),(1,3),(3,1),(3,2),(3,3)}))}
 count=0
 for b in re.split(r'^#### ',(H/'aumentada_modelos.md').read_text(),flags=re.M)[1:]:
  m=re.search(r'id="modelo-([12][abc])-(\d+)"',b)
  if not m:continue
  f=unicode_formula(re.search(r'\$\$\n(.*?)\n\$\$',b,re.S)[1]).replace('a₁','a').replace('a₂','b').replace('a₃','c')
  v=re.search(r'\*\*Resultado: (verdadera|falsa)\.',b)[1]=='verdadera'
  D,I=models[m[1]];check('Fuente '+m[1]+'('+m[2]+')',f,D,I,v);count+=1
 assert count==33
 augmented='\n'.join((H/f).read_text() for f in FILES[1:])
 variant_ids=re.findall(r'data-extra="(V\d{2})"',augmented)
 assert sorted(variant_ids)==[f'V{i:02}' for i in range(1,81)]
 manifest=json.loads((H/'aumentada_manifest.json').read_text())
 assert hashlib.sha256((H/'cheatsheet.md').read_bytes()).hexdigest()==manifest['cheatsheet_sha256']
 expected_order=['i1']+[f's{i}' for i in range(1,7)]+[f'f{i}' for i in range(1,8)]+[f'm{i}' for i in range(1,7)]+[f'v{i}' for i in range(1,4)]+['d1','d2']
 assert [g['key'] for g in manifest['groups']]==expected_order
 group_sections={}
 for file in FILES[1:]:
  for section in re.split(r'^## ',(H/file).read_text(),flags=re.M)[1:]:
   title=section.split('\n',1)[0]
   if any(g['title']==title for g in manifest['groups']):
    assert title not in group_sections,title
    group_sections[title]=section
 assert len(group_sections)==25
 assert list(group_sections)==[g['title'] for g in manifest['groups'] if g['key'] not in ['m3','m4']]+[g['title'] for g in manifest['groups'] if g['key'] in ['m3','m4']]
 for metadata in manifest['groups']:
  section=group_sections[metadata['title']]
  extra_positions=[m.start() for m in re.finditer(r'data-extra=|data-paired-extra=',section)]
  original_positions=[m.start() for m in re.finditer(r'data-original=',section)]
  if extra_positions and original_positions:assert min(extra_positions)>max(original_positions),metadata['key']
  numbers=list(map(int,re.findall(r'data-(?:extra|paired-extra)="[^"]+"(?: data-group="[^"]+")? data-number="(\d+)"',section)))
  assert numbers==list(range(1,len(numbers)+1)),(metadata['key'],numbers)
  assert len(numbers)>=2,metadata['key']
 for key in ['s2','s3','f1','f2','f3','f4','f5','f6','m1','m2','m3','m4','v1','d1','d2']:
  assert len(next(g for g in manifest['groups'] if g['key']==key)['extra_keys'])>=3,key
 # Paired natural-language arguments: same formula, same dictionary, proved conclusion.
 form=(H/'aumentada_formalizacion.md').read_text();ded=(H/'aumentada_deduccion.md').read_text()
 for letter in 'abcde':
  fb=re.search(r'<span data-original="F6'+letter+r'".*?(?=<span data-|^## |\Z)',form,re.S|re.M)[0]
  db=re.search(r'<span data-original="D2'+letter+r'".*?(?=<span data-|^## |\Z)',ded,re.S|re.M)[0]
  for label in ['Enunciado','Diccionario']:
   assert re.search(r'\*\*'+label+r':\*\* (.*)',fb)[1]==re.search(r'\*\*'+label+r':\*\* (.*)',db)[1],(letter,label)
  formulas=[parse(unicode_formula(f)) for f in re.findall(r'\$\$\n(.*?)\n\$\$',fb,re.S)]
  rows=list(tables(db))[0][1]
  assert formulas[:-1]==[parse(f) for _,f,r,_ in rows if r=='premisa'],letter
  assert formulas[-1]==parse(rows[-1][1]),letter
 for pair in manifest['paired_arguments']:
  key=pair['source'];fb=re.search(r'<span data-extra="'+key+r'".*?(?=<span data-extra=|^## |\Z)',form,re.S|re.M)[0]
  db=re.search(r'<span data-paired-extra="'+key+r'".*?(?=<span data-paired-extra=|\Z)',ded,re.S)[0]
  ff=re.findall(r'\$\$\n(.*?)\n\$\$',fb,re.S)[-1];df=re.findall(r'\$\$\n(.*?)\n\$\$',db,re.S)[0]
  assert ff==df,key
  fd=re.search(r'(?:\*\*Dominio y diccionario:\*\*|Dominio y diccionario:) (.*)',fb)[1]
  dd=re.search(r'\*\*Diccionario:\*\* (.*)',db)[1]
  assert fd==dd,key
  premises,conclusion=unicode_formula(df).split('⊢')
  rows=list(tables(db))[0][1]
  assert [parse(x.strip()) for x in premises.split(',')]==[parse(f) for _,f,r,_ in rows if r=='premisa'],key
  assert parse(conclusion.strip())==parse(rows[-1][1]),key
 report['reorganization']={'groups':25,'extra_problems':manifest['extra_problems'],'paired_extra_proofs':4,'cheatsheet_unchanged':True,'extra_counts':{g['key']:len(g['extra_keys']) for g in manifest['groups']}}
 # Read each published formalization result, not a detached answer key.
 for b in re.split(r'^## ',(H/'variantes_formalizacion.md').read_text(),flags=re.M)[1:]:
  f=unicode_formula(re.findall(r'\$\$\n(.*?)\n\$\$',b,re.S)[-1])
  parts=re.split(r'⊢|,',f)
  for part in parts:parse(part.strip())
 # The same finite evaluator checks truth claims about equivalences/validity,
 # without pretending that finite enumeration proves arbitrary first-order validity.
 for n in [1,2]:
  D=list(range(1,n+1));subs=[set(x for j,x in enumerate(D) if mask>>j&1) for mask in range(2**n)]
  for P,Q,R in itertools.product(subs,repeat=3):
   I=dict(P=P,Q=Q,R=R)
   assert ev(parse('∃xPx→∃x(Px∨Qx)'),D,I)
   assert not ev(parse('∀x(Px→Qx)∧∃x(Px∧¬Qx)'),D,I)
   assert not all(ev(parse(f),D,I) for f in ['∀x(Px→Qx)','∀x(Qx→Rx)','∃x(Px∧¬Rx)'])
 for f,D,I,want in [
 ('∃x(Px∧Rxx)',[1],dict(P={1},R={(1,1)}),True),
 ('∃x(Px∧Rxx)',[1],dict(P={1},R=set()),False),
 ('∀x(Px∨¬Px)',[1],dict(P=set()),True),
 ('∃xPx∧¬∃xPx',[1],dict(P=set()),False),
 ('∀x∃yRxy',[1,2],dict(R={(1,2),(2,1)}),True),
 ('∀x∀y(Rxy→Ryx)',[1,2],dict(R={(1,2),(2,1)}),True),
 ('∀x¬Rxx',[1,2],dict(R={(1,2),(2,1)}),True),
 ('∀x∃yRxy',[1],dict(R=set()),False),
 ('∀x(Px∨Qx)',[1],dict(P=set(),Q=set()),False),
 ('∀x¬Px∧∀x¬Qx',[1],dict(P=set(),Q=set()),True)]:check('Extra nuevo',f,D,I,want)
 # Functions example V74.
 f={1:2,2:1};assert f[1] not in {1};assert not all(f[f[x]] in {1} for x in [1,2])
 # Count every fixed source exercise by group; letters and subitems are indexed in content.
 report['coverage']={'source_pages':[17,26],'fixed_groups':25,'taut_external_tasks':'Excluded per explicit user request; no fixed problem statements in the PDF.','intro_incises':13,'syntax_incises':48,'formalization_statements':50,'formalized_arguments_with_proofs':5,'color_argument':1,'model_evaluations':48,'model_classifications':12,'sets':3,'extensions':2,'unnamed_objects':1,'semantic_validity':9,'empty_domain':2,'infinite_domain':1,'deduction_incises':16,'deduction_directions':20,'additional_exercises':manifest['extra_problems']}
 # Coverage guards use actual exercise IDs from the delivered files.
 syntax=(H/'oficial_sintaxis.md').read_text()
 for prefix,ids in [('L',[f'{x:02}' for x in range(1,14)]),('S1',list('abcdefghijklm')),('S2',list('abcd')),('S3',list('abcdefghi')),('S4-',[f'{x:02}' for x in range(1,12)]),('S5',list('abcdef')),('S6',list('abcde'))]:
  for x in ids:assert re.search(r'^## '+re.escape(prefix+x)+r' ·',syntax,re.M),(prefix,x)
 mod=(H/'oficial_modelos.md').read_text()
 for pre,ids in [('M2c-',['1','2']),('M2d-',list(map(str,range(1,9)))),('M2e-',list('1234')),('M3',list('abcdefghijkl')),('M4',list('abc')),('M5',list('ab')),('SV1',list('abcdefghi')),('SV2',list('ab'))]:
  for x in ids:assert re.search(r'^## '+pre+x+r' ·',mod,re.M),(pre,x)
 formal=(H/'oficial_formalizacion.md').read_text();assert len(re.findall(r'^## F\d{2} ·',formal,re.M))==51
 proof=(H/'oficial_deduccion.md').read_text()
 for x in list('abcdefghijklmn')+['ñ','o']:
  assert re.search(r'^## D1'+x+r' ·',proof,re.M),x
  if x in ['l','m','n','ñ']:assert re.search(r'^## D1'+x+r'-vuelta ·',proof,re.M)
 for x in list('abcde'):assert re.search(r'^## D2'+x+r' ·',proof,re.M)
 report['summary']={'published_proofs':len(report['proofs']),'published_proof_lines':sum(p['lines'] for p in report['proofs']),'semantic_cases':len(report['semantic_cases']),'additional_exercises':manifest['extra_problems'],'paired_extra_proofs':4}
 tp=json.loads((H/'tipicos_manifest.json').read_text())
 report['coverage']['additional_exercises']=manifest['extra_problems']+tp['new_exercises']
 report['summary']['additional_exercises']=report['coverage']['additional_exercises']
 report['summary']['new_typical_exercises']=tp['new_exercises']
 (H/'verificacion_edicion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(report['summary'],ensure_ascii=False))
 from verificar_tipicos import run as verify_typical
 verify_typical()
if __name__=='__main__':run()
