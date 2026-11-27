from logica import *
import json
fs=['¬¬((p∧q)→r)','¬(((p∨q)∧¬r)→(p→(q∨r)))','((p→q)→r)∨¬(p∧(q∨r))','¬((p∨q)→(r∨¬r))','((p∧q)∨(p∧¬q))↔(p∧(r∨¬r))']
xs=list(map(parse,fs));vs=vals(xs)
depth=lambda x:0 if x[0]=='atom' else 1+max(depth(y) for y in x[1:])
assert all(depth(x)==4 and len(atoms(x))==3 for x in xs)
out=card('taut-tablas','1.3.1.1 o · Cinco tablas de práctica','Ejemplos propios equivalentes al ejercicio aleatorio','''**Configuración de la consigna:** cinco fórmulas, profundidad 4 y tres letras. Las siguientes son ejemplos propios con esas características, no una supuesta clave de una sesión de TAUT.

**Procedimiento.** Escribir las ocho filas pqr; evaluar desde las partes internas; clasificar la columna principal: todos 1=T, todos 0=K, mezcla=C. ¬ invierte; ∧ requiere dos 1; ∨ alguno; → falla sólo 1→0; ↔ compara igualdad.

'''+ '\n\n'.join(f'**F{i+1}.** `{f}`.' for i,f in enumerate(fs))+'\n\n'+table(['pqr']+['F'+str(i+1) for i in range(5)],[[''.join(str(v[a]) for a in 'pqr')]+[int(ev(x,v)) for x in xs] for v in vs])+'\n\n**Clasificaciones:** '+', '.join('F'+str(i+1)+': '+('T' if all(ev(x,v) for v in vs) else 'K' if not any(ev(x,v) for v in vs) else 'C') for i,x in enumerate(xs))+'.\n\n**Ejemplo F5.** El miembro izquierdo vale p: si p=0, ambos disyuntos son 0; si p=1, q o ¬q hace uno verdadero. El derecho también vale p porque r∨¬r=1. El bicondicional compara valores siempre iguales: T. Para responder con tablas, escribir igualmente las columnas solicitadas, no reemplazarlas sólo por esta observación.','Práctica complementaria · TAUT')
args=['p→q,p⊨q','p→q,q⊨p','p∨q,¬q⊨p','p→(q∧r),p⊨r','p→q,¬p⊨¬q']
body='''**Configuración:** cinco argumentos, dos premisas, profundidad máxima 3 y hasta tres letras. Ejemplos propios; la página web genera otros casos.

**Procedimiento.** Calcular P1, P2 y C en cada fila; una triple **110** es contraejemplo. Ninguna otra triple refuta. En la tabla cada casilla contiene, en ese orden, los valores P1/P2/C; pqr identifica la valuación completa. Para los argumentos sin r, su valor no altera el resultado.

'''
pscs=[]
for i,a in enumerate(args):
 l,r=a.split('⊨');ps=list(map(parse,l.split(',')));c=parse(r);pscs.append((ps,c));body+=f'**A{i+1}.** `{a}`.\n\n'
body+=table(['pqr']+['A'+str(i+1) for i in range(5)],[[''.join(str(v[a]) for a in 'pqr')]+[''.join(str(int(ev(z,v))) for z in ps+[c]) for ps,c in pscs] for v in vs])
body+='\n\n**A1, A3 y A4 válidos:** no aparece 110 en sus columnas. **A2 inválido:** p=0,q=1 (r cualquiera) da P1=P2=1,C=0. **A5 inválido:** p=0,q=1 también da premisas verdaderas y ¬q falsa. A2 afirma el consecuente; A5 niega el antecedente: ninguna es una regla válida.'
out+=card('taut-validez','1.3.1.3 k · Cinco argumentos con tabla','Práctica propia · todos los valores',body)
body='''**Configuración:** cinco fórmulas de profundidad 4 y tres letras, con valuaciones dadas. Se usan F1–F5 del bloque de tablas; se reproducen para que no sea necesario buscar sus definiciones.

**Procedimiento y formato.** Copiar los valores dados; calcular las subfórmulas; informar V(F)=… . ¬ invierte, ∧ pide ambos 1, ∨ alguno, → sólo falla 1→0, ↔ pide igualdad. No convertir un resultado de esta fila en una clasificación general.

'''
chosen=[{'p':1,'q':1,'r':0},{'p':1,'q':0,'r':0},{'p':1,'q':1,'r':0},{'p':0,'q':0,'r':1},{'p':0,'q':1,'r':0}]
for i,(f,x,v) in enumerate(zip(fs,xs,chosen)):
 body+=f'**{i+1}.** `{f}`; p={v["p"]},q={v["q"]},r={v["r"]}. **Resultado: {int(ev(x,v))}.**\n\n'
body+='**Desarrollo del caso 2.** p∨q=1; ¬r=1; (p∨q)∧¬r=1; q∨r=0; p→(q∨r)=0; el condicional exterior antes de negar es 1→0=0; su negación da 1. La raíz de la fórmula es esa última negación, no el condicional.'
out+=card('taut-valores','1.3.1.6 f · Cinco valuaciones dadas','Práctica propia con desarrollo',body)
# Five examples with two premises, no invented website output.
pr=[('p→q,p⊢q','Activar el condicional con su antecedente.',[(1,'p→q','premisa'),(2,'p','premisa'),(3,'q','E→ 1,2')]),
('p∨q,¬q⊢p','Construir p→p y q→p; el segundo por contradicción y EFSQ.',[(1,'p∨q','premisa'),(2,'¬q','premisa'),(3,'p','supuesto'),(4,'p','Rep 3'),(5,'p→p','I→ 3-4'),(6,'q','supuesto'),(7,'⊥','E¬ 2,6'),(8,'p','EFSQ 7'),(9,'q→p','I→ 6-8'),(10,'p','E∨ 1,5,9')]),
('p→(q∧r),p⊢q∧p','Obtener la conjunción del consecuente, extraer q y reunirlo con p.',[(1,'p→(q∧r)','premisa'),(2,'p','premisa'),(3,'q∧r','E→ 1,2'),(4,'q','E∧ 3'),(5,'q∧p','I∧ 4,2')]),
('p→q,q→r⊢p→r','Suponer p, recorrer la cadena de condicionales y descargar p.',[(1,'p→q','premisa'),(2,'q→r','premisa'),(3,'p','supuesto'),(4,'q','E→ 1,3'),(5,'r','E→ 2,4'),(6,'p→r','I→ 3-5')]),
('p∨q,p→q⊢q','Ya hay un condicional de un caso; construir q→q para el otro.',[(1,'p∨q','premisa'),(2,'p→q','premisa'),(3,'q','supuesto'),(4,'q','Rep 3'),(5,'q→q','I→ 3-4'),(6,'q','E∨ 1,2,5')])]
out+=card('e142','1.4.2 · Cinco deducciones de práctica','Guía p. 15 · ejemplos propios para TAUT','''**Configuración de la consigna:** cinco argumentos de dos premisas, hasta tres letras y profundidad máxima 3. Estos ejemplos son fijos y resueltos para practicar en papel.

**Procedimiento.** Anotar premisas y meta; si la meta es A→B, suponer A y obtener B; si es conjunción, obtener las dos partes; ante una disyunción de premisas, llevar ambos casos a la misma conclusión.

**Reglas usadas aquí.** E→: A→B y A dan B. E∧: A∧B da A o B. I∧: A y B dan A∧B. Rep reitera una línea accesible. I→ descarga el bloque A…B y da A→B. E¬ de A y ¬A da ⊥; EFSQ de ⊥ da cualquier fórmula. E∨ de A∨B, A→C y B→C da C. Una línea interna de un bloque cerrado deja de estar disponible.

**Entrega.** Numeración, fórmula, regla y referencias. Las barras indican supuestos; no se admiten premisas nuevas. Un contraejemplo semántico prueba que no hay derivación clásica correcta: antes de buscar indefinidamente, revisar la validez si no viene garantizada.''')
for i,(arg,plan,rs) in enumerate(pr):
 inter=[]
 for n,f,r in rs:
  if r.startswith('I→'):inter.append(tuple(map(int,re.findall(r'\d+',r))))
 body=f'**Meta:** `{arg}`.\n\n**Plan.** {plan}\n\n```text\n'
 for n,f,r in rs:body+=str(n)+' '+('│ '*sum(a<=n<=b for a,b in inter))+f+'  '+r+'\n'
 body+='```'
 out+=card('taut-dn-'+str(i+1),f'1.4.2 · Ejemplo {i+1}','Práctica propia · reglas básicas',body)
(HERE/'08_practica.md').write_text(out)
(HERE/'datos_practica.json').write_text(json.dumps({'formulas':fs,'arguments':args,'valuations':chosen,'proofs':pr},ensure_ascii=False,indent=2))
