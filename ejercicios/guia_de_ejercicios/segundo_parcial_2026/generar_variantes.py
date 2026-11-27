"""Ochenta ejercicios adicionales: datos editoriales, pruebas y modelos verificables."""
from pathlib import Path
import json
from formato_formulas import latex_formula
H=Path(__file__).resolve().parent
manifest=[];semantics=[]
def math(f):return '$$\n'+latex_formula(f)+'\n$$\n'
def header(n,title,statement):
 manifest.append({'id':f'V{n:02}','title':title})
 return f'## V{n:02} · {title}\n\n**Enunciado:** {statement}\n\n'
def steps(ss):return '\n'.join(f'{i}. {v}\n' for i,v in enumerate(ss,1))
def model(D,I):
 def v(x):
  if isinstance(x,(list,tuple,set)):
   if not x:return r'\emptyset'
   return r'\lbrace '+', '.join((r'\langle '+','.join(map(str,t))+r'\rangle') if isinstance(t,(tuple,list)) else str(t) for t in sorted(x))+r'\rbrace'
  return str(x)
 lines=['D&='+v(D)]+['I('+k+')&='+v(x) for k,x in I.items()]
 return '$$\n'+r'\begin{aligned}'+'\n'+(' '+chr(92)*2+'\n').join(lines)+'\n'+r'\end{aligned}'+'\n$$\n'
def case(n,f,D,I,want,g=None):semantics.append(dict(id=f'V{n:02}',formula=f,D=D,I={k:sorted(v) if isinstance(v,set) else v for k,v in I.items()},expected=bool(want),g=g))
F=[
('Una propiedad necesaria','Sólo los investigadores que publicaron son invitados.','Personas; Ix: investigador, Px: publicó, Vx: invitado.','∀x(Vx→(Ix∧Px))',['“Sólo” restringe a los invitados: si alguien es invitado, debe satisfacer lo que sigue a “sólo”.','Ser investigador y haber publicado son dos exigencias simultáneas; unilas con ∧.','Cuantificá a toda persona. No afirmes la recíproca: cumplir ambas condiciones no garantiza ser invitado.']),
('Una excepción con dos propiedades','No todos los libros breves son fáciles.','Objetos; Lx: libro, Bx: breve, Fx: fácil.','∃x((Lx∧Bx)∧¬Fx)',['Negar que todos los libros breves sean fáciles exige un libro breve que no sea fácil.','El mismo x debe ser libro, breve y no fácil: no separes esas propiedades en testigos distintos.','La existencia afirma esa excepción y no dice que ningún libro breve sea fácil.']),
('Nadie satisface dos propiedades','Ningún alumno que trabaja falta.','Personas; Ax: alumno, Tx: trabaja, Fx: falta.','∀x((Ax∧Tx)→¬Fx)',['Restringí el universal a quienes sean alumnos y trabajen.','A esas personas se les exige no faltar; la negación recae sobre Fx.','También sirve ¬∃x((Ax∧Tx)∧Fx), que prohíbe un contraejemplo.']),
('Un autor diferente para cada lector','Cada lector admira a algún escritor.','Personas; Lx: lector, Ex: escritor, Axy: x admira a y.','∀x(Lx→∃y(Ey∧Axy))',['Fijá primero un lector x; el universal se restringe mediante Lx→.','Dentro de esa condición elegí un escritor y al que x admire.','Como ∃y queda dentro de ∀x, distintos lectores pueden admirar escritores distintos.']),
('Un autor común','Hay un escritor al que admiran todos los lectores.','Personas; Ex: escritor, Lx: lector, Axy: x admira a y.','∃y(Ey∧∀x(Lx→Axy))',['Elegí el escritor y antes de recorrer a los lectores: ∃y queda afuera.','Exigí Ey y que cada lector x admire a ese mismo y.','Axy conserva al lector como primer argumento. El escritor es quien recibe la admiración.']),
('Invertir quién actúa','Algún escritor admira a todos los lectores.','Personas; Ex: escritor, Lx: lector, Axy: x admira a y.','∃y(Ey∧∀x(Lx→Ayx))',['El escritor y sigue siendo un testigo fijo para todos los lectores.','Ahora el escritor realiza la acción: debe ir primero en Ayx.','La diferencia con “al que admiran” está en el orden de argumentos, no en los cuantificadores.']),
('Ninguno admira a todos','Ningún lector admira a todos los escritores.','Personas; Lx: lector, Ex: escritor, Axy: x admira a y.','∀x(Lx→¬∀y(Ey→Axy))',['Para cada lector negá la afirmación completa “admira a todos los escritores”.','La universal interior se restringe a escritores mediante Ey→.','Equivale a ∀x(Lx→∃y(Ey∧¬Axy)): cada lector debe dejar de admirar a algún escritor.']),
('No todos admiran a alguien','No todos los lectores admiran a algún escritor.','Personas; Lx: lector, Ex: escritor, Axy: x admira a y.','∃x(Lx∧¬∃y(Ey∧Axy))',['La negación de “todos” da un lector que constituye la excepción.','Lo que ese lector no cumple es “admirar a algún escritor”; negá toda la existencia interior.','No alcanza con encontrar un escritor al que no admire: debe no admirar a ninguno.']),
('Dos existenciales independientes','Algunos alumnos leen y algunos alumnos escriben.','Personas; Ax: alumno, Lx: lee, Ex: escribe.','∃x(Ax∧Lx)∧∃y(Ay∧Ey)',['La primera parte afirma un alumno lector; la segunda, un alumno escritor.','Uní ambas existencias con ∧. El enunciado no obliga a que sus testigos coincidan.','Tampoco obliga a que sean distintos: ambas existencias podrían cumplirse con una misma persona.']),
('Un testigo con dos acciones','Algunos alumnos leen y escriben.','Personas; Ax: alumno, Lx: lee, Ex: escribe.','∃x((Ax∧Lx)∧Ex)',['La frase atribuye leer y escribir a los mismos alumnos.','Elegí un único x y reuní las tres propiedades bajo su existencial.','Esta fórmula es más fuerte que dos existencias independientes: garantiza un alumno que hace ambas cosas.']),
('Conservar el objeto del pronombre','Todo alumno que compra un libro lo lee.','Objetos; Ax: alumno, Lx: libro, Cxy: x compra y, Rxy: x lee y.','∀x∀y(((Ax∧Ly)∧Cxy)→Rxy)',['“Lo” remite al libro comprado, y. No introduzcas un nuevo libro en el consecuente.','Cuantificá al comprador x y al libro y. Si x es alumno, y es libro y x compra y, exigí Rxy.','La afirmación no dice que todo alumno compre libros; regula lo que pasa si los compra.']),
('El dueño del objeto prestado','Alguien pidió prestado un libro y no se lo devolvió a su dueño.','Objetos; Px: persona, Lx: libro, Bxy: x pidió prestado y, Dzy: z es dueño de y, Vxyz: x devolvió y a z.','∃x∃y∃z((((Px∧Ly)∧Bxy)∧Dzy)∧¬Vxyz)',['Elegí a quien pidió el libro, al libro y a su dueño: x,y,z.','Dzy mantiene a z como dueño del mismo y que se pidió prestado.','Negá Vxyz, que devuelve ese libro a ese dueño. La fórmula usa una relación de tres lugares para no perder participantes.']),
('Una ciudad nombrada','Todos los turistas que visitaron Roma visitaron alguna ciudad italiana.','Personas y ciudades; Tx: turista, Cx: ciudad, Ix: italiana, Vxy: x visitó y, r: Roma.','∀x((Tx∧Vxr)→∃y((Cy∧Iy)∧Vxy))',['El antecedente selecciona turistas que visitaron la ciudad nombrada por r.','El consecuente exige una ciudad italiana visitada por el mismo turista.','No exijas que y sea distinta de Roma: el enunciado no lo dice.']),
('Una condición sobre una ciudad','Si Clara visitó alguna ciudad, todos visitaron esa ciudad.','Personas y ciudades; Px: persona, Cx: ciudad, Vxy: x visitó y, c: Clara.','∀y((Cy∧Vcy)→∀x(Px→Vxy))',['“Esa ciudad” debe conservar la referencia y dentro del condicional.','Para cada ciudad y, si Clara la visitó, todas las personas la visitaron.','No escribas una existencia en el antecedente que deje y libre en el consecuente: la ligadura debe abarcar ambas partes.']),
('Una relación consigo mismo','Ningún profesor recomienda a quien no se recomienda a sí mismo.','Personas; Px: profesor, Rxy: x recomienda a y.','∀x∀y((Px∧¬Ryy)→¬Rxy)',['El que no se recomienda a sí mismo es y: escribí ¬Ryy.','Si x es profesor y y cumple esa condición, x no recomienda a y.','No confundas ¬Ryy con ¬Rxx, que cambiaría de quién se habla.']),
('Prohibir sólo una clase de destinatarios','Los médicos sólo atienden a pacientes registrados.','Personas; Mx: médico, Px: paciente, Gx: registrado, Axy: x atiende a y.','∀x∀y((Mx∧Axy)→(Py∧Gy))',['Si un médico x atiende a alguien y, ese destinatario debe ser paciente y estar registrado.','La fórmula restringe las atenciones existentes; no afirma que todos los médicos atiendan a alguien.','Tampoco afirma que todo paciente registrado reciba atención.']),
('Una disyunción bajo el universal','Todo alumno lee o escribe.','Personas; Ax: alumno, Lx: lee, Ex: escribe.','∀x(Ax→(Lx∨Ex))',['Para cada alumno, exigí al menos una de las dos acciones.','La elección puede variar: uno puede leer y otro escribir; también pueden hacer ambas.','No reemplaces por “todos leen o todos escriben”, que exige una alternativa común.']),
('Una disyunción entre universales','O todos los alumnos leen o todos los alumnos escriben.','Personas; Ax: alumno, Lx: lee, Ex: escribe.','∀x(Ax→Lx)∨∀x(Ax→Ex)',['Separá las dos afirmaciones completas: “todos leen” y “todos escriben”.','La conectiva principal es ∨; cada lado lleva su propia universal.','Puede ocurrir que sean verdaderas ambas. No se necesita una disyunción exclusiva.']),
('Condición necesaria y suficiente','Un alumno aprueba si y sólo si estudia y entrega el trabajo.','Personas; Ax: alumno, Px: aprueba, Ex: estudia, Tx: entrega el trabajo.','∀x(Ax→(Px↔(Ex∧Tx)))',['Leé “un alumno” como una generalización sobre alumnos.','El bicondicional une aprobar con la conjunción de estudiar y entregar.','Las dos direcciones son necesarias: aprobar exige ambas cosas y ambas cosas bastan para aprobar.']),
('Negar toda una condicional universal','No es cierto que, si todos estudian, alguien aprueba.','Personas; Ex: estudia, Px: aprueba.','¬(∀xEx→∃yPy)',['La negación exterior afecta al condicional completo.','Un condicional es falso sólo con antecedente V y consecuente F. Por eso equivale a ∀xEx∧¬∃yPy.','No distribuyas la negación negando ambas partes: se afirma que todos estudian y nadie aprueba.']),
('Una relación de tres lugares','Cada docente entregó algún libro a algún alumno.','Personas y libros; Dx: docente, Lx: libro, Ax: alumno, Exyz: x entregó y a z.','∀x(Dx→∃y∃z((Ly∧Az)∧Exyz))',['El verbo requiere tres participantes: docente, libro y destinatario.','Fijá un docente x y elegí dentro de su alcance un libro y y un alumno z.','Ambos pueden cambiar según el docente; los argumentos de E conservan el orden del diccionario.']),
('Un objeto común y destinatarios variables','Hay un libro que cada docente recomendó a algún alumno.','Personas y libros; Lx: libro, Dx: docente, Ax: alumno, Rxyz: x recomendó y a z.','∃y(Ly∧∀x(Dx→∃z(Az∧Rxyz)))',['Elegí el libro común y afuera del universal de docentes.','Para cada docente x, permití elegir un alumno z diferente.','El orden ∃y∀x∃z fija sólo el libro; no exige que todos recomienden al mismo alumno.']),
('Universal negativa con dos restricciones','Ningún alumno admira a un profesor que lo desaprueba.','Personas; Ax: alumno, Px: profesor, Rxy: x admira a y, Dxy: x desaprueba a y.','∀x∀y(((Ax∧Py)∧Dyx)→¬Rxy)',['x es el alumno e y el profesor. “Lo desaprueba” dice que y desaprueba a x: Dyx.','Si se cumplen esas condiciones, se niega que el alumno admire al profesor: ¬Rxy.','Las dos relaciones tienen direcciones opuestas; el orden de variables lo muestra.']),
('Formalizar un argumento con exclusión','Ningún investigador es improvisado. Algunos docentes son investigadores. Por lo tanto, algunos docentes no son improvisados.','Personas; Ix: investigador, Px: improvisado, Dx: docente.','∀x(Ix→¬Px), ∃x(Dx∧Ix) ⊢ ∃x(Dx∧¬Px)',['La primera oración es la universal que excluye improvisación de los investigadores.','La segunda aporta un mismo individuo docente e investigador. Ambas son premisas.','La conclusión conserva a ese docente y cambia la información de investigador por la consecuencia no-improvisado. El signo ⊢ separa premisas y conclusión.']),
('Formalizar un argumento con relaciones','Todo lector admira a algún autor. Todo autor es paciente. Por lo tanto, todo lector admira a alguien paciente.','Personas; Lx: lector, Ax: autor, Px: paciente, Rxy: x admira a y.','∀x(Lx→∃y(Ay∧Rxy)), ∀x(Ax→Px) ⊢ ∀x(Lx→∃y(Py∧Rxy))',['La primera premisa permite elegir un autor para cada lector. La segunda atribuye paciencia a cualquier autor.','La conclusión mantiene la misma relación de admiración y exige paciencia del admirado, no del lector.','Conservá y como segundo argumento de R. La forma permite aplicar la propiedad universal al autor elegido.'])]
out=['# Variantes resueltas · Formalización (V01–V25)\n']
for n,(title,en,di,f,st) in enumerate(F,1):out.append(header(n,title,'Formalice y explicite dominio y diccionario: «'+en+'».')+'**Dominio y diccionario:** '+di+'\n\n'+steps(st)+'\n**Resultado**\n\n'+math(f))
(H/'variantes_formalizacion.md').write_text('\n'.join(out))
# Proof rows carry the actual inference references, checked by verificar.validate.
P=[]
def proof(title,goal,why,rows):P.append((title,goal,why,rows.strip().splitlines()))
proof('Encadenar dos condiciones universales','∀x(Px→Qx), ∀x(Qx→Rx) ⊢ ∀x(Px→Rx)',['La meta es universal y condicional: elegí c arbitraria y suponé Pc.','Las dos premisas permiten pasar de Pc a Qc y de Qc a Rc. Cerrá el condicional antes de generalizar.'],'''
∀x(Px→Qx);premisa
∀x(Qx→Rx);premisa
Pc;supuesto
Pc→Qc;E∀ 1
Qc;E→ 3,4
Qc→Rc;E∀ 2
Rc;E→ 5,6
Pc→Rc;I→ 3-7
∀x(Px→Rx);I∀ 8
''')
proof('Separar una conjunción universal','∀x(Px∧Qx) ⊢ ∀xQx',['Elegí c arbitraria e instanciá la universal.','Extraé Qc con E∧; no necesitás conservar Pc para esta meta. Generalizá después.'],'''
∀x(Px∧Qx);premisa
Pc∧Qc;E∀ 1
Qc;E∧ 2
∀xQx;I∀ 3
''')
proof('Reunir dos universales','∀xPx, ∀xQx ⊢ ∀x(Px∧Qx)',['Usá el mismo individuo arbitrario c para las dos universales.','Reuní Pc y Qc con I∧. Como c no tiene ninguna propiedad especial asumida, aplicá I∀.'],'''
∀xPx;premisa
∀xQx;premisa
Pc;E∀ 1
Qc;E∀ 2
Pc∧Qc;I∧ 3,4
∀x(Px∧Qx);I∀ 5
''')
proof('Contraponer una condición','∀x(Px→Qx) ⊢ ∀x(¬Qx→¬Px)',['Para el condicional, suponé ¬Qc. Para negar Pc, abrí además Pc.','La universal da Qc, que contradice ¬Qc. Cerrá primero Pc, luego ¬Qc, y recién después generalizá.'],'''
∀x(Px→Qx);premisa
¬Qc;supuesto
Pc;supuesto
Pc→Qc;E∀ 1
Qc;E→ 3,4
⊥;E¬ 2,5
¬Pc;I¬ 3-6
¬Qc→¬Pc;I→ 2-7
∀x(¬Qx→¬Px);I∀ 8
''')
proof('Extraer una propiedad de un testigo','∃x(Px∧Qx) ⊢ ∃xPx',['Abrí Pc∧Qc con c nueva. Un testigo que cumple ambas propiedades también cumple P.','Extraé Pc e introducí la existencia antes de cerrar el supuesto: la conclusión exterior ya no menciona c.'],'''
∃x(Px∧Qx);premisa
Pc∧Qc;supuesto
Pc;E∧ 2
∃xPx;I∃ 3
(Pc∧Qc)→∃xPx;I→ 2-4
∃xPx;E∃ 1,5
''')
proof('Aplicar una universal a un testigo','∃xPx, ∀xQx ⊢ ∃x(Px∧Qx)',['Abrí Pc para el testigo de la existencia.','La universal vale también para ese c, por lo que obtenés Qc. Uní ambas propiedades antes de volver a cuantificar.'],'''
∃xPx;premisa
∀xQx;premisa
Pc;supuesto
Qc;E∀ 2
Pc∧Qc;I∧ 3,4
∃x(Px∧Qx);I∃ 5
Pc→∃x(Px∧Qx);I→ 3-6
∃x(Px∧Qx);E∃ 1,7
''')
proof('Dos existencias a partir de un mismo testigo','∃x(Px∧Qx) ⊢ ∃xPx∧∃xQx',['El testigo inicial tiene ambas propiedades: puede probar cada existencia por separado.','Construí la conjunción de existencias dentro del supuesto y después eliminá el testigo. La conclusión no lo nombra.'],'''
∃x(Px∧Qx);premisa
Pc∧Qc;supuesto
Pc;E∧ 2
Qc;E∧ 2
∃xPx;I∃ 3
∃xQx;I∃ 4
∃xPx∧∃xQx;I∧ 5,6
(Pc∧Qc)→(∃xPx∧∃xQx);I→ 2-7
∃xPx∧∃xQx;E∃ 1,8
''')
proof('Una universal negativa y una existencia','∀x¬Px, ∃xPx ⊢ ⊥',['La existencia aporta temporalmente Pc y la universal da ¬Pc para el mismo c.','La contradicción no menciona c, de modo que puede salir del supuesto mediante E∃.'],'''
∀x¬Px;premisa
∃xPx;premisa
Pc;supuesto
¬Pc;E∀ 1
⊥;E¬ 3,4
Pc→⊥;I→ 3-5
⊥;E∃ 2,6
''')
proof('Un contraejemplo se transmite hacia atrás','∀x(Px→Qx), ∃x¬Qx ⊢ ∃x¬Px',['Abrí ¬Qc con c nueva. Para obtener ¬Pc, suponé Pc y aplicá la condición universal.','La contradicción con ¬Qc permite negar Pc. Introducí ∃x¬Px y eliminá el testigo de la premisa.'],'''
∀x(Px→Qx);premisa
∃x¬Qx;premisa
¬Qc;supuesto
Pc;supuesto
Pc→Qc;E∀ 1
Qc;E→ 4,5
⊥;E¬ 3,6
¬Pc;I¬ 4-7
∃x¬Px;I∃ 8
¬Qc→∃x¬Px;I→ 3-9
∃x¬Px;E∃ 2,10
''')
proof('Aplicar simetría a un par nombrado','∀x∀y(Rxy→Ryx), Rab ⊢ Rba',['Eliminá un cuantificador por vez: primero x por a, después y por b.','Obtenés Rab→Rba. La segunda premisa aporta el antecedente y E→ da la meta.'],'''
∀x∀y(Rxy→Ryx);premisa
Rab;premisa
∀y(Ray→Rya);E∀ 1
Rab→Rba;E∀ 3
Rba;E→ 2,4
''')
proof('Elegir una fila de una relación','∀x∃yRxy ⊢ ∃yRay',['La premisa ya afirma una existencia para cada x. Sólo necesitás el caso x=a.','Aplicá E∀ a la matriz ∃yRxy. No hay que eliminar ∃y: es justamente la conclusión pedida.'],'''
∀x∃yRxy;premisa
∃yRay;E∀ 1
''')
proof('Agregar una existencia al primer argumento','∃xRax ⊢ ∃y∃xRxy',['Abrí Rac con c nueva: c ocupa el segundo argumento.','Primero cuantificá el primer argumento a para obtener ∃xRxc; después cuantificá c mediante y. Cerrá el testigo.'],'''
∃xRax;premisa
Rac;supuesto
∃xRxc;I∃ 2
∃y∃xRxy;I∃ 3
Rac→∃y∃xRxy;I→ 2-4
∃y∃xRxy;E∃ 1,5
''')
proof('La diagonal de una relación universal','∀x∀yRxy ⊢ ∀xRxx',['Elegí c arbitraria para el primer cuantificador y el mismo c para el segundo.','Rcc es la instancia de la diagonal. Generalizá para todos los objetos.'],'''
∀x∀yRxy;premisa
∀yRcy;E∀ 1
Rcc;E∀ 2
∀xRxx;I∀ 3
''')
proof('Fortalecer el antecedente','∀x(Px→Qx) ⊢ ∀x((Px∧Rx)→Qx)',['Suponé Pc∧Rc para un c arbitrario. La primera parte alcanza para activar la premisa.','Obtené Qc, cerrá el supuesto completo y generalizá. No hace falta usar Rc.'],'''
∀x(Px→Qx);premisa
Pc∧Rc;supuesto
Pc;E∧ 2
Pc→Qc;E∀ 1
Qc;E→ 3,4
(Pc∧Rc)→Qc;I→ 2-5
∀x((Px∧Rx)→Qx);I∀ 6
''')
proof('Dos consecuencias del mismo antecedente','∀x(Px→Qx), ∀x(Px→Rx) ⊢ ∀x(Px→(Qx∧Rx))',['Suponé Pc para c arbitraria. Aplicá ambas condiciones a esa misma hipótesis.','Una vez obtenidos Qc y Rc, unilos con I∧. Cerrá Pc antes de I∀.'],'''
∀x(Px→Qx);premisa
∀x(Px→Rx);premisa
Pc;supuesto
Pc→Qc;E∀ 1
Pc→Rc;E∀ 2
Qc;E→ 3,4
Rc;E→ 3,5
Qc∧Rc;I∧ 6,7
Pc→(Qc∧Rc);I→ 3-8
∀x(Px→(Qx∧Rx));I∀ 9
''')
proof('Un testigo con una disyunción','∃x(Px∨Qx) ⊢ ∃xPx∨∃xQx',['El testigo c cumple Pc∨Qc, pero no sabés qué disyunto. Abrí y cerrá los dos casos.','En el primer caso obtené ∃xPx y la disyunción final; en el segundo obtené ∃xQx y esa misma disyunción.','Usá E∨ dentro del supuesto del testigo; después cerrá ese supuesto con E∃.'],'''
∃x(Px∨Qx);premisa
Pc∨Qc;supuesto
Pc;supuesto
∃xPx;I∃ 3
∃xPx∨∃xQx;I∨ 4
Pc→(∃xPx∨∃xQx);I→ 3-5
Qc;supuesto
∃xQx;I∃ 7
∃xPx∨∃xQx;I∨ 8
Qc→(∃xPx∨∃xQx);I→ 7-9
∃xPx∨∃xQx;E∨ 2,6,10
(Pc∨Qc)→(∃xPx∨∃xQx);I→ 2-11
∃xPx∨∃xQx;E∃ 1,12
''')
proof('Una disyunción entre existencias','∃xPx∨∃xQx ⊢ ∃x(Px∨Qx)',['La disyunción principal exige dos casos. Dentro de cada uno, la existencia requiere su propio testigo.','Desde Pc, construí Pc∨Qc y después la existencia final. En el caso de Q, repetí con Qd y Pd∨Qd.','Cerrá primero cada testigo y después cada caso; E∨ reúne los resultados.'],'''
∃xPx∨∃xQx;premisa
∃xPx;supuesto
Pc;supuesto
Pc∨Qc;I∨ 3
∃x(Px∨Qx);I∃ 4
Pc→∃x(Px∨Qx);I→ 3-5
∃x(Px∨Qx);E∃ 2,6
∃xPx→∃x(Px∨Qx);I→ 2-7
∃xQx;supuesto
Qd;supuesto
Pd∨Qd;I∨ 10
∃x(Px∨Qx);I∃ 11
Qd→∃x(Px∨Qx);I→ 10-12
∃x(Px∨Qx);E∃ 9,13
∃xQx→∃x(Px∨Qx);I→ 9-14
∃x(Px∨Qx);E∨ 1,8,15
''')
proof('Una disyunción entre universales','∀xPx∨∀xQx ⊢ ∀x(Px∨Qx)',['Abrí primero el caso ∀xPx. Instanciá en c y construí Pc∨Qc; podés generalizar porque c no aparece en el supuesto universal.','Repetí desde ∀xQx. Ambos casos producen la misma universal, así que aplicá E∨.'],'''
∀xPx∨∀xQx;premisa
∀xPx;supuesto
Pc;E∀ 2
Pc∨Qc;I∨ 3
∀x(Px∨Qx);I∀ 4
∀xPx→∀x(Px∨Qx);I→ 2-5
∀xQx;supuesto
Qd;E∀ 7
Pd∨Qd;I∨ 8
∀x(Px∨Qx);I∀ 9
∀xQx→∀x(Px∨Qx);I→ 7-10
∀x(Px∨Qx);E∨ 1,6,11
''')
proof('Un testigo que cumple un condicional','∃x(Px→Qx), ∀xPx ⊢ ∃xQx',['La existencia no afirma Q directamente: el testigo sólo satisface Pc→Qc.','La otra premisa sí garantiza Pc. Aplicá E→, cuantificá Qc y cerrá el testigo.'],'''
∃x(Px→Qx);premisa
∀xPx;premisa
Pc→Qc;supuesto
Pc;E∀ 2
Qc;E→ 3,4
∃xQx;I∃ 5
(Pc→Qc)→∃xQx;I→ 3-6
∃xQx;E∃ 1,7
''')
proof('Excluir el antecedente para todos','∀x(Px→Qx), ∀x¬Qx ⊢ ∀x¬Px',['Para c arbitraria, suponé Pc. La primera universal da Qc y la segunda ¬Qc.','La contradicción permite cerrar ¬Pc. Ya sin el supuesto particular, generalizá.'],'''
∀x(Px→Qx);premisa
∀x¬Qx;premisa
Pc;supuesto
Pc→Qc;E∀ 1
Qc;E→ 3,4
¬Qc;E∀ 2
⊥;E¬ 5,6
¬Pc;I¬ 3-7
∀x¬Px;I∀ 8
''')
proof('Conservar una propiedad mientras cambia otra','∃x(Px∧Rx), ∀x(Rx→Qx) ⊢ ∃x(Px∧Qx)',['El testigo inicial aporta Pc y Rc. Conservá Pc y usá Rc para obtener Qc.','La conclusión debe juntar Pc y Qc del mismo testigo antes de introducir la existencia.'],'''
∃x(Px∧Rx);premisa
∀x(Rx→Qx);premisa
Pc∧Rc;supuesto
Pc;E∧ 3
Rc;E∧ 3
Rc→Qc;E∀ 2
Qc;E→ 5,6
Pc∧Qc;I∧ 4,7
∃x(Px∧Qx);I∃ 8
(Pc∧Rc)→∃x(Px∧Qx);I→ 3-9
∃x(Px∧Qx);E∃ 1,10
''')
proof('Un testigo dependiente de cada individuo','∀x∃yRxy, ∀x∀y(Rxy→Qy) ⊢ ∀x∃y(Rxy∧Qy)',['Fijá c arbitraria. La primera premisa da alguien relacionado con c; abrí Rcd con d nueva.','La segunda premisa transforma Rcd en Qd. Reuní ambas cosas e introducí ∃y antes de cerrar el testigo d.','Una vez que d desapareció, podés generalizar c: el argumento sirve para cada individuo.'],'''
∀x∃yRxy;premisa
∀x∀y(Rxy→Qy);premisa
∃yRcy;E∀ 1
Rcd;supuesto
∀y(Rcy→Qy);E∀ 2
Rcd→Qd;E∀ 5
Qd;E→ 4,6
Rcd∧Qd;I∧ 4,7
∃y(Rcy∧Qy);I∃ 8
Rcd→∃y(Rcy∧Qy);I→ 4-9
∃y(Rcy∧Qy);E∃ 3,10
∀x∃y(Rxy∧Qy);I∀ 11
''')
proof('Un objeto relacionado con todos y consigo mismo','∃x∀yRxy ⊢ ∃xRxx',['Abrí ∀yRcy con c nueva. “Todos” incluye al propio c, por lo que E∀ permite Rcc.','Usá Rcc como instancia de Rxx e introducí ∃x. El nombre c debe desaparecer antes de E∃.'],'''
∃x∀yRxy;premisa
∀yRcy;supuesto
Rcc;E∀ 2
∃xRxx;I∃ 3
∀yRcy→∃xRxx;I→ 2-4
∃xRxx;E∃ 1,5
''')
proof('Convertir una incompatibilidad en condicional','¬∃x(Px∧Qx) ⊢ ∀x(Px→¬Qx)',['Elegí c arbitraria y suponé Pc. Para negar Qc, abrí Qc.','La conjunción da la existencia prohibida. Cerrá Qc con I¬, luego Pc con I→ y finalmente aplicá I∀.'],'''
¬∃x(Px∧Qx);premisa
Pc;supuesto
Qc;supuesto
Pc∧Qc;I∧ 2,3
∃x(Px∧Qx);I∃ 4
⊥;E¬ 1,5
¬Qc;I¬ 3-6
Pc→¬Qc;I→ 2-7
∀x(Px→¬Qx);I∀ 8
''')
proof('Eliminar un disyunto para cada individuo','∀x(Px∨Qx), ∀x¬Px ⊢ ∀xQx',['Instanciá ambas premisas en c arbitraria. La disyunción Pc∨Qc exige considerar los dos casos.','Si Pc, chocás con ¬Pc y obtenés Qc por EFSQ. Si Qc, reiterás Qc.','Cerrá ambos casos y aplicá E∨; después generalizá c.'],'''
∀x(Px∨Qx);premisa
∀x¬Px;premisa
Pc∨Qc;E∀ 1
¬Pc;E∀ 2
Pc;supuesto
⊥;E¬ 4,5
Qc;EFSQ 6
Pc→Qc;I→ 5-7
Qc;supuesto
Qc;Rep 9
Qc→Qc;I→ 9-10
Qc;E∨ 3,8,11
∀xQx;I∀ 12
''')
from verificar import validate
out=['# Variantes resueltas · Deducción natural (V26–V50)\n']
assert len(P)==25
for n,(title,goal,st,lines) in enumerate(P,26):
 stack=[];rows=[]
 for i,l in enumerate(lines,1):
  f,r=l.split(';');r=r.strip()
  if r=='supuesto':stack.append(i)
  elif r.startswith(('I→','I¬')):stack.pop()
  rows.append((i,f,r,', '.join(map(str,stack)) or '—'))
 validate(rows)
 table='| Línea | Fórmula | Regla y referencias | Abiertos |\n| --- | --- | --- | --- |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows)+'\n'
 out.append(header(n,title,'Demuestre mediante deducción natural el siguiente argumento.')+math(goal)+'\n'+steps(st)+'\n'+table)
(H/'variantes_deduccion.md').write_text('\n'.join(out))
M=[]
def evaluation(title,f,D,I,st,result,g=None):M.append((title,'Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.',f,D,I,st,result,g))
evaluation('Un condicional con consecuente falso','Pa→Rab',[1,2],dict(a=1,b=2,P={1},R={(2,1)}),['I(a)=1 pertenece a I(P), así que Pa es V.','El par necesario para Rab es (1,2). No está en I(R): Rab es F. La presencia de (2,1) no sirve porque invierte la relación.','Un condicional con antecedente V y consecuente F es F.'],False)
evaluation('Una fila vacía refuta una universal','∀x∃yRxy',[1,2,3],dict(R={(1,2),(2,1)}),['Para x=1 sirve y=2; para x=2 sirve y=1.','Para x=3 no hay ningún par que empiece con 3. Todos los y del dominio fallan.','La instancia ∃yR3y es F; ese solo x hace falso el universal.'],False)
evaluation('Una fila completa prueba una existencia','∃x∀yRxy',[1,2,3],dict(R={(2,1),(2,2),(2,3),(1,3)}),['Probá x=2. Los tres pares (2,1),(2,2),(2,3) están en I(R).','Por eso el universal interior es V para x=2.','Ese testigo basta para la existencia exterior. No importa que otras filas estén incompletas.'],True)
evaluation('Una columna completa','∃y∀xRxy',[1,2,3],dict(R={(1,3),(2,3),(3,3)}),['Elegí y=3 y mantenelo fijo.','Para x=1,2,3, los pares con destino 3 pertenecen a I(R). El universal interior es V.','Por ∃, la fórmula es V: todos se relacionan con el mismo objeto 3.'],True)
evaluation('Una columna que no recibe flechas','∀y∃xRxy',[1,2,3],dict(R={(1,1),(2,1),(3,2)}),['Los destinos 1 y 2 reciben flechas: (1,1) y (3,2) ofrecen testigos.','El destino 3 no aparece como segundo componente de ningún par. Para y=3 la existencia es F.','Por ∀, la fórmula es F. Que todas las filas tengan salida no alcanza para que cada columna reciba una.'],False)
evaluation('Un universal restringido verdadero','∀x(Px→∃y(Qy∧Rxy))',[1,2,3],dict(P={1,3},Q={2},R={(1,2),(3,2)}),['Los únicos objetos con P son 1 y 3. Para ambos, y=2 tiene Q y recibe una flecha desde ellos.','Para x=2, Px es F y su condicional es V, aunque no tenga salidas.','Todas las instancias son V; el universal es V.'],True)
evaluation('Ningún testigo satisface toda la conjunción','∃x(Px∧∀yRxy)',[1,2],dict(P={1},R={(2,1),(2,2)}),['x=1 tiene P, pero su fila está vacía; no cumple ∀yRxy.','x=2 se relaciona con todos, pero no tiene P.','Cada candidato falla en alguna parte de la conjunción. No se pueden combinar propiedades de distintos objetos: la existencia es F.'],False)
evaluation('Una sola flecha sin inversa','∀x∀y(Rxy→Ryx)',[1,2,3],dict(R={(1,2),(2,1),(2,3)}),['Para refutar una universal basta una pareja que falle. Probá x=2,y=3.','R2,3 es V porque (2,3) está en I(R); R3,2 es F porque falta (3,2).','El condicional de esa pareja es F. La fórmula es F: la relación no es simétrica.'],False)
evaluation('Dos pasos sin conexión directa','∀x∀y∀z((Rxy∧Ryz)→Rxz)',[1,2,3],dict(R={(1,2),(2,3)}),['Elegí x=1,y=2,z=3. Están las flechas 1 a 2 y 2 a 3.','El antecedente Rxy∧Ryz es V, pero falta (1,3), de modo que Rxz es F.','Ese condicional falso refuta la universal. La relación no es transitiva.'],False)
evaluation('El mayor de un dominio finito','∃x∀y(Ryx∨Rxx)',[1,2,3],dict(R={(1,2),(1,3),(2,3)}),['R significa aquí menor que según la extensión dada. Todos los lazos Rxx son F.','Para cualquier candidato x, el universal incluye y=x. Allí Ryx también se vuelve Rxx y la disyunción es F.','Ningún x sirve, ni siquiera 3. Ser el mayor no significa ser mayor que sí mismo: la fórmula es F.'],False)
out=['# Variantes resueltas · Modelos y validez (V51–V75)\n']
for n,(title,en,f,D,I,st,v,g) in enumerate(M,51):
 out.append(header(n,title,en)+model(D,I)+'\n'+math(f)+'\n'+steps(st)+'\n**Resultado: '+('verdadera' if v else 'falsa')+'.**\n');case(n,f,D,I,v,g)
# Countermodels specify and test every premise and the conclusion.
C=[('Afirmar el consecuente no prueba el antecedente',['∀x(Px→Qx)','∃xQx'],'∃xPx',[1],dict(P=set(),Q={1}),['La primera premisa es V: para el único objeto Px es F, de modo que el condicional es V.','La segunda premisa es V por el testigo 1, que tiene Q.','La conclusión es F porque no hay ningún P. El mismo modelo hace verdaderas ambas premisas y falsa la conclusión: no es una consecuencia válida.']),('Una existencia de condicional no conecta dos existencias',['∃x(Px→Qx)'],'∃xPx→∃xQx',[1,2],dict(P={1},Q=set()),['La premisa es V: x=2 no tiene P, por lo que su condicional Px→Qx es V aunque Q esté vacío.','En la conclusión, ∃xPx es V por 1 y ∃xQx es F. Su condicional es F.','El testigo que hace verdadero el condicional de la premisa no es un P que produzca Q. El argumento es inválido.']),('Una fila completa no completa las demás',['∃x∀yRxy'],'∀x∃yRxy',[1,2],dict(R={(1,1),(1,2)}),['La premisa es V: x=1 se relaciona con ambos objetos.','En la conclusión falla x=2, cuya fila no tiene ninguna salida.','Es un contramodelo: la existencia de un objeto relacionado con todos no asegura una salida para cada objeto.']),('Tener salidas no garantiza recibir flechas',['∀x∃yRxy'],'∀y∃xRxy',[1,2],dict(R={(1,1),(2,1)}),['Para x=1 y x=2 sirve y=1. La premisa es V.','La columna y=2 no recibe flechas; su existencia interior es F. La conclusión es F.','La diferencia es la dirección: filas con salida y columnas con entrada son condiciones distintas.']),('Cada objeto elige una alternativa diferente',['∀x(Px∨Qx)'],'∀xPx∨∀xQx',[1,2],dict(P={1},Q={2}),['El objeto 1 cumple P y el 2 cumple Q. Cada instancia de Px∨Qx es V; la premisa es V.','∀xPx es F por 2; ∀xQx es F por 1. La disyunción de universales es F.','El universal de una disyunción no exige que todos cumplan el mismo disyunto. El argumento es inválido.'])]
for n,(title,fs,c,D,I,st) in enumerate(C,61):
 out.append(header(n,title,'Decida si la conclusión se sigue semánticamente de las premisas. Si no, construya un contramodelo.')+math(', '.join(fs)+' ⊨ '+c)+'\n'+model(D,I)+'\n'+steps(st))
 for f in fs:case(n,f,D,I,1)
 case(n,c,D,I,0)
out.append(header(66,'Un condicional entre universales','Clasifique ∀xPx→∀xQx como válida, contingente o insatisfacible. Dé los modelos necesarios.')+steps(['Para falsearlo necesitás que todos tengan P y que alguien no tenga Q. Un objeto alcanza.','Para hacerlo verdadero podés hacer falso el antecedente: basta dejar P vacío.','Los dos modelos siguientes dan resultados diferentes; la fórmula es contingente.'])+'\n**Modelo verdadero**\n\n'+model([1],dict(P=set(),Q=set()))+'\n**Modelo falso**\n\n'+model([1],dict(P={1},Q=set())))
case(66,'∀xPx→∀xQx',[1],dict(P=set(),Q=set()),1);case(66,'∀xPx→∀xQx',[1],dict(P={1},Q=set()),0)
out.append(header(67,'Debilitar la propiedad de una existencia','Clasifique ∃xPx→∃x(Px∨Qx) y justifique sin limitarse a un ejemplo.')+steps(['Sea M cualquier modelo. Si no hay P, el antecedente es F y el condicional V.','Si hay P, elegí un testigo d. Como Pd es V, Pd∨Qd es V aunque no sepamos Qd.','El mismo d prueba la existencia del consecuente. En todos los casos el condicional es V: es válida.']))
out.append(header(68,'Una condición universal y su excepción','Clasifique ∀x(Px→Qx)∧∃x(Px∧¬Qx).')+steps(['Si la fórmula fuera V, su existencia daría un objeto d con Pd V y Qd F.','Su universal exigiría Pd→Qd V para ese mismo d. Pero ese condicional tiene antecedente V y consecuente F.','Las dos partes no pueden ser verdaderas a la vez: la fórmula es insatisfacible. En cualquier modelo falla al menos una.']))
case(68,'∀x(Px→Qx)∧∃x(Px∧¬Qx)',[1],dict(P=set(),Q=set()),0)
D=[1,2];I=dict(P={1},Q={1});fs=['∃xPx','∀x(Px→Qx)','∃x¬Qx']
out.append(header(69,'Satisfacer una inclusión y una excepción','Construya un modelo de las tres oraciones: ∃xPx; ∀x(Px→Qx); ∃x¬Qx. Explique por qué un solo objeto no alcanza.')+model(D,I)+steps(['1 pertenece a P, así que satisface la primera existencia.','Todo P pertenece a Q: 1 tiene ambas propiedades y para 2 el antecedente P es F. La universal es V.','2 no tiene Q y satisface la última existencia.','Con un único objeto, la primera y segunda oraciones le exigirían Q y la tercera ¬Q. Necesitás al menos dos objetos.']))
for f in fs:case(69,f,D,I,1)
D=[1,2];I=dict(R={(1,1),(2,2),(1,2)});fs=['∀xRxx','∃x∃y(Rxy∧¬Ryx)']
out.append(header(70,'Reflexividad sin simetría','Construya un modelo de ∀xRxx y ∃x∃y(Rxy∧¬Ryx).')+model(D,I)+steps(['Incluí los dos lazos: así cada objeto se relaciona consigo mismo y la universal es V.','Agregá (1,2), pero no (2,1). Para x=1,y=2, Rxy es V y Ryx es F.','Ese par satisface la existencia. La reflexividad no exige simetría; ambas condiciones de la consigna son compatibles.']))
for f in fs:case(70,f,D,I,1)
out.append(header(71,'Un conjunto incompatible por dos pasos','Decida si {∀x(Px→Qx), ∀x(Qx→Rx), ∃x(Px∧¬Rx)} es satisfacible.')+steps(['La existencia obligaría a tener un objeto d con P y sin R.','La primera universal le daría Q; la segunda, R.','El mismo objeto tendría R y ¬R. No puede existir un modelo común: el conjunto es insatisfacible.']))
D=[1,2,3];I=dict(R={(1,1),(2,2),(3,3),(1,2),(2,3)})
out.append(header(72,'Tres propiedades distintas de una relación','Determine si la relación del modelo es reflexiva, simétrica y transitiva. Justifique cada respuesta.')+model(D,I)+steps(['Reflexiva significa ∀xRxx. Están los tres lazos: es reflexiva.','Simétrica significa ∀x∀y(Rxy→Ryx). Está (1,2) y falta (2,1): no es simétrica.','Transitiva significa ∀x∀y∀z((Rxy∧Ryz)→Rxz). Están (1,2) y (2,3), pero falta (1,3): no es transitiva.']))
for f,v in [('∀xRxx',1),('∀x∀y(Rxy→Ryx)',0),('∀x∀y∀z((Rxy∧Ryz)→Rxz)',0)]:case(72,f,D,I,v)
D=[1,2];I=dict(R={(1,2)});f='Rxy∧∃xRxy'
out.append(header(73,'Una variable libre y otra ligada con el mismo nombre','Evalúe Rxy∧∃xRxy con g(x)=2 y g(y)=2 en el modelo siguiente.')+model(D,I)+steps(['En el primer átomo usá la asignación inicial: Rxy se evalúa como R2,2, que es F.','En el existencial se cambia sólo x. Con x=1 y manteniendo y=2, el par (1,2) está en R: ∃xRxy es V.','La conjunción tiene valores F y V, por lo que es F. La x ligada del segundo componente no modifica la x libre del primero.']))
case(73,f,D,I,0,dict(x=2,y=2))
out.append(header(74,'Funciones dentro de una evaluación','En D={1,2}, a nombra 1, P se interpreta como {1}, y f intercambia los objetos: f(1)=2, f(2)=1. Evalúe Pf(a) y ∀xPf(f(x)).')+r'''
$$
\begin{aligned}
D&=\lbrace1,2\rbrace\\
I(a)&=1 & I(P)&=\lbrace1\rbrace\\
I(f)(1)&=2 & I(f)(2)&=1
\end{aligned}
$$

'''+steps(['Evaluá el término de adentro hacia afuera: a denota 1 y f(a) denota 2. Como 2 no pertenece a P, Pf(a) es F.','Aplicar f dos veces devuelve el objeto inicial: f(f(1))=1 y f(f(2))=2.','Para x=2, Pf(f(x)) es F. Esa instancia refuta la universal, que también es F.']))
out.append(header(75,'Justificar una consecuencia sin elegir un modelo','Pruebe por modelos: ∀x(Px→∃y(Qy∧Rxy)), ∀y(Qy→Sy) ⊨ ∀x(Px→∃y(Sy∧Rxy)).')+steps(['Sea M un modelo cualquiera de las dos premisas. Elegí un objeto d cualquiera. Si d no tiene P, el condicional de la conclusión ya es V.','Si d tiene P, la primera premisa da un objeto e con Q y relacionado desde d: Qe y Rde son V.','La segunda premisa exige Qe→Se; por eso Se es V. El mismo e cumple Se∧Rde y prueba la existencia del consecuente.','Así el condicional es V para cualquier d. Por ∀, la conclusión es V en todo modelo de las premisas: la consecuencia es válida.']))
(H/'variantes_modelos.md').write_text('\n'.join(out))
# Five syntax variants, each with all requested outputs.
out=['# Variantes resueltas · Sintaxis (V76–V80)\n']
out.append(header(76,'Un cuantificador en cada rama','Analice ∀x(Px→Rxy)∧∃yQy: árbol, signo principal, alcance y variables libres. Calcule además [a/y].')+steps(['El signo principal es ∧. La izquierda es una universal sobre Px→Rxy; la derecha, una existencia sobre Qy.','La y de Rxy está libre: el ∃y de la derecha no alcanza la rama izquierda. Las x de la izquierda y la y de Qy están ligadas. La fórmula es abierta.','Hay tres predicados distintos: P y Q unarios, R binario.','Al sustituir a por y sólo cambia la aparición libre: ∀x(Px→Rxa)∧∃yQy.'])+'''
```text
∀x(Px→Rxy)∧∃yQy
├── ∀x(Px→Rxy)
│   └── Px→Rxy
│       ├── Px
│       └── Rxy
└── ∃yQy
    └── Qy
```
''')
out.append(header(77,'Evitar captura al sustituir una variable','Calcule [y/x]∃y(Rxy∧Py), evitando captura.')+steps(['La x de Rxy está libre y debe reemplazarse. Si escribieras ∃y(Ryy∧Py), la nueva y quedaría ligada y cambiarías el significado.','Renombrá primero la variable ligada con una nueva z: ∃z(Rxz∧Pz). Cambian las apariciones ligadas de y, no la x libre.','Ahora sustituí y por x: ∃z(Ryz∧Pz). La y que entró queda libre, como corresponde.']))
out.append(header(78,'La aridad y el argumento que falta','En un lenguaje con R binario y P unario, determine si ∀x(Rx→Px) es fórmula. Si no, indique el defecto y muestre dos reparaciones posibles.')+steps(['El universal necesita una matriz que sea fórmula. Para construir Rx→Px, ambos componentes deberían ser fórmulas.','Px está bien formado, pero Rx tiene un solo argumento y R requiere dos. La expresión completa no es fórmula.','Dos reparaciones posibles son ∀x(Rxa→Px) y ∀x(Rxx→Px). Son fórmulas diferentes: una relaciona x con a y otra consigo mismo. No se puede elegir cuál expresa la intención sin más información.']))
out.append(header(79,'Un cuantificador vacuo dentro de otro','Analice ∀x∃y(Px∧Rxx). Indique signo principal, alcances, variables libres y subfórmulas distintas.')+steps(['El constructor exterior es ∀x y su alcance es ∃y(Px∧Rxx). El alcance de ∃y es Px∧Rxx.','No aparece y en la matriz: el existencial es vacuo. Todas las x quedan ligadas por ∀x. La fórmula es cerrada.','Al desarmar el árbol obtenés cinco subfórmulas distintas: la completa, ∃y(Px∧Rxx), Px∧Rxx, Px y Rxx.','Hay dos predicados distintos, P unario y R binario. Que y no aparezca no vuelve mal formada a la fórmula.'])+'''
```text
∀x∃y(Px∧Rxx)
└── ∃y(Px∧Rxx)
    └── Px∧Rxx
        ├── Px
        └── Rxx
```
''')
out.append(header(80,'Términos anidados y variable libre','Con f unaria, R binario y P unario, clasifique f(f(a)), Rf(a)x y ∀x(Pf(x)→Rf(x)y). Analice la última fórmula y calcule [b/y].')+steps(['f(f(a)) es término: a es término y se aplica f dos veces. No es una fórmula.','Rf(a)x es fórmula atómica: sus términos son f(a) y x. Es abierta por x.','La última es fórmula: Pf(x) es atómica unaria y Rf(x)y es atómica binaria. El signo principal es ∀x; su alcance es el condicional completo.','Las x dentro de f(x) están ligadas; y queda libre. Por eso la fórmula es abierta.','Al sustituir b por y sólo cambia el segundo argumento de R: ∀x(Pf(x)→Rf(x)b). Los términos f(x) se conservan.']))
(H/'variantes_sintaxis.md').write_text('\n'.join(out))
assert len(manifest)==80 and len({e['id'] for e in manifest})==80
(H/'variantes_80.json').write_text(json.dumps({'exercises':manifest,'semantic_checks':semantics},ensure_ascii=False,indent=2)+'\n')
print('Generadas 80 variantes: 25 formalizaciones, 25 deducciones, 25 modelos y 5 de sintaxis.')
