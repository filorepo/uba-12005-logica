"""Check concrete examples and the two new published natural-deduction proofs."""
from pathlib import Path
import itertools,re,json
H=Path(__file__).resolve().parent
texts={p.name:p.read_text() for p in (H/'impresion').glob('*.md')}
checks=[]
def parse(s):
 tokens=re.findall(r'\\(?:forall|exists|neg|land|lor|to|bot)|[()]|[A-Z][a-z]{1,2}|[a-z]',s);i=0
 def unit():
  nonlocal i
  t=tokens[i];i+=1
  if t=='(':
   a=expr(0);assert tokens[i]==')';i+=1;return a
  if t==r'\neg':return ('not',unit())
  if t in (r'\forall',r'\exists'):
   v=tokens[i];i+=1;return (t[1:],v,unit())
  return ('atom',t)
 prec={r'\to':1,r'\lor':2,r'\land':3}
 def expr(m):
  nonlocal i
  a=unit()
  while i<len(tokens) and tokens[i] in prec and prec[tokens[i]]>=m:
   op=tokens[i];i+=1;b=expr(prec[op]+(op!=r'\to'));a=(op[1:],a,b)
  return a
 a=expr(0);assert i==len(tokens),(s,tokens[i:]);return a
def ev(a,v=None,D=None,I=None,g=None):
 v=v or {};I=I or {};g=g or {};op=a[0]
 if op=='atom':
  t=a[1]
  if t==r'\bot':return False
  if t[0].isupper():
   args=tuple(g[x] if x in g else I[x] for x in t[1:]);return (args[0] if len(args)==1 else args) in I[t[0]]
  return bool(v[t])
 if op=='not':return not ev(a[1],v,D,I,g)
 if op in ('forall','exists'):
  vals=[ev(a[2],v,D,I,{**g,a[1]:d}) for d in D];return all(vals) if op=='forall' else any(vals)
 x=ev(a[1],v,D,I,g);y=ev(a[2],v,D,I,g)
 return {'land':lambda:x and y,'lor':lambda:x or y,'to':lambda:(not x) or y}[op]()
def valid(prems,conclusion):
 asts=[parse(x) for x in prems];goal=parse(conclusion);letters=sorted(set(re.findall(r'(?<![A-Za-z])[pqr](?![A-Za-z])',' '.join(prems+[conclusion]))))
 return all(not all(ev(a,dict(zip(letters,vals))) for a in asts) or ev(goal,dict(zip(letters,vals))) for vals in itertools.product([False,True],repeat=len(letters)))
for prems,c,result in [([r'p\to q',r'\neg q'],r'\neg p',True),([r'p\to q','q'],'p',False),([r'p\lor q','p'],r'\neg q',False),([r'p\lor q',r'\neg p'],'q',True),([r'p\land\neg p'],'q',True),([r'p\to q',r'p\to r'],r'p\to(q\land r)',True),([r'p\to q',r'p\to\neg q'],r'\neg p',True)]:
 assert valid(prems,c)==result,(prems,c);checks.append({'type':'LP exhaustive','premises':prems,'conclusion':c,'valid':result})
for f,v,result in [(r'p\to(q\land r)',{'p':0,'q':0,'r':0},True),(r'(p\to q)\land r',{'p':0,'q':0,'r':0},False)]:assert ev(parse(f),v)==result;checks.append({'type':'scope','formula':f,'value':result})
model_cases=[
 ([r'\forall x(Px\to Qx)'],r'\exists xPx',{1},{'P':set(),'Q':set()}),
 ([r'\exists x(Px\to Qx)'],r'(\exists xPx\to\exists xQx)',{1,2},{'P':{1},'Q':set()}),
 ([r'\forall x(Px\to Qx)',r'\exists xQx'],r'\exists xPx',{1},{'P':set(),'Q':{1}}),
 ([r'\exists xPx'],'Pa',{1,2},{'a':1,'P':{2}}),
 ([r'\forall x\exists yRxy'],r'\exists y\forall xRxy',{1,2},{'R':{(1,2),(2,1)}}),
 (['Pa','Pb'],r'\forall xPx',{1,2},{'a':1,'b':1,'P':{1}}),
]
for prems,c,D,I in model_cases:
 assert all(ev(parse(x),D=D,I=I) for x in prems) and not ev(parse(c),D=D,I=I),(prems,c)
 checks.append({'type':'LPO countermodel','premises':prems,'conclusion':c})
D={1,2};I={'a':1,'b':2,'P':{1},'R':{(1,2)}}
for f,expected in [('Rab',True),('Rba',False),(r'\exists xRax',True),(r'\exists xRxa',False),(r'\neg\forall xPx',True),(r'\exists x\neg Px',True),(r'\forall x\neg Px',False)]:
 assert ev(parse(f),D=D,I=I)==expected;checks.append({'type':'model evaluation','formula':f,'value':expected})
# Parse the actual published proof tables rather than substitute fixture formulas.
g=texts['guia.md']
for letter in ('F','G'):
 block=g.split(f'#### Ejemplo {letter}:',1)[1];block=re.split(r'^#{3,4} ',block,1,flags=re.M)[0]
 rows=re.findall(r'^\| (\d+) \| \$(.*?)\$ \| (.*?) \|$',block,re.M);assert len(rows)==7
 proof={};deps={}
 for number,formula,rule in rows:
  n=int(number);a=parse(formula);proof[n]=a
  if rule in ('Premisa','Supuesto temporal'):deps[n]={n}
  elif 'Eliminación de $\\to$' in rule:
   refs=[int(x) for x in re.findall(r'\d+',rule)];x,y=refs;assert x<n and y<n
   assert proof[x][0]=='to' and proof[x][1]==proof[y] and proof[x][2]==a;deps[n]=deps[x]|deps[y]
  elif 'Introducción de $\\land$' in rule:
   x,y=map(int,re.findall(r'\d+',rule));assert a==('land',proof[x],proof[y]);deps[n]=deps[x]|deps[y]
  elif 'Eliminación de $\\neg$' in rule:
   x,y=map(int,re.findall(r'\d+',rule));assert proof[y]==('not',proof[x]) and a==('atom',r'\bot');deps[n]=deps[x]|deps[y]
  elif 'Introducción de $\\to$' in rule:
   start,end,discharged=map(int,re.findall(r'\d+',rule));assert start==discharged==3 and end==6 and a==('to',proof[start],proof[end]);deps[n]=deps[end]-{start}
  elif 'Introducción de $\\neg$' in rule:
   start,end,discharged=map(int,re.findall(r'\d+',rule));assert start==discharged==3 and end==6 and proof[end]==('atom',r'\bot') and a==('not',proof[start]);deps[n]=deps[end]-{start}
  else:raise AssertionError(rule)
 assert deps[7]=={1,2};checks.append({'type':'published derivation','example':letter,'lines':7,'final_dependencies':sorted(deps[7])})
b=texts['extra_clase_0211.md'].split('## B10.',1)[1]
assert len(re.findall(r'^\| «',b,re.M))==24
assert len(re.findall(r'^\*\*¿',b,re.M))==6
assert sum(t.count('class="concept-map"') for t in texts.values())==4
result={'passed':len(checks),'checks':checks,'B10_assertions':24,'B10_developed_answers':6,'diagrams':4,'scope':'Concrete truth tables, displayed finite models and published proofs F/G; general metatheorems reviewed editorially.'}
(H/'verificacion_matematica_ampliacion.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps({k:result[k] for k in ('passed','B10_assertions','B10_developed_answers','diagrams')}))
