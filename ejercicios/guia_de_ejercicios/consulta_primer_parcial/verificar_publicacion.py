from logica import *
from generar_pruebas import check_proof
import json,itertools
report={}
# Verify that the published fences preserve every checked line and its scope.
proofs=json.loads((HERE/'pruebas.json').read_text())
md=(HERE/'06_deducciones.md').read_text()
for p in proofs:
 key='dn-'+p['key'].replace('ñ','nn')
 content=md.split('### '+key+' |',1)[1].split('### ',1)[0]
 code=re.search(r'```text\n(.*?)```',content,re.S).group(1)
 rows=[]
 for ln in code.strip().splitlines():
  m=re.match(r'^(\d+)\s+(.*?)\s{2,}(.*)$',ln);assert m,(key,ln)
  n,f,r=m.groups();n=int(n);d=f.count('│');f=f.replace('│','').strip()
  assert d==sum(a<=n<=b for a,b in p['intervals']),(key,n,'scope rendering')
  rows.append([n,f,r])
 cp={**p,'rows':rows};check_proof(cp)
report['published_fixed_proofs']=len(proofs);report['published_fixed_proof_lines']=sum(len(p['rows']) for p in proofs)
# Constructions and semantic witnesses independent of pagination.
T=lambda f:all(ev(parse(f),v) for v in vals([parse(f)]))
K=lambda f:not any(ev(parse(f),v) for v in vals([parse(f)]))
C=lambda f:not T(f) and not K(f)
E=lambda a,b:T('('+a+')↔('+b+')')
checks=[]
def check(name,cond):assert cond,name;checks.append(name)
for label,f in [('a','p∨¬p'),('c','(p∨¬p)∧((q∨¬q)∧(r∨¬r))'),('d','p→p')]:check('1.3.1.2 '+label,T(f))
for label,f in [('b','p∧¬p'),('h','¬(p→p)')]:check('1.3.1.2 '+label,K(f))
check('1.3.1.2 f',C('p∧q'))
for label,f,n in [('i','(p∧q)∧r',1),('j','p∧(q∨(r∨¬r))',4)]:check('1.3.1.2 '+label,sum(ev(parse(f),v) for v in vals([parse(f)]))==n)
check('1.3.1.2 k-l',E('p→q','¬p∨q') and C('p→q'))
for label,arg in [('a','p∨¬p⊨q→q'),('b','p∨q,p→r,q→r⊨r'),('c','q,¬q⊨p'),('d','p∨q,¬q⊨p'),('e','p→q,q→r,p⊨r')]:
 l,r=arg.split('⊨');check('1.3.1.4 '+label,not counter(list(map(parse,l.split(','))),parse(r)))
for label,a,b,target,avoid in [('a','p','¬p∨q',1,0),('b','p','¬p∧q',0,1)]:
 x,y=parse(a),parse(b);vv=vals([x,y]);check('1.3.1.5 '+label,not T(a) and not T(b) and not K(a) and not K(b) and any(ev(x,v)==target and ev(y,v)==target for v in vv) and not any(ev(x,v)==avoid and ev(y,v)==avoid for v in vv))
check('1.3.1.5 c',E('p∧q','¬(p→¬q)'))
check('1.3.1.5 d',E('p↔q','¬(¬p∨¬q)∨¬(p∨q)'))
x=parse('((p∧q)∧¬r)∨(((p∧¬q)∧r)∨((¬p∧q)∧r))');check('1.3.1.5 e',all(ev(x,v)==(sum(v.values())==2) for v in vals([x])))
for label,f in incisos('1.3.1-6').items():
 if label!='f':check('1.3.1.6 '+label,ev(parse(f),{'p':1,'q':0,'r':1}))
for label,arg in incisos('1.3.1-7').items():
 l,r=arg.split('⊨');check('1.3.1.7 '+label,not counter([parse(p) for p in l.split(',') if p.strip()],parse(r)))
# Check table results against expected classification, not merely generated text.
expected=['Contradicción','Contingencia','Contingencia','Contradicción','Contingencia','Contingencia','Contradicción','Tautología','Contingencia','Tautología','Tautología','Contingencia','Contradicción','Contingencia','Contingencia']
tables=json.loads((HERE/'datos_tablas.json').read_text())
check('15 classifications',[d['class'] for d in tables[:15]]==expected)
check('10 validities',[d['valid'] for d in tables[15:]]==[True,False,True,False,True,False,False,True,False,False])
# Check supplementary published proofs; axiom/tonk handled explicitly.
def supplemental(code,name,system='classical'):
 rows=[];intervals=[]
 for ln in code.strip().splitlines():
  m=re.match(r'^(\d+)\s+(.*?)\s{2,}(.*)$',ln);n,f,r=m.groups();n=int(n);depth=f.count('│');f=f.replace('│','').strip();rows.append((n,f,r,depth))
  if r.startswith(('I→','I¬')):intervals.append(tuple(map(int,re.findall(r'\d+',r))))
 scope=lambda n:set((a,b) for a,b in intervals if a<=n<=b)
 F={};R={}
 for n,f,r,dep in rows:
  assert dep==len(scope(n)),(name,n,'depth')
  rule=r.split()[0];refs=list(map(int,re.findall(r'\d+',r)));R[n]=rule
  if 'tonk' in f:
   l,rr=f.split('tonk');F[n]=('tonk',parse(l),parse(rr))
  else:F[n]=parse(f)
  z=F[n];rr=[F[j] for j in refs]
  if rule not in ('I→','I¬'):assert all(j<n and scope(j)<=scope(n) for j in refs),(name,n,'access')
  if rule=='axioma':assert z[0]=='∨' and z[2]==('¬',z[1]),(name,n,'axiom')
  elif rule=='supuesto':assert any(a==n for a,b in intervals),(name,n,'open')
  elif rule=='premisa':assert not scope(n),(name,n)
  elif rule in ('I→','I¬'):
   a,b=refs;assert b==n-1 and R[a]=='supuesto' and scope(a)==scope(b) and scope(n)==scope(a)-{(a,b)},(name,n,'discharge')
   assert z==(('→',F[a],F[b]) if rule=='I→' else ('¬',F[a])),(name,n,'formula')
   if rule=='I¬':assert F[b]==('atom','⊥')
  elif rule=='Rep':assert rr==[z]
  elif rule=='E→':assert any(a[0]=='→' and a[1]==b and a[2]==z for a,b in itertools.permutations(rr))
  elif rule=='E∧':assert len(rr)==1 and rr[0][0]=='∧' and z in rr[0][1:]
  elif rule=='I∧':assert z==('∧',*rr)
  elif rule=='I∨':assert len(rr)==1 and z[0]=='∨' and rr[0] in z[1:]
  elif rule=='E∨':assert any(d[0]=='∨' and a==('→',d[1],z) and b==('→',d[2],z) for d,a,b in itertools.permutations(rr))
  elif rule=='E¬':assert z==('atom','⊥') and any(a==('¬',b) for a,b in itertools.permutations(rr))
  elif rule=='EFSQ':assert rr==[('atom','⊥')] and system!='minimal-tonk'
  elif rule=='DN':assert rr==[('¬',('¬',z))] and system=='classical'
  elif rule=='Itonk':assert system=='minimal-tonk' and len(rr)==1 and z[0]=='tonk' and z[1]==rr[0]
  elif rule=='Etonk':assert system=='minimal-tonk' and len(rr)==1 and rr[0][0]=='tonk' and rr[0][2]==z
  else:raise AssertionError((name,n,rule))
 assert not scope(rows[-1][0]),name
 return len(rows)
extra_lines=0
s=(HERE/'07_sistemas.md').read_text()
for i,(code,system) in enumerate(zip(re.findall(r'```text\n(.*?)```',s,re.S),['intuitionistic-lem','classical','minimal-tonk'])):extra_lines+=supplemental(code,'systems '+str(i),system)
s=(HERE/'08_practica.md').read_text()
for i,code in enumerate(re.findall(r'```text\n(.*?)```',s,re.S)):extra_lines+=supplemental(code,'TAUT '+str(i))
report['additional_proofs']=8;report['additional_proof_lines']=extra_lines
report['semantic_checks']=checks
report['scope']='All 50 fixed derivations, 3 system demonstrations and 5 own TAUT derivations, with line access, discharge and rule restrictions. Metatheoretic universal proofs and language interpretations reviewed editorially, not certified by finite enumeration.'
(HERE/'verificacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print({k:v for k,v in report.items() if k not in ('semantic_checks','scope')});print('Additional semantic checks:',len(checks))
