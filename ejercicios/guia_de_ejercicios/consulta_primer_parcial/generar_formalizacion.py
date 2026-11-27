from logica import *
import re
sol=SOURCE.split('## Soluciones · 1.2.2 · Forma lógica')[1].split('## Soluciones · Una semántica')[0]
sol=re.sub(r'<details>.*?</details>','',sol,flags=re.S)
sol=re.sub(r'<span[^>]*></span>|<p class="ocr-page".*?</p>','',sol,flags=re.S)
parts=re.split(r'\*\*([1-5])\.\*\*',sol)
sols={parts[i]:parts[i+1] for i in range(1,len(parts),2)}
intro={
1:('Enunciados simples y compuestos','pp. 8–9','Diccionario de oraciones completas → separar los bloques unidos por «pero», «si», «sii» → identificar la principal → formalizar cada bloque y retraducir.','¬A niega exactamente A; A∧B afirma ambos; A∨B admite ambos; A→B excluye A verdadera/B falsa; A↔B exige el mismo valor. En «si A, entonces si B, C», la forma es A→(B→C). «Ni A ni B» es ¬A∧¬B, mientras «no es cierto que A y B» es ¬(A∧B).','No introducir predicados para «todos»: en LP esa oración completa es una letra. Conservar las tres negaciones de j en la traducción estructural. En n, la disyunción de actores queda dentro de una conjunción; en p, el primer «pero» determina la principal.'),
2:('Sólo si y condiciones','p. 9','Identificar cuál es el requisito necesario y cuál basta → escribir la flecha desde lo suficiente hacia lo necesario → probar el único caso excluido, antecedente 1/consecuente 0.','Diccionario fijo: p = saco más de 4; q = apruebo. «Si A, B» y «B si A»: A→B. «A sólo si B»: A→B. «A es suficiente para B»: A→B. «A es necesario para B»: B→A. «Necesario y suficiente»: ↔.','No modificar «más de 4» por «4 o más». No deducir del enunciado una regla real de calificación. En j, aprobar es suficiente para sacar más de 4: q→p.'),
3:('Condicionales anidados','pp. 9–10','Resolver la condición más interna → encerrar ese resultado como un bloque → agregar la condición externa → unir con ∧ los bloques coordinados por «pero».','A sólo si B = A→B; A si B = B→A; B necesario para A = A→B. Cada letra abrevia una oración completa; dos frases parecidas sobre objetos distintos deben recibir letras distintas. A→(B→C) no es (A→B)→C.','En k y n, «sólo si» invierte el orden verbal del condicional interno. En l, «el lenguaje es modular» y «el reconocimiento es modular» son atómicas diferentes. Se sigue el alcance de la clave: el «si» final afecta al reconocimiento.'),
4:('Trampas y lecturas difíciles','p. 10','Preguntar primero si la expresión conecta enunciados o sólo nombres → fijar lectura inclusiva/exclusiva → declarar alcance y diccionario → formalizar sin inventar estructura interna veritativo-funcional.','Ni A ni B = ¬A∧¬B; no ambos = ¬(A∧B). Creer, causar y relaciones entre personas no se descomponen mecánicamente con conectivas de LP. Una disyunción exclusiva exige (A∨B)∧¬(A∧B). «Respectivamente» puede emparejar dos condiciones.','La clave trata «siempre y cuando» como ↔ y «a menos que» como una exclusión recíproca. Se consignan sus respuestas y las lecturas alternativas: no memorizar una ambigüedad como ley universal.'),
5:('Formalización de argumentos','p. 10','Localizar C aunque aparezca primero → listar todas las P → construir un único diccionario para todo el argumento → escribir P sobre la barra y C debajo → recién después, si se pide, evaluar validez.','«Dado que», «pues», «puesto que» y «porque» pueden introducir premisas; «por lo tanto» introduce C. No son automáticamente conectivas →. A necesario para B = B→A. Una barra organiza el argumento; escribir ⊨ sin verificarlo afirma además que es válido.','Formalizar no autoriza reparar un argumento inválido. En a falta información para concluir que no se recibe: una conjunción falsa puede fallar sólo por Anatomía. En d no reemplazar «San Lorenzo no tiene chance» por «Vélez gana» sin agregar una premisa explícita.')}
chunks=[]
for n in range(1,6):
 title,pages,proc,tools,warn=intro[n]
 if n in (3,4,5):tools+=' Recordatorio: ¬ niega; ∧ afirma ambos; ∨ afirma al menos uno; A→B excluye A verdadera con B falsa; ↔ afirma ambas direcciones del condicional.'
 ident='e122'+str(n)
 body=f'**Procedimiento.** {proc}\n\n**Herramientas locales.** {tools}\n\n**Formato de entrega.** Diccionario con una oración por letra; fórmula parentetizada. Para argumentos, premisas separadas y conclusión bajo la barra. Si hay dos lecturas, nombrar la elegida y la diferencia.\n\n**Atención.** {warn}'
 chunks.append(card(ident,f'1.2.2.{n} · {title}','Guía '+pages,body,'Formalización · guía pp. 8–10'))
 raw=re.sub(r'^\s*a\)', '**a)**',sols[str(n)])
 labels=re.split(r'\*\*([a-zñ])\)\*\*',raw)
 answers={labels[i]:labels[i+1].strip() for i in range(1,len(labels),2)}
 cons=incisos('1.2.2-'+str(n))
 buf=[];batch=0
 for k,(label,ans) in enumerate(answers.items()):
  if not buf:first_label=label
  if n==2:
   form=ans.splitlines()[-1].strip()
   # Formula shares the consigna line in this source.
   form=re.search(r'([pq] [→↔] [pq])\s*$',ans).group(1)
   buf.append(f'**{label}.** {cons[label]} → `{form}`.')
  elif n<5:
   # Last non-empty paragraph contains the formula (occasionally appended to dictionary).
   m=re.search(r'(?<![A-Za-z])([¬(]*[pqrst][pqrst¬∧∨→↔()\s]*)\s*$',ans)
   assert m,(n,label,ans)
   form=m.group(1).strip();parse(form)
   pre=ans[:m.start()].strip()
   dic=re.findall(r'\b([pqrst])\s*:\s*(.*?)(?=\b[pqrst]\s*:|$)',pre,re.S)
   assert dic,(n,label,ans)
   dictionary='; '.join(f'{a}: '+re.sub(r'\s+',' ',b).rstrip(' .') for a,b in dic)+'.'
   buf.append(f'**{label}.** {cons[label]}\n\n**Dicc.** {dictionary}\n\n**Fórmula:** `{form}`.')
  else:
   # final formula lines follow the dictionary paragraphs
   ls=[x.strip() for x in ans.splitlines() if x.strip()]
   fl=[]
   while ls and re.fullmatch(r'[pqr¬∧∨→↔()\s]+',ls[-1]):fl.insert(0,ls.pop())
   assert fl,(label,ls)
   pre=' '.join(ls);dic=re.findall(r'\b([pqr])\s*:\s*(.*?)(?=\b[pqr]\s*:|$)',pre)
   dictionary='; '.join(f'{a}: {b.rstrip(" .")}' for a,b in dic)+'.'
   argument='<div class="argument">'+''.join('<div><code>'+p+'</code></div>' for p in fl[:-1])+'<div class="arg-conclusion"><code>'+fl[-1]+'</code></div></div>'
   buf.append(f'**{label}.** {cons[label]}\n\n**Dicc.** {dictionary}\n\n{argument}')
  extra={
   (1,'o'):'**Despiece.** A=(p∧q) es la condición externa; B=(r→s) es todo el consecuente. No convertirlo en ((p∧q)→r)→s.',
   (1,'p'):'**Despiece.** X=(p∨¬p); Y=(p∧¬q); Z=(r↔s). La estructura es X∧(Y→Z). La traducción conserva X aunque sea una tautología.',
   (3,'k'):'**Control de dirección.** Lo más perfecto (r) exige existencia (q): r→q. Que el argumento sea bueno (p) es condición de esa afirmación completa.',
   (3,'ñ'):'**Despiece.** «En bicicleta si el tiempo…» da q→p. El otro bloque es ¬q→(r→s), pues tener nafta es requisito para viajar en auto. «Pero» une ambos bloques.',
   (4,'a'):'**Alternativa declarada.** Si «siempre y cuando» sólo introduce condición suficiente, q→p. La clave elige el bicondicional p↔q.',
   (4,'b'):'**Alternativa declarada.** Lectura inclusiva habitual: ¬q→p, equivalente a p∨q. La clave añade que, si hay varénikes, no hay knishes: p↔¬q. Difieren cuando se comen ambos.',
   (4,'c'):'**Alternativa declarada.** Lectura inclusiva: ¬p→q; la clave adopta ¬p↔q, que también excluye que dicte el teórico viajando.',
   (4,'g'):'**Criterio de la clave.** Mantiene la oración completa como atómica. No equivale automáticamente a «todo sucedió en Londres» ∧ «todo sucedió en Roma»: la lectura distribuida puede repartir sucesos entre ciudades.',
   (4,'m'):'**Por qué no basta (p∨q)→(r∨s).** Con p=1,q=0,r=0,s=1 ese condicional es verdadero, pero falla el emparejamiento deontología/Kant exigido por «respectivamente».',
   (4,'n'):'**Alcance.** «Ninguna de esas luces» es ¬q∧¬r. La clave usa ∨ inclusiva en la primera parte. Si el contexto exigiera una sola luz, reemplazar q∨r por (q∨r)∧¬(q∧r) y declarar esa lectura.',
   (5,'a'):'**Control adicional.** Es inválido: p=1,q=0,r=1 hace verdaderas ambas premisas y falsa ¬r. Se obtiene ¬(q∧r), no ¬r por sí sola.',
   (5,'b'):'**Control adicional.** Es válido: ¬p y ¬p→q dan q; q→r da r.',
   (5,'c'):'**Control adicional.** Es válido por aplicación de ¬q→¬p a ¬q. La conclusión estaba al comienzo del texto.',
   (5,'d'):'**Control adicional.** Con p=0,q=0,r=0 las premisas son verdaderas y C falsa. Para derivar q haría falta, por ejemplo, ¬r→p. No añadirla silenciosamente.',
   (5,'e'):'**Control adicional.** Por casos: si p, junto con ¬r se forma p∧¬r y sale q; si q, ya se tiene q. El argumento es válido.'}.get((n,label))
  if extra:buf[-1]+='\n\n'+extra
  cap=5 if n==2 else (1 if n==5 else 3)
  if len(buf)>=cap or k==len(answers)-1:
   batch+=1;chunks.append(card(ident+'-r'+str(batch),f'1.2.2.{n} · Respuestas '+ ('a–e' if n==2 and batch==1 else 'f–j' if n==2 else (first_label+'–'+label if first_label!=label else label)), 'Guía '+pages+' · diccionario independiente por inciso','\n\n'.join(buf)));buf=[]
(HERE/'03_formalizacion.md').write_text(''.join(chunks))
print({n:len(incisos('1.2.2-'+str(n))) for n in range(1,6)})
