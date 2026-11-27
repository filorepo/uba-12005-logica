from logica import *
import json
checks=[]
rules='**Cláusulas.** ¬A invierte A; A∧B=1 sólo con ambos 1; A∨B=1 con al menos uno 1; A→B=0 sólo con A=1 y B=0; A↔B=1 cuando coinciden. Una letra mantiene su valor en todas sus apariciones de una fila.'
truth=table(['A','B','¬A','A∧B','A∨B','A→B','A↔B'],[[1,1,0,1,1,1,1],[1,0,0,0,1,0,0],[0,1,1,0,1,1,0],[0,0,1,0,0,1,1]])
out=card('e1311','1.3.1.1 · Construir y clasificar tablas','Guía p. 11','''**Procedimiento.** Contar letras **distintas** n → construir 2ⁿ filas sin repetir → identificar principal y subfórmulas → calcular desde las internas → clasificar la última columna. Con p,q,r, escribir 111,110,101,100,011,010,001,000; con cuatro letras, 1111 hasta 0000.

'''+rules+'\n\n'+truth+'''

**Criterios y formato.** Tautología (T): sólo 1; contradicción (K): sólo 0; contingencia (C): al menos un 1 y un 0. Entregar tabla y frase conclusiva. Si es C, identificar una valuación de cada clase. «Satisfacible» incluye tanto T como C; «no tautológica» no significa K.

**Cómo leer las tablas siguientes.** La primera columna agrupa, en el orden indicado, los valores de las letras: «101» bajo pqr significa p=1,q=0,r=1. A₁,A₂… nombran subfórmulas **sólo dentro del inciso**. F es la fórmula completa. Si se necesitan dos tablas, las filas con el mismo código son la misma valuación. No se omite ninguna fila ni ningún cálculo de conectiva. Para entregar la tabla en su presentación usual, desplegá una columna por letra; aquí se agrupan sus valores para ahorrar espacio sin perder información.

**Trampas.** Clasificar la principal, no una columna intermedia. Una fórmula con cuatro apariciones de p y ninguna otra letra requiere dos filas. En c, F equivale a q: la prosa de la clave invierte sus ejemplos de valores. En m, las exigencias q=0 y q=1 se contradicen.''','Semántica · tablas completas')
for label,f in incisos('1.3.1-1').items():
 if label=='o':continue
 x=parse(f);vs=vals([x]);aa=sorted(atoms(x));sub=[]
 def collect(y):
  for z in y[1:] if y[0]!='atom' else []:collect(z)
  if y[0]!='atom' and y not in sub:sub.append(y)
 collect(x)
 lab={y:'A'+str(i+1).translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')) for i,y in enumerate(sub[:-1])};lab[x]='F'
 body='**Fórmula F:** `'+f+'`.\n\n'+'; '.join('`'+lab[y]+'='+fmt(y)+'`' for y in sub[:-1])+'.\n\n'
 for j in range(0,len(sub),5):
  nodes=sub[j:j+5]
  body+=table([''.join(aa)]+['`'+lab[z]+'`' for z in nodes],[[''.join(str(v[a]) for a in aa)]+[int(ev(z,v)) for z in nodes] for v in vs])+'\n\n'
 res=[ev(x,v) for v in vs];typ='Tautología' if all(res) else 'Contradicción' if not any(res) else 'Contingencia'
 body+='**Resultado: '+typ+'.** '
 if typ=='Contingencia':
  witness=lambda b:', '.join(a+'='+str(next(v for v in vs if ev(x,v)==b)[a]) for a in aa)
  body+='F=1 con '+witness(True)+'; F=0 con '+witness(False)+'.'
 else:body+='La columna F contiene sólo '+('1.' if all(res) else '0.')
 comments={'f':'El antecedente exterior puede ser 1 o 0, pero nunca fuerza el caso 1→0: si ¬p∨q fuera 0, p=1 y q=0; entonces (q↔p)→(q∧p)=0→0=1, por lo que la fórmula exterior sería 1→0=0. La tabla muestra esta contingencia.', 'm':'¬(s→q) exige s=1,q=0; ¬(q→r) exige q=1,r=0. Ninguna fila satisface ambas; no puede ser contingente.','ñ':'No pasar por alto que la principal es ↔. Su miembro derecho ¬q∧p no niega toda la equivalencia; sólo forma uno de sus componentes.'}
 # Only use directly correct explanation for f after checking classification.
 if label=='f': comments[label]='Para buscar falsedad, forzar ¬p∨q=0: p=1,q=0. Entonces q↔p=0 y q∧p=0; el antecedente exterior vale 1 y F=0. Esta fila basta para descartar tautología, pero la tabla completa muestra también filas verdaderas.'
 if label in comments:body+='\n\n**Control.** '+comments[label]
 if len(sub)<=5:
  out+=card('t-'+('nn' if label=='ñ' else label),'1.3.1.1 '+label+' · Tabla y clasificación','Guía p. 11',body)
 else:
  result=body[body.index('**Resultado:'):]
  for part,j in enumerate(range(0,len(sub),5)):
   nodes=sub[j:j+5]
   local='**Fórmula F:** `'+f+'`.\n\n'
   definitions='; '.join('`'+lab[y]+'='+fmt(y)+'`' for y in nodes if y!=x)
   if definitions:local+=definitions+'.\n\n'
   local+=table([''.join(aa)]+['`'+lab[z]+'`' for z in nodes],[[''.join(str(v[a]) for a in aa)]+[int(ev(z,v)) for z in nodes] for v in vs])+'\n\n'
   if part==0:local+='**Lectura.** Estas columnas calculan subfórmulas; la columna F y la clasificación están en la segunda parte, con las mismas valuaciones.'
   else:local+=result
   out+=card('t-'+('nn' if label=='ñ' else label)+('' if part==0 else '-2'),'1.3.1.1 '+label+' · Tabla '+str(part+1)+'/2','Guía p. 11 · códigos de fila idénticos en ambas partes',local)
 checks.append({'exercise':'1.3.1.1 '+label,'formula':f,'values':list(map(int,res)),'class':typ})
(HERE/'04_tablas.md').write_text(out)
out=card('e1313','1.3.1.3 · Validez por tablas','Guía p. 12','''**Procedimiento.** Listar letras distintas → 2ⁿ filas → calcular cada premisa Pᵢ y la conclusión C → buscar una fila con **todas** las Pᵢ=1 y C=0. Si existe, la relación escrita con ⊨ no se cumple; dar sus valores. Si no existe, sí se cumple.

'''+rules+'''

**Sin premisas**, revisar que C=1 en todas las filas. **Premisas incompatibles**, ninguna fila las hace todas verdaderas: la consecuencia es válida vacíamente, aunque C sea falsa en otras filas. Una premisa falsa en una fila descarta esa fila como contraejemplo; no vuelve automáticamente válido todo el argumento.

**Respuesta:** «Se cumple/no se cumple… porque no hay/hay una fila…». En las tablas siguientes, P1…Pn siguen el orden de la consigna. La columna agrupada pqrs da todos los valores atómicos; no mezclar valores entre filas. Se incluyen todas las filas, incluso las que no satisfacen las premisas.''','Semántica · consecuencia lógica')
for label,argument in incisos('1.3.1-3').items():
 if label=='k':continue
 l,r=argument.split('⊨');ps=[parse(p) for p in l.split(',') if p.strip()];c=parse(r);vs=vals(ps+[c]);aa=sorted(set().union(*(atoms(z) for z in ps+[c])))
 body='**Consigna:** `'+argument+'`.\n\n'+table([''.join(aa)]+['P'+str(i+1) for i in range(len(ps))]+['C'],[[''.join(str(v[a]) for a in aa)]+[int(ev(p,v)) for p in ps]+[int(ev(c,v))] for v in vs])+'\n\n'
 cs=counter(ps,c)
 if cs:
  v=cs[0];body+='**No se cumple.** Contraejemplo: '+', '.join('V('+a+')='+str(v[a]) for a in aa)+'. Todas las premisas valen 1 y la conclusión vale 0.'
 else:
  body+='**Sí se cumple.** '
  body+= 'No existe una fila con todas las premisas 1; las premisas son conjuntamente insatisfacibles. La conclusión no necesita ser tautológica.' if ps and not any(all(ev(p,v) for p in ps) for v in vs) else 'No hay fila con premisas verdaderas y conclusión falsa.' if ps else 'La conclusión es verdadera en todas las filas: es tautológica.'
 out+=card('v-'+label,'1.3.1.3 '+label+' · Tabla de validez','Guía p. 12',body)
 checks.append({'exercise':'1.3.1.3 '+label,'argument':argument,'valid':not cs,'counterexample':cs[:1]})
(HERE/'04_validez.md').write_text(out)
(HERE/'datos_tablas.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2))
print('Tablas:',len(checks))
