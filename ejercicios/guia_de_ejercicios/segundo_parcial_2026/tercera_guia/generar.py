from pathlib import Path
import sys,re,json,hashlib
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from verificar import parse,ev,validate,tables
from datos_formalizacion import F
from datos_semantica import E,C,K,O
from datos_deduccion import N

def write(n,s): (HERE/n).write_text(s.strip()+'\n')
def setstr(v):
 if not v:return '∅'
 return '{'+', '.join('('+','.join(map(str,x))+')' if isinstance(x,tuple) else str(x) for x in sorted(v))+'}'
def model(D,I,g=None):
 s='**Modelo:** M=⟨D,I⟩; D='+setstr(D)+'.\n\n'
 constants=[f'I({k})={v}' for k,v in I.items() if k.islower()]
 if constants:s+='**Constantes:** '+ '; '.join(constants)+'.\n\n'
 for k,v in I.items():
  if k.isupper():s+=f'**Extensión {k}:** I({k})={setstr(v)}.\n\n'
 if g:s+='**Asignación dada:** '+', '.join(f'g({k})={v}' for k,v in g.items())+'.\n\n'
 return s
def table(fs,vs):
 s='| Fórmula | Valor |\n| --- | --- |\n'
 return s+''.join(f'| {f} | {"V (1)" if v else "F (0)"} |\n' for f,v in zip(fs,vs))+'\n'
def matrix(D,R):
 s='**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.\n\n'
 s+='| Origen / destino | '+' | '.join(map(str,D))+' |\n| --- | '+' | '.join('---' for _ in D)+' |\n'
 for x in D:s+='| x='+str(x)+' | '+' | '.join('V' if (x,y) in R else 'F' for y in D)+' |\n'
 return s+'\n'
fs='# Formalización: 28 casos resueltos\n\n**Cómo consultar:** reconocé el giro del castellano, buscá su código y usá el procedimiento con el diccionario de tu consigna. Las fórmulas con igual letra en ejercicios diferentes no necesariamente tienen el mismo significado.\n\n'
for i,(title,statement,dic,prem,res,why,control) in enumerate(F,1):
 fs+=f'## F{i:02d}. {title}\n\n**Enunciado:** {statement}\n\n**Dominio y diccionario:** {dic}\n\n**Cómo resolver:** {why}\n\n'
 fs+='| Parte | Formalización |\n| --- | --- |\n'
 for j,f in enumerate(prem,1):fs+=f'| Premisa {j} | {f} |\n'
 fs+=f'| {"Conclusión" if prem else "Resultado"} | {res} |\n\n**Control:** {control}\n\n'
write('formalizacion.md',fs)
s='# Semántica: 20 evaluaciones paso a paso\n\n**Cómo consultar:** con un modelo dado no elegís pertenencias nuevas. Buscá el patrón: fila, columna, diagonal, condición, negación o asignación. EV01–EV10 usan los datos del modelo del repaso y muestran distintos recorridos.\n\n'
for i,(t,f,v,why,D,I,g) in enumerate(E,1):
 assert ev(parse(f),D,I,g)==v,(i,t)
 s+=f'## EV{i:02d}. {t}\n\n**Consigna:** evaluar {f} en el siguiente modelo.\n\n'+model(D,I,g)
 if i in [1,2,3,6,11,12,13] and 'R' in I:s+=matrix(D,I['R'])
 s+='**Resolución:** '+why+'\n\n'+table([f],[v])

write('evaluacion.md',s)
s='# Construcción: 28 pedidos de primera V y segunda F\n\n**Cómo consultar:** A y B son las dos fórmulas de la consigna. Las dos se evalúan en el mismo modelo. Para adaptar un modelo, mantené las condiciones sobre pertenencias y flechas; si agregás objetos, revisá otra vez todos los cuantificadores. En CM24–CM28 el pedido es imposible; la justificación explica el conflicto general.\n\n'
for i,(t,a,b,D,I,why) in enumerate(C,1):
 s+=f'## CM{i:02d}. {t}\n\n| Pedido | Fórmula |\n| --- | --- |\n| A verdadera | {a} |\n| B falsa | {b} |\n\n**Decisión y resolución:** {why}\n\n'
 if D is not None:
  assert ev(parse(a),D,I) and not ev(parse(b),D,I),(i,t)
  s+=model(D,I)+table([a,b],[True,False])

 else:s+='**Resultado:** no existe un modelo con A V y B F. La razón anterior vale para cualquier interpretación con dominio no vacío; no se basa sólo en probar dominios pequeños.\n\n'
write('construccion.md',s)
s='# Clasificación y conjuntos: variantes del repaso\n\n## CL. Cómo distinguir los tres resultados\n\nUna fórmula es contingente si admite un modelo V y otro F. Es verdad lógica si siempre es V; falsedad lógica si siempre es F. Los ejemplos no bastan para las dos últimas: la explicación debe cubrir todos los modelos. CL01–CL12 recorren los incisos a–l del ejercicio 3 del repaso.\n\n'
for i,(t,f,V,Ff,why) in enumerate(K,1):
 s+=f'## CL{i:02d}. {t}\n\n**Fórmula:** {f}\n\n**Cómo decidir:** {why}\n\n'
 for word,m,w in [('verdadero',V,True),('falso',Ff,False)]:
  if m:
   D,I=m;assert ev(parse(f),D,I)==w
   s+=f'**Modelo {word}:**\n\n'+model(D,I)+table([f],[w])
 s+='**Clasificación:** '+('contingente: se exhibieron ambos valores.' if V and Ff else 'verdad lógica; no hay modelo falso.' if V else 'falsedad lógica; no hay modelo verdadero.')+'\n\n'
s+='## CO. Construir para varias oraciones\n\nPara un conjunto, todas las oraciones deben ser V juntas en un único modelo. Para el segundo pedido, “al menos una falsa”, basta una F: no se requiere que todas fallen. CO01 y CO02 desarrollan los grupos 4(a) y 4(b) del repaso.\n\n'
for i,(t,forms,yes,no,why) in enumerate(O,1):
 s+=f'## CO{i:02d}. {t}\n\n**Consigna:** un modelo con todas V y otro con al menos una F, de ser posible.\n\n'
 s+='| Oración | Fórmula |\n| --- | --- |\n'+''.join(f'| ({j}) | {f} |\n' for j,f in enumerate(forms,1))+'\n'
 s+='**Resolución:** '+why+'\n\n'
 if yes:
  D,I=yes; vals=[ev(parse(f),D,I) for f in forms];assert all(vals)
  s+='**Modelo donde todas son V:**\n\n'+model(D,I)+table(forms,vals)
 else:s+='**Todas V:** imposible por el conflicto explicado.\n\n'
 D,I=no;vals=[ev(parse(f),D,I) for f in forms];assert not all(vals)
 s+='**Modelo donde al menos una es F:**\n\n'+model(D,I)+table(forms,vals)
write('clasificacion.md',s)
s='# Deducción natural: 24 pruebas completas\n\n**Cómo consultar:** DN01–DN09: instanciar y generalizar; DN10–DN12: trabajar con supuestos; DN13–DN20: eliminar existenciales; DN21–DN24: negaciones y casos. Cada tabla muestra reglas, referencias y supuestos todavía abiertos. Elegí el molde por la forma, no por las letras.\n\n'
proofcount=0;lines=0
for i,(t,goal,plan,proof,control) in enumerate(N,1):
 s+=f'## DN{i:02d}. {t}\n\n**Consigna:** {goal}\n\n**Plan y reglas necesarias:** {plan}\n\n'
 s+='| Línea | Fórmula | Regla | Abiertos |\n| --- | --- | --- | --- |\n'
 stack=[]; rows=[]
 for j,line in enumerate(proof.splitlines(),1):
  f,r=line.split(';')
  if r=='Supuesto':stack.append(j)
  if r.startswith(('I→','I¬')):stack.pop()
  o=','.join(map(str,stack)) or '—'
  rows.append((j,f,r,o));s+=f'| {j} | {f} | {r} | {o} |\n'
 validate(rows);proofcount+=1;lines+=len(rows)
 # Exact sequent match, not just rule correctness.
 premises,conclusion=goal.split('⊢')
 assert [parse(f.strip()) for f in premises.split(',')]==[parse(f) for _,f,r,_ in rows if r=='Premisa']
 assert parse(conclusion.strip())==parse(rows[-1][1])
 s+='\n**Control de cierre:** '+control+'\n\n'
write('deduccion.md',s)
for _,rows in tables((HERE/'consulta_deduccion.md').read_text()):validate(rows)
manifest={'counts':{'formalizacion':len(F),'evaluacion':len(E),'construccion':len(C),'clasificacion':len(K),'conjuntos':len(O),'deduccion':len(N)},'total_cases':len(F)+len(E)+len(C)+len(K)+len(O)+len(N),'proof_tables_bank':proofcount,'proof_lines_bank':lines}
manifest['files']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.glob('*.md') if p.name!='README.md'}
(HERE/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(manifest,ensure_ascii=False))
