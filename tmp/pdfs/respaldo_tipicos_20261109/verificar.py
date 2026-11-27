"""Verifica las tablas publicadas de DN y certificados semánticos concretos.
No certifica traducciones del castellano ni resuelve la validez general de LPO.
"""
from pathlib import Path
import re,json,itertools,hashlib
ROOT=Path(__file__).resolve().parent
class Parser:
 def __init__(self,s): self.s=re.sub(r'\s+','',s);self.i=0
 def peek(self):return self.s[self.i:self.i+1]
 def unary(self):
  c=self.peek();self.i+=1
  if c=='(':a=self.expr();assert self.peek()==')',self.s;self.i+=1;return a
  if c=='¬':return ('¬',self.unary())
  if c in ('∀','∃'):
   v=self.peek();self.i+=1;return(c,v,self.unary())
  if c=='⊥':return('⊥',)
  assert c and c.isupper(),(self.s,self.i,c)
  terms=[]
  while self.peek() and self.peek().islower():terms.append(self.peek());self.i+=1
  assert terms,(self.s,c)
  return('atom',c,tuple(terms))
 def expr(self,level=0):
  ops=['↔','→','∨','∧']
  if level==4:return self.unary()
  a=self.expr(level+1)
  while self.peek() and self.peek() in ops[level]:
   op=self.peek();self.i+=1;b=self.expr(level+1);a=(op,a,b)
  return a
 def parse(self):
  a=self.expr();assert self.i==len(self.s),(self.s,self.i);return a
def parse(s):return Parser(s).parse()
def symbols(a):
 if a[0]=='atom':return set(a[2])
 if a[0]=='⊥':return set()
 if a[0] in ('∀','∃'):return symbols(a[2])|{a[1]}
 return set().union(*(symbols(v) for v in a[1:]))
def subst(a,v,t):
 if a[0]=='atom':return ('atom',a[1],tuple(t if x==v else x for x in a[2]))
 if a[0]=='⊥':return a
 if a[0] in ('∀','∃'):
  if a[1]==v:return a
  return (a[0],a[1],subst(a[2],v,t))
 return (a[0],*(subst(x,v,t) for x in a[1:]))
def inst(q,a):return [t for t in 'abcdefghijklmnostuv' if subst(q[2],q[1],t)==a]
def tables(md):
 title='';rows=[]
 for l in md.splitlines()+['']:
  if l.startswith('#'):title=l.lstrip('# ')
  m=re.match(r'\| (\d+) \| (.*?) \| (.*?) \| (.*?) \|$',l)
  if m:
   n,f,r,o=m.groups()
   if n=='1' and rows:yield title,rows;rows=[]
   rows.append((int(n),f,r,o))
  elif rows:yield title,rows;rows=[]
def validate(rows):
 fs={};scopes={};stack=[];prem=[]
 for n,f,rule,opened in rows:
  assert n==len(fs)+1,('sequence',n)
  a=parse(f); r=re.sub(r'\s+','',rule)
  refs=list(map(int,re.findall(r'\d+',r)))
  kind=re.match(r'(premisa|supuesto|EFSQ|Rep|DN|[IE][∀∃∧∨→¬])',r,re.I)
  assert kind,rule
  k=kind.group(1).lower()
  for ref in refs:assert ref in fs,('reference',n,ref)
  if k=='premisa':assert not stack;prem.append(a)
  elif k=='supuesto':stack.append(n)
  elif k in ('i→','i¬'):
   assert len(refs)==2 and stack and stack[-1]==refs[0],('discharge',n,stack,refs)
   i,j=refs;assert scopes[j]==tuple(stack),(n,j,scopes[j],stack)
   assert a==('→',fs[i],fs[j]) if k=='i→' else (fs[j]==('⊥',) and a==('¬',fs[i])),('closure',n,f)
   stack.pop()
  else:
   for ref in refs:assert tuple(stack[:len(scopes[ref])])==scopes[ref],('closed scope',n,ref)
   bs=[fs[x] for x in refs]
   if k=='e∧':assert len(bs)==1 and bs[0][0]=='∧' and a in bs[0][1:],(n,rule)
   elif k=='i∧':assert len(bs)==2 and a[0]=='∧' and (a[1:]==tuple(bs) or a[1:]==tuple(reversed(bs))),(n,rule)
   elif k=='e→':assert len(bs)==2 and any(b[0]=='→' and b[1]==bs[1-i] and b[2]==a for i,b in enumerate(bs)),(n,rule)
   elif k=='i∨':assert len(bs)==1 and a[0]=='∨' and bs[0] in a[1:],(n,rule)
   elif k=='e∨':
    assert len(bs)==3 and bs[0][0]=='∨' and bs[1]==('→',bs[0][1],a) and bs[2]==('→',bs[0][2],a),(n,rule)
   elif k=='e¬':assert len(bs)==2 and a==('⊥',) and (bs[0]==('¬',bs[1]) or bs[1]==('¬',bs[0])),(n,rule)
   elif k=='efsq':assert len(bs)==1 and bs[0]==('⊥',),(n,rule)
   elif k=='rep':assert bs==[a],(n,rule)
   elif k=='dn':assert len(bs)==1 and bs[0]==('¬',('¬',a)),(n,rule)
   elif k=='e∀':assert len(bs)==1 and bs[0][0]=='∀' and inst(bs[0],a),(n,rule)
   elif k=='i∃':assert len(bs)==1 and a[0]=='∃' and inst(a,bs[0]),(n,rule)
   elif k=='i∀':
    forbidden=set().union(*(symbols(x) for x in prem+[fs[i] for i in stack]+[a]))
    assert len(bs)==1 and a[0]=='∀' and any(t not in forbidden for t in inst(a,bs[0])),('eigenvariable ∀',n,rule)
   elif k=='e∃':
    assert len(bs)==2 and bs[0][0]=='∃' and bs[1][0]=='→' and bs[1][2]==a,(n,rule)
    forbidden=set().union(*(symbols(x) for x in prem+[fs[i] for i in stack]+[a,bs[0]]))
    assert any(t not in forbidden for t in inst(bs[0],bs[1][1])),('eigenvariable ∃',n,rule)
   else:raise AssertionError(k)
  claimed=list(map(int,re.findall(r'\d+',opened)))
  assert claimed==stack,('open column',n,claimed,stack)
  fs[n]=a;scopes[n]=tuple(stack)
 assert not stack
 return len(fs)
def ev(a,D,I,g=None):
 g={} if g is None else g
 op=a[0]
 if op=='atom':
  args=tuple(g[t] if t in g else I[t] for t in a[2]);ext=I[a[1]]
  return (args[0] if len(args)==1 else args) in ext
 if op=='⊥':return False
 if op=='¬':return not ev(a[1],D,I,g)
 if op in ('∀','∃'):
  vals=[ev(a[2],D,I,{**g,a[1]:d}) for d in D]
  return all(vals) if op=='∀' else any(vals)
 a1=ev(a[1],D,I,g);a2=ev(a[2],D,I,g)
 return {'∧':a1 and a2,'∨':a1 or a2,'→':not a1 or a2,'↔':a1==a2}[op]
def run():
 report={'proofs':[],'semantic_cases':[],'negative_tests':[],'files':{}}
 for fn in ['guia.md','metodos.md','simulacro_integrador.md','demostraciones.md','catalogo.md','practica.md','modelos_resueltos.md','consulta_rapida.md','formalizaciones_resueltas.md','sintaxis_resuelta.md','sintaxis_oficial.md','inicio.md']:
  s=(ROOT/fn).read_text();report['files'][fn]=hashlib.sha256(s.encode()).hexdigest()
  for title,rows in (tables(s) if fn not in ['modelos_resueltos.md','consulta_rapida.md'] else []):
   try:n=validate(rows)
   except Exception as e:raise AssertionError((fn,title,e))
   report['proofs'].append({'file':fn,'title':title,'lines':n})
 def check(label,formula,D,I,want,g=None):
  actual=ev(parse(formula),D,I,g);assert actual==want,(label,actual,want)
  report['semantic_cases'].append({'label':label,'formula':formula,'expected':want,'actual':actual})
 # Original PDF 22: a1,a2,a3 are represented as a,b,c in the verifier.
 I={'a':1,'b':2,'c':3,'P':{1,3},'R':{(1,2),(2,3),(3,3),(1,3)}}
 for j,(f,v) in enumerate(zip(['Rbc↔Pb','¬Pb→(Raa∨Rab)','∃x¬Rax','∀z¬Rzz','∃x∀yRyx','∀x∀y∀z((Rxy∧Ryz)→Rxz)','∀x(¬Px↔Rxc)','∃x∃y∃z((Px∧Py)∧Pz)'],[0,1,1,0,1,1,0,1]),1):check(f'PDF 22 1b({j})',f,[1,2,3],I,bool(v))
 I={'a':1,'b':2,'c':3,'P':{1},'R':{(1,2),(1,3),(3,1),(3,2),(3,3)}}
 for j,(f,v) in enumerate(zip(['∀x(Px→∃yRyx)','∀x(¬Px→∃yRxy)','∃x∀yRxy','∃x(¬Px∧∀yRxy)','∃x∃y∃z(((Rxz∧Rxy)∧Px)∧Ryy)','∀x(Px∨Rax)','∀x(Rxx∨Px)','∃x∃y(((Rxy∧Ryx)∧¬Px)∧¬Py)','∀x∀yRxy','∀x(∃yRxy↔∃yRyx)'],[1,0,1,1,1,1,0,1,0,0]),1):check(f'PDF 23 2a({j})',f,[1,2,3],I,bool(v))
 cases=[
 ('M01-1','∀x(Px→∃yRxy)',[1,2],{'P':set(),'R':set()},1),
 ('M01-2','∀x∃yRxy',[1,2],{'R':set()},0),
 ('M02-premise','∀x∃yRxy',[1,2],{'R':{(1,1),(2,2)}},1),
 ('M02-conclusion','∃y∀xRxy',[1,2],{'R':{(1,1),(2,2)}},0),
 ('M03-premise','∀x(Px∨Qx)',[1,2],{'P':{1},'Q':{2}},1),
 ('M03-conclusion','∀xPx∨∀xQx',[1,2],{'P':{1},'Q':{2}},0),
 ('M04-P','∃xPx',[1,2],{'P':{1}},1),('M04-Q','∃xQx',[1,2],{'Q':{2}},1),
 ('M04-conclusion','∃x(Px∧Qx)',[1,2],{'P':{1},'Q':{2}},0),
 ('M05','∀x∃yRxy∧∀x¬Rxx',[1,2],{'R':{(1,2),(2,1)}},1),
 ('M07-1','Pa∧Pb',[1,2],{'a':1,'b':1,'P':{1}},1),('M07-2','Rab',[1,2],{'a':1,'b':1,'R':{(1,1)}},1),
 ('M07-3','∃x∃y(Px∧Py)',[1,2],{'P':{1}},1)]
 for c in cases:check(*c)
 for f,v in [('Rax',1),('Rxy',0),('∃yRyx',1)]:check('M06',f,[1,2],{'a':1,'R':{(1,2)}},bool(v),{'x':2,'y':1})
 for f,v in [('∀xRxx',0),('∀x∀y(Rxy→Ryx)',1),('∀x∀y∀z((Rxy∧Ryz)→Rxz)',0)]:check('M08',f,[1,2,3],{'R':{(1,2),(2,1),(2,3),(3,2)}},bool(v))
 I={'a':1,'P':{1,2},'R':{(1,2),(2,2),(3,1)}}
 for f,v in zip(['∀x∃yRxy','∃y∀xRxy','∀x(Px→∃y(Py∧Rxy))','∃x(Px∧¬Rxx)','∀x(Rxx→Px)','∀x∃yRyx'],[1,0,1,1,1,0]):check('E8',f,[1,2,3],I,bool(v))
 I={'a':1,'P':{1,3},'Q':{2},'R':{(1,2),(2,2),(3,1)}}
 for f,v in zip(['∀x∃yRxy','∃y∀xRxy','∀x(Px→∃y(Qy∧Rxy))'],[1,0,0]):check('A3',f,[1,2,3],I,bool(v))
 for f in ['∃xPx','∀x(Px→Qx)','∃x¬Qx']:check('E10/B3a',f,[1,2],{'P':{1},'Q':{1}},True)
 for f,v in [('∀x(Px→Qx)',1),('∃xQx',1),('∃xPx',0)]:check('B3b',f,[1],{'P':set(),'Q':{1}},bool(v))
 # Published examples from 2.3.1.3, both contingent models.
 certs=[('a','Pa∧¬Qa',[1],{'a':1,'P':{1},'Q':set()},[1],{'a':1,'P':set(),'Q':set()}),('b','Pa∧Pb',[1],{'a':1,'b':1,'P':{1}},[1],{'a':1,'b':1,'P':set()}),('c','∃xPx→∀xPx',[1],{'P':set()},[1,2],{'P':{1}}),('e','∀x(Px→¬Px)',[1],{'P':set()},[1],{'P':{1}}),('f','∃zRaz',[1],{'a':1,'R':{(1,1)}},[1],{'a':1,'R':set()}),('g','∀x∀y(Rxy↔Ryx)',[1,2],{'R':set()},[1,2],{'R':{(1,2)}}),('i','∀x(Px∨Qx)→∀yMy',[1],{'P':{1},'Q':set(),'M':{1}},[1],{'P':{1},'Q':set(),'M':set()}),('l','∀y∃xRxy→∃x∀yRxy',[1],{'R':{(1,1)}},[1,2],{'R':{(1,1),(2,2)}})]
 for l,f,d1,i1,d2,i2 in certs:check('2.3.1.3'+l+' V',f,d1,i1,True);check('2.3.1.3'+l+' F',f,d2,i2,False)
 # Read and evaluate the 33 actual published model-table formulas and V/F cells.
 model_data={
 '1a':([1,2,3],{'s':1,'p':2,'a':3,'R':{(1,2),(2,3),(1,3),(3,3)}}),
 '1b':([1,2,3],{'a':1,'b':2,'c':3,'P':{1,3},'R':{(1,2),(2,3),(3,3),(1,3)}}),
 '1c':([1,2,3,4],{'f':1,'h':2,'r':3,'t':4,'P':{3,4},'Q':{2},'R':{(1,2),(1,3),(1,4),(3,4),(4,4)}}),
 '2a':([1,2,3],{'a':1,'b':2,'c':3,'P':{1},'R':{(1,2),(1,3),(3,1),(3,2),(3,3)}})}
 published=0
 from formato_formulas import unicode_formula
 model_text=(ROOT/'modelos_resueltos.md').read_text()
 for block in re.split(r'^### ',model_text,flags=re.M)[1:]:
  m=re.search(r'id="modelo-([12][abc])-(\d+)"',block)
  if not m:continue
  group,inc=m.groups();D,I=model_data[group]
  formula=unicode_formula(re.search(r'\$\$\n(.*?)\n\$\$',block,re.S)[1])
  formula=formula.replace('a₁','a').replace('a₂','b').replace('a₃','c')
  result=re.search(r'\*\*Resultado: (verdadera|falsa)\.',block)[1]
  check('Published '+group+'('+inc+')',formula,D,I,result=='verdadera');published+=1
 assert published==33,published
 # Full conjunctions of published satisfying model certificates, PDF 25.
 check('2.3.1.4b','∃xPx∧(¬∀x∃yRxy∧(∃x∀yRyx→Pa))',[1,2],{'a':1,'P':{1},'R':{(1,2)}},True)
 check('2.3.1.4c','(((Pa∧Pb)∧Pc)∧¬∀xPx)∧(((Rab∨Rac)→∃x(Px∧Rax))∧((∀x(Px↔Px)→∀y∃zRyz)∧(¬Raa∧∀x(¬Px→¬Rax))))',[1,2,3,4],{'a':1,'b':2,'c':3,'P':{1,2,3},'R':{(1,2),(2,2),(3,3),(4,4)}},True)
 # Regression of corrected source data and new worked examples.
 assert r'g(x) &= \text{Luna}' in (ROOT/'guia.md').read_text()
 m07=model_text.split('Variante M07.')[1].split('Variante M08.')[0]
 assert re.search(r'I\(a\)\s*&?=\s*1',m07), 'Missing interpretation of a in M07'
 D=[1,2];I={'a':1,'P':{1},'R':{(1,2),(2,2)}}
 for f,v in [('Pa',1),('Raa',0),('∀x(Px→∃yRxy)',1),('∃x∀yRxy',0),('∃y∀xRxy',1),('∀x∃yRxy',1),('∀y∃xRxy',0),('∃x(Px∧¬Rxx)',1)]:check('Taller M11',f,D,I,bool(v))
 for f,v in [('Rxy',0),('∃yRxy',1)]:check('Taller M11 asignación',f,D,I,bool(v),{'x':2,'y':1})
 I={'P':{1},'Q':set(),'R':{1},'S':{2}}
 for f,v in [('∃x(Px∨Qx)',1),('∃xSx',1),('∀x(Px→Rx)',1),('∀x(Qx→Rx)',1),('∃x∃y(Rx∧Sy)',1),('∃x(Rx∧Sx)',0)]:check('Simulacro C2',f,D,I,bool(v))
 I={'P':{1},'R':{(1,2),(2,1)}}
 for f,v in [('∀x∃yRxy',1),('∀x¬Rxx',1),('∃xPx',1),('∀x(Px→∀y(Rxy→¬Py))',1),('∃y∀xRxy',0),('∀x∀y∀z((Rxy∧Ryz)→Rxz)',0)]:check('Simulacro C3',f,D,I,bool(v))
 I={'E':{1},'T':set(),'C':set(),'A':set()}
 for f,v in [('∀x(Ex→∃y(Ty∧(Cxy∧Ayx)))',0),('∃y(Ty∧∀x((Ex∧Cxy)→Ayx))',0),('¬∃x(Ex∧∀y(Ty→Cxy))',0),('∀y∀x((Ex∧Ayx)→Ty)',1)]:check('Simulacro C1 sin tutores',f,D,I,bool(v))
 # Guards: reject the characteristic errors rather than accepting any table.
 negatives=[[(1,'Pc','supuesto','1'),(2,'∀xPx','I∀ 1','1')],[(1,'∃xPx','premisa','—'),(2,'Pc','supuesto','2'),(3,'Pc','Rep 2','2'),(4,'Pc→Pc','I→ 2-3','—'),(5,'Pc','E∃ 1,4','—')],[(1,'Pc','supuesto','1'),(2,'Pc','Rep 1','1'),(3,'Pc→Pc','I→ 1-2','—'),(4,'Pc','Rep 1','—')],[(1,'Pa→Qa','premisa','—'),(2,'Qa','premisa','—'),(3,'Pa','E→ 1,2','—')]]
 for i,rs in enumerate(negatives):
  try:validate(rs)
  except AssertionError:report['negative_tests'].append({'case':i+1,'rejected':True})
  else:raise AssertionError('accepted invalid proof')
 report['summary']={'proof_tables':len(report['proofs']),'proof_lines':sum(x['lines'] for x in report['proofs']),'semantic_certificates':len(report['semantic_cases']),'negative_tests':len(negatives)}
 (ROOT/'verificacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(report['summary'],ensure_ascii=False))
if __name__=='__main__':
 run()
 from verificar_edicion import run as run_current
 run_current()
