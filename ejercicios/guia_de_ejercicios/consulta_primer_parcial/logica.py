from pathlib import Path
import re,itertools
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
SOURCE=(ROOT/'bibliografia/practica/guia_de_ejercicios.md').read_text()
def parse(s):
 t=re.findall(r'[a-zA-Zϕψχ][₀-₉]*|[¬∧∨→↔⊥()]|tonk',s)
 assert ''.join(t)==re.sub(r'\s','',s),('Tokens',s,t)
 i=0
 def exp(n=0):
  nonlocal i
  a=t[i];i+=1
  if a=='¬':x=('¬',exp(5))
  elif a=='(':
   x=exp();assert t[i]==')',s;i+=1
  else:x=('atom',a)
  prec={'↔':1,'→':2,'∨':3,'∧':4}
  while i<len(t) and prec.get(t[i],-1)>=n:
   op=t[i];p=prec[op];i+=1;x=(op,x,exp(p if op=='→' else p+1))
  return x
 x=exp();assert i==len(t),(s,t[i:]);return x

def fmt(x):
 if x[0]=='atom':return x[1]
 if x[0]=='¬':return '¬'+fmt(x[1])
 return '('+fmt(x[1])+x[0]+fmt(x[2])+')'
def atoms(x):
 if x[0]=='atom':return set() if x[1]=='⊥' else {x[1]}
 return set().union(*(atoms(y) for y in x[1:]))
def ev(x,v):
 if x[0]=='atom':return False if x[1]=='⊥' else bool(v[x[1]])
 a=ev(x[1],v)
 if x[0]=='¬':return not a
 b=ev(x[2],v)
 return {'∧':a and b,'∨':a or b,'→':not a or b,'↔':a==b}[x[0]]
def vals(xs):
 aa=sorted(set().union(*(atoms(x) for x in xs)))
 return [dict(zip(aa,r)) for r in itertools.product((1,0),repeat=len(aa))]
def counter(ps,c):return [v for v in vals(ps+[c]) if all(ev(p,v) for p in ps) and not ev(c,v)]
def exercise(key):return SOURCE.split(f'<span id="ej-{key}"></span>',1)[1].split('<span id="ej-',1)[0].split('## Soluciones',1)[0]
def incisos(key):return dict(re.findall(r'^\*\*([a-zñ])\)\*\* ([^\n]+)',exercise(key),re.M))
def card(id,title,ref,body,group=None):
 return (f'## {group}\n' if group else '')+f'### {id} | {title} | {ref}\n\n{body.strip()}\n\n'
def table(head,rows):return '\n'.join(['| '+' | '.join(head)+' |','|'+'|'.join(['---']*len(head))+'|']+['| '+' | '.join(map(str,r))+' |' for r in rows])
