from logica import *
import json,copy
s=SOURCE.split('## Soluciones · 1.4 · Deducción natural proposicional')[1].split('## Soluciones · Lógica de Predicados')[0]
a=re.split(r'^\*\*([1345])\.\*\*',s,flags=re.M)
groups={}
for i in range(1,len(a),2):groups.setdefault(a[i],a[i+1])
proofs=[]
corrections=[]
for g,raw in groups.items():
 raw=re.sub(r'^\s*a\)', '**a)**',raw)
 a=re.split(r'\*\*([a-zñ])\)\*\*',raw)
 for i in range(1,len(a),2):
  label=a[i];body=a[i+1]
  if g=='5' and label not in ('a','b'):continue
  # Group 5 b ends before the exercise 6 prose accidentally flattened into a table.
  if g=='5':body=body.split('| 6 | a) Probamos que')[0]
  rows=re.findall(r'^\| (\d+) \| (.*?) \| (.*?) \|',body,re.M)
  blocks=[]
  for n,f,r in rows:
   if n=='1':blocks.append([])
   blocks[-1].append([int(n),f,r.split(' La dirección contraria')[0]])
  for direction,ls in enumerate(blocks):
   key=f'{g}{label}'+('v' if direction else 'i')
   fixed={
    ('1','c',0,7):(None,'I∧ 6,5'),
    ('3','j',0,6):(None,'I∨ 5'),('3','j',0,7):(None,'I→ 5-6'),
    ('4','c',0,13):(None,'I→ 11-12'),
    ('4','i',0,13):('¬¬(¬ϕ ∨ ¬ψ)','I¬ 2-12'),
    ('4','r',0,14):(None,'I→ 10-13'),
    ('4','s',0,25):(None,'DN 24')}
   for row in ls:
    k=(g,label,direction,row[0])
    if k in fixed:
     f,r=fixed[k];corrections.append({'proof':key,'line':row[0],'before':row[1:],'after':[f or row[1],r]});row[1]=f or row[1];row[2]=r
   proofs.append({'key':key,'g':g,'label':label,'direction':direction,'rows':ls})
# Full reverse of associativity; source only sketches this direction.
proofs.insert(next(i for i,p in enumerate(proofs) if p['key']=='4ci')+1,{'key':'4cv','g':'4','label':'c','direction':1,'rows':[
[1,'(ϕ∨ψ)∨χ','premisa'],[2,'ϕ∨ψ','supuesto'],[3,'ϕ','supuesto'],[4,'ϕ∨(ψ∨χ)','I∨ 3'],[5,'ϕ→(ϕ∨(ψ∨χ))','I→ 3-4'],[6,'ψ','supuesto'],[7,'ψ∨χ','I∨ 6'],[8,'ϕ∨(ψ∨χ)','I∨ 7'],[9,'ψ→(ϕ∨(ψ∨χ))','I→ 6-8'],[10,'ϕ∨(ψ∨χ)','E∨ 2,5,9'],[11,'(ϕ∨ψ)→(ϕ∨(ψ∨χ))','I→ 2-10'],[12,'χ','supuesto'],[13,'ψ∨χ','I∨ 12'],[14,'ϕ∨(ψ∨χ)','I∨ 13'],[15,'χ→(ϕ∨(ψ∨χ))','I→ 12-14'],[16,'ϕ∨(ψ∨χ)','E∨ 1,11,15']]})

def check_proof(p):
 rows=p['rows'];forms={n:parse(f) for n,f,r in rows};rules={};intervals=[]
 for n,f,r in rows:
  r=r.replace('Rep.','Rep');rule,*tail=r.split(maxsplit=1);rs=re.findall(r'\d+',tail[0] if tail else '');refs=list(map(int,rs));rules[n]=(rule,refs)
  if rule in ('I→','I¬'):
   assert len(refs)==2,(p['key'],n,'block refs');start,end=refs
   assert end==n-1 and start<=end,(p['key'],n,'bad end',refs)
   intervals.append((start,end))
 assert len(set(a for a,b in intervals))==len(intervals),(p['key'],'duplicate discharge')
 scopes=lambda n:set((a,b) for a,b in intervals if a<=n<=b)
 for n,f,r in rows:
  rule,refs=rules[n];F=forms[n]
  if rule=='supuesto':assert any(a==n for a,b in intervals),(p['key'],n,'open assumption')
  elif rule=='premisa':assert not scopes(n),(p['key'],n,'premise within assumption')
  elif rule in ('I→','I¬'):
   a,b=refs
   assert rules[a][0]=='supuesto' and scopes(b)==scopes(a),(p['key'],n,'scope discharge')
   assert scopes(n)==scopes(a)-{(a,b)},(p['key'],n,'outside scope')
   expected=('→',forms[a],forms[b]) if rule=='I→' else ('¬',forms[a])
   assert F==expected,(p['key'],n,'wrong discharge formula',f,fmt(expected))
   if rule=='I¬':assert forms[b]==('atom','⊥'),(p['key'],n,'no absurd')
  else:
   assert all(j<n and scopes(j)<=scopes(n) for j in refs),(p['key'],n,'inaccessible',refs)
   R=[forms[j] for j in refs];ok=False
   if rule=='Rep':ok=len(R)==1 and F==R[0]
   elif rule=='I∧':ok=len(R)==2 and F==('∧',*R)
   elif rule=='E∧':ok=len(R)==1 and R[0][0]=='∧' and F in R[0][1:]
   elif rule=='I∨':ok=len(R)==1 and F[0]=='∨' and R[0] in F[1:]
   elif rule=='E→':ok=len(R)==2 and any(a[0]=='→' and a[1]==b and a[2]==F for a,b in itertools.permutations(R))
   elif rule=='E¬':ok=len(R)==2 and F==('atom','⊥') and any(a==('¬',b) for a,b in itertools.permutations(R))
   elif rule=='DN':ok=len(R)==1 and (R[0]==('¬',('¬',F)) or F==('¬',('¬',R[0])))
   elif rule=='EFSQ':ok=R==[('atom','⊥')]
   elif rule=='E∨':ok=len(R)==3 and any(d[0]=='∨' and a==('→',d[1],F) and b==('→',d[2],F) for d,a,b in itertools.permutations(R))
   assert ok,(p['key'],n,rule,f,refs)
  if p['g']=='1':assert rule in ('premisa','I∧','E∧','I∨','E∨','E→','DN','Rep')
  if p['g']=='5':assert rule!='Rep'
  if p['g']=='5' and p['label']=='b':assert rule not in ('I→','E→','I¬','E¬','DN','EFSQ')
 assert not scopes(rows[-1][0]),(p['key'],'final scope')
 # Goal and premises are read from the exercise statement, not inferred from proof.
 if p['g'] in ('1','3','4'):
  target=incisos('1.4-'+p['g'])[p['label']]
  target=re.split(r' (?:Transposición|Asociatividad|Silogismo|Modus|Regla|Definición)',target)[0]
  if '⊣⊢' in target:
   l,r=target.split('⊣⊢');l,r=(r,l) if p['direction'] else (l,r)
  else:l,r=target.split('⊢')
  goal=parse(r.strip());premises=[parse(z) for z in l.split(',') if z.strip()]
 else:
  goal=parse('ϕ→ϕ' if p['label']=='a' else 'ϕ∧ϕ');premises=[] if p['label']=='a' else [parse('ϕ')]
 assert [forms[n] for n,f,r in rows if rules[n][0]=='premisa']==premises,(p['key'],'premises')
 assert forms[rows[-1][0]]==goal,(p['key'],'goal',r)
 assert not counter(premises,goal),(p['key'],'semantic counterexample')
 p['intervals']=intervals
 return len(rows)

if __name__=='__main__':
 counts=[check_proof(p) for p in proofs]
 # Negative controls: wrong conjunction reference, inaccessible line, missing negation, self-reference.
 for key,line,formula,rule in [('1ci',7,None,'I∧ 4,6'),('3bi',5,None,'Rep 3'),('4ii',13,'¬(¬ϕ∨¬ψ)',None),('4ri',14,None,'I→ 10-14')]:
  bad=copy.deepcopy(next(p for p in proofs if p['key']==key));row=bad['rows'][line-1]
  if formula:row[1]=formula
  if rule:row[2]=rule
  try:check_proof(bad)
  except AssertionError:pass
  else:raise AssertionError(('negative control passed',key))
 (HERE/'pruebas.json').write_text(json.dumps(proofs,ensure_ascii=False,indent=2))
 (HERE/'correcciones_pruebas.json').write_text(json.dumps(corrections,ensure_ascii=False,indent=2))
 print({'proofs':len(proofs),'lines':sum(counts),'corrected_source_lines':len(corrections),'negative_controls':4})
