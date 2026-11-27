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
  for title,rows in (tables(text) if fn!="oficial_modelos.md" else []):
   validate(rows);report['proofs'].append({'file':fn,'title':title,'lines':len(rows)})
 def check(label,f,D,I,v,g=None):
  actual=ev(parse(f),D,I,g);assert actual==v,(label,f,actual,v)
  report['semantic_cases'].append({'id':label,'formula':f,'value':v})
 for datafile,key in [('casos_semanticos_oficiales.json',None),('variantes_80.json','semantic_checks')]:
  data=json.loads((H/datafile).read_text());data=data[key] if key else data
  for row in data:check(row.get('id',row.get('label')),row['formula'],row['D'],decode(row['I']),row['expected'],row.get('g'))
 models={'1a':([1,2,3],dict(s=1,p=2,a=3,R={(1,2),(2,3),(1,3),(3,3)})), '1b':([1,2,3],dict(a=1,b=2,c=3,P={1,3},R={(1,2),(2,3),(3,3),(1,3)})), '1c':([1,2,3,4],dict(f=1,h=2,r=3,t=4,P={3,4},Q={2},R={(1,2),(1,3),(1,4),(3,4),(4,4)})), '2a':([1,2,3],dict(a=1,b=2,c=3,P={1},R={(1,2),(1,3),(3,1),(3,2),(3,3)}))}
 count=0
 for b in re.split(r'^### ',(H/'oficial_modelos.md').read_text(),flags=re.M)[1:]:
  m=re.search(r'id="modelo-([12][abc])-(\d+)"',b)
  if not m:continue
  f=unicode_formula(re.search(r'\$\$\n(.*?)\n\$\$',b,re.S)[1]).replace('a₁','a').replace('a₂','b').replace('a₃','c')
  v=re.search(r'\*\*Resultado: (verdadera|falsa)\.',b)[1]=='verdadera'
  D,I=models[m[1]];check('Fuente '+m[1]+'('+m[2]+')',f,D,I,v);count+=1
 assert count==33
 variant_ids=[]
 for f in FILES:
  if f.startswith('variantes_'):variant_ids+=re.findall(r'^## (V\d{2}) ·', (H/f).read_text(),re.M)
 assert sorted(variant_ids)==[f'V{i:02}' for i in range(1,81)]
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
 # Functions example V74.
 f={1:2,2:1};assert f[1] not in {1};assert not all(f[f[x]] in {1} for x in [1,2])
 # Count every fixed source exercise by group; letters and subitems are indexed in content.
 report['coverage']={'source_pages':[17,26],'fixed_groups':25,'taut_external_tasks':'Excluded per explicit user request; no fixed problem statements in the PDF.','intro_incises':13,'syntax_incises':48,'formalization_statements':50,'formalized_arguments_with_proofs':5,'color_argument':1,'model_evaluations':48,'model_classifications':12,'sets':3,'extensions':2,'unnamed_objects':1,'semantic_validity':9,'empty_domain':2,'infinite_domain':1,'deduction_incises':16,'deduction_directions':20,'additional_exercises':80}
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
 report['summary']={'published_proofs':len(report['proofs']),'published_proof_lines':sum(p['lines'] for p in report['proofs']),'semantic_cases':len(report['semantic_cases']),'additional_exercises':len(variant_ids)}
 (H/'verificacion_edicion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(report['summary'],ensure_ascii=False))
if __name__=='__main__':run()
