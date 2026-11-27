"""Check published proof blocks and selected finite semantic claims.

This is a bounded artifact check, not a proof of completeness of the notes.
"""
from pathlib import Path
import re, itertools, json

HERE=Path(__file__).resolve().parent
TEXT=(HERE/'banco_nuevo.md').read_text()

class Parser:
    def __init__(self,s):self.s=s.replace(' ','');self.i=0
    def parse(self):
        a=self.expr(0)
        assert self.i==len(self.s),(self.s,self.i)
        return a
    def expr(self,level):
        ops=['↔','→','∨','∧']
        if level==4:return self.atom()
        a=self.expr(level+1)
        while self.i<len(self.s) and self.s[self.i]==ops[level]:
            op=self.s[self.i];self.i+=1;b=self.expr(level if op=='→' else level+1);a=(op,a,b)
        return a
    def atom(self):
        c=self.s[self.i];self.i+=1
        if c=='¬':return ('¬',self.atom())
        if c in '∀∃':
            v=self.s[self.i];self.i+=1;return(c,v,self.atom())
        if c=='(':
            a=self.expr(0);assert self.s[self.i]==')',self.s;self.i+=1;return a
        if c=='⊥':return '⊥'
        s=c
        if c.isupper():
            while self.i<len(self.s) and self.s[self.i].islower():s+=self.s[self.i];self.i+=1
        return s

def P(s):return Parser(s).parse()
def substitute(a,var,const):
    if isinstance(a,str):return a[0]+a[1:].replace(var,const) if a and a[0].isupper() else a
    if a[0] in '∀∃':return a if a[1]==var else (a[0],a[1],substitute(a[2],var,const))
    return (a[0],*(substitute(x,var,const) for x in a[1:]))
def has(a,c):return c in repr(a)
def value(a,v):
    if isinstance(a,str):return False if a=='⊥' else v[a]
    if a[0]=='¬':return not value(a[1],v)
    x,y=value(a[1],v),value(a[2],v)
    return {'∧':x and y,'∨':x or y,'→':(not x)or y,'↔':x==y}[a[0]]
def vals(letters):return [dict(zip(letters,t)) for t in itertools.product([True,False],repeat=len(letters))]
def countermodels(premises,conclusion,letters):
    pp=list(map(P,premises));cc=P(conclusion)
    return [''.join('1' if v[x] else '0' for x in letters) for v in vals(letters) if all(value(a,v) for a in pp) and not value(cc,v)]

proof_count=0;line_count=0
for match in re.finditer(r'### (p\d+) \|.*?\n(.*?)(?=\n### |\Z)',TEXT,re.S):
    qid,body=match.groups()
    alias={'p33':'¬p∨¬q','p35':'¬p∨q','p39':'∃x(Qx∧Rx)'}.get(qid)
    for proof in re.findall(r'```text\n(.*?)\n```',body,re.S):
        history={};opens=[];premises=[];proof_count+=1
        for raw in proof.splitlines():
            m=re.match(r'^(\d+)\s+(.*?)\s{2,}(\S+)(?:\s+(.*))?$',raw)
            assert m,(qid,raw)
            ns,fs,rule,rs=m.groups();n=int(ns);depth=fs.count('│');fs=fs.replace('│','').strip()
            if alias:fs=re.sub(r'A',f'({alias})',fs)
            f=P(fs);refs=[int(x) for x in re.findall(r'\d+',rs or '')]
            if rule=='Supuesto':
                assert depth>=1 and depth<=len(opens)+1,(qid,n,'scope')
                opens=opens[:depth-1]+[n]
            else:opens=opens[:depth]
            scope=tuple(opens)
            def get(r,inside=False):
                row=history[r]
                if not inside:assert set(row['scope'])<=set(scope),(qid,n,'closed line',r)
                return row['f']
            if rule=='Premisa':
                assert depth==0;premises.append(f)
            elif rule=='Supuesto':pass
            elif rule=='I∧':assert f==('∧',get(refs[0]),get(refs[1])),(qid,n)
            elif rule=='E∧':
                a=get(refs[0]);assert a[0]=='∧' and f in a[1:],(qid,n)
            elif rule=='E→':
                a,b=map(get,refs);assert a==('→',b,f),(qid,n,'MP')
            elif rule in ['I→','I¬']:
                start,end=refs;first,last=get(start,True),get(end,True)
                assert history[start]['rule']=='Supuesto' and history[start]['scope']==scope+(start,),(qid,n,'discharge start')
                assert set(history[end]['scope'])<=set(scope+(start,)),(qid,n,'discharge end')
                if rule=='I→':assert f==('→',first,last),(qid,n)
                else:assert last=='⊥' and f==('¬',first),(qid,n)
            elif rule=='I∨':assert f[0]=='∨' and get(refs[0]) in f[1:],(qid,n)
            elif rule=='E∨':
                a,b,c=map(get,refs);assert a[0]=='∨' and b==('→',a[1],f) and c==('→',a[2],f),(qid,n)
            elif rule=='E¬':
                a,b=map(get,refs);assert f=='⊥' and (a==('¬',b) or b==('¬',a)),(qid,n)
            elif rule=='¬¬':assert get(refs[0])==('¬',('¬',f)),(qid,n)
            elif rule=='EFSQ':assert get(refs[0])=='⊥',(qid,n)
            elif rule=='Rep':assert get(refs[0])==f,(qid,n)
            elif rule in ['E∀','I∃','I∀']:
                a=get(refs[0]);quant,target=(a,f) if rule=='E∀' else (f,a)
                assert quant[0]==('∃' if rule=='I∃' else '∀'),(qid,n)
                candidates=[c for c in 'abc' if substitute(quant[2],quant[1],c)==target]
                assert candidates,(qid,n,'instance',a,f)
                if rule=='I∀':
                    c=candidates[0]
                    assert not has(quant[2],c) and all(not has(p,c) for p in premises+[history[o]['f'] for o in opens]),(qid,n,'fresh forall')
            elif rule=='E∃':
                a,b=map(get,refs);assert a[0]=='∃' and b[0]=='→' and b[2]==f,(qid,n)
                candidates=[c for c in 'abc' if substitute(a[2],a[1],c)==b[1]]
                assert candidates,(qid,n,'exist instance')
                c=candidates[0];assert not has(a[2],c) and not has(f,c) and all(not has(p,c) for p in premises+[history[o]['f'] for o in opens]),(qid,n,'fresh exists')
            else:raise AssertionError((qid,n,rule))
            history[n]={'f':f,'scope':scope,'rule':rule};line_count+=1

checks={}
checks['P09_tautologia']=not countermodels([], '((p→q)∧(q→r))→(p→r)','pqr')
checks['P22_contraejemplo_unico']=countermodels(['p→(q∨r)','q→s','¬s'],'¬p','pqrs')==['1010']
checks['P22_reparacion']=not countermodels(['p→(q∨r)','q→s','r→s','¬s'],'¬p','pqrs')
checks['P23_contexto']=not countermodels(['p→q','q→p'],'¬(p∧r)∨s↔(¬(q∧r)∨s)','pqrs')
checks['P27_equivalencia_condicional']=not countermodels([], '(p→p)↔(p→(p∨q))','pq')
checks['P32_inversa']=countermodels(['p→q'],'¬p→¬q','pq')==['01']
checks['P38_conjuncion_invalida']='1010' in countermodels(['p∨q','p→r','q→s'],'r∧s','pqrs')
gamma=['p→(q∨r)','q→s','r→s','¬s']
for i,witness in enumerate(['1000','1100','1010','1101']):
    checks[f'P50_premisa_{i+1}']=witness in countermodels(gamma[:i]+gamma[i+1:],'¬p','pqrs')
checks['P50_unico_modelo']=[''.join('1' if v[x] else '0' for x in 'pqrs') for v in vals('pqrs') if all(value(P(s),v) for s in gamma)]==['0000']

fnd='(p∧¬q∧r)∨(¬p∧q∧r)∨(¬p∧q∧¬r)'
simple='(p∧¬q∧r)∨(¬p∧q)'
fnc='(¬p∨¬q∨¬r)∧(¬p∨¬q∨r)∧(¬p∨q∨r)∧(p∨q∨¬r)∧(p∨q∨r)'
for label,f in [('FND',fnd),('simplificada',simple),('FNC',fnc)]:
    checks[f'P14_{label}']=[''.join('1' if v[x] else '0' for x in 'pqr') for v in vals('pqr') if value(P(f),v)]==['101','011','010']

vf=[tuple(v[x] for v in vals('pq')) for x in 'pq'];closure=set(vf)
while True:
    new=closure|{tuple((not x)or y for x,y in zip(a,b)) for a in closure for b in closure}
    if new==closure:break
    closure=new
checks['P16_seis_clases']=len(closure)==6 and closure=={tuple(value(P(s),v) for v in vals('pq')) for s in ['p','q','p→q','q→p','p∨q','p→p']}

# Read the eight printed P09 table rows, not a second handwritten table.
p09=TEXT.split('### p09 |')[1].split('### p10 |')[0]
rows=re.findall(r'^\| ([01]{3}) \| (.*?) \|$',p09,re.M)
checks['P09_tabla_publicada']=len(rows)==8
for triple,columns in rows:
    v=dict(zip('pqr',map(lambda x:x=='1',triple)))
    expected=[int(value(P(s),v)) for s in ['p→q','q→r','(p→q)∧(q→r)','p→r','((p→q)∧(q→r))→(p→r)']]
    checks['P09_fila_'+triple]=list(map(int,columns.split(' | ')))==expected

# Finite LPO countermodels and the witness-dependence claims.
D={0,1};R={(0,0),(1,1)}
checks['P40_testigos_distintos']=bool({0}) and bool({1}) and not ({0}&{1})
checks['P41_intercambio_invalido']=all(any((x,y) in R for x in D) for y in D) and not any(all((x,y) in R for y in D) for x in D)
checks['P42_diagonal']=all((x,x) in R for x in D) and not all((0,y) in R for y in D)
checks['P43_equivalencia_abierta']=(0 in D)==(0 in {0}) and (all(x in D for x in D)!=all(x in {0} for x in D))
assert all(checks.values()),[k for k,v in checks.items() if not v]
report={'derivaciones_publicadas':proof_count,'lineas_verificadas':line_count,'comprobaciones_semanticas':len(checks),'resultados':checks,'limite':'Control de bloques de prueba y casos finitos indicados; no certifica exhaustividad editorial ni demuestra los metateoremas generales.'}
(HERE/'verificacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='resultados'},ensure_ascii=False))
