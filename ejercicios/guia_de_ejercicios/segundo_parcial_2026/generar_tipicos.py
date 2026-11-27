"""Añade el bloque final y traslada modelos 3–4 sin duplicarlos en el imprimible."""
from pathlib import Path
import re,json,itertools,hashlib
from markdown.extensions.toc import slugify
from verificar import parse,ev,validate,tables
from formato_formulas import latex_formula
from tipicos_datos import FORM,EVAL,CLASS,SETS,PAIRS
H=Path(__file__).resolve().parent
CHECKS=[];INDEX=[];ITEMS=[]
def inline(f):return '$'+latex_formula(f)+'$'
def display(f):return '$$\n'+latex_formula(f)+'\n$$\n\n'
def blocktex(s):return '$$\n'+s+'\n$$\n\n'
def formula(a):
 op=a[0]
 if op=='atom':return a[1]+''.join(a[2])
 if op=='⊥':return '⊥'
 if op=='¬':return '¬'+formula(a[1])
 if op in ['∀','∃']:return op+a[1]+formula(a[2])
 return '('+formula(a[1])+op+formula(a[2])+')'
def fmt(f,image=False):return f.translate(str.maketrans({'a':'a₁','b':'a₂','c':'a₃'})) if image else f
def valword(v):return 'V' if v else 'F'
def predspec(a,out=None):
 out={} if out is None else out
 if a[0]=='atom':
  if a[1] in out:assert out[a[1]]==len(a[2])
  out[a[1]]=len(a[2])
 elif a[0] in ('∀','∃'):predspec(a[2],out)
 elif a[0]!='⊥':
  for c in a[1:]:predspec(c,out)
 return out
def constants(a,bound=frozenset()):
 if a[0]=='atom':return set(a[2])-bound
 if a[0]=='⊥':return set()
 if a[0] in ['∀','∃']:return constants(a[2],bound|{a[1]})
 return set().union(*(constants(c,bound) for c in a[1:]))
def find_model(fs,vs,maxn=2):
 asts=[parse(f) for f in fs];ps={}
 for a in asts:predspec(a,ps)
 cs=sorted(set().union(*(constants(a) for a in asts)))
 for n in range(1,maxn+1):
  D=list(range(1,n+1));opts=[];keys=sorted(ps)
  for k in keys:
   base=D if ps[k]==1 else list(itertools.product(D,repeat=ps[k]))
   opts.append([set(x for j,x in enumerate(base) if mask>>j&1) for mask in range(2**len(base))])
  for exts in itertools.product(*opts):
   for cvals in itertools.product(D,repeat=len(cs)):
    I={**dict(zip(keys,exts)),**dict(zip(cs,cvals))}
    if all(ev(a,D,I)==v for a,v in zip(asts,vs)):return D,I
 return None

def model(D,I,image=False):
 def collection(v):
  if not v:return r'\emptyset'
  return r'\lbrace '+', '.join((r'\langle '+','.join(map(str,x))+r'\rangle') if isinstance(x,tuple) else str(x) for x in sorted(v))+r'\rbrace'
 lines=['D &= '+collection(D)]
 for k in sorted(I,key=lambda x:(x.isupper(),x)):
  label=latex_formula(fmt(k,image));value=collection(I[k]) if isinstance(I[k],set) else str(I[k])
  if isinstance(I[k],set) and len(I[k])>3 and all(isinstance(v,tuple) for v in I[k]):
   parts=[r'\langle '+','.join(map(str,v))+r'\rangle' for v in sorted(I[k])]
   value=r'\lbrace '+(r'\\[3pt] &\quad ').join(', '.join(parts[j:j+3])+(',' if j+3<len(parts) else '') for j in range(0,len(parts),3))+r'\rbrace'
  lines.append('I('+label+') &= '+value)
 return blocktex(r'\begin{aligned}'+(r'\\[3pt]'+'\n').join(lines)+r'\end{aligned}')

def explain(a,D,I,g=None,image=False):
 """Deriva la verdad con cláusulas; visita todos los casos que exige el cuantificador."""
 g={} if g is None else g;op=a[0];v=ev(a,D,I,g);f=inline(fmt(formula(a),image))
 def sub(c,env=None):return explain(c,D,I,g if env is None else env,image)
 scope=', '.join(f'{k}={d}' for k,d in g.items())
 prefix=('Con '+scope+', ') if scope else ''
 if op=='atom':
  vals=tuple(g[t] if t in g else I[t] for t in a[2]);obj=vals[0] if len(vals)==1 else vals
  objtext=str(obj) if isinstance(obj,int) else '('+','.join(map(str,obj))+')'
  return [prefix+f+' es **'+valword(v)+'**: '+objtext+(' pertenece' if v else ' no pertenece')+' a '+inline('I('+a[1]+')')+'.']
 if op=='¬':return sub(a[1])+[prefix+'la negación invierte '+valword(not v)+' a **'+valword(v)+'**.']
 if op in ('∀','∃'):
  vv=[ev(a[2],D,I,{**g,a[1]:d}) for d in D]
  if (op=='∃' and v) or (op=='∀' and not v):
   d=D[vv.index(v)];role='testigo' if op=='∃' else 'contraejemplo'
   return [prefix+'para '+f+', elegí '+inline(a[1]+'='+str(d))+' como '+role+'.']+sub(a[2],{**g,a[1]:d})+[('Una instancia verdadera basta para el existencial' if op=='∃' else 'Una instancia falsa basta para refutar el universal')+': **'+valword(v)+'**.']
  # All branches are necessary: explicitly derive each instance, with the assigned object named.
  lines=[prefix+('el universal exige verificar todos los objetos' if op=='∀' else 'para descartar la existencia hay que descartar todos los candidatos')+'.']
  for d in D:lines+=sub(a[2],{**g,a[1]:d})
  lines.append('Las instancias para '+', '.join(f'{a[1]}={d}: {valword(x)}' for d,x in zip(D,vv))+' dan **'+valword(v)+'** a '+f+'.')
  return lines
 left=ev(a[1],D,I,g);right=ev(a[2],D,I,g)
 if op=='∧' and not v:
  c=a[1] if not left else a[2];return sub(c)+[prefix+'esa parte falsa basta para que la conjunción sea **F**.']
 if op=='∨' and v:
  c=a[1] if left else a[2];return sub(c)+[prefix+'ese disyunto verdadero basta para que la disyunción sea **V**.']
 if op=='→' and not left:return sub(a[1])+[prefix+'el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.']
 rule={'∧':'La conjunción exige ambos miembros verdaderos','∨':'La disyunción es falsa sólo si ambos miembros son falsos','→':'El condicional sólo es falso con antecedente V y consecuente F','↔':'El bicondicional exige que coincidan ambos valores'}[op]
 return sub(a[1])+sub(a[2])+[prefix+rule+f': {valword(left)} {op} {valword(right)} da **{valword(v)}**.']

def resolution(f,D,I,want,label,image=False):
 actual=ev(parse(f),D,I);assert actual==want,(label,f,actual,want)
 CHECKS.append(dict(id=label,formula=f,D=D,I={k:sorted(v) if isinstance(v,set) else v for k,v in I.items()},expected=want))
 return '\n'.join(str(i)+'. '+s[0].upper()+s[1:] for i,s in enumerate(explain(parse(f),D,I,image=image),1))+'\n\n**Resultado: '+('verdadera' if want else 'falsa')+'.**\n\n'

def heading(file,code,title,shape='',group=''):
 text=code+' · '+title;INDEX.append(dict(file=file,id=slugify(text,'-'),code=code,title=title,shape=shape,group=group));ITEMS.append(code)
 return '\n### '+text+'\n\n'
def write(file,text):
 text=re.sub(r'(?<!\n)\n(?=#{1,4} )','\n\n',text)
 (H/file).write_text(text.rstrip()+'\n')
def proof(rows):
 validate([(i,f,r,o) for i,(f,r,o) in enumerate(rows,1)])
 return '| Línea | Fórmula | Regla y referencias | Abiertos |\n| --- | --- | --- | --- |\n'+''.join(f'| {i} | {f} | {r} | {o} |\n' for i,(f,r,o) in enumerate(rows,1))+'\n'

def build():
 CHECKS.clear();INDEX.clear();ITEMS.clear()
 # Base generator has just emitted the complete models file. Move the two exact groups.
 s=(H/'aumentada_modelos.md').read_text();m3=re.search(r'(?m)^## Verdad en un modelo · Ejercicio 3 .*?(?=^## Verdad en un modelo · Ejercicio 4 )',s,re.S)[0];m4=re.search(r'(?m)^## Verdad en un modelo · Ejercicio 4 .*?(?=^## Verdad en un modelo · Ejercicio 5 )',s,re.S)[0]
 write('aumentada_modelos.md',s.replace(m3,'').replace(m4,''))
 # Formalization: two reference arguments and 25 new complete translations.
 file='tipicos_formalizacion.md';out='# Formalización de argumentos\n\n## Separar premisas y conclusión\n\nLa palabra “por tanto” marca qué se quiere concluir. Un “si” dentro de esa conclusión no agrega una premisa: introduce un antecedente que debe quedar dentro de los paréntesis. “Todos los A son B” se escribe con un condicional; “algunos A son B”, con una conjunción bajo el existencial.\n\n'
 examples=[('F-base-1','Animales en extinción','Algunos animales están en extinción. Si están en extinción, no están a salvo. Por lo tanto, algunos animales no están a salvo.','Seres; Ax: animal; Ex: está en extinción; Sx: está a salvo.',['∃x(Ax∧Ex)','∀x(Ex→¬Sx)'],'∃x(Ax∧¬Sx)','La segunda oración elide el sujeto. Aquí se lee “todo ser que está en extinción no está a salvo”. Si se la restringe a animales, también es adecuada ∀x((Ax∧Ex)→¬Sx). Elegí una lectura y explicitala; ambas permiten la conclusión.'),('F-base-2','Moby Dick y dos condicionales','Todas las ballenas son mamíferos. Por ende, si Moby Dick es una ballena, entonces, si todos los mamíferos son vertebrados, Moby Dick es vertebrado.','Animales; Bx: ballena; Mx: mamífero; Vx: vertebrado; m: Moby Dick.',['∀x(Bx→Mx)'],'Bm→(∀x(Mx→Vx)→Vm)','Hay una sola premisa. La conclusión completa empieza en “si Moby Dick…”. Primero armá el condicional interior ∀x(Mx→Vx)→Vm y después anteponé Bm→. No reemplaces esa conclusión por Vm.')]
 for code,t,en,di,ps,c,decision in examples+[(f'F{i:02}',*r) for i,r in enumerate(FORM,1)]:
  out+=heading(file,code,t,('Dos “si” en la conclusión' if c.count('→')>=3 else 'Premisas universales y conclusión condicional' if '→' in c else 'Un mismo testigo en premisas y conclusión'),'Formalización')
  out+='**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «'+en+'»\n\n**Dominio y diccionario:** '+di+'\n\n**Resolución paso a paso**\n\n1. '+decision+'\n2. Traducí las afirmaciones dadas como premisas:\n\n'
  for j,f in enumerate(ps,1):out+=f'**Premisa {j}**\n\n'+display(f)
  out+='3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:\n\n'+display(c)+'**Control:** '+('La conclusión es condicional: no afirma por sí sola el consecuente.' if '→' in c else 'La misma variable une las propiedades del individuo cuya existencia se concluye.')+'\n\n'
  for f in ps+[c]:parse(f)
 write(file,out)
 # Evaluation: exact supplied image plus 25 complete three-formula exercises.
 file='tipicos_evaluacion.md';out='# Evaluar valores de verdad en un modelo\n\n## Leer el modelo antes de calcular\n\nEl dominio enumera los objetos; I(P) enumera los que tienen P; I(R) enumera pares ordenados. Rxy se lee desde x hacia y: la fila representa el origen y la columna el destino. Un universal recorre todo el dominio; un existencial necesita un testigo. Para refutar ∃ hay que descartar todos los candidatos. Para refutar ∀ alcanza un contraejemplo.\n\nEn las matrices, 1 significa que el par pertenece a R y 0 que no pertenece. Las constantes nombran objetos según I: su subíndice no determina por sí solo su interpretación.\n\n'
 evals=[('EV-base','Modelo de referencia: tres objetos',{2},{(1,1),(1,2),(1,3),(3,2)},['¬∃x∀yRxy','∃x(Px→∀y¬Rxy)','∃xRxb'])]+[(f'EV{i:02}',*r) for i,r in enumerate(EVAL,1)]
 for code,t,P,R,fs in evals:
  D=[1,2,3];I=dict(a=1,b=2,c=3,P=P,R=R)
  if code=='EV25':I.update(a=3,b=1,c=2)
  out+=heading(file,code,t,' / '.join(fmt(f,True) for f in fs),'Evaluación')
  out+='**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.\n\n'+model(D,I,True)
  out+='| R: origen / destino | 1 | 2 | 3 |\n| --- | --- | --- | --- |\n'
  for x in D:out+='| '+str(x)+' | '+' | '.join(str(int((x,y) in R)) for y in D)+' |\n'
  out+='\n'
  for j,f in enumerate(fs,1):out+=f'**({j})**\n\n'+display(fmt(f,True))+resolution(f,D,I,ev(parse(f),D,I),code+'-'+str(j),True)
 write(file,out)
 # Original groups move with all old extras; append 25 additional exercises to each.
 for file,group,base,data,first in [('tipicos_clasificacion.md','Clasificación',m3,CLASS,7),('tipicos_conjuntos.md','Conjuntos',m4,SETS,6)]:
  title='Modelo verdadero, modelo falso y clasificación' if group=='Clasificación' else 'Un modelo común para varias oraciones'
  out='# '+title+'\n\n'+base
  for match in re.finditer(r'^### (.+)$',base,re.M):
   t=match[1];INDEX.append(dict(file=file,id=slugify(t,'-'),code=('G3-' if group=='Clasificación' else 'G4-')+t.split(')')[0],title=t,shape='',group=group+' · guía y extras conservados'))
  for j,row in enumerate(data,first):
   code=('CL' if group=='Clasificación' else 'CO')+f'{j-first+1:02}';t=row[0]
   # Preserve local extra numbering while adding an unambiguous index identifier.
   head=f'extra-{j}) {code} · {t}';out+='\n### '+head+'\n\n';INDEX.append(dict(file=file,id=slugify(head,'-'),code=code,title=t,shape=row[1] if isinstance(row[1],str) else ' ; '.join(row[1]),group=group));ITEMS.append(code)
   if group=='Clasificación':
    _,f,reason=row;out+='**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.\n\n'+display(f)
    true=find_model([f],[True]);false=find_model([f],[False])
    if reason:
     invalid=reason.startswith('FALSA:');assert (true is None) if invalid else (false is None)
     out+='**Por qué uno de los modelos es imposible:** '+reason.removeprefix('FALSA: ')+'\n\n'
    else:assert true and false,(code,f)
    for label,want,found in [('Modelo verdadero',True,true),('Modelo falso',False,false)]:
     if found:
      D,I=found;out+='**'+label+'**\n\n'+model(D,I)+resolution(f,D,I,want,code+(' V' if want else ' F'))
    result='contingente' if true and false else 'verdad lógica' if true else 'falsedad lógica (insatisfacible)'
    out+='**Clasificación: '+result+'.** '+('Los dos modelos muestran que puede ser verdadera y falsa.' if true and false else 'La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.')+'\n\n'
   else:
    _,fs,sat,why=row;out+='**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.\n\n'
    for k,f in enumerate(fs,1):out+=f'**Oración {k}**\n\n'+display(f)
    out+='**Cómo elegir el modelo:** '+why.removeprefix('AMBAS VÁLIDAS: ')+'\n\n';found=find_model(fs,[True]*len(fs));assert bool(found)==sat,code
    if found:
     D,I=found;out+='**Modelo común**\n\n'+model(D,I)
     for k,f in enumerate(fs,1):out+=f'**Verificación de la oración {k}**\n\n'+resolution(f,D,I,True,code+' común '+str(k))
    else:out+='**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.\n\n'
    false=find_model(['∧'.join('('+f+')' for f in fs)],[False])
    if false:
     D,I=false;out+='**Modelo donde falla al menos una**\n\n'+model(D,I);k=next(i for i,f in enumerate(fs) if not ev(parse(f),D,I))
     out+=f'La oración {k+1} ya es falsa; la consigna no exige que lo sean todas.\n\n'+resolution(fs[k],D,I,False,code+' falla '+str(k+1))
    else:assert why.startswith('AMBAS VÁLIDAS:');out+='**No hay modelo donde falle alguna:** cada oración es una verdad lógica, como se justificó arriba.\n\n'
    out+='**Clasificación del conjunto: '+('satisfacible' if sat else 'insatisfacible')+'.**\n\n'
  write(file,out)
 # 50 paired construction exercises.
 file='tipicos_construccion.md';out='''# Construir un modelo: primera verdadera y segunda falsa\n\n## Procedimiento para imponer ambos valores\n\nLa consigna pide **un solo modelo**: el dominio y las interpretaciones deben ser los mismos al verificar las dos fórmulas. Hacer la primera verdadera en un modelo y la segunda falsa en otro no resuelve este ejercicio.\n\n1. Separá las dos exigencias: φ debe ser V y ψ debe ser F. Es equivalente a buscar un modelo de φ∧¬ψ.\n2. Convertí cada exigencia en condiciones sobre objetos, propiedades y pares. Si ψ es un universal, elegí una instancia falsa; si es un existencial, eliminá todos los testigos posibles.\n3. Empezá con uno o dos objetos. Agregá otro si necesitás distinguir propiedades incompatibles o separar una fila de una columna. Elegí qué nombres designan cada objeto.\n4. Escribí el dominio y todas las interpretaciones usadas. Lo que no figura en la extensión de un predicado es falso.\n5. Volvé a evaluar ambas fórmulas completas en ese único modelo. La comprobación final debe dar V y F, en ese orden.\n\n| Si necesitás… | Qué imponer en el modelo |
| --- | --- |
| ∀x A verdadera | Cada objeto debe satisfacer A. |
| ∀x A falsa | Elegí un objeto que no satisfaga A. |
| ∃x A verdadera | Elegí un objeto que satisfaga A. |
| ∃x A falsa | Ningún objeto puede satisfacer A. |
| A→B falsa | A verdadera y B falsa simultáneamente. |
| A→B verdadera | A falsa o B verdadera; no exige ambos verdaderos. |
| A∧B verdadera | Ambas verdaderas. |
| A∨B falsa | Ambas falsas. |
| A↔B falsa | Valores distintos para A y B. |
\nSi las condiciones se contradicen, no inventes un modelo. Por ejemplo, no puede hacerse ∀xPx verdadera y ∃xPx falsa en un dominio no vacío: el universal da P a cualquier objeto, que sirve de testigo. Los 50 ejercicios siguientes sí admiten un modelo con los valores pedidos.\n\n'''
 for i,(t,f,g,why) in enumerate(PAIRS,1):
  code=f'CM{i:02}';out+=heading(file,code,t,f+' V / '+g+' F','Primera V y segunda F')
  out+='**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.\n\n**Primera fórmula: debe ser V**\n\n'+display(f)+'**Segunda fórmula: debe ser F**\n\n'+display(g)+'**Decisión de construcción:** '+why+'\n\n'
  found=find_model([f,g],[True,False]);assert found,(code,f,g);D,I=found
  out+='**Modelo único**\n\n'+model(D,I)+'**Verificar la primera fórmula**\n\n'+resolution(f,D,I,True,code+' primera')+'**Verificar la segunda fórmula**\n\n'+resolution(g,D,I,False,code+' segunda')+'**Control final:** el mismo modelo da **V / F**.\n\n'
 write(file,out)
 # Two exact class derivations, with the course's conditional form of existential elimination.
 file='tipicos_deduccion.md';out='# Deducción natural: usar las cuatro reglas de cuantificadores\n\n## Elegir la regla y cuidar la constante\n\nE∀ permite pasar de un universal a una instancia; I∃ pasa de una instancia a una existencia. Las restricciones aparecen al generalizar con I∀ y al eliminar un existencial con E∃. Las premisas permanecen disponibles durante toda la prueba. La columna “Abiertos” enumera sólo los supuestos auxiliares todavía activos.\n\n'
 out+=heading(file,'DN01','Reunir dos universales','∀xAx∧∀xBx ⊢ ∀x(Ax∧Bx)','Deducción natural')
 out+='**Enunciado:** Pruebe el razonamiento mediante deducción natural.\n\n'+display('∀xAx∧∀xBx ⊢ ∀x(Ax∧Bx)')+'**Cómo decidir los pasos:** La meta es universal. Tomá una constante a que no aparezca en las premisas y obtené Aa∧Ba sin abrir ningún supuesto sobre a. La premisa es una conjunción: primero separá sus dos universales, luego instanciá ambos con la misma constante.\n\n'
 rows=[('∀xAx∧∀xBx','premisa','—'),('∀xAx','E∧ 1','—'),('∀xBx','E∧ 1','—'),('Aa','E∀ 2','—'),('Ba','E∀ 3','—'),('Aa∧Ba','I∧ 4,5','—'),('∀x(Ax∧Bx)','I∀ 6','—')]
 out+=proof(rows)+'1. Las líneas 2 y 3 separan información ya afirmada: no son supuestos nuevos.\n2. En 4 y 5 elegís el mismo a; por eso podés reunir Aa y Ba en 6. Usar Aa y Bb no daría la conjunción sobre un mismo objeto.\n3. I∀ es lícita en 7 porque a no aparece en la premisa ni en supuestos auxiliares abiertos. Aa∧Ba se obtuvo de leyes generales, sin atribuirle a a una propiedad especial.\n\n'
 out+=heading(file,'DN02','Eliminar una existencia mediante un condicional','∀x(Ax→Bx), ∃xAx ⊢ ∃xBx','Deducción natural')
 out+='**Enunciado:** Pruebe el razonamiento mediante deducción natural.\n\n'+display('∀x(Ax→Bx), ∃xAx ⊢ ∃xBx')+'**Qué se sabe:** hay algún A, pero no se conoce su identidad. La universal dice qué ocurre con cualquier A. Trabajá temporalmente con Aa y obtené una conclusión que ya no nombre a ese individuo.\n\n'
 rows=[('∀x(Ax→Bx)','premisa','—'),('∃xAx','premisa','—'),('Aa→Ba','E∀ 1','—'),('Aa','supuesto','4'),('Ba','E→ 3,4','4'),('∃xBx','I∃ 5','4'),('Aa→∃xBx','I→ 4-6','—'),('∃xBx','E∃ 2,7','—')]
 out+=proof(rows)+r'''**Por qué funciona cada etapa**

1. **Línea 3:** E∀ permite sustituir x por a en Ax→Bx. Así se obtiene Aa→Ba. No se afirmó Aa: la línea sigue siendo un condicional.
2. **Línea 4:** Aa se abre como supuesto auxiliar. No se obtiene de ∃xAx por instanciación directa. Es el comienzo del razonamiento “si este individuo cualquiera fuera A…”.
3. **Líneas 5–6:** combiná el supuesto Aa con el condicional para obtener Ba; luego I∃ permite concluir ∃xBx. Esta línea todavía depende del supuesto 4.
4. **Línea 7:** I→ descarga el supuesto 4. La línea 6 deja de estar disponible por sí sola fuera del subargumento; lo que conservás es Aa→∃xBx.
5. **Línea 8:** E∃ combina la existencia de algún A, línea 2, con el hecho de que desde un A arbitrario se llega a ∃xBx, línea 7. Ahora la conclusión ya no depende del supuesto 4.

**La regla E∃ usada en esta prueba**

$$
\frac{\exists x\,\varphi(x)\qquad \varphi(a)\to\psi}{\psi}
$$

La constante auxiliar a no debe aparecer en las premisas ni en otros supuestos que permanezcan abiertos; tampoco debe estar ya en la matriz φ(x) ni aparecer en la conclusión ψ. En este ejercicio φ(x) es Ax y ψ es ∃xBx: se cumplen las condiciones.

**¿Por qué se puede usar a en la línea 3 antes de abrir el supuesto?** La restricción no prohíbe que a aparezca en una línea derivada por E∀. Aa→Ba proviene de una ley universal y no aporta información particular sobre quién es a. La constante sigue siendo arbitraria respecto de las premisas. Por eso la prueba de ocho líneas es correcta; también sería válido abrir Aa antes de obtener Aa→Ba.

**¿Por qué no terminar en la línea 6?** Porque allí sigue abierto Aa. Esa línea demuestra qué se sigue de ese supuesto, no todavía qué se sigue sólo de las premisas. Las líneas 7 y 8 realizan los dos pasos que faltan en el formato de esta cátedra.

**¿Por qué no concluir Ba con E∃?** Ba todavía contiene a y violaría la condición de independencia. Por ejemplo, en D={1,2}, A=B={1} y a=2, las premisas son verdaderas pero Ba es falsa. El existencial asegura algún B; no asegura que un individuo nombrado de antemano sea B.

**¿Por qué no aplicar I∀ a Ba en la línea 5?** Porque el supuesto Aa sigue abierto y contiene a. Ese objeto fue considerado como A, no como un individuo cualquiera sin condiciones. La conclusión ∀xBx no está justificada: en el mismo modelo A=B={1}, el objeto 2 no es B.

**Diferencia con la presentación en una sola caja:** algunos sistemas escriben E∃ citando directamente la existencia y el subargumento 4–6. Aquí el cierre se escribe explícitamente en dos pasos: I→ produce la línea 7 y E∃ usa 2 y 7. Son presentaciones distintas del mismo razonamiento; para estos ejercicios se conserva la forma de ocho líneas.

**Control de las cuatro reglas en esta prueba:** E∀ se aplica en 3; I∃ en 6; E∃ en 8. I∀ no hace falta. No es obligatorio usar las cuatro reglas en toda demostración.
'''
 # Make semantic counterexample an aligned model block rather than an inline definition.
 out=out.replace('Por ejemplo, en D={1,2}, A=B={1} y a=2, las premisas son verdaderas pero Ba es falsa.','Por ejemplo, en el siguiente modelo las premisas son verdaderas pero Ba es falsa.\n\n'+model([1,2],dict(A={1},B={1},a=2)))
 out=out.replace('en el mismo modelo A=B={1}, el objeto 2 no es B.','en el mismo modelo, el objeto 2 no es B.')
 write(file,out)
 # All exercise IDs are indexed, including the moved original items and pre-existing extras.
 index='# Ejercicios típicos de parcial\n\n## Índice para reconocer la consigna\n\nBuscá primero qué pide el enunciado. Los códigos identifican ejercicios de este bloque; las páginas impresas llevan a la resolución completa. En las fórmulas comparadas importa el orden de los cuantificadores y la posición de la negación, aunque en tu parcial cambien las letras.\n\n'
 index+='| Si la consigna pide… | Dónde buscar |\n| --- | --- |\n'
 routes=[('Formalizar un razonamiento con “algunos”, “todos” o dos “si”','F-base-1'),('Evaluar tres fórmulas en un modelo dado','EV-base'),('Dar un modelo verdadero y otro falso de una fórmula','CL01'),('Hacer verdaderas todas las oraciones de un conjunto','CO01'),('Un único modelo: primera fórmula V y segunda F','CM01'),('Reunir información universal sobre un mismo objeto','DN01'),('Usar una premisa existencial: abrir y cerrar el supuesto','DN02')]
 for label,code in routes:
  e=next(x for x in INDEX if x['code']==code);index+='| '+label+' | '+ref(e)+' |\n'
 index+='\n**Tres tareas distintas de semántica:** evaluar usa un modelo ya dado; clasificar una fórmula permite usar dos modelos diferentes; construir φ verdadera y ψ falsa exige comprobar ambas en el mismo modelo.\n\n'
 last=None
 for e in INDEX:
  if last!=e['group']:
   index+='\n### '+e['group']+'\n\n| Ejercicio y página | Qué reconocer |\n| --- | --- |\n';last=e['group']
  # Shapes in the index are concise descriptions except for construction pairs, where both target formulas matter.
  desc=e['title']
  if e['group']=='Formalización':desc+=' · '+e['shape']
  if e['group']=='Clasificación':desc=inline(e['shape'])+' · '+e['title']
  if e['group']=='Evaluación':desc='; '.join(inline(f) for f in e['shape'].split(' / '))
  if e['group']=='Conjuntos':desc='; '.join(inline(f) for f in e['shape'].split(' ; '))
  if e['group']=='Deducción natural':desc=inline(e['shape'])
  if e['group']=='Primera V y segunda F':
   row=PAIRS[int(e['code'][2:])-1];desc=inline(row[1])+' **V**; '+inline(row[2])+' **F**'
  index+='| '+ref(e)+' | '+desc+' |\n'
 write('tipicos_indice.md',index)
 from publicacion_archivos import FILES as current,FOCUS_FILES
 files=[f for f in current if not f.startswith('tipicos_')]+['tipicos_indice.md','tipicos_formalizacion.md','tipicos_evaluacion.md','tipicos_clasificacion.md','tipicos_conjuntos.md','tipicos_construccion.md','tipicos_deduccion.md']
 (H/'publicacion_archivos.py').write_text('FOCUS_FILES='+repr(FOCUS_FILES)+'\nFILES='+repr(files)+'\n')
 for prefix,n in [('F',25),('EV',25),('CL',25),('CO',25),('CM',50)]:assert all(f'{prefix}{i:02}' in ITEMS for i in range(1,n+1))
 report={'new_exercises':150,'formalization':25,'evaluation_sets':25,'classification':25,'sets':25,'paired_models':50,'reference_examples':5,'relocated_groups':['m3','m4'],'index':INDEX,'checks':CHECKS,'cheatsheet_sha256':hashlib.sha256((H/'cheatsheet.md').read_bytes()).hexdigest()}
 (H/'tipicos_manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print('Típicos:',len(INDEX),'entradas; 150 nuevos; verificaciones semánticas:',len(CHECKS))

def ref(e):return '<a class="page-ref" href="'+e['file']+'#'+e['id']+'">'+e['code']+'</a>'
if __name__=='__main__':raise SystemExit('Ejecutar generar_aumentada.py: primero recompone los grupos antes del traslado.')
