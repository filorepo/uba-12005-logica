"""Extras nuevos de la guía aumentada. Enunciados y soluciones editoriales."""
from formato_formulas import latex_formula
from verificar import validate
NEW={}
def math(s):return '$$\n'+latex_formula(s)+'\n$$\n'
def add(group,key,title,prompt,steps,formula=None,tail=''):
 body='**Enunciado:** '+prompt+'\n\n'
 if formula:body+=math(formula)+'\n'
 body+='\n'.join(f'{i}. {s}\n' for i,s in enumerate(steps,1))+'\n'+tail
 NEW.setdefault(group,[]).append(dict(key=key,title=title,body=body))
# Verdadero/falso, seis contrastes distintos.
for i,(title,prompt,st) in enumerate([
('Una oración con cuantificador vacuo','Toda fórmula que contiene ∃x tiene al menos una aparición de x en su matriz.',['Falso. En ∃xPa, la matriz Pa no contiene x y es una fórmula.','El cuantificador es vacuo, pero la regla de formación permite anteponerlo. No confundas “no liga ninguna aparición” con “mal formado”.']),
('Una variable ligada no abre la fórmula','Si una fórmula contiene una variable, entonces es abierta.',['Falso: ∀xPx contiene la variable x, pero su aparición en Px está ligada.','Para decidir apertura buscá apariciones libres, no sólo letras de variable. ∀xPx es una oración.']),
('La negación conserva las variables libres','A y ¬A tienen las mismas variables libres.',['Verdadero. La negación no liga variables ni cambia el alcance de los cuantificadores dentro de A.','Por ejemplo, Rxy y ¬Rxy conservan x,y libres; ∀xPx y ¬∀xPx no tienen ninguna.']),
('Cambiar un nombre ligado puede capturar','∀xRxy y ∀yRyy sólo difieren en el nombre de una variable ligada.',['Falso. En la primera, y está libre; en la segunda, ambas y están ligadas.','El cambio captura la y que antes era libre. Un renombramiento correcto sería ∀zRzy, con z nueva.']),
('Cerrar sólo una parte','Si A es abierta, ∀xA siempre es cerrada.',['Falso. Tomá A=Rxy. Al escribir ∀xRxy sólo se liga x; y sigue libre.','La cuantificación cierra la fórmula sólo si no quedan otras variables libres.']),
('Dos nombres no exigen dos individuos','Una fórmula con constantes a y b sólo puede interpretarse en dominios con al menos dos objetos.',['Falso. Con D={1}, ambas constantes pueden denotar 1.','Los nombres distintos no llevan incorporada una exigencia de objetos distintos. La sintaxis de Rab no impone que I(a) e I(b) difieran.'])],1):add('s2',f'N-S2-{i}',title,'Indique si es verdadero o falso y justifique: «'+prompt+'».',st)
for i,(title,prompt,st) in enumerate([
('Identificar qué queda libre','En ∃x(Rxy∧∀yPy), ¿qué apariciones están libres y cuáles ligadas? ¿Es una oración?',['La x de Rxy está ligada por ∃x, cuyo alcance es toda la conjunción.','La y de Rxy queda libre. El ∀y sólo alcanza Py, así que liga únicamente la y de ese átomo.','No es oración: conserva una aparición libre de y.']),
('Contar subfórmulas y apariciones','Enumere las subfórmulas distintas de ¬∀x(Px→Qx). ¿Cuántas hay?',['Quitá la negación exterior: aparece ∀x(Px→Qx). Quitá ∀x: aparece Px→Qx.','La implicación tiene dos componentes atómicos: Px y Qx.','Son cinco: la completa, ∀x(Px→Qx), Px→Qx, Px y Qx. x no es subfórmula: es término.']),
('Eliminar el universal del vocabulario','Escriba ∀x(Px→Qx) usando sólo ∃ y las conectivas; explique la equivalencia.',['“Todos cumplen una condición” equivale a “no existe una excepción”.','Una excepción tiene P y no Q. Por eso la respuesta es ¬∃x(Px∧¬Qx).','También sirve ¬∃x¬(Px→Qx); ambas fórmulas prohíben exactamente los mismos contraejemplos.']),
('Contar con tres términos disponibles','Con sólo R binario y los términos x,y,a, ¿cuántas fórmulas atómicas y cuántas oraciones pueden construirse?',['Hay tres opciones para el primer argumento y tres para el segundo. Se obtienen 3×3=9 átomos.','Son Rxx,Rxy,Rxa,Ryx,Ryy,Rya,Rax,Ray,Raa.','Sólo Raa carece de variables libres: hay una oración. No hay cuantificadores disponibles para cerrar los demás.']),
('Quitar un cuantificador vacuo','Con dominio no vacío, ¿son equivalentes ∀xPa, ∃xPa y Pa?',['Sí. La verdad de Pa no varía cuando cambia x, porque x no aparece en la matriz.','Si Pa es V, todas sus instancias son V y hay al menos una: ambos cuantificadores dan V. Si Pa es F, todas son F y ninguno da V.','El dominio no vacío importa: en el vacío, el universal sería V y el existencial F.']),
('Cuantificador interior de la misma variable','¿Qué x liga cada cuantificador en ∀x(Px∧∃xQx)?',['El ∀x exterior liga la x de Px.','En Qx manda el ∃x interior: la x de Qx está ligada por él, aunque también esté dentro del alcance del universal.','La fórmula es cerrada. Podés aclarar las ligaduras renombrando sólo el cuantificador interior: ∀x(Px∧∃yQy).'])],1):add('s3',f'N-S3-{i}',title,prompt,st)
# Formalización sin cuantificadores y con nombres propios.
FORM=[
('f1','N-F1-1','Dos relaciones en sentidos contrarios','Ana ayuda a Bruno, pero Bruno no ayuda a Ana.','Personas; a: Ana, b: Bruno, Axy: x ayuda a y.','Aab∧¬Aba',['La primera relación es Aab y la segunda Aba.','“Pero” une dos afirmaciones; la negación afecta sólo a la segunda.']),
('f1','N-F1-2','Negación de una condición','No es cierto que, si Ana estudia, Bruno aprueba.','Personas; a: Ana, b: Bruno, Ex: estudia, Px: aprueba.','¬(Ea→Pb)',['Formá primero Ea→Pb. La frase exterior niega ese condicional completo.','Equivale a Ea∧¬Pb: un condicional falla sólo con antecedente verdadero y consecuente falso.']),
('f1','N-F1-3','Una condición necesaria','Ana visita Roma sólo si Bruno visita París.','Personas y ciudades; a: Ana, b: Bruno, r: Roma, p: París, Vxy: x visita y.','Var→Vbp',['“Sólo si” introduce lo necesario: la visita de Ana exige la de Bruno.','La dirección es Var→Vbp. No se afirma que la visita de Bruno baste para que Ana visite Roma.']),
('f1','N-F1-4','Bicondicional y conjunción','Carla viaja si y sólo si Ana y Bruno trabajan.','Personas; c: Carla, a: Ana, b: Bruno, Vx: viaja, Tx: trabaja.','Vc↔(Ta∧Tb)',['Ana y Bruno realizan la misma actividad, pero son dos afirmaciones: Ta y Tb.','El “si y sólo si” relaciona Vc con toda esa conjunción y afirma las dos direcciones.']),
('f3','N-F3-1','Un admirador de una persona nombrada','Algún estudiante no admira a Ada.','Personas; Ex: estudiante, Axy: x admira a y, a: Ada.','∃x(Ex∧¬Axa)',['El testigo debe ser estudiante y no admirar a Ada.','La constante a queda fija; sólo varía quien admira. La negación no cambia los argumentos.']),
('f3','N-F3-2','Una relación dirigida hacia el testigo','Todo músico fue invitado por Clara.','Personas; Mx: músico, Ixy: x invitó a y, c: Clara.','∀x(Mx→Icx)',['Restringí el universal a músicos.','Clara realiza la invitación y ocupa el primer argumento: Icx, no Ixc.']),
('f3','N-F3-3','Una excepción con un destino fijo','No todos los turistas visitaron Lima.','Personas y ciudades; Tx: turista, Vxy: x visitó y, l: Lima.','∃x(Tx∧¬Vxl)',['Buscá un turista que constituya una excepción a “todos visitaron Lima”.','El mismo x debe ser turista y no haber visitado l; la existencia no dice que ninguno haya ido.']),
('f3','N-F3-4','Un nombre y una relación reflexiva','Nadie que admire a Elena se admira a sí mismo.','Personas; Axy: x admira a y, e: Elena.','∀x(Axe→¬Axx)',['Axe selecciona a quienes admiran a Elena.','El consecuente niega que ese mismo x se admire: ¬Axx. La constante e no reemplaza ninguna aparición reflexiva.'])]
for g,k,t,en,di,f,st in FORM:add(g,k,t,'Formalice: «'+en+'». Explicite el diccionario y el dominio.', ['Dominio y diccionario: '+di]+st,tail='**Resultado**\n\n'+math(f))
# Grupos con diccionario común, tres juegos completos.
for i,(title,di,items) in enumerate([
('Lectores y autores','Personas; Lx: lector, Ex: escritor, Axy: x admira a y.',[
('Todos los lectores admiran a alguien.','∀x(Lx→∃yAxy)','Fijá un lector x y elegí dentro de su alcance un admirado y. No se exige que y sea escritor.'),
('Hay alguien a quien admiran todos los lectores.','∃y∀x(Lx→Axy)','Elegí y antes de recorrer los lectores: se exige un admirado común.'),
('Hay un escritor que no admira a ningún lector.','∃x(Ex∧∀y(Ly→¬Axy))','Elegí al escritor x; para cada lector y, negá la admiración de x hacia y.')]),
('Médicos y pacientes','Personas; Mx: médico, Px: paciente, Axy: x atiende a y.',[
('Todo paciente es atendido por algún médico.','∀y(Py→∃x(Mx∧Axy))','Fijá al paciente y; elegí un médico x que actúe como primer argumento.'),
('Algún médico atiende a todos los pacientes.','∃x(Mx∧∀y(Py→Axy))','El mismo médico queda fijo para todos los pacientes.'),
('Ningún médico se atiende a sí mismo.','∀x(Mx→¬Axx)','Seleccioná médicos y negá el par reflexivo de cada uno.')]),
('Personas y ciudades','Personas y ciudades; Px: persona, Cx: ciudad, Vxy: x visitó y, r: Roma.',[
('Alguna persona visitó Roma y alguna ciudad.','∃x(Px∧(Vxr∧∃y(Cy∧Vxy)))','La persona x es la misma en ambas visitas; el enunciado no exige que y sea distinta de Roma.'),
('Toda persona que visitó Roma visitó todas las ciudades.','∀x((Px∧Vxr)→∀y(Cy→Vxy))','La condición es sobre visitantes de Roma; el consecuente recorre las ciudades con y.'),
('Hay una ciudad que ninguna persona visitó.','∃y(Cy∧∀x(Px→¬Vxy))','Fijá una ciudad y y negá todas las visitas hacia ella.')])],1):
 body='**Enunciado:** Formalice los siguientes enunciados utilizando el mismo diccionario en todo el grupo.\n\n**Dominio y diccionario:** '+di+'\n\n'
 for j,(en,f,why) in enumerate(items,1):body+=f'**({j}) {en}**\n\n1. {why}\n2. Conservá el orden del diccionario en cada aparición de la relación.\n\n'+math(f)+'\n'
 NEW.setdefault('f5',[]).append(dict(key=f'N-F5-{i}',title=title,body=body))
# Two new arguments; the same keys identify their later natural-deduction solutions.
ARGS=[
('N-A3','Lectores, estudio y aprobación','Todos los lectores estudian. Todos los que estudian aprueban. Por lo tanto, todos los lectores aprueban.','Personas; Lx: lector, Ex: estudia, Ax: aprueba.','∀x(Lx→Ex), ∀x(Ex→Ax) ⊢ ∀x(Lx→Ax)', ['Cada una de las dos primeras oraciones es una premisa universal: leer implica estudiar y estudiar implica aprobar.','La conclusión conserva la restricción a lectores. No afirma que todas las personas aprueben.','El objeto que pasa por las dos condiciones es el mismo: se mantiene x en los tres predicados.']),
('N-A4','Un músico paciente y creativo','Todos los músicos son pacientes. Algunos músicos son creativos. Por lo tanto, alguien es paciente y creativo.','Personas; Mx: músico, Px: paciente, Cx: creativo.','∀x(Mx→Px), ∃x(Mx∧Cx) ⊢ ∃x(Px∧Cx)', ['La primera oración es universal; la segunda aporta un mismo músico creativo. Ambas son premisas.','La conclusión pide un único testigo con paciencia y creatividad; no son dos existencias independientes.','La paciencia se obtiene aplicando la primera premisa al testigo de la segunda.'])]
for k,t,en,di,f,st in ARGS:add('f6',k,t,'Formalice el razonamiento y distinga premisas de conclusión: «'+en+'».',['Dominio y diccionario: '+di]+st,tail='**Premisas y conclusión**\n\n'+math(f))
# Classification: all required witnesses, not just a label.
for i,(t,f,st,tail) in enumerate([
('Existencia con propiedad reflexiva','∃x(Px∧Rxx)', ['Para hacerla verdadera necesitás un objeto con P y un lazo en ese mismo objeto.','Para hacerla falsa podés conservar P y quitar todos los pares de R. Así ningún candidato cumple Rxx.','Los modelos siguientes prueban que es contingente.'],r'''**Modelo verdadero**

$$
\begin{aligned}D&=\lbrace1\rbrace\\I(P)&=\lbrace1\rbrace\\I(R)&=\lbrace\langle1,1\rangle\rbrace\end{aligned}
$$

**Modelo falso**

$$
\begin{aligned}D&=\lbrace1\rbrace\\I(P)&=\lbrace1\rbrace\\I(R)&=\emptyset\end{aligned}
$$
'''),
('Una disyunción siempre satisfecha','∀x(Px∨¬Px)',['Para cualquier objeto, Px es V o F. En el primer caso cumple el primer disyunto; en el segundo, ¬Px es V.','Por eso todas las instancias son V: la fórmula es válida. No existe modelo falso.','Un modelo verdadero concreto es D={1}, I(P)=∅; la instancia es F∨V.'],''),
('Negar y afirmar la misma existencia','∃xPx∧¬∃xPx',['La primera parte exige que la existencia sea V; la segunda, que esa misma existencia sea F.','No pueden cumplirse a la vez en ningún modelo: la fórmula es insatisfacible.','Como ejemplo falso, D={1}, I(P)=∅: la primera parte es F, por lo que falla la conjunción. No existe modelo verdadero.'],'')],1):add('m3',f'N-M3-{i}',t,'Dé modelos verdadero y falso si existen; clasifique y justifique.',st,f,tail)
for i,(t,fs,st,tail) in enumerate([
('Obligar una relación de ida y vuelta','∀x∃yRxy, ∀x∀y(Rxy→Ryx), ∀x¬Rxx',['La primera pide una salida por objeto; la segunda exige invertir cada flecha; la tercera prohíbe lazos.','Con dos objetos, poné (1,2) y (2,1). Cada uno tiene salida, cada flecha tiene inversa y no hay lazos: el conjunto es satisfacible.','Con D={1} y R vacío, la primera fórmula es falsa. Ése es el modelo donde falla al menos una.'],r'''**Modelo común**

$$
\begin{aligned}D&=\lbrace1,2\rbrace\\I(R)&=\lbrace\langle1,2\rangle,\langle2,1\rangle\rbrace\end{aligned}
$$
'''),
('Todo pertenece a P o Q, pero nadie pertenece a ellos','∀x(Px∨Qx), ∀x¬Px, ∀x¬Qx',['Elegí un objeto d del dominio no vacío. Las dos últimas fórmulas exigen Pd F y Qd F.','La primera exige Pd∨Qd V, imposible si ambos disyuntos son F. El conjunto es insatisfacible.','D={1}, I(P)=I(Q)=∅ hace verdadera cada negación universal y falsa la primera fórmula: sirve para el modelo donde alguna falla.'],'')],1):add('m4',f'N-M4-{i}',t,'Halle un modelo común y otro donde al menos una oración sea falsa, si es posible. Clasifique el conjunto.',st,fs,tail)
for i,(t,f,st) in enumerate([
('Proyectar una propiedad universal','∀x(Px∧Qx) ⊨ ∀xPx',['Sea M un modelo cualquiera de la premisa. Para cualquier nombre c del dominio, Pc∧Qc es V por ∀.','Por la cláusula de ∧, Pc es V. Como c designa un objeto arbitrario, todas las instancias de Px son V.','Por ∀, la conclusión es V. Si hay objetos sin nombre, se usan nombres auxiliares para abarcar también esos objetos.']),
('Combinar una universal y una existencia','∀x(Px→Qx), ∃xPx ⊨ ∃xQx',['Sea M cualquier modelo de ambas premisas. La existencia da un objeto nombrado c con Pc V.','La universal exige Pc→Qc V. Como Pc es V, Qc debe ser V.','Por la cláusula de ∃, c prueba ∃xQx. No se eligió un modelo particular.']),
('Negar una existencia a partir de una incompatibilidad','∀x(Px→¬Qx) ⊨ ¬∃x(Px∧Qx)',['Sea M cualquier modelo de la premisa. Si la conclusión fuera F, habría un objeto c con Pc y Qc verdaderas.','La premisa exigiría Pc→¬Qc V; con Pc V, ¬Qc tendría que ser V. Esto contradice Qc V.','No puede existir ese testigo. La existencia es F y su negación V: la consecuencia es válida.'])],1):add('v1',f'N-V1-{i}',t,'Pruebe el siguiente hecho por sustitución.',st,f)
# Natural deduction for all four argument extras in formalization 6.
PAIRED={}
def paired(key,rows,steps):
 stack=[];rs=[]
 for i,line in enumerate(rows.strip().splitlines(),1):
  f,r=line.split(';')
  if r=='supuesto':stack.append(i)
  if r.startswith(('I→','I¬')):stack.pop()
  rs.append((i,f,r,', '.join(map(str,stack)) or '—'))
 validate(rs)
 PAIRED[key]='**Resolución paso a paso**\n\n'+'\n'.join(f'{i}. {s}\n' for i,s in enumerate(steps,1))+'\n| Línea | Fórmula | Regla y referencias | Abiertos |\n| --- | --- | --- | --- |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rs)+'\n'
paired('V24','''
∀x(Ix→¬Px);premisa
∃x(Dx∧Ix);premisa
Dc∧Ic;supuesto
Dc;E∧ 3
Ic;E∧ 3
Ic→¬Pc;E∀ 1
¬Pc;E→ 5,6
Dc∧¬Pc;I∧ 4,7
∃x(Dx∧¬Px);I∃ 8
(Dc∧Ic)→∃x(Dx∧¬Px);I→ 3-9
∃x(Dx∧¬Px);E∃ 2,10
''',['Abrí el testigo docente e investigador con c nueva. Separá ambas propiedades.','Aplicá la universal a Ic y obtené ¬Pc. Conservá Dc y reunilo con ¬Pc.','Introducí la existencia de la conclusión; cerrá el supuesto y aplicá E∃. c no sale del bloque.'])
paired('V25','''
∀x(Lx→∃y(Ay∧Rxy));premisa
∀x(Ax→Px);premisa
Lc;supuesto
Lc→∃y(Ay∧Rcy);E∀ 1
∃y(Ay∧Rcy);E→ 3,4
Ad∧Rcd;supuesto
Ad;E∧ 6
Rcd;E∧ 6
Ad→Pd;E∀ 2
Pd;E→ 7,9
Pd∧Rcd;I∧ 10,8
∃y(Py∧Rcy);I∃ 11
(Ad∧Rcd)→∃y(Py∧Rcy);I→ 6-12
∃y(Py∧Rcy);E∃ 5,13
Lc→∃y(Py∧Rcy);I→ 3-14
∀x(Lx→∃y(Py∧Rxy));I∀ 15
''',['Elegí c arbitraria y suponé que es lector. La primera premisa da un autor admirado por c.','Abrí Ad∧Rcd con d nueva. La otra universal da Pd; la relación Rcd se conserva.','Cuantificá a d y cerrá su supuesto con E∃. Después cerrá Lc y generalizá c.'])
paired('N-A3','''
∀x(Lx→Ex);premisa
∀x(Ex→Ax);premisa
Lc;supuesto
Lc→Ec;E∀ 1
Ec;E→ 3,4
Ec→Ac;E∀ 2
Ac;E→ 5,6
Lc→Ac;I→ 3-7
∀x(Lx→Ax);I∀ 8
''',['Elegí c arbitraria y suponé Lc para construir el condicional pedido.','Instanciá las dos universales: obtenés primero Ec y después Ac.','Cerrá Lc→Ac. c no figura en ninguna premisa ni supuesto abierto; aplicá I∀.'])
paired('N-A4','''
∀x(Mx→Px);premisa
∃x(Mx∧Cx);premisa
Mc∧Cc;supuesto
Mc;E∧ 3
Cc;E∧ 3
Mc→Pc;E∀ 1
Pc;E→ 4,6
Pc∧Cc;I∧ 7,5
∃x(Px∧Cx);I∃ 8
(Mc∧Cc)→∃x(Px∧Cx);I→ 3-9
∃x(Px∧Cx);E∃ 2,10
''',['Abrí el testigo músico y creativo con c nueva.','Extraé Mc y Cc; la universal permite pasar de Mc a Pc.','Uní Pc con Cc, introducí la existencia y eliminá el supuesto del testigo.'])
# Also give the smaller and optional groups at least two local extras.
add('i1','N-I1-1','Una excepción a «todos»','Indique si contiene cuantificación: «No todos los vecinos tienen mascotas».',['“Todos” cuantifica universalmente sobre vecinos y “no” niega esa universal.','La oración afirma una excepción: existe un vecino que no tiene mascotas. Sí contiene cuantificación; no dice que ningún vecino tenga mascotas.'])
add('i1','N-I1-2','Un nombre propio y una existencia','Indique si contiene cuantificación: «Lucía compró un libro».',['Lucía es un nombre propio; por sí solo no cuantifica.','“Un libro” afirma que existe al menos un libro comprado por Lucía. La cuantificación es existencial aunque no aparezca la palabra “existe”.'])
add('s4','N-S4-1','Sustituir sin tocar la rama ligada','Calcule la sustitución $[a/x]$ en la fórmula $Rxb∧∀x(Px→Rxc)$.',['La x de Rxb está libre, por lo que pasa a Rab.','Las x de la segunda rama están ligadas por ∀x: no cambian. Tampoco se altera la variable escrita junto al cuantificador.','Resultado: Rab∧∀x(Px→Rxc).'])
add('s5','N-S5-1','Un término dentro de una relación','Con f unaria y R binario, determine si Rf(f(a))x es término, fórmula o ninguna de las dos.',['a es término; f(a) y después f(f(a)) también lo son. x es otro término.','R recibe exactamente esos dos términos: f(f(a)) y x. La expresión es una fórmula atómica, no un término.','Es abierta porque x aparece libre. El anidamiento de funciones no agrega argumentos a R.'])
add('s6','N-S6-1','Aplicar los conteos recursivos','Cuente cuantificadores, apariciones de predicado, apariciones de término y conectivas en ∀x(Px→∃y(Qy∧Rxy)).',['En Px hay un predicado y un término; en Qy, uno y uno; en Rxy, uno y dos. Sumás tres apariciones de predicado y cuatro de término.','La conjunción y el condicional aportan dos conectivas. Los átomos no aportan conectivas.','Hay dos cuantificadores: ∀x y ∃y. Las variables escritas junto a ellos no se cuentan como términos en lugares de argumento.','Resultado: 2 cuantificadores, 3 apariciones de predicado, 4 apariciones de término y 2 conectivas.'])
add('s6','N-S6-2','Apariciones frente a símbolos distintos','En ∀x(Px∧Px), cuente las apariciones de predicado y explique por qué no es lo mismo que contar predicados distintos.',['Cada átomo Px aporta una aparición del predicado. La regla recursiva de ∧ suma los conteos de ambas ramas: 1+1=2.','Sólo aparece un símbolo de predicado distinto, P. Repetirlo no crea otro símbolo.','El conteo recursivo por apariciones da 2; el conteo de predicados distintos da 1. Es necesario indicar qué se está contando.'])
add('f7','N-F7-1','Tratar un color como objeto','Formalice: «El azul es un color. La bandera tiene el color azul. Por lo tanto, la bandera tiene algún color». Explique la elección del dominio.',['El dominio incluye objetos y colores. Usá a: azul, b: bandera, Cx: x es un color y Txy: x tiene el color y.','Las premisas son Ca y Tba. La conclusión es ∃y(Cy∧Tby).','Azul aparece siempre como el objeto nombrado por a, no unas veces como constante y otras como predicado. El testigo a satisface la conjunción y justifica la conclusión.'],tail=math('Ca, Tba ⊨ ∃y(Cy∧Tby)'))
add('f7','N-F7-2','Cuantificar sobre propiedades','¿Puede escribirse ∀P(Pa→Pb) como fórmula de la LPO de esta guía? ¿Qué cambia si se representan propiedades como objetos?',['No es una fórmula de ese lenguaje: ∀ sólo liga variables de individuo, como x, y o z; P es letra de predicado.','Para representar propiedades como objetos, debe cambiarse el diccionario: Cx significa “x es una propiedad” y Hxy, “x posee la propiedad y”. Entonces puede escribirse ∀y((Cy∧Hay)→Hby).','Esta nueva fórmula recorre los objetos del dominio que C clasifica como propiedades. No equivale por sí sola a cuantificar sobre todos los predicados o todos los subconjuntos del dominio.'])
add('m5','N-M5-1','Agregar un objeto que rompe un universal','Parta de D={1}, I(P)={1}. ¿Puede ∀xPx volverse falsa en una extensión con D⊆D′ e I(P)⊆I′(P)?',['Sí. Agregá 2 al dominio y no lo agregues a P. Las inclusiones pedidas se conservan.','El objeto 2 hace falsa Px en el modelo ampliado y refuta el universal.','Un testigo de existencia antiguo se conserva al ampliar P; un universal puede fallar por un objeto nuevo.'],tail=r'''**Extensión**

$$
\begin{aligned}D'&=\lbrace1,2\rbrace\\I'(P)&=\lbrace1\rbrace\end{aligned}
$$
''')
add('m5','N-M5-2','Agregar una propiedad que elimina una negación','Parta de D={1}, I(P)=∅. ¿Puede ¬∃xPx volverse falsa en una extensión con D⊆D′ e I(P)⊆I′(P)?',['Al inicio no hay P y la negación existencial es verdadera.','Elegí D′={1} e I′(P)={1}; no hace falta ampliar estrictamente el dominio. La extensión de P sí se amplía y conserva la inclusión.','Ahora 1 prueba ∃xPx, por lo que su negación es falsa.'])
add('m6','N-M6-1','Una constante deja fuera un objeto','En D={1,2}, I(a)=1 e I(P)={1}, evalúe ∀xPx↔Pa por asignación y por sustitución restringida al único nombre a.',['Por asignación, x=2 hace falsa Px. El universal es F, mientras Pa es V. El bicondicional es F.','Si se prueban sólo sustituciones con a, la única instancia es Pa, verdadera. Esa lectura restringida considera verdadero el universal y da V al bicondicional.','La discrepancia se debe al objeto 2 sin nombre. No autoriza a omitirlo en la semántica asignacional.'])
add('m6','N-M6-2','Agregar el nombre que faltaba','En D={1,2}, I(a)=1, I(b)=2 e I(P)={1}, evalúe ∀xPx↔(Pa∧Pb) por sustitución y por asignación.',['Pa es V y Pb es F; por ∧, el lado derecho es F.','El universal es F tanto por la instancia Pb como por la asignación x=2. Ambos enfoques detectan ahora el mismo contraejemplo.','El bicondicional tiene lados F y F: es V. Los nombres a y b cubren todo el dominio.'])
add('v2','N-V2-1','Un existencial exterior con matriz válida','¿Sigue siendo lógicamente verdadera ∃x∀y(Py∨¬Py) si se admite el dominio vacío?',['En cualquier dominio no vacío, Py∨¬Py es V para cada y; el universal es V y cualquier x prueba la existencia exterior.','En el dominio vacío, el universal interior sigue siendo V por vacuidad. Pero no hay x para la existencia exterior.','La fórmula completa es F en el vacío: deja de ser lógicamente verdadera al permitirlo.'])
add('v2','N-V2-2','Una dualidad que resiste el dominio vacío','¿Sigue valiendo ¬∀xPx↔∃x¬Px si se admite el dominio vacío?',['Sí. En un dominio no vacío, negar que todos tengan P equivale a que exista un objeto sin P.','En el dominio vacío, ∀xPx es V y su negación F; ∃x¬Px también es F porque no hay testigos.','Los dos lados tienen el mismo valor incluso en el vacío; el bicondicional sigue siendo válido.'])
add('v3','N-V3-1','Qué pasa al quitar transitividad','¿Puede ∀x¬Rxx∧∀x∃yRxy ser verdadera en un dominio finito? Dé un modelo y explique por qué no se aplica el argumento de infinitud.',['Sí. En D={1,2}, usá R={(1,2),(2,1)}. No hay lazos y cada objeto tiene una salida.','Al seguir salidas se repiten objetos, pero ya no se exige transitividad. El ciclo no obliga a agregar (1,1) ni (2,2).','La transitividad era indispensable para convertir un ciclo en un lazo y obtener la contradicción.'],tail=r'''$$
\begin{aligned}D&=\lbrace1,2\rbrace\\I(R)&=\lbrace\langle1,2\rangle,\langle2,1\rangle\rbrace\end{aligned}
$$
''')
add('v3','N-V3-2','Qué pasa al permitir lazos','¿Puede ∀x∀y∀z((Rxy∧Ryz)→Rxz)∧∀x∃yRxy ser verdadera en un dominio con un solo objeto?',['Sí: elegí D={1} e I(R)={(1,1)}. El único objeto tiene una salida hacia sí mismo.','La única terna posible es (1,1,1). Su condicional es V, pues tanto el antecedente como el consecuente son V.','La relación es transitiva y cumple la existencia para cada objeto. Sin irreflexividad, no se fuerza un dominio infinito.'],tail=r'''$$
\begin{aligned}D&=\lbrace1\rbrace\\I(R)&=\lbrace\langle1,1\rangle\rbrace\end{aligned}
$$
''')
