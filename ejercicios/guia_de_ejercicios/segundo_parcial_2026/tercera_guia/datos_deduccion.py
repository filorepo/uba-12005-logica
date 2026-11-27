N=[]
def n(title,goal,plan,proof,control):N.append((title,goal,plan,proof.strip(),control))
n('Repaso fácil: reunir dos universales','∀xAx∧∀xBx ⊢ ∀x(Ax∧Bx)','Extraé los dos universales por E∧; instancialos con la misma c arbitraria mediante E∀; reuní sus resultados con I∧ y generalizá con I∀. No hace falta suponer nada.', '''
∀xAx∧∀xBx;Premisa
∀xAx;E∧ 1
∀xBx;E∧ 1
Ac;E∀ 2
Bc;E∀ 3
Ac∧Bc;I∧ 4,5
∀x(Ax∧Bx);I∀ 6
''','c no aparece en la premisa ni hay supuestos abiertos. Usar Ac y Bd no daría la instancia de Ax∧Bx: hay que hablar del mismo individuo.')
n('Separar una conjunción universal','∀x(Px∧Qx) ⊢ ∀xPx∧∀xQx','Instanciá el universal con c por E∀. Sacá cada conjunción con E∧, generalizá cada propiedad con I∀ y uní los universales mediante I∧.', '''
∀x(Px∧Qx);Premisa
Pc∧Qc;E∀ 1
Pc;E∧ 2
Qc;E∧ 2
∀xPx;I∀ 3
∀xQx;I∀ 4
∀xPx∧∀xQx;I∧ 5,6
''','La regla final es I∧ porque el signo principal de la meta es ∧. La constante c es arbitraria en ambas generalizaciones.')
n('Universal y dato de un individuo','∀x(Px→Qx), Pa ⊢ Qa','El dato particular usa a; instanciá el universal con esa misma a mediante E∀. Después E→ combina el antecedente Pa con Pa→Qa.', '''
∀x(Px→Qx);Premisa
Pa;Premisa
Pa→Qa;E∀ 1
Qa;E→ 2,3
''','No necesitás un nombre nuevo para E∀. Aquí a ya está dado; no podrías generalizar Qa a ∀xQx desde estas premisas.')
n('Construir una existencia desde un nombre','Pa, Qa ⊢ ∃x(Px∧Qx)','Reuní las dos propiedades del mismo a con I∧. La instancia Pa∧Qa habilita I∃: existe alguien con ambas.', '''
Pa;Premisa
Qa;Premisa
Pa∧Qa;I∧ 1,2
∃x(Px∧Qx);I∃ 3
''','I∃ permite usar una constante dada. No necesita cerrar supuestos cuando la instancia proviene de premisas permanentes.')
n('Relación con un lugar fijo','∀xRxa ⊢ Rba','E∀ reemplaza la variable x por b. La constante a que ya estaba en la matriz queda fija en el segundo lugar.', '''
∀xRxa;Premisa
Rba;E∀ 1
''','Rab sería otra fórmula: cambia el orden de argumentos. La sustitución no reemplaza todas las letras minúsculas.')
n('Dos universales, dos instanciaciones','∀x∀yRxy ⊢ Rab','Quitá primero ∀x usando a; queda ∀yRay. Después quitá ∀y usando b. Cada línea elimina un cuantificador.', '''
∀x∀yRxy;Premisa
∀yRay;E∀ 1
Rab;E∀ 2
''','No uses c arbitraria si la meta exige nombres concretos a y b. E∀ permite precisamente esas instancias.')
n('Renombrar una variable ligada mediante reglas','∀xPx ⊢ ∀yPy','Instanciá con c arbitraria por E∀ y volvé a generalizar usando la variable y por I∀.', '''
∀xPx;Premisa
Pc;E∀ 1
∀yPy;I∀ 2
''','La letra de una variable ligada no fija un individuo. c no aparece en premisas ni en la conclusión.')
n('Proyectar una propiedad universal','∀x(Px∧Qx) ⊢ ∀xPx','Obtené Pc∧Qc por E∀, extraé Pc por E∧ y generalizá con I∀ porque c no tiene propiedades particulares asumidas.', '''
∀x(Px∧Qx);Premisa
Pc∧Qc;E∀ 1
Pc;E∧ 2
∀xPx;I∀ 3
''','No elimines ∧ directamente sobre ∀x(Px∧Qx): la conectiva principal de la premisa es ∀; primero hay que instanciar.')
n('Aplicar una regla a todos','∀x(Px→Qx), ∀xPx ⊢ ∀xQx','Usá c arbitraria en ambos universales; E→ obtiene Qc y después I∀ permite generalizar.', '''
∀x(Px→Qx);Premisa
∀xPx;Premisa
Pc→Qc;E∀ 1
Pc;E∀ 2
Qc;E→ 3,4
∀xQx;I∀ 5
''','Pc proviene de un universal, no de un supuesto particular abierto. Por eso c conserva arbitrariedad.')
n('Meta condicional: abrir y cerrar','∀x(Px→Qx) ⊢ Pa→Qa','Para construir Pa→Qa, abrí Pa como supuesto; instanciá la premisa con a, obtené Qa por E→ y descargá Pa con I→.', '''
∀x(Px→Qx);Premisa
Pa;Supuesto
Pa→Qa;E∀ 1
Qa;E→ 2,3
Pa→Qa;I→ 2-4
''','Esta meta también sale por E∀ directamente; la versión larga muestra la apertura y descarga que se necesita en casos anidados. No confundir la línea 2 con una premisa permanente.')
n('Moby Dick: dos supuestos anidados','∀x(Bx→Mx) ⊢ Bd→(∀x(Mx→Vx)→Vd)','Abrí Bd y luego ∀x(Mx→Vx), en el orden de los antecedentes de la meta. E∀ da Bd→Md y Md→Vd; dos E→ dan Vd. Cerrá primero el supuesto interior, luego el exterior.', '''
∀x(Bx→Mx);Premisa
Bd;Supuesto
∀x(Mx→Vx);Supuesto
Bd→Md;E∀ 1
Md;E→ 2,4
Md→Vd;E∀ 3
Vd;E→ 5,6
∀x(Mx→Vx)→Vd;I→ 3-7
Bd→(∀x(Mx→Vx)→Vd);I→ 2-8
''','La línea 8 sigue dependiendo de Bd. Recién la 9 queda sin supuestos. Los universales dentro de una conclusión no se copian como premisas del ejercicio.')
n('Encadenar reglas y generalizar al final','∀x(Px→Qx), ∀x(Qx→Rx) ⊢ ∀x(Px→Rx)','Elegí c fresca; suponé Pc para obtener Rc mediante los dos condicionales instanciados. Cerrá Pc→Rc con I→ antes de I∀.', '''
∀x(Px→Qx);Premisa
∀x(Qx→Rx);Premisa
Pc;Supuesto
Pc→Qc;E∀ 1
Qc→Rc;E∀ 2
Qc;E→ 3,4
Rc;E→ 5,6
Pc→Rc;I→ 3-7
∀x(Px→Rx);I∀ 8
''','I∀ se aplica a Pc→Rc, no a Rc mientras Pc esté supuesto. El cierre hace desaparecer la dependencia particular de c.')
n('Repaso difícil: trasladar una existencia','∀x(Ax→Bx), ∃xAx ⊢ ∃xBx','Abrí Ac con c fresca como testigo auxiliar de la existencia. E∀ y E→ producen Bc. I∃ permite formular la meta sin c. Cerrá el supuesto por I→ y terminá E∃.', '''
∀x(Ax→Bx);Premisa
∃xAx;Premisa
Ac;Supuesto
Ac→Bc;E∀ 1
Bc;E→ 3,4
∃xBx;I∃ 5
Ac→∃xBx;I→ 3-6
∃xBx;E∃ 2,7
''','La existencia en 6 depende de Ac; la de 8 no. La c auxiliar no aparece en las premisas originales ni en ∃xBx. Este es el molde central para el difícil.')
n('Animales: conservar una propiedad','∃x(Ax∧Ex), ∀x(Ex→¬Sx) ⊢ ∃x(Ax∧¬Sx)','Suponé Ac∧Ec con c fresca. Conservá Ac, usá Ec con la regla instanciada para obtener ¬Sc y reconstruí Ac∧¬Sc. I∃, I→ y E∃ cierran la prueba.', '''
∃x(Ax∧Ex);Premisa
∀x(Ex→¬Sx);Premisa
Ac∧Ec;Supuesto
Ac;E∧ 3
Ec;E∧ 3
Ec→¬Sc;E∀ 2
¬Sc;E→ 5,6
Ac∧¬Sc;I∧ 4,7
∃x(Ax∧¬Sx);I∃ 8
(Ac∧Ec)→∃x(Ax∧¬Sx);I→ 3-9
∃x(Ax∧¬Sx);E∃ 1,10
''','No pierdas “animal”: ∃x¬Sx sería una conclusión más débil que la pedida. La negación sale por E→, sin necesitar una prueba por absurdo.')
n('Existencia de una conjunción a una propiedad','∃x(Px∧Qx) ⊢ ∃xPx','Abrí Pc∧Qc con c nueva; E∧ extrae Pc, I∃ obtiene ∃xPx y el cierre I→ seguido de E∃ elimina la dependencia del auxiliar.', '''
∃x(Px∧Qx);Premisa
Pc∧Qc;Supuesto
Pc;E∧ 2
∃xPx;I∃ 3
(Pc∧Qc)→∃xPx;I→ 2-4
∃xPx;E∃ 1,5
''','No escribas Pc por E∃ directamente. El existencial sólo habilita el uso del testigo dentro de una subprueba controlada.')
n('Existencial con relación y una constante dada','∃xRxa, ∀x(Rxa→Px) ⊢ ∃xPx','a queda fija como destino. Elegí c nueva para el individuo que se relaciona con a; suponé Rca. Instanciá la regla con c y obtené Pc; luego I∃ y cierre E∃.', '''
∃xRxa;Premisa
∀x(Rxa→Px);Premisa
Rca;Supuesto
Rca→Pc;E∀ 2
Pc;E→ 3,4
∃xPx;I∃ 5
Rca→∃xPx;I→ 3-6
∃xPx;E∃ 1,7
''','c no reemplaza a: sólo reemplaza x. Suponer Raa identificaría sin permiso al testigo con el destino nombrado.')
n('Dos pasos entre existencia y meta','∃xPx, ∀x(Px→Qx), ∀x(Qx→Rx) ⊢ ∃xRx','Dentro del supuesto Pc, recorré P→Q→R con dos E→. Después generalizá existencialmente Rc y cerrá la subprueba.', '''
∃xPx;Premisa
∀x(Px→Qx);Premisa
∀x(Qx→Rx);Premisa
Pc;Supuesto
Pc→Qc;E∀ 2
Qc→Rc;E∀ 3
Qc;E→ 4,5
Rc;E→ 6,7
∃xRx;I∃ 8
Pc→∃xRx;I→ 4-9
∃xRx;E∃ 1,10
''','Las dos reglas se instancian con la misma c: la cadena sigue al mismo testigo. No cierres E∃ antes de obtener una meta sin c.')
n('Reordenar propiedades del testigo','∃x(Px∧Qx) ⊢ ∃x(Qx∧Px)','Suponé Pc∧Qc, separá las propiedades con E∧ y reunilas en el orden nuevo con I∧. Luego I∃ y cierre E∃.', '''
∃x(Px∧Qx);Premisa
Pc∧Qc;Supuesto
Pc;E∧ 2
Qc;E∧ 2
Qc∧Pc;I∧ 4,3
∃x(Qx∧Px);I∃ 5
(Pc∧Qc)→∃x(Qx∧Px);I→ 2-6
∃x(Qx∧Px);E∃ 1,7
''','La conmutación de ∧ se demuestra con reglas; no hace falta agregar una regla de equivalencia no autorizada.')
n('Dos existencias: auxiliares distintos','∃xPx, ∃yQy ⊢ ∃x∃y(Px∧Qy)','Abrí Pc para la primera existencia y Qd para la segunda, con nombres frescos distintos. I∧ da Pc∧Qd; introducí primero ∃y y luego ∃x. Cerrá E∃ de la segunda y después de la primera.', '''
∃xPx;Premisa
∃yQy;Premisa
Pc;Supuesto
Qd;Supuesto
Pc∧Qd;I∧ 3,4
∃y(Pc∧Qy);I∃ 5
∃x∃y(Px∧Qy);I∃ 6
Qd→∃x∃y(Px∧Qy);I→ 4-7
∃x∃y(Px∧Qy);E∃ 2,8
Pc→∃x∃y(Px∧Qy);I→ 3-9
∃x∃y(Px∧Qy);E∃ 1,10
''','Los nombres auxiliares distintos no afirman que los objetos sean distintos. Impiden tratarlos injustificadamente como el mismo. No se puede reemplazar la meta por ∃x(Px∧Qx).')
n('Intercambiar dos existenciales con una relación','∃x∃yRxy ⊢ ∃y∃xRxy','El primer testigo c deja ∃yRcy. Abrí el segundo con d: Rcd. Introducí ∃x para obtener ∃xRxd, después ∃y. Descargá de adentro hacia afuera.', '''
∃x∃yRxy;Premisa
∃yRcy;Supuesto
Rcd;Supuesto
∃xRxd;I∃ 3
∃y∃xRxy;I∃ 4
Rcd→∃y∃xRxy;I→ 3-5
∃y∃xRxy;E∃ 2,6
∃yRcy→∃y∃xRxy;I→ 2-7
∃y∃xRxy;E∃ 1,8
''','La primera descarga usa d fresca respecto del supuesto exterior; la segunda descarga usa c. En ambos casos la conclusión final no contiene al auxiliar que se elimina.')
n('Negación de un universal desde una existencia','∃xPx ⊢ ¬∀x¬Px','Para obtener una negación, suponé ∀x¬Px. Dentro abrí Pc como testigo auxiliar de ∃xPx; E∀ produce ¬Pc y E¬ da ⊥. Cerrá E∃ para obtener ⊥ sin depender de Pc y finalmente I¬.', '''
∃xPx;Premisa
∀x¬Px;Supuesto
Pc;Supuesto
¬Pc;E∀ 2
⊥;E¬ 3,4
Pc→⊥;I→ 3-5
⊥;E∃ 1,6
¬∀x¬Px;I¬ 2-7
''','No descargues el supuesto exterior mientras el testigo auxiliar todavía esté abierto. E∃ también puede concluir ⊥, porque ⊥ no contiene c.')
n('Contraposición dentro de un universal','∀x(Px→Qx) ⊢ ∀x(¬Qx→¬Px)','Elegí c arbitraria. Suponé ¬Qc y luego Pc; de la regla obtenés Qc y contradicción. Cerrá ¬Pc con I¬, después ¬Qc→¬Pc con I→ y al final I∀.', '''
∀x(Px→Qx);Premisa
¬Qc;Supuesto
Pc;Supuesto
Pc→Qc;E∀ 1
Qc;E→ 3,4
⊥;E¬ 2,5
¬Pc;I¬ 3-6
¬Qc→¬Pc;I→ 2-7
∀x(¬Qx→¬Px);I∀ 8
''','No apliques I∀ mientras ¬Qc siga abierto. La prueba muestra una negación útil; no requiere memorizar la contraposición como regla adicional.')
n('Dos casos proposicionales bajo un universal','∀x(Px∨Qx), ∀x(Px→Rx), ∀x(Qx→Rx) ⊢ ∀xRx','Para c arbitraria, E∀ da una disyunción y los dos condicionales con el mismo consecuente Rc. E∨ concluye Rc y luego I∀ generaliza. Aquí los condicionales ya están disponibles: no hace falta volver a demostrarlos con supuestos.', '''
∀x(Px∨Qx);Premisa
∀x(Px→Rx);Premisa
∀x(Qx→Rx);Premisa
Pc∨Qc;E∀ 1
Pc→Rc;E∀ 2
Qc→Rc;E∀ 3
Rc;E∨ 4,5,6
∀xRx;I∀ 7
''','E∨ no permite elegir a capricho Pc o Qc. Usa ambos caminos al mismo Rc. c no aparece en las premisas originales.')
n('Existencial con disyunción: mismo cierre externo','∃x(Px∨Qx), ∀x(Px→Rx), ∀x(Qx→Rx) ⊢ ∃xRx','Suponé Pc∨Qc con c fresca. E∀ obtiene las dos rutas a Rc y E∨ permite concluirlo. I∃ quita c de la meta; I→ y E∃ cierran la dependencia del testigo.', '''
∃x(Px∨Qx);Premisa
∀x(Px→Rx);Premisa
∀x(Qx→Rx);Premisa
Pc∨Qc;Supuesto
Pc→Rc;E∀ 2
Qc→Rc;E∀ 3
Rc;E∨ 4,5,6
∃xRx;I∃ 7
(Pc∨Qc)→∃xRx;I→ 4-8
∃xRx;E∃ 1,9
''','No supongas sólo Pc: la premisa garantiza P o Q. La eliminación de la disyunción maneja esa alternativa; la de ∃ cierra el testigo. La meta de la línea 8 aún tiene un supuesto abierto.')
assert len(N)==24
