"""Organiza el solucionario por los 25 ejercicios del PDF y agrega extras locales."""
from pathlib import Path
import re,json,hashlib
from extras_ampliacion import NEW,PAIRED,math
from verificar import tables
H=Path(__file__).resolve().parent
manifest={'groups':[],'originals':[],'extras':[],'paired_arguments':[],'cheatsheet_sha256':hashlib.sha256((H/'cheatsheet.md').read_bytes()).hexdigest()}
def blocks(file):
 s=(H/file).read_text();return {b.split('\n',1)[0]:b.split('\n',1)[1].strip() for b in re.split(r'^## ',s,flags=re.M)[1:]}
S=blocks('oficial_sintaxis.md');F=blocks('oficial_formalizacion.md');D=blocks('oficial_deduccion.md');M=blocks('oficial_modelos.md')
V={}
for f in ['variantes_formalizacion.md','variantes_deduccion.md','variantes_modelos.md','variantes_sintaxis.md']:
 for title,body in blocks(f).items():
  code,desc=title.split(' · ',1);V[int(code[1:])]=dict(key=code,title=desc,body=body)
def get(data,code):
 found=[(k,v) for k,v in data.items() if k.startswith(code+' · ')];assert len(found)==1,(code,len(found));return found[0]
def clean(body):
 body=re.sub(r'^<span[^>]*class="referencia"[^>]*>.*?</span>\s*',lambda m: ('<span id="'+re.search(r'id="([^"]+)"',m[0])[1]+'"></span>\n\n') if 'id=' in m[0] else '',body,flags=re.M)
 body=re.sub(r'^\*\*Página [^\n]*\*\*\s*','',body,flags=re.M)
 return body.strip()
def original(data,code,label,group):
 title,body=get(data,code);desc=title.split(' · ',1)[1]
 manifest['originals'].append(dict(group=group,source=code))
 return f'<span data-original="{code}"></span>\n\n### {label}) {desc}\n\n'+clean(body)+'\n'
def group(key,title,prompt):
 manifest['groups'].append(dict(key=key,title=title,extra_keys=[]))
 return f'\n\n## {title}\n\n**Consigna:** {prompt}\n\n'
def extras(key,nums=()):
 items=[V[n] for n in nums]+NEW.get(key,[]);out=[]
 for i,item in enumerate(items,1):
  tag=item['key'];manifest['extras'].append(dict(group=key,number=i,source=tag))
  manifest['groups'][-1]['extra_keys'].append(tag)
  body=item['body'].replace('.».', '.»')
  # Exercises grouped under evaluation by clauses spell out that requirement locally.
  if key=='m2':body=body.replace('justifique el resultado paso a paso.','justifique mediante las cláusulas de la valuación.')
  out.append(f'<span data-extra="{tag}" data-group="{key}" data-number="{i}"></span>\n\n### extra-{i}) {item["title"]}\n\n'+body.strip()+'\n')
 return '\n'.join(out)
files=[]
def save(name,title,out):
 text='# '+title+'\n\n'+out.strip()+'\n'
 text=re.sub(r'(?<!\n)\n(?=(?:#{1,4} |<span data-))','\n\n',text)
 (H/name).write_text(text);files.append(name)
# Introduction.
out=group('i1','Introducción · Ejercicio 1 · Página 17','Considere las siguientes oraciones del lenguaje natural e indique cuáles de ellas contienen algún cuantificador.')
for i,l in enumerate('abcdefghijklm',1):out+=original(S,f'L{i:02}',l,'i1')
out+=extras('i1')
save('aumentada_introduccion.md','Lógica de predicados · Introducción',out)
# Syntax.
out='La abreviatura de la guía permite usar A para predicados de distinta aridad. A unario y A binario cuentan como símbolos diferentes. Se conservan las expresiones mal formadas para diagnosticar sus defectos.\n\n'
configs=[('s1','1','17–18','¿Cuáles de las siguientes son fórmulas de LPO? Si no lo son, indique por qué. En caso de que lo sean, especifique su árbol constructivo, signo principal, alcance de los cuantificadores, si es abierta o cerrada (y por qué) y cantidad de letras de predicado.','S1',list('abcdefghijklm'),[76,78,79]),('s2','2','18','Indique si los siguientes enunciados son verdaderos o falsos justificando brevemente su respuesta.','S2',list('abcd'),[]),('s3','3','18','Responda las siguientes preguntas.','S3',list('abcdefghi'),[]),('s4','4','19','Para cada fórmula, indique si la propuesta es el resultado de reemplazar las apariciones libres de la variable de individuo x por la constante de individuo c, es decir, [c/x]φ.','S4-',[f'{i:02}' for i in range(1,12)],[77]),('s5','5','19','Determine cuáles de las expresiones son términos del lenguaje ampliado con funciones unarias, cuáles son fórmulas y cuáles no son ninguna de las dos.','S5',list('abcdef'),[80]),('s6','6','19','Ofrezca definiciones recursivas de las siguientes nociones.','S6',list('abcde'),[])]
for key,n,pg,prompt,pre,labels,vs in configs:
 out+=group(key,f'Sintaxis · Ejercicio {n} · Página {pg}'+(' · Opcional' if key in ['s5','s6'] else ''),prompt)
 if key=='s5':out+=S['Funciones unarias · Convención del ejercicio 5']+'\n\n'
 for label in labels:out+=original(S,pre+label,str(int(label)) if label.isdigit() else label,key)
 out+=extras(key,vs)
save('aumentada_sintaxis.md','El lenguaje de LPO · Sintaxis',out)
# Formalization, including arguments before their deductions.
out=''
fconfig=[('f1',1,'20','Formalice los siguientes enunciados sin cuantificación. Especifique el diccionario utilizado.',range(1,7),[]),('f2',2,'20','Formalice los siguientes enunciados con cuantificación simple. Especifique el diccionario utilizado.',range(7,13),[1,2,3,9,10,17,18,19]),('f3',3,'20','Formalice los siguientes enunciados con cuantificación simple, constantes de individuo y predicados diádicos. Especifique el diccionario utilizado y el dominio de discurso.',range(13,18),[]),('f4',4,'20–21','Formalice los siguientes enunciados, explicitando el diccionario utilizado y el dominio.',range(18,31),[11,12,13,14,15,16,20,21,22,23]),('f5',5,'21','Formalice los siguientes grupos de enunciados utilizando el mismo diccionario en cada grupo.',range(31,51),[4,5,6,7,8])]
for key,n,pg,prompt,ids,vs in fconfig:
 out+=group(key,f'Forma lógica · Ejercicio {n} · Página {pg}',prompt)
 for i,num in enumerate(ids):
  if n==5:
   label=('a('+str(i+1)+')' if i<6 else 'b('+str(i-5)+')' if i<12 else 'c('+str(i-11)+')')
  else:label=chr(97+i)
  out+=original(F,f'F{num:02}',label,key)
 out+=extras(key,vs)
out+=group('f6','Forma lógica · Ejercicio 6 · Páginas 21–22','Formalice los siguientes razonamientos. Diferencie premisas de conclusión. Emplee la Teoría de Modelos para confeccionar el diccionario.')
arg_heads={}
for l in 'abcde':
 title,body=get(D,'D2'+l)
 en=re.search(r'^\*\*Enunciado:\*\* (.*)$',body,re.M)[1]
 di=re.search(r'^\*\*Diccionario:\*\* (.*)$',body,re.M)[1]
 rows=list(tables(body))[0][1];prem=[f for _,f,r,_ in rows if r=='premisa'];con=rows[-1][1]
 head='**Enunciado:** '+en+'\n\n**Diccionario:** '+di+'\n\n'
 arg_heads[l]=head
 out+=f'<span data-original="F6{l}"></span>\n\n### {l}) '+title.split(' · ',1)[1]+'\n\n'+head
 out+='1. Identificá qué afirmación se quiere sostener: “por tanto”, “por ende” o “en conclusión” suelen introducirla. Reconocé las premisas por su función de razones; pueden aparecer después de la conclusión, introducidas por “porque”, “pues” o “puesto que”. Releé el argumento completo antes de separarlo.\n2. Traducí cada afirmación con el mismo diccionario. Los universales restringidos usan →; las existencias que reúnen propiedades usan ∧.\n\n'
 for j,f in enumerate(prem,1):out+=f'**Premisa {j}**\n\n'+math(f)+'\n'
 out+='**Conclusión**\n\n'+math(con)+'\n3. La conclusión debe conservar los individuos y propiedades del enunciado. La demostración de este mismo argumento figura en Deducción natural, ejercicio 2, inciso '+l+'.\n\n'
 manifest['originals'].append(dict(group='f6',source='F6'+l))
out+=extras('f6',[24,25])
f6items=[V[24],V[25]]+NEW['f6']
out+='Los extras de este ejercicio se demuestran con el mismo número en Deducción natural, ejercicio 2.\n\n'
out+=group('f7','Forma lógica · Ejercicio 7 · Página 22 · Opcional','Indique, si así lo cree, por qué no es posible formalizar adecuadamente el siguiente argumento en LPO.')+original(F,'F51','Argumento','f7')
out+=extras('f7')
save('aumentada_formalizacion.md','El lenguaje de LPO · Forma lógica',out)
# Models: use complete model data and original subitems without separating them.
out=''
modelkeys=list(M)
def segment(start,end):
 keys=modelkeys[modelkeys.index(start):modelkeys.index(end) if end else len(modelkeys)]
 return '\n'.join('### '+k+'\n\n'+clean(M[k])+'\n' for k in keys)
out+=group('m1','Verdad en un modelo · Ejercicio 1 · Páginas 22–23','Dados los siguientes modelos para LPO y oraciones de LPO, evalúe el valor de verdad de las últimas en los modelos correspondientes.')
for label,key in [('a','Modelo: Sócrates, Platón y Aristóteles'),('b','Modelo: Números 1, 2 y 3'),('c','Modelo: Frege, Husserl, Russell y Wittgenstein')]:
 body=clean(M[key]);body=re.sub(r'^### M1[a-c]-(\d+) · (.+)$',r'#### (\1) \2',body,flags=re.M)
 out+=f'### {label}) '+key+'\n\n'+body+'\n\n';manifest['originals'].append(dict(group='m1',source='M1'+label))
out+=extras('m1',[51,52,53,54,55,58,59,60,72,73])
out+=group('m2','Verdad en un modelo · Ejercicio 2 · Páginas 23–24','Dados los siguientes modelos para LPO y oraciones de LPO, evalúe el valor de verdad de las últimas en los modelos correspondientes justificando mediante las cláusulas de la función valuación (por sustitución) basada en un modelo.')
body=clean(M['Modelo: Objetos P₁, P₂ y P₃']);body=re.sub(r'^### M2a-(\d+) · (.+)$',r'#### (\1) \2',body,flags=re.M)
out+='### a) Modelo: objetos P₁, P₂ y P₃\n\n'+body+'\n\n'
# Retain original heads in hidden attributes and human labels in visible heads.
for key in modelkeys[modelkeys.index('M2b · Dos variables, un mismo testigo'):modelkeys.index('M3a · Clasificar: Pa∧¬Qa')]:
 label=key
 if key.startswith('M2b '):label='b) Dos variables, un mismo testigo'
 elif key.startswith('Modelo numérico · Menor'):label='c) Modelo: menor que e impar'
 elif key.startswith('Modelo numérico · Divisibilidad'):label='d) Modelo: divisibilidad (opcional)'
 elif key.startswith('Modelo numérico · Primos'):label='e) Modelo: primos y mayor que (opcional)'
 m=re.match(r'M2([cde])-(\d+) · (.*)',key)
 out+=('#### ('+m[2]+') '+m[3] if m else '### '+label)+'\n\n'+clean(M[key])+'\n\n'
manifest['originals'] += [dict(group='m2',source='M2'+x) for x in 'abcde']
out+=extras('m2',[56,57,74])
for key,n,pg,pre,labels,prompt,vs in [('m3',3,'24','M3','abcdefghijkl','Para cada una de las siguientes fórmulas, dé un modelo en el cual sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es alguna de ellas una verdad lógica o una falsedad lógica? Justifique.',[66,67,68]),('m4',4,'24–25','M4','abc','Para cada grupo de oraciones dado a continuación halle un modelo en el cual todas ellas sean verdaderas y otro en el cual al menos una sea falsa, de ser posible. Clasifique los grupos de oraciones en satisfacibles e insatisfacibles.',[69,70,71]),('m5',5,'25','M5','ab','Considere las siguientes fórmulas, verdaderas en el modelo inicial, e indique si alguna puede volverse falsa en un modelo que lo extienda.',[])]:
 out+=group(key,f'Verdad en un modelo · Ejercicio {n} · Página {pg}'+(' · Opcional' if n==5 else ''),prompt)
 if n==5:out+=clean(M['Extender el dominio y la propiedad'])+'\n\n'
 for l in labels:out+=original(M,pre+l,l,key)
 out+=extras(key,vs)
out+=group('m6','Verdad en un modelo · Ejercicio 6 · Página 25 · Opcional','Determine el valor de verdad utilizando el enfoque sustitucional y luego el asignacional.')+original(M,'M6','Modelo y fórmula','m6')
out+=extras('m6')
save('aumentada_modelos.md','Una semántica para LPO · Verdad en un modelo',out)
# Semantic validity.
out=''
for key,n,pg,pre,labels,prompt,vs in [('v1',1,'25','SV1','abcdefghi','Pruebe los siguientes hechos por sustitución.',[61,62,63,64,65,75]),('v2',2,'25–26','SV2','ab','Suponga que dejamos de lado la restricción de que el dominio de un modelo es siempre no vacío. Indique si las siguientes fórmulas siguen siendo lógicamente verdaderas.',[])]:
 out+=group(key,f'Validez · Ejercicio {n} · Página {pg}'+(' · Opcional' if n==2 else ''),prompt)
 if n==1:out+=M['Validez por sustitución · Cómo leer las pruebas']+'\n\n'
 for l in labels:out+=original(M,pre+l,l,key)
 out+=extras(key,vs)
out+=group('v3','Validez · Ejercicio 3 · Página 26 · Opcional','¿Puede la siguiente fórmula ser verdadera en algún modelo con dominio finito? ¿Es verdadera en todo modelo con dominio infinito?')+original(M,'SV3','Fórmula y resolución','v3')
out+=extras('v3')
save('aumentada_validez.md','Una semántica para LPO · Validez',out)
# Natural deduction.
out='La columna **Abiertos** indica los supuestos auxiliares que siguen activos. Una línea interior deja de estar disponible cuando se cierra su supuesto. En las equivalencias se prueban las dos direcciones.\n\n'
out+=group('d1','Deducción natural · Ejercicio 1 · Página 26','Pruebe los siguientes hechos utilizando el sistema de Deducción Natural.')
for l in list('abcdefghijklmn')+['ñ','o']:
 out+=original(D,'D1'+l,l,'d1')
 if l in ['l','m','n','ñ']:out+=original(D,'D1'+l+'-vuelta',l+' · dirección inversa','d1')
out+=extras('d1',range(26,51))
out+=group('d2','Deducción natural · Ejercicio 2 · Página 26','Muestre que existe una derivación de la conclusión a partir de las premisas en cada uno de los razonamientos del ejercicio 6 de Forma lógica. Se incluyen también sus extras, con la misma numeración.')
for l in 'abcde':out+=original(D,'D2'+l,l,'d2')
for i,item in enumerate(f6items,1):
 key=item['key'];b=item['body']
 # Copy the statement and dictionary exactly; reuse exactly the argument formula.
 en=re.search(r'^\*\*Enunciado:\*\* (.*)$',b,re.M)[1]
 quoted=re.search('«(.*)»',en)
 if quoted:en=quoted[1].rstrip('.')
 dm=re.search(r'(?:\*\*Dominio y diccionario:\*\*|Dominio y diccionario:) (.*)',b)
 dic=dm[1].split('\n')[0] if dm else ''
 formulas=re.findall(r'\$\$\n(.*?)\n\$\$',b,re.S);assert formulas,key
 out+=f'<span data-paired-extra="{key}" data-number="{i}"></span>\n\n### extra-{i}) '+item['title'].replace('Formalizar', 'Demostrar')+'\n\n**Enunciado:** Demuestre el argumento del ejercicio 6, extra-'+str(i)+': «'+en+'».\n\n**Diccionario:** '+dic+'\n\n$$\n'+formulas[-1]+'\n$$\n\n'+PAIRED[key]+'\n'
 manifest['paired_arguments'].append(dict(source=key,formalization_extra=i,deduction_extra=i))
 manifest['groups'][-1]['extra_keys'].append(key)
save('aumentada_deduccion.md','Un sistema deductivo para LPO · Deducción natural',out)
assert len(manifest['groups'])==25
vkeys=[x['source'] for x in manifest['extras'] if re.fullmatch(r'V\d+',x['source'])]
assert sorted(vkeys)==[f'V{i:02}' for i in range(1,81)],vkeys
assert len({(x['group'],x['number']) for x in manifest['extras']})==len(manifest['extras'])
manifest['files']=files;manifest['extra_problems']=len(manifest['extras']);manifest['paired_extra_proofs']=len(manifest['paired_arguments'])
(H/'aumentada_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
focus=['formalizacion_cheatsheet.md','preparacion_parcial.md','simulacros_practica.md','soluciones_simulacros.md']
(H/'publicacion_archivos.py').write_text('FOCUS_FILES='+repr(focus)+'\nFILES='+repr(focus[:2]+['cheatsheet.md']+focus[2:]+files)+'\n')
print('Grupos:',len(manifest['groups']),'extras:',len(manifest['extras']),'pruebas de extras:',len(manifest['paired_arguments']))

# La ampliación final traslada los grupos 3–4 y agrega los casos de parcial.
from generar_tipicos import build
build()
