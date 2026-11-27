# El lenguaje de LPO · Forma lógica

## Forma lógica · Ejercicio 1 · Página 20

**Consigna:** Formalice los siguientes enunciados sin cuantificación. Especifique el diccionario utilizado.

<span data-original="F01"></span>

### a) Ren y Stimpy: afirmar y negar una relación

<span id="formalizacion-1a"></span>

**Enunciado:** Ren escupió a Stimpy pero Stimpy no escupió a Ren.

**Dominio y diccionario:** Individuos; r: Ren; s: Stimpy; Exy: x escupió a y.

1. La primera afirmación es Ers: Ren ocupa el primer lugar porque realiza la acción.
2. La segunda es ¬Esr: invertís los argumentos y negás esa relación.
3. “Pero” afirma ambas partes, así que las unís con ∧.

**Resultado**

$$
Ers \land  \neg Esr
$$

**Por qué esta traducción:** No es ¬Ers: la negación corresponde a la acción de Stimpy.

<span data-original="F02"></span>

### b) Dinamarca: negar una conjunción

<span id="formalizacion-1b"></span>

**Enunciado:** No es cierto que Dinamarca esté entre Alemania y Francia y sea hexagonal.

**Dominio y diccionario:** Países; d: Dinamarca; a: Alemania; f: Francia; Exyz: x está entre y y z; Hx: x es hexagonal.

1. Escribí Edaf y Hd: la relación “entre” necesita tres argumentos.
2. La afirmación interior es Edaf ∧ Hd.
3. “No es cierto que” niega esa conjunción completa.

**Resultado**

$$
\neg (Edaf \land  Hd)
$$

**Por qué esta traducción:** No niegues ambas partes por separado: la oración permite que una sea verdadera y la otra falsa.

<span data-original="F03"></span>

### c) Alberto y Jorge: una condición necesaria

<span id="formalizacion-1c"></span>

**Enunciado:** Alberto y Jorge se aman mutuamente sólo si Jorge se ama a sí mismo.

**Dominio y diccionario:** Personas; a: Alberto; j: Jorge; Axy: x ama a y.

1. “Mutuamente” exige Aaj y Aja, por lo que el antecedente es Aaj ∧ Aja.
2. “Jorge se ama a sí mismo” es Ajj.
3. “Sólo si” introduce una condición necesaria: lo anterior implica Ajj.

**Resultado**

$$
(Aaj \land  Aja) \to  Ajj
$$

**Por qué esta traducción:** El caso prohibido es que se amen mutuamente y Jorge no se ame a sí mismo.

<span data-original="F04"></span>

### d) Superman y Luisa: un condicional compuesto

<span id="formalizacion-1d"></span>

**Enunciado:** Si Superman es un extraterrestre valiente, entonces Luisa Lane no es valiente y ama a Clark Kent.

**Dominio y diccionario:** Individuos; s: Superman; l: Luisa Lane; c: Clark Kent; Ex: extraterrestre; Vx: valiente; Axy: x ama a y.

1. El antecedente exige dos propiedades de s: Es ∧ Vs.
2. El consecuente afirma ¬Vl y Alc. La negación sólo afecta a la valentía.
3. Uní antecedente y consecuente con →.

**Resultado**

$$
(Es \land  Vs) \to  (\neg Vl \land  Alc)
$$

**Por qué esta traducción:** La persona amada es c; invertir Alc cambiaría quién ama a quién.

<span data-original="F05"></span>

### e) Hitler: dos propiedades en tensión

<span id="formalizacion-1e"></span>

**Enunciado:** Hitler fue un general alemán, aunque no era alemán.

**Dominio y diccionario:** Personas; h: Hitler; Gx: x fue un general alemán; Ax: x era alemán.

1. Representá “general alemán” con G, como hace el diccionario del solucionario.
2. Escribí Gh para la primera afirmación y ¬Ah para la segunda.
3. “Aunque” afirma ambas, por lo que se usa ∧.

**Resultado**

$$
Gh \land  \neg Ah
$$

**Por qué esta traducción:** Formalizá lo dicho aunque parezca extraño; no elimines una parte por su contenido histórico.

<span data-original="F06"></span>

### f) Juan y Mariela: negar un condicional

<span id="formalizacion-1f"></span>

**Enunciado:** Juan y Mariela son hermanos, y no es cierto que si Juan es más grande que Mariela, entonces es más alto que ella.

**Dominio y diccionario:** Personas; j: Juan; m: Mariela; Hxy: x e y son hermanos; Gxy: x es más grande que y; Axy: x es más alto que y.

1. “Son hermanos” es Hjm.
2. El condicional interior es Gjm → Ajm; “no es cierto” lo niega entero.
3. Conectá Hjm y ¬(Gjm → Ajm) mediante ∧.

**Resultado**

$$
Hjm \land  \neg (Gjm \to  Ajm)
$$

**Por qué esta traducción:** Negar un condicional no equivale a negar solamente su consecuente; exige antecedente verdadero y consecuente falso.

<span data-extra="N-F1-1" data-group="f1" data-number="1"></span>

### extra-1) Dos relaciones en sentidos contrarios

**Enunciado:** Formalice: «Ana ayuda a Bruno, pero Bruno no ayuda a Ana.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas; a: Ana, b: Bruno, Axy: x ayuda a y.

2. La primera relación es Aab y la segunda Aba.

3. “Pero” une dos afirmaciones; la negación afecta sólo a la segunda.

**Resultado**

$$
Aab\land \neg Aba
$$

<span data-extra="N-F1-2" data-group="f1" data-number="2"></span>

### extra-2) Negación de una condición

**Enunciado:** Formalice: «No es cierto que, si Ana estudia, Bruno aprueba.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas; a: Ana, b: Bruno, Ex: estudia, Px: aprueba.

2. Formá primero Ea→Pb. La frase exterior niega ese condicional completo.

3. Equivale a Ea∧¬Pb: un condicional falla sólo con antecedente verdadero y consecuente falso.

**Resultado**

$$
\neg (Ea\to Pb)
$$

<span data-extra="N-F1-3" data-group="f1" data-number="3"></span>

### extra-3) Una condición necesaria

**Enunciado:** Formalice: «Ana visita Roma sólo si Bruno visita París.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas y ciudades; a: Ana, b: Bruno, r: Roma, p: París, Vxy: x visita y.

2. “Sólo si” introduce lo necesario: la visita de Ana exige la de Bruno.

3. La dirección es Var→Vbp. No se afirma que la visita de Bruno baste para que Ana visite Roma.

**Resultado**

$$
Var\to Vbp
$$

<span data-extra="N-F1-4" data-group="f1" data-number="4"></span>

### extra-4) Bicondicional y conjunción

**Enunciado:** Formalice: «Carla viaja si y sólo si Ana y Bruno trabajan.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas; c: Carla, a: Ana, b: Bruno, Vx: viaja, Tx: trabaja.

2. Ana y Bruno realizan la misma actividad, pero son dos afirmaciones: Ta y Tb.

3. El “si y sólo si” relaciona Vc con toda esa conjunción y afirma las dos direcciones.

**Resultado**

$$
Vc\leftrightarrow (Ta\land Tb)
$$


## Forma lógica · Ejercicio 2 · Página 20

**Consigna:** Formalice los siguientes enunciados con cuantificación simple. Especifique el diccionario utilizado.

<span data-original="F07"></span>

### a) Libros: un individuo con tres propiedades

<span id="formalizacion-2a"></span>

**Enunciado:** Algunos libros famosos son aburridos.

**Dominio y diccionario:** Cosas; Lx: libro; Fx: famoso; Ax: aburrido.

1. “Algunos” exige ∃x.
2. Ese mismo x debe ser libro, famoso y aburrido: (Lx ∧ Fx) ∧ Ax.
3. Poné las tres propiedades dentro del alcance de ∃x.

**Resultado**

$$
\exists x\,((Lx \land  Fx) \land  Ax)
$$

**Por qué esta traducción:** No uses tres existenciales independientes: tienen que cumplirse las tres propiedades en un mismo objeto.

<span data-original="F08"></span>

### b) Cefalópodos: una universal con disyunción

<span id="formalizacion-2b"></span>

**Enunciado:** Todos los animales cefalópodos son sensibles o valientes.

**Dominio y diccionario:** Cosas; Ax: animal; Cx: cefalópodo; Sx: sensible; Vx: valiente.

1. “Todos” exige ∀x. Seleccioná el grupo con Ax ∧ Cx.
2. A cada miembro del grupo se le exige Sx ∨ Vx.
3. Usá → para restringir la afirmación al grupo seleccionado.

**Resultado**

$$
\forall x\,((Ax \land  Cx) \to  (Sx \lor  Vx))
$$

**Por qué esta traducción:** No exige que todo el dominio sean animales cefalópodos. La disyunción permite ser sensible y valiente.

<span data-original="F09"></span>

### c) Zombies: interpretar “sólo”

<span id="formalizacion-2c"></span>

**Enunciado:** Sólo los muertos son zombies.

**Dominio y diccionario:** Individuos; Mx: muerto; Zx: zombie.

1. Preguntá qué condición debe cumplir un zombie: tiene que estar muerto.
2. Escribí Zx → Mx.
3. La condición vale para cualquier individuo, por eso cerrá con ∀x.

**Resultado**

$$
\forall x\,(Zx \to  Mx)
$$

**Por qué esta traducción:** Un muerto que no sea zombie no viola la oración; un zombie que no esté muerto sí.

<span data-original="F10"></span>

### d) Mares: negar una propiedad y afirmar otra

<span id="formalizacion-2d"></span>

**Enunciado:** Algunos mares no son azules sino verdes.

**Dominio y diccionario:** Cosas; Mx: mar; Ax: azul; Vx: verde.

1. “Algunos” pide ∃x y Mx.
2. “No azules sino verdes” exige ¬Ax ∧ Vx, ambas a la vez.
3. Uní todas las condiciones bajo la existencia.

**Resultado**

$$
\exists x\,(Mx \land  (\neg Ax \land  Vx))
$$

**Por qué esta traducción:** “Sino” no es ∨: el mar debe ser verde y no azul.

<span data-original="F11"></span>

### e) Herejes: negar una existencia

<span id="formalizacion-2e"></span>

**Enunciado:** Ningún hereje vivirá.

**Dominio y diccionario:** Personas; Hx: hereje; Vx: vivirá.

1. Construí primero el caso prohibido: un individuo hereje que vivirá, Hx ∧ Vx.
2. Que haya uno sería ∃x(Hx ∧ Vx).
3. Negá esa existencia porque la oración dice “ningún”.

**Resultado**

$$
\neg \exists x\,(Hx \land  Vx)
$$

**Por qué esta traducción:** También sirve ∀x(Hx → ¬Vx). No se niega la existencia de herejes.

<span data-original="F12"></span>

### f) Mafiosos: una excepción a la universal

<span id="formalizacion-2f"></span>

**Enunciado:** No todos los mafiosos se dañan a sí mismos.

**Dominio y diccionario:** Personas; Mx: mafioso; Dxy: x daña a y.

1. “A sí mismo” exige repetir x: Dxx.
2. “Todos los mafiosos” daría ∀x(Mx → Dxx).
3. Negá ese universal completo.

**Resultado**

$$
\neg \forall x\,(Mx \to  Dxx)
$$

**Por qué esta traducción:** Equivale a ∃x(Mx ∧ ¬Dxx): exige una excepción, no que ningún mafioso se dañe.

<span data-extra="V01" data-group="f2" data-number="1"></span>

### extra-1) Una propiedad necesaria

**Enunciado:** Formalice y explicite dominio y diccionario: «Sólo los investigadores que publicaron son invitados.»

**Dominio y diccionario:** Personas; Ix: investigador, Px: publicó, Vx: invitado.

1. “Sólo” restringe a los invitados: si alguien es invitado, debe satisfacer lo que sigue a “sólo”.

2. Ser investigador y haber publicado son dos exigencias simultáneas; unilas con ∧.

3. Cuantificá a toda persona. No afirmes la recíproca: cumplir ambas condiciones no garantiza ser invitado.

**Resultado**

$$
\forall x\,(Vx\to (Ix\land Px))
$$

<span data-extra="V02" data-group="f2" data-number="2"></span>

### extra-2) Una excepción con dos propiedades

**Enunciado:** Formalice y explicite dominio y diccionario: «No todos los libros breves son fáciles.»

**Dominio y diccionario:** Objetos; Lx: libro, Bx: breve, Fx: fácil.

1. Negar que todos los libros breves sean fáciles exige un libro breve que no sea fácil.

2. El mismo x debe ser libro, breve y no fácil: no separes esas propiedades en testigos distintos.

3. La existencia afirma esa excepción y no dice que ningún libro breve sea fácil.

**Resultado**

$$
\exists x\,((Lx\land Bx)\land \neg Fx)
$$

<span data-extra="V03" data-group="f2" data-number="3"></span>

### extra-3) Nadie satisface dos propiedades

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún alumno que trabaja falta.»

**Dominio y diccionario:** Personas; Ax: alumno, Tx: trabaja, Fx: falta.

1. Restringí el universal a quienes sean alumnos y trabajen.

2. A esas personas se les exige no faltar; la negación recae sobre Fx.

3. También sirve ¬∃x((Ax∧Tx)∧Fx), que prohíbe un contraejemplo.

**Resultado**

$$
\forall x\,((Ax\land Tx)\to \neg Fx)
$$

<span data-extra="V09" data-group="f2" data-number="4"></span>

### extra-4) Dos existenciales independientes

**Enunciado:** Formalice y explicite dominio y diccionario: «Algunos alumnos leen y algunos alumnos escriben.»

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. La primera parte afirma un alumno lector; la segunda, un alumno escritor.

2. Uní ambas existencias con ∧. El enunciado no obliga a que sus testigos coincidan.

3. Tampoco obliga a que sean distintos: ambas existencias podrían cumplirse con una misma persona.

**Resultado**

$$
\exists x\,(Ax\land Lx)\land \exists y\,(Ay\land Ey)
$$

<span data-extra="V10" data-group="f2" data-number="5"></span>

### extra-5) Un testigo con dos acciones

**Enunciado:** Formalice y explicite dominio y diccionario: «Algunos alumnos leen y escriben.»

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. La frase atribuye leer y escribir a los mismos alumnos.

2. Elegí un único x y reuní las tres propiedades bajo su existencial.

3. Esta fórmula es más fuerte que dos existencias independientes: garantiza un alumno que hace ambas cosas.

**Resultado**

$$
\exists x\,((Ax\land Lx)\land Ex)
$$

<span data-extra="V17" data-group="f2" data-number="6"></span>

### extra-6) Una disyunción bajo el universal

**Enunciado:** Formalice y explicite dominio y diccionario: «Todo alumno lee o escribe.»

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. Para cada alumno, exigí al menos una de las dos acciones.

2. La elección puede variar: uno puede leer y otro escribir; también pueden hacer ambas.

3. No reemplaces por “todos leen o todos escriben”, que exige una alternativa común.

**Resultado**

$$
\forall x\,(Ax\to (Lx\lor Ex))
$$

<span data-extra="V18" data-group="f2" data-number="7"></span>

### extra-7) Una disyunción entre universales

**Enunciado:** Formalice y explicite dominio y diccionario: «O todos los alumnos leen o todos los alumnos escriben.»

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. Separá las dos afirmaciones completas: “todos leen” y “todos escriben”.

2. La conectiva principal es ∨; cada lado lleva su propia universal.

3. Puede ocurrir que sean verdaderas ambas. No se necesita una disyunción exclusiva.

**Resultado**

$$
\forall x\,(Ax\to Lx)\lor \forall x\,(Ax\to Ex)
$$

<span data-extra="V19" data-group="f2" data-number="8"></span>

### extra-8) Condición necesaria y suficiente

**Enunciado:** Formalice y explicite dominio y diccionario: «Un alumno aprueba si y sólo si estudia y entrega el trabajo.»

**Dominio y diccionario:** Personas; Ax: alumno, Px: aprueba, Ex: estudia, Tx: entrega el trabajo.

1. Leé “un alumno” como una generalización sobre alumnos.

2. El bicondicional une aprobar con la conjunción de estudiar y entregar.

3. Las dos direcciones son necesarias: aprobar exige ambas cosas y ambas cosas bastan para aprobar.

**Resultado**

$$
\forall x\,(Ax\to (Px\leftrightarrow (Ex\land Tx)))
$$


## Forma lógica · Ejercicio 3 · Página 20

**Consigna:** Formalice los siguientes enunciados con cuantificación simple, constantes de individuo y predicados diádicos. Especifique el diccionario utilizado y el dominio de discurso.

<span data-original="F13"></span>

### a) Gene Kelly: existencia y nombre propio

<span id="formalizacion-3a"></span>

**Enunciado:** Hay famosos que no admiran a Gene Kelly.

**Dominio y diccionario:** Personas; g: Gene Kelly; Fx: famoso; Axy: x admira a y.

1. El sujeto variable es x; Gene Kelly queda fijo como g.
2. Pedí Fx y ¬Axg para ese mismo individuo.
3. “Hay” cierra con ∃x.

**Resultado**

$$
\exists x\,(Fx \land  \neg Axg)
$$

**Por qué esta traducción:** ¬Agx diría que Gene Kelly no admira al famoso; es otra oración.

<span data-original="F14"></span>

### b) Duke Ellington: universal y nombre propio

<span id="formalizacion-3b"></span>

**Enunciado:** Todo jazzista escuchó a Duke Ellington.

**Dominio y diccionario:** Personas; d: Duke Ellington; Jx: jazzista; Exy: x escuchó a y.

1. El jazzista varía: Jx. Duke Ellington queda fijo: d.
2. Si x es jazzista, se exige Exd.
3. Cerrá la condición con ∀x.

**Resultado**

$$
\forall x\,(Jx \to  Exd)
$$

**Por qué esta traducción:** El nombre d no lleva cuantificador y ocupa el segundo lugar de E.

<span data-original="F15"></span>

### c) Roma: un destino fijo

<span id="formalizacion-3c"></span>

**Enunciado:** Todos los caminos conducen a Roma.

**Dominio y diccionario:** Cosas y lugares; r: Roma; Cx: camino; Dxy: x conduce a y.

1. Seleccioná los caminos con Cx.
2. Conducir a Roma es Dxr; r queda fijo.
3. La condición vale para todos: ∀x(Cx → Dxr).

**Resultado**

$$
\forall x\,(Cx \to  Dxr)
$$

**Por qué esta traducción:** D es binario. El diccionario impreso omite y al rotularlo, pero la relación necesita origen y destino.

<span data-original="F16"></span>

### d) Raúl Portal: negar “todos”

<span id="formalizacion-3d"></span>

**Enunciado:** No es cierto que Raúl Portal ame a todos los animales.

**Dominio y diccionario:** Personas y animales; r: Raúl Portal; Bx: animal; Axy: x ama a y.

1. “Raúl ama a x” es Arx.
2. “Ama a todos los animales” es ∀x(Bx → Arx).
3. Negá la afirmación completa.

**Resultado**

$$
\neg \forall x\,(Bx \to  Arx)
$$

**Por qué esta traducción:** Equivale a ∃x(Bx ∧ ¬Arx). No afirma que Raúl no ame a ningún animal.

<span data-original="F17"></span>

### e) Kafka y Max Brod: referencias y posesivos

<span id="formalizacion-3e"></span>

**Enunciado:** Kafka estaba avergonzado de sí mismo, pero Max Brod no estaba avergonzado de Kafka y publicó todas sus novelas.

**Dominio y diccionario:** Personas y cosas; k: Kafka; m: Max Brod; Axy: x se avergüenza de y; Pxy: x publica y; Nx: novela; Exy: x escribió y.

1. Las dos primeras afirmaciones son Akk y ¬Amk.
2. Leé “sus novelas” como las de Kafka: Nx ∧ Ekx. A cada una se le exige Pmx.
3. Formá ∀x((Nx ∧ Ekx) → Pmx) y uní las tres afirmaciones con ∧.

**Resultado**

$$
Akk \land  (\neg Amk \land  \forall x\,((Nx \land  Ekx) \to  Pmx))
$$

**Por qué esta traducción:** La universal no afirma por sí sola que Kafka haya escrito novelas; sólo exige que Max publique las que haya.

<span data-extra="N-F3-1" data-group="f3" data-number="1"></span>

### extra-1) Un admirador de una persona nombrada

**Enunciado:** Formalice: «Algún estudiante no admira a Ada.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas; Ex: estudiante, Axy: x admira a y, a: Ada.

2. El testigo debe ser estudiante y no admirar a Ada.

3. La constante a queda fija; sólo varía quien admira. La negación no cambia los argumentos.

**Resultado**

$$
\exists x\,(Ex\land \neg Axa)
$$

<span data-extra="N-F3-2" data-group="f3" data-number="2"></span>

### extra-2) Una relación dirigida hacia el testigo

**Enunciado:** Formalice: «Todo músico fue invitado por Clara.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas; Mx: músico, Ixy: x invitó a y, c: Clara.

2. Restringí el universal a músicos.

3. Clara realiza la invitación y ocupa el primer argumento: Icx, no Ixc.

**Resultado**

$$
\forall x\,(Mx\to Icx)
$$

<span data-extra="N-F3-3" data-group="f3" data-number="3"></span>

### extra-3) Una excepción con un destino fijo

**Enunciado:** Formalice: «No todos los turistas visitaron Lima.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas y ciudades; Tx: turista, Vxy: x visitó y, l: Lima.

2. Buscá un turista que constituya una excepción a “todos visitaron Lima”.

3. El mismo x debe ser turista y no haber visitado l; la existencia no dice que ninguno haya ido.

**Resultado**

$$
\exists x\,(Tx\land \neg Vxl)
$$

<span data-extra="N-F3-4" data-group="f3" data-number="4"></span>

### extra-4) Un nombre y una relación reflexiva

**Enunciado:** Formalice: «Nadie que admire a Elena se admira a sí mismo.» Explicite el diccionario y el dominio.

1. Dominio y diccionario: Personas; Axy: x admira a y, e: Elena.

2. Axe selecciona a quienes admiran a Elena.

3. El consecuente niega que ese mismo x se admire: ¬Axx. La constante e no reemplaza ninguna aparición reflexiva.

**Resultado**

$$
\forall x\,(Axe\to \neg Axx)
$$


## Forma lógica · Ejercicio 4 · Página 20–21

**Consigna:** Formalice los siguientes enunciados, explicitando el diccionario utilizado y el dominio.

<span data-original="F18"></span>

### a) Paquetes de caramelos: lectura general de “un”

<span id="formalizacion-4a"></span>

**Enunciado:** Un paquete de caramelos no es comida.

**Dominio y diccionario:** Cosas; Px: paquete de caramelos; Cx: comida.

1. Aquí “un” se lee genéricamente: cualquier paquete de caramelos.
2. Si un objeto es P, no es C: Px → ¬Cx.
3. Cerrá con ∀x.

**Resultado**

$$
\forall x\,(Px \to  \neg Cx)
$$

**Por qué esta traducción:** Se entiende “un paquete” de manera general, como “cualquier paquete”. La lectura “hay un paquete que no es comida” usaría ∃ y diría algo diferente.

<span data-original="F19"></span>

### b) Filósofos: un condicional entre oraciones

<span id="formalizacion-4b"></span>

**Enunciado:** Si sólo asisten filósofos yo no voy.

**Dominio y diccionario:** Personas; l: yo; Ax: asiste; Fx: filósofo.

1. “Sólo asisten filósofos” exige que cada asistente sea filósofo: ∀x(Ax → Fx).
2. “Yo no voy” es ¬Al.
3. El “si” exterior conecta esas dos fórmulas completas.

**Resultado**

$$
\forall x\,(Ax \to  Fx) \to  \neg Al
$$

**Por qué esta traducción:** El signo principal es →, no ∀. No afirma incondicionalmente que no voy.

<span data-original="F20"></span>

### c) París: una relación de tres lugares

<span id="formalizacion-4c"></span>

**Enunciado:** Todos llevan a alguien a París.

**Dominio y diccionario:** Personas y lugares; p: París; Px: persona; Lxyz: x lleva a y a z.

1. “Todos” recorre las personas x: ∀x(Px → …).
2. Para cada x se exige una persona y y la relación Lxyp. París ocupa el tercer lugar.
3. Introducí ∃y dentro del universal: el acompañante puede cambiar con x.

**Resultado**

$$
\forall x\,(Px \to  \exists y\,(Py \land  Lxyp))
$$

**Por qué esta traducción:** Py explicita “alguien”. Si el diccionario de L ya restringe su segundo lugar a personas, Py puede omitirse. No inviertas los dos cuantificadores.

<span data-original="F21"></span>

### d) Nadie tiene todo: negar una universal interior

<span id="formalizacion-4d"></span>

**Enunciado:** Nadie tiene todo.

**Dominio y diccionario:** Personas y cosas; Px: persona; Txy: x tiene y.

1. “x tiene todo” es ∀yTxy.
2. La existencia de una persona así sería ∃x(Px ∧ ∀yTxy).
3. “Nadie” niega esa existencia completa.

**Resultado**

$$
\neg \exists x\,(Px \land  \forall y\,Txy)
$$

**Por qué esta traducción:** No dice que nadie tenga nada: cada persona puede tener algunas cosas, siempre que no tenga todas.

<span data-original="F22"></span>

### e) Acciones: no causar nada

<span id="formalizacion-4e"></span>

**Enunciado:** Algunas acciones no causan nada.

**Dominio y diccionario:** Cosas; Ax: acción; Cxy: x causa y.

1. Elegí una acción x mediante ∃x y Ax.
2. “Causa algo” es ∃yCxy; “no causa nada” es ¬∃yCxy.
3. Uní Ax con esa negación bajo ∃x.

**Resultado**

$$
\exists x\,(Ax \land  \neg \exists y\,Cxy)
$$

**Por qué esta traducción:** ∃y¬Cxy sólo hallaría algo que no causa; no descartaría que cause otras cosas.

<span data-original="F23"></span>

### f) Vecinos: un individuo frente a todos

<span id="formalizacion-4f"></span>

**Enunciado:** Algunos vecinos odian a todos los políticos.

**Dominio y diccionario:** Personas; Vx: vecino; Px: político; Oxy: x odia a y.

1. “Algunos vecinos” exige ∃x y Vx.
2. Ese mismo x odia a cada político y: ∀y(Py → Oxy).
3. Conectá la propiedad Vx con la universal mediante ∧.

**Resultado**

$$
\exists x\,(Vx \land  \forall y\,(Py \to  Oxy))
$$

**Por qué esta traducción:** x queda fijo durante todo el recorrido de y. La fórmula exige vecinos, pero no la existencia de políticos.

<span data-original="F24"></span>

### g) Rebeldes: no todos generan alguna revolución

<span id="formalizacion-4g"></span>

**Enunciado:** No todos los rebeldes generan una revolución.

**Dominio y diccionario:** Personas y cosas; Rx: rebelde; Sy: revolución; Gxy: x genera y.

1. Generar una revolución es ∃y(Gxy ∧ Sy).
2. Que todos los rebeldes lo hagan sería ∀x(Rx → ∃y(Gxy ∧ Sy)).
3. Negá ese universal.

**Resultado**

$$
\neg \forall x\,(Rx \to  \exists y\,(Gxy \land  Sy))
$$

**Por qué esta traducción:** La excepción es un rebelde que no genera ninguna revolución. No es sólo que haya una revolución particular que no genere.

<span data-original="F25"></span>

### h) Argumentos: no convencer a nadie

<span id="formalizacion-4h"></span>

**Enunciado:** Hay argumentos válidos que no convencen a nadie.

**Dominio y diccionario:** Personas y cosas; Ax: argumento; Vx: válido; Py: persona; Cxy: x convence a y.

1. El mismo x debe cumplir Ax y Vx.
2. Convencer a alguien sería ∃y(Py ∧ Cxy); negalo para expresar “a nadie”.
3. Afirmá la existencia de un x que reúna todo.

**Resultado**

$$
\exists x\,((Ax \land  Vx) \land  \neg \exists y\,(Py \land  Cxy))
$$

**Por qué esta traducción:** La negación alcanza a la existencia de una persona convencida, no a la validez del argumento.

<span data-original="F26"></span>

### i) Líneas: negar una tercera relación común

<span id="formalizacion-4i"></span>

**Enunciado:** Si dos líneas cualesquiera no son paralelas, no habrá una tercera que sea perpendicular a ambas.

**Dominio y diccionario:** Cosas; Lx: línea; Pxy: x es paralela a y; Qxy: x es perpendicular a y.

1. Tomá cualquier x e y: ∀x∀y. El antecedente exige Lx, Ly y ¬Pxy.
2. Una línea perpendicular a ambas cumpliría Lz ∧ (Qzx ∧ Qzy).
3. Negá la existencia de ese z y colocá la negación como consecuente.

**Resultado**

$$
\forall x\,\forall y\,(((Lx \land  Ly) \land  \neg Pxy) \to  \neg \exists z\,(Lz \land  (Qzx \land  Qzy)))
$$

**Por qué esta traducción:** La misma z debe ser perpendicular a las dos. La traducción de la guía no añade desigualdades; ∃z por sí solo no expresa “distinta de x e y”.

<span data-original="F27"></span>

### j) Hermanos: mantener la referencia a dos individuos

<span id="formalizacion-4j"></span>

**Enunciado:** Si los hermanos se pelean, los devoran los de afuera.

**Dominio y diccionario:** Personas; Hxy: x e y son hermanos; Pxy: x e y se pelean; Axyz: x es externo a y y z; Dxy: x devora a y.

1. Tomá dos personas cualesquiera x,y. El antecedente es Hxy ∧ Pxy.
2. Esta lectura exige alguien z externo a ambos que devore a los dos: Azxy ∧ (Dzx ∧ Dzy).
3. Cuantificá z existencialmente en el consecuente y x,y universalmente afuera.

**Resultado**

$$
\forall x\,\forall y\,((Hxy \land  Pxy) \to  \exists z\,(Azxy \land  (Dzx \land  Dzy)))
$$

**Por qué esta traducción:** Es la lectura con un mismo agente externo para ambos hermanos. La relación ternaria A conserva a qué pareja se refiere “afuera”.

<span data-original="F28"></span>

### k) María: el destinatario de un préstamo

<span id="formalizacion-4k"></span>

**Enunciado:** María le prestó su auto a alguien y no recuerda a quién.

**Dominio y diccionario:** Personas y cosas; m: María; a: su auto; Px: persona; Lxyz: x prestó y a z; Rxyz: x recuerda haber prestado y a z.

1. El préstamo a una persona x es Px ∧ Lmax.
2. Aquí “no recuerda a quién” se expresa como ¬∃yRmay.
3. Afirmá que existe el destinatario x y uní ambas condiciones.

**Resultado**

$$
\exists x\,((Px \land  Lmax) \land  \neg \exists y\,Rmay)
$$

**Por qué esta traducción:** y recorre posibles destinatarios recordados; es independiente de x. La lectura supone que no recuerda ningún destinatario del préstamo.

<span data-original="F29"></span>

### l) Autos: conservar los participantes de una relación

<span id="formalizacion-4l"></span>

**Enunciado:** Alguien tomó prestado un auto y no piensa devolverlo a su dueño.

**Dominio y diccionario:** Personas y cosas; Px: persona; Az: auto; Txzy: x tomó prestado z de y; Dxzy: x piensa devolver z a y.

1. Elegí una persona x, una persona y y un auto z.
2. El préstamo es Txzy y la intención de no devolución es ¬Dxzy. Conservá los mismos tres objetos.
3. Uní las propiedades y relaciones; cerrá las tres variables con ∃.

**Resultado**

$$
\exists x\,\exists y\,\exists z\,((Px \land  Py) \land  (Az \land  (Txzy \land  \neg Dxzy)))
$$

**Por qué esta traducción:** El auto prestado y el que no piensa devolver son el mismo z. La lectura identifica a y con el dueño mencionado.

<span data-original="F30"></span>

### m) Romper y pagar: una condición general

<span id="formalizacion-4m"></span>

**Enunciado:** El que rompe, paga.

**Dominio y diccionario:** Personas y cosas; Px: persona; Cy: cosa; Rxy: x rompe y; Gxy: x paga y.

1. La lectura exige que se pague lo que se rompe: mantené la misma x y la misma y.
2. El antecedente es (Px ∧ Cy) ∧ Rxy; el consecuente, Gxy.
3. La regla vale para cualquier persona y cosa: ∀x∀y.

**Resultado**

$$
\forall x\,\forall y\,(((Px \land  Cy) \land  Rxy) \to  Gxy)
$$

**Por qué esta traducción:** ∃yGxy permitiría pagar otra cosa; no conserva la referencia al objeto roto.

<span data-extra="V11" data-group="f4" data-number="1"></span>

### extra-1) Conservar el objeto del pronombre

**Enunciado:** Formalice y explicite dominio y diccionario: «Todo alumno que compra un libro lo lee.»

**Dominio y diccionario:** Objetos; Ax: alumno, Lx: libro, Cxy: x compra y, Rxy: x lee y.

1. “Lo” remite al libro comprado, y. No introduzcas un nuevo libro en el consecuente.

2. Cuantificá al comprador x y al libro y. Si x es alumno, y es libro y x compra y, exigí Rxy.

3. La afirmación no dice que todo alumno compre libros; regula lo que pasa si los compra.

**Resultado**

$$
\forall x\,\forall y\,(((Ax\land Ly)\land Cxy)\to Rxy)
$$

<span data-extra="V12" data-group="f4" data-number="2"></span>

### extra-2) El dueño del objeto prestado

**Enunciado:** Formalice y explicite dominio y diccionario: «Alguien pidió prestado un libro y no se lo devolvió a su dueño.»

**Dominio y diccionario:** Objetos; Px: persona, Lx: libro, Bxy: x pidió prestado y, Dzy: z es dueño de y, Vxyz: x devolvió y a z.

1. Elegí a quien pidió el libro, al libro y a su dueño: x,y,z.

2. Dzy mantiene a z como dueño del mismo y que se pidió prestado.

3. Negá Vxyz, que devuelve ese libro a ese dueño. La fórmula usa una relación de tres lugares para no perder participantes.

**Resultado**

$$
\exists x\,\exists y\,\exists z\,((((Px\land Ly)\land Bxy)\land Dzy)\land \neg Vxyz)
$$

<span data-extra="V13" data-group="f4" data-number="3"></span>

### extra-3) Una ciudad nombrada

**Enunciado:** Formalice y explicite dominio y diccionario: «Todos los turistas que visitaron Roma visitaron alguna ciudad italiana.»

**Dominio y diccionario:** Personas y ciudades; Tx: turista, Cx: ciudad, Ix: italiana, Vxy: x visitó y, r: Roma.

1. El antecedente selecciona turistas que visitaron la ciudad nombrada por r.

2. El consecuente exige una ciudad italiana visitada por el mismo turista.

3. No exijas que y sea distinta de Roma: el enunciado no lo dice.

**Resultado**

$$
\forall x\,((Tx\land Vxr)\to \exists y\,((Cy\land Iy)\land Vxy))
$$

<span data-extra="V14" data-group="f4" data-number="4"></span>

### extra-4) Una condición sobre una ciudad

**Enunciado:** Formalice y explicite dominio y diccionario: «Si Clara visitó alguna ciudad, todos visitaron esa ciudad.»

**Dominio y diccionario:** Personas y ciudades; Px: persona, Cx: ciudad, Vxy: x visitó y, c: Clara.

1. “Esa ciudad” debe conservar la referencia y dentro del condicional.

2. Para cada ciudad y, si Clara la visitó, todas las personas la visitaron.

3. No escribas una existencia en el antecedente que deje y libre en el consecuente: la ligadura debe abarcar ambas partes.

**Resultado**

$$
\forall y\,((Cy\land Vcy)\to \forall x\,(Px\to Vxy))
$$

<span data-extra="V15" data-group="f4" data-number="5"></span>

### extra-5) Una relación consigo mismo

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún profesor recomienda a quien no se recomienda a sí mismo.»

**Dominio y diccionario:** Personas; Px: profesor, Rxy: x recomienda a y.

1. El que no se recomienda a sí mismo es y: escribí ¬Ryy.

2. Si x es profesor y y cumple esa condición, x no recomienda a y.

3. No confundas ¬Ryy con ¬Rxx, que cambiaría de quién se habla.

**Resultado**

$$
\forall x\,\forall y\,((Px\land \neg Ryy)\to \neg Rxy)
$$

<span data-extra="V16" data-group="f4" data-number="6"></span>

### extra-6) Prohibir sólo una clase de destinatarios

**Enunciado:** Formalice y explicite dominio y diccionario: «Los médicos sólo atienden a pacientes registrados.»

**Dominio y diccionario:** Personas; Mx: médico, Px: paciente, Gx: registrado, Axy: x atiende a y.

1. Si un médico x atiende a alguien y, ese destinatario debe ser paciente y estar registrado.

2. La fórmula restringe las atenciones existentes; no afirma que todos los médicos atiendan a alguien.

3. Tampoco afirma que todo paciente registrado reciba atención.

**Resultado**

$$
\forall x\,\forall y\,((Mx\land Axy)\to (Py\land Gy))
$$

<span data-extra="V20" data-group="f4" data-number="7"></span>

### extra-7) Negar toda una condicional universal

**Enunciado:** Formalice y explicite dominio y diccionario: «No es cierto que, si todos estudian, alguien aprueba.»

**Dominio y diccionario:** Personas; Ex: estudia, Px: aprueba.

1. La negación exterior afecta al condicional completo.

2. Un condicional es falso sólo con antecedente V y consecuente F. Por eso equivale a ∀xEx∧¬∃yPy.

3. No distribuyas la negación negando ambas partes: se afirma que todos estudian y nadie aprueba.

**Resultado**

$$
\neg (\forall x\,Ex\to \exists y\,Py)
$$

<span data-extra="V21" data-group="f4" data-number="8"></span>

### extra-8) Una relación de tres lugares

**Enunciado:** Formalice y explicite dominio y diccionario: «Cada docente entregó algún libro a algún alumno.»

**Dominio y diccionario:** Personas y libros; Dx: docente, Lx: libro, Ax: alumno, Exyz: x entregó y a z.

1. El verbo requiere tres participantes: docente, libro y destinatario.

2. Fijá un docente x y elegí dentro de su alcance un libro y y un alumno z.

3. Ambos pueden cambiar según el docente; los argumentos de E conservan el orden del diccionario.

**Resultado**

$$
\forall x\,(Dx\to \exists y\,\exists z\,((Ly\land Az)\land Exyz))
$$

<span data-extra="V22" data-group="f4" data-number="9"></span>

### extra-9) Un objeto común y destinatarios variables

**Enunciado:** Formalice y explicite dominio y diccionario: «Hay un libro que cada docente recomendó a algún alumno.»

**Dominio y diccionario:** Personas y libros; Lx: libro, Dx: docente, Ax: alumno, Rxyz: x recomendó y a z.

1. Elegí el libro común y afuera del universal de docentes.

2. Para cada docente x, permití elegir un alumno z diferente.

3. El orden ∃y∀x∃z fija sólo el libro; no exige que todos recomienden al mismo alumno.

**Resultado**

$$
\exists y\,(Ly\land \forall x\,(Dx\to \exists z\,(Az\land Rxyz)))
$$

<span data-extra="V23" data-group="f4" data-number="10"></span>

### extra-10) Universal negativa con dos restricciones

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún alumno admira a un profesor que lo desaprueba.»

**Dominio y diccionario:** Personas; Ax: alumno, Px: profesor, Rxy: x admira a y, Dxy: x desaprueba a y.

1. x es el alumno e y el profesor. “Lo desaprueba” dice que y desaprueba a x: Dyx.

2. Si se cumplen esas condiciones, se niega que el alumno admire al profesor: ¬Rxy.

3. Las dos relaciones tienen direcciones opuestas; el orden de variables lo muestra.

**Resultado**

$$
\forall x\,\forall y\,(((Ax\land Py)\land Dyx)\to \neg Rxy)
$$


## Forma lógica · Ejercicio 5 · Página 21

**Consigna:** Formalice los siguientes grupos de enunciados utilizando el mismo diccionario en cada grupo.

<span data-original="F31"></span>

### a(1)) Baile: dos existencias

<span id="formalizacion-5a(1)"></span>

**Enunciado:** Alguien sacó a bailar a alguien.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Hay un sujeto x y un destinatario y; ambos se eligen existencialmente.
2. La acción es Bxy: no inviertas quién invita.

**Resultado**

$$
\exists x\,\exists y\,Bxy
$$

**Por qué esta traducción:** No se exige que x e y sean distintos.

<span data-original="F32"></span>

### a(2)) Baile: un joven que invita a todos

<span id="formalizacion-5a(2)"></span>

**Enunciado:** Hay jóvenes que sacaron a bailar a todos.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un joven fijo x: ∃x y Jx.
2. Exigí que ese mismo x invite a cada y: ∀yBxy.

**Resultado**

$$
\exists x\,(Jx \land  \forall y\,Bxy)
$$

**Por qué esta traducción:** El existencial va afuera porque un mismo joven debe invitar a todos.

<span data-original="F33"></span>

### a(3)) Baile: ancianos que no invitan a jóvenes

<span id="formalizacion-5a(3)"></span>

**Enunciado:** Hay ancianos que no sacaron a bailar a ningún joven.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un anciano x.
2. “Invitó a algún joven” sería ∃y(Jy ∧ Bxy); negá esa existencia.

**Resultado**

$$
\exists x\,(Ax \land  \neg \exists y\,(Jy \land  Bxy))
$$

**Por qué esta traducción:** x ocupa el primer lugar porque el anciano es quien no invita.

<span data-original="F34"></span>

### a(4)) Baile: ancianos que no reciben invitaciones

<span id="formalizacion-5a(4)"></span>

**Enunciado:** Hay ancianos a los cuales ningún joven sacó a bailar.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un anciano x.
2. “Un joven invitó a x” sería ∃y(Jy ∧ Byx); negalo.

**Resultado**

$$
\exists x\,(Ax \land  \neg \exists y\,(Jy \land  Byx))
$$

**Por qué esta traducción:** x va en el segundo lugar: el anciano es quien no recibe invitaciones.

<span data-original="F35"></span>

### a(5)) Baile: una relación consigo mismo

<span id="formalizacion-5a(5)"></span>

**Enunciado:** Ningún joven se sacó a bailar a sí mismo.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. El caso prohibido reúne Jx y Bxx.
2. Negá que exista un individuo con ambas propiedades.

**Resultado**

$$
\neg \exists x\,(Jx \land  Bxx)
$$

**Por qué esta traducción:** “A sí mismo” obliga a repetir x en B.

<span data-original="F36"></span>

### a(6)) Baile: algunos no invitan a algunos

<span id="formalizacion-5a(6)"></span>

**Enunciado:** Algunos ancianos no sacaron a bailar a algunos ancianos.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un anciano x y otro candidato anciano y; no hace falta que sean distintos.
2. La relación negada entre esas elecciones es ¬Bxy; no se niega la existencia de y.

**Resultado**

$$
\exists x\,(Ax \land  \exists y\,(Ay \land  \neg Bxy))
$$

**Por qué esta traducción:** No dice que no hayan invitado a ningún anciano: alcanza hallar una pareja sin invitación.

<span data-original="F37"></span>

### b(1)) Perros: un niño para cada perro

<span id="formalizacion-5b(1)"></span>

**Enunciado:** Todos los perros obedecen a algún niño.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Tomá cualquier perro x: ∀x(Px → …).
2. Dentro, elegí un niño y al que x obedezca: ∃y(Ny ∧ Oxy).

**Resultado**

$$
\forall x\,(Px \to  \exists y\,(Ny \land  Oxy))
$$

**Por qué esta traducción:** y puede variar para cada perro; no tiene que ser un niño común a todos.

<span data-original="F38"></span>

### b(2)) Perros: negar que obedezcan a todos

<span id="formalizacion-5b(2)"></span>

**Enunciado:** Ningún perro obedece a todos los niños.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. “x obedece a todos los niños” es ∀y(Ny → Oxy).
2. Negá que exista un perro que cumpla esa universal.

**Resultado**

$$
\neg \exists x\,(Px \land  \forall y\,(Ny \to  Oxy))
$$

**Por qué esta traducción:** No equivale a que ningún perro obedezca a ningún niño.

<span data-original="F39"></span>

### b(3)) Perros: restringir a quién obedecen

<span id="formalizacion-5b(3)"></span>

**Enunciado:** Los perros sólo obedecen a los niños.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Si x es perro y obedece a y, la condición necesaria es que y sea niño.
2. Escribí (Px ∧ Oxy) → Ny y cuantificá las dos variables universalmente.

**Resultado**

$$
\forall x\,\forall y\,((Px \land  Oxy) \to  Ny)
$$

**Por qué esta traducción:** No exige que un perro obedezca a alguien; restringe a quién puede obedecer.

<span data-original="F40"></span>

### b(4)) Niños: un amigo de todos los perros

<span id="formalizacion-5b(4)"></span>

**Enunciado:** Algunos niños son amigos de todos los perros.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Elegí un niño x con ∃x y Nx.
2. Para cada perro y exigí Fxy: ∀y(Py → Fxy).

**Resultado**

$$
\exists x\,(Nx \land  \forall y\,(Py \to  Fxy))
$$

**Por qué esta traducción:** Usamos F para amistad en todo el grupo; el solucionario cambia esa letra a A por errata.

<span data-original="F41"></span>

### b(5)) Perros: negar una universal existencial

<span id="formalizacion-5b(5)"></span>

**Enunciado:** No todos los perros son amigos de algún niño.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. “x es amigo de algún niño” es ∃y(Ny ∧ Fxy).
2. Formá la universal para todos los perros y negala entera.

**Resultado**

$$
\neg \forall x\,(Px \to  \exists y\,(Ny \land  Fxy))
$$

**Por qué esta traducción:** La excepción es un perro sin ningún amigo niño; no sólo un perro que no sea amigo de un niño particular.

<span data-original="F42"></span>

### b(6)) Perros: a quién se refiere “éste”

<span id="formalizacion-5b(6)"></span>

**Enunciado:** Si un perro desobedece a algún amigo suyo, entonces éste no es un niño.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Tomá x e y cualesquiera: x es perro, no obedece a y y es amigo de y.
2. “Éste” refiere a y: el consecuente es ¬Ny. Cuantificá ambas variables afuera del condicional.

**Resultado**

$$
\forall x\,\forall y\,(((Px \land  \neg Oxy) \land  Fxy) \to  \neg Ny)
$$

**Por qué esta traducción:** Una ∃y limitada al antecedente dejaría sin referencia a y en el consecuente. Se representa desobedecer mediante ¬Oxy.

<span data-original="F43"></span>

### c(1)) Ciudades: dos nombres propios

<span id="formalizacion-5c(1)"></span>

**Enunciado:** Juan visitó Roma.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Juan y Roma son individuos fijos: j y r.
2. El visitante ocupa el primer lugar y la ciudad el segundo.

**Resultado**

$$
Vjr
$$

**Por qué esta traducción:** No necesita cuantificadores porque ambos lugares ya tienen constantes.

<span data-original="F44"></span>

### c(2)) Ciudades: todos visitaron Roma

<span id="formalizacion-5c(2)"></span>

**Enunciado:** Todos visitaron Roma.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. “Todos” refiere a todas las personas del dominio: Px.
2. A cada una se le exige Vxr; Roma permanece fija.

**Resultado**

$$
\forall x\,(Px \to  Vxr)
$$

**Por qué esta traducción:** Sin Px, afirmarías que también las ciudades y demás cosas visitaron Roma.

<span data-original="F45"></span>

### c(3)) Ciudades: nadie visitó todas

<span id="formalizacion-5c(3)"></span>

**Enunciado:** Nadie ha visitado todas las ciudades.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. “x visitó todas las ciudades” es ∀y(Cy → Vxy).
2. Negá que exista una persona que cumpla eso.

**Resultado**

$$
\neg \exists x\,(Px \land  \forall y\,(Cy \to  Vxy))
$$

**Por qué esta traducción:** No afirma que nadie haya visitado alguna ciudad; niega que una persona las haya visitado todas.

<span data-original="F46"></span>

### c(4)) Ciudades: una ciudad para cada persona

<span id="formalizacion-5c(4)"></span>

**Enunciado:** Todos han visitado alguna ciudad.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Tomá cualquier persona x.
2. Dentro del universal, elegí una ciudad y visitada por esa persona.

**Resultado**

$$
\forall x\,(Px \to  \exists y\,(Cy \land  Vxy))
$$

**Por qué esta traducción:** La ciudad elegida puede cambiar con x.

<span data-original="F47"></span>

### c(5)) Ciudades: una misma ciudad para todos

<span id="formalizacion-5c(5)"></span>

**Enunciado:** Hay una ciudad que todos han visitado.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Elegí primero una ciudad x: ∃x y Cx.
2. Pedí que toda persona y la haya visitado: ∀y(Py → Vyx).

**Resultado**

$$
\exists x\,(Cx \land  \forall y\,(Py \to  Vyx))
$$

**Por qué esta traducción:** Esta vez la ciudad x queda fija para todas las personas; no intercambies ∃ y ∀.

<span data-original="F48"></span>

### c(6)) Ciudades: una visita implica otra

<span id="formalizacion-5c(6)"></span>

**Enunciado:** Todos los que visitaron Roma, visitaron Londres.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Seleccioná a las personas que visitaron Roma: Px ∧ Vxr.
2. Para cada una exigí Vxl; la misma x aparece en ambas visitas.

**Resultado**

$$
\forall x\,((Px \land  Vxr) \to  Vxl)
$$

**Por qué esta traducción:** No dice que todos hayan visitado Roma ni que los visitantes de Londres hayan ido a Roma.

<span data-original="F49"></span>

### c(7)) Ciudades: mantener la ciudad en un condicional

<span id="formalizacion-5c(7)"></span>

**Enunciado:** Si Pedro visitó una ciudad, entonces todos la visitaron.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. “Una ciudad” se interpreta aquí como cualquier ciudad que Pedro haya visitado: Cx ∧ Vpx.
2. “La” mantiene x: toda persona y la visitó, ∀y(Py → Vyx).

**Resultado**

$$
\forall x\,((Cx \land  Vpx) \to  \forall y\,(Py \to  Vyx))
$$

**Por qué esta traducción:** El ∀x exterior conserva la ciudad en las dos partes del condicional.

<span data-original="F50"></span>

### c(8)) Ciudades: de alguna ciudad a todas

<span id="formalizacion-5c(8)"></span>

**Enunciado:** Los que visitaron una ciudad, visitaron todas.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Seleccioná una persona x que visitó al menos una ciudad: Px ∧ ∃y(Cy ∧ Vxy).
2. Exigí que esa persona visite cada ciudad z: ∀z(Cz → Vxz).

**Resultado**

$$
\forall x\,((Px \land  \exists y\,(Cy \land  Vxy)) \to  \forall z\,(Cz \to  Vxz))
$$

**Por qué esta traducción:** y y z tienen alcances distintos; z recorre todas las ciudades, no sólo la primera elegida.

<span data-extra="V04" data-group="f5" data-number="1"></span>

### extra-1) Un autor diferente para cada lector

**Enunciado:** Formalice y explicite dominio y diccionario: «Cada lector admira a algún escritor.»

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

1. Fijá primero un lector x; el universal se restringe mediante Lx→.

2. Dentro de esa condición elegí un escritor y al que x admire.

3. Como ∃y queda dentro de ∀x, distintos lectores pueden admirar escritores distintos.

**Resultado**

$$
\forall x\,(Lx\to \exists y\,(Ey\land Axy))
$$

<span data-extra="V05" data-group="f5" data-number="2"></span>

### extra-2) Un autor común

**Enunciado:** Formalice y explicite dominio y diccionario: «Hay un escritor al que admiran todos los lectores.»

**Dominio y diccionario:** Personas; Ex: escritor, Lx: lector, Axy: x admira a y.

1. Elegí el escritor y antes de recorrer a los lectores: ∃y queda afuera.

2. Exigí Ey y que cada lector x admire a ese mismo y.

3. Axy conserva al lector como primer argumento. El escritor es quien recibe la admiración.

**Resultado**

$$
\exists y\,(Ey\land \forall x\,(Lx\to Axy))
$$

<span data-extra="V06" data-group="f5" data-number="3"></span>

### extra-3) Invertir quién actúa

**Enunciado:** Formalice y explicite dominio y diccionario: «Algún escritor admira a todos los lectores.»

**Dominio y diccionario:** Personas; Ex: escritor, Lx: lector, Axy: x admira a y.

1. El escritor y sigue siendo un testigo fijo para todos los lectores.

2. Ahora el escritor realiza la acción: debe ir primero en Ayx.

3. La diferencia con “al que admiran” está en el orden de argumentos, no en los cuantificadores.

**Resultado**

$$
\exists y\,(Ey\land \forall x\,(Lx\to Ayx))
$$

<span data-extra="V07" data-group="f5" data-number="4"></span>

### extra-4) Ninguno admira a todos

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún lector admira a todos los escritores.»

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

1. Para cada lector negá la afirmación completa “admira a todos los escritores”.

2. La universal interior se restringe a escritores mediante Ey→.

3. Equivale a ∀x(Lx→∃y(Ey∧¬Axy)): cada lector debe dejar de admirar a algún escritor.

**Resultado**

$$
\forall x\,(Lx\to \neg \forall y\,(Ey\to Axy))
$$

<span data-extra="V08" data-group="f5" data-number="5"></span>

### extra-5) No todos admiran a alguien

**Enunciado:** Formalice y explicite dominio y diccionario: «No todos los lectores admiran a algún escritor.»

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

1. La negación de “todos” da un lector que constituye la excepción.

2. Lo que ese lector no cumple es “admirar a algún escritor”; negá toda la existencia interior.

3. No alcanza con encontrar un escritor al que no admire: debe no admirar a ninguno.

**Resultado**

$$
\exists x\,(Lx\land \neg \exists y\,(Ey\land Axy))
$$

<span data-extra="N-F5-1" data-group="f5" data-number="6"></span>

### extra-6) Lectores y autores

**Enunciado:** Formalice los siguientes enunciados utilizando el mismo diccionario en todo el grupo.

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

**(1) Todos los lectores admiran a alguien.**

1. Fijá un lector x y elegí dentro de su alcance un admirado y. No se exige que y sea escritor.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\forall x\,(Lx\to \exists y\,Axy)
$$

**(2) Hay alguien a quien admiran todos los lectores.**

1. Elegí y antes de recorrer los lectores: se exige un admirado común.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\exists y\,\forall x\,(Lx\to Axy)
$$

**(3) Hay un escritor que no admira a ningún lector.**

1. Elegí al escritor x; para cada lector y, negá la admiración de x hacia y.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\exists x\,(Ex\land \forall y\,(Ly\to \neg Axy))
$$

<span data-extra="N-F5-2" data-group="f5" data-number="7"></span>

### extra-7) Médicos y pacientes

**Enunciado:** Formalice los siguientes enunciados utilizando el mismo diccionario en todo el grupo.

**Dominio y diccionario:** Personas; Mx: médico, Px: paciente, Axy: x atiende a y.

**(1) Todo paciente es atendido por algún médico.**

1. Fijá al paciente y; elegí un médico x que actúe como primer argumento.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\forall y\,(Py\to \exists x\,(Mx\land Axy))
$$

**(2) Algún médico atiende a todos los pacientes.**

1. El mismo médico queda fijo para todos los pacientes.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\exists x\,(Mx\land \forall y\,(Py\to Axy))
$$

**(3) Ningún médico se atiende a sí mismo.**

1. Seleccioná médicos y negá el par reflexivo de cada uno.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\forall x\,(Mx\to \neg Axx)
$$

<span data-extra="N-F5-3" data-group="f5" data-number="8"></span>

### extra-8) Personas y ciudades

**Enunciado:** Formalice los siguientes enunciados utilizando el mismo diccionario en todo el grupo.

**Dominio y diccionario:** Personas y ciudades; Px: persona, Cx: ciudad, Vxy: x visitó y, r: Roma.

**(1) Alguna persona visitó Roma y alguna ciudad.**

1. La persona x es la misma en ambas visitas; el enunciado no exige que y sea distinta de Roma.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\exists x\,(Px\land (Vxr\land \exists y\,(Cy\land Vxy)))
$$

**(2) Toda persona que visitó Roma visitó todas las ciudades.**

1. La condición es sobre visitantes de Roma; el consecuente recorre las ciudades con y.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\forall x\,((Px\land Vxr)\to \forall y\,(Cy\to Vxy))
$$

**(3) Hay una ciudad que ninguna persona visitó.**

1. Fijá una ciudad y y negá todas las visitas hacia ella.
2. Conservá el orden del diccionario en cada aparición de la relación.

$$
\exists y\,(Cy\land \forall x\,(Px\to \neg Vxy))
$$


## Forma lógica · Ejercicio 6 · Páginas 21–22

**Consigna:** Formalice los siguientes razonamientos. Diferencie premisas de conclusión. Emplee la Teoría de Modelos para confeccionar el diccionario.

<span data-original="F6a"></span>

### a) Guillermo: dos condicionales anidados

**Enunciado:** Todos los niños son traviesos. Por ende, si Guillermo es un niño, entonces, si todos los seres traviesos son adorables, Guillermo es adorable.

**Diccionario:** Dominio personas; g: Guillermo; Nx: niño; Tx: travieso; Ax: adorable.

1. Identificá qué afirmación se quiere sostener: “por tanto”, “por ende” o “en conclusión” suelen introducirla. Reconocé las premisas por su función de razones; pueden aparecer después de la conclusión, introducidas por “porque”, “pues” o “puesto que”. Releé el argumento completo antes de separarlo.
2. Traducí cada afirmación con el mismo diccionario. Los universales restringidos usan →; las existencias que reúnen propiedades usan ∧.

**Premisa 1**

$$
\forall x\,(Nx \to  Tx)
$$

**Conclusión**

$$
Ng \to  (\forall x\,(Tx \to  Ax) \to  Ag)
$$

3. La conclusión debe conservar los individuos y propiedades del enunciado. La demostración de este mismo argumento figura en Deducción natural, ejercicio 2, inciso a.

<span data-original="F6b"></span>

### b) Genios y compositores

**Enunciado:** Si existe algún genio, todos los grandes compositores son genios. Si alguien es temperamental, todos los genios son temperamentales. Por tanto, si alguien es un genio temperamental, todos los grandes compositores son temperamentales.

**Diccionario:** Dominio personas; Gx: genio; Cx: gran compositor; Tx: temperamental.

1. Identificá qué afirmación se quiere sostener: “por tanto”, “por ende” o “en conclusión” suelen introducirla. Reconocé las premisas por su función de razones; pueden aparecer después de la conclusión, introducidas por “porque”, “pues” o “puesto que”. Releé el argumento completo antes de separarlo.
2. Traducí cada afirmación con el mismo diccionario. Los universales restringidos usan →; las existencias que reúnen propiedades usan ∧.

**Premisa 1**

$$
\exists x\,Gx \to  \forall x\,(Cx \to  Gx)
$$

**Premisa 2**

$$
\exists x\,Tx \to  \forall x\,(Gx \to  Tx)
$$

**Conclusión**

$$
\exists x\,(Gx \land  Tx) \to  \forall x\,(Cx \to  Tx)
$$

3. La conclusión debe conservar los individuos y propiedades del enunciado. La demostración de este mismo argumento figura en Deducción natural, ejercicio 2, inciso b.

<span data-original="F6c"></span>

### c) Estudiosos, psicólogos e inseguridad

**Enunciado:** Ninguna persona insegura es psicóloga. Todos los estudiosos de la conducta son psicólogos. Por tanto, ningún estudioso de la conducta es una persona insegura.

**Diccionario:** Dominio personas; Ix: persona insegura; Px: psicóloga; Ex: estudiosa de la conducta. I representa “persona insegura”.

1. Identificá qué afirmación se quiere sostener: “por tanto”, “por ende” o “en conclusión” suelen introducirla. Reconocé las premisas por su función de razones; pueden aparecer después de la conclusión, introducidas por “porque”, “pues” o “puesto que”. Releé el argumento completo antes de separarlo.
2. Traducí cada afirmación con el mismo diccionario. Los universales restringidos usan →; las existencias que reúnen propiedades usan ∧.

**Premisa 1**

$$
\neg \exists x\,(Ix \land  Px)
$$

**Premisa 2**

$$
\forall x\,(Ex \to  Px)
$$

**Conclusión**

$$
\neg \exists x\,(Ex \land  Ix)
$$

3. La conclusión debe conservar los individuos y propiedades del enunciado. La demostración de este mismo argumento figura en Deducción natural, ejercicio 2, inciso c.

<span data-original="F6d"></span>

### d) Por qué los parapsicólogos no son psicólogos

**Enunciado:** Los parapsicólogos no son conductistas. Ningún psicólogo es competente en cuestiones extrasensoriales. Los que no son conductistas son competentes en cuestiones extrasensoriales. Por tanto, los parapsicólogos no son psicólogos.

**Diccionario:** Dominio personas; Px: parapsicólogo; Cx: conductista; Sx: psicólogo; Ex: competente en cuestiones extrasensoriales.

1. Identificá qué afirmación se quiere sostener: “por tanto”, “por ende” o “en conclusión” suelen introducirla. Reconocé las premisas por su función de razones; pueden aparecer después de la conclusión, introducidas por “porque”, “pues” o “puesto que”. Releé el argumento completo antes de separarlo.
2. Traducí cada afirmación con el mismo diccionario. Los universales restringidos usan →; las existencias que reúnen propiedades usan ∧.

**Premisa 1**

$$
\forall x\,(Px \to  \neg Cx)
$$

**Premisa 2**

$$
\neg \exists x\,(Sx \land  Ex)
$$

**Premisa 3**

$$
\forall x\,(\neg Cx \to  Ex)
$$

**Conclusión**

$$
\forall x\,(Px \to  \neg Sx)
$$

3. La conclusión debe conservar los individuos y propiedades del enunciado. La demostración de este mismo argumento figura en Deducción natural, ejercicio 2, inciso d.

<span data-original="F6e"></span>

### e) Ejecutivos y poetas: dos testigos separados

**Enunciado:** Todo ejecutivo que sea un poeta es una persona imaginativa. Toda persona imaginativa es amante del riesgo. Si algún amante del riesgo no gusta de la poesía, ningún poeta es amante del riesgo. En conclusión, si hay alguna persona imaginativa a la que no le guste la poesía, ningún ejecutivo es poeta.

**Diccionario:** Dominio personas; Ex: ejecutivo; Px: poeta; Ix: imaginativo; Ax: amante del riesgo; Gx: gusta de la poesía.

1. Identificá qué afirmación se quiere sostener: “por tanto”, “por ende” o “en conclusión” suelen introducirla. Reconocé las premisas por su función de razones; pueden aparecer después de la conclusión, introducidas por “porque”, “pues” o “puesto que”. Releé el argumento completo antes de separarlo.
2. Traducí cada afirmación con el mismo diccionario. Los universales restringidos usan →; las existencias que reúnen propiedades usan ∧.

**Premisa 1**

$$
\forall x\,((Ex \land  Px) \to  Ix)
$$

**Premisa 2**

$$
\forall x\,(Ix \to  Ax)
$$

**Premisa 3**

$$
\exists x\,(Ax \land  \neg Gx) \to  \neg \exists x\,(Px \land  Ax)
$$

**Conclusión**

$$
\exists x\,(Ix \land  \neg Gx) \to  \neg \exists x\,(Ex \land  Px)
$$

3. La conclusión debe conservar los individuos y propiedades del enunciado. La demostración de este mismo argumento figura en Deducción natural, ejercicio 2, inciso e.

<span data-extra="V24" data-group="f6" data-number="1"></span>

### extra-1) Formalizar un argumento con exclusión

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún investigador es improvisado. Algunos docentes son investigadores. Por lo tanto, algunos docentes no son improvisados.»

**Dominio y diccionario:** Personas; Ix: investigador, Px: improvisado, Dx: docente.

1. La primera oración es la universal que excluye improvisación de los investigadores.

2. La segunda aporta un mismo individuo docente e investigador. Ambas son premisas.

3. La conclusión conserva a ese docente y cambia la información de investigador por la consecuencia no-improvisado. El signo ⊢ separa premisas y conclusión.

**Resultado**

$$
\forall x\,(Ix\to \neg Px), \exists x\,(Dx\land Ix) \vdash  \exists x\,(Dx\land \neg Px)
$$

<span data-extra="V25" data-group="f6" data-number="2"></span>

### extra-2) Formalizar un argumento con relaciones

**Enunciado:** Formalice y explicite dominio y diccionario: «Todo lector admira a algún autor. Todo autor es paciente. Por lo tanto, todo lector admira a alguien paciente.»

**Dominio y diccionario:** Personas; Lx: lector, Ax: autor, Px: paciente, Rxy: x admira a y.

1. La primera premisa permite elegir un autor para cada lector. La segunda atribuye paciencia a cualquier autor.

2. La conclusión mantiene la misma relación de admiración y exige paciencia del admirado, no del lector.

3. Conservá y como segundo argumento de R. La forma permite aplicar la propiedad universal al autor elegido.

**Resultado**

$$
\forall x\,(Lx\to \exists y\,(Ay\land Rxy)), \forall x\,(Ax\to Px) \vdash  \forall x\,(Lx\to \exists y\,(Py\land Rxy))
$$

<span data-extra="N-A3" data-group="f6" data-number="3"></span>

### extra-3) Lectores, estudio y aprobación

**Enunciado:** Formalice el razonamiento y distinga premisas de conclusión: «Todos los lectores estudian. Todos los que estudian aprueban. Por lo tanto, todos los lectores aprueban.»

1. Dominio y diccionario: Personas; Lx: lector, Ex: estudia, Ax: aprueba.

2. Cada una de las dos primeras oraciones es una premisa universal: leer implica estudiar y estudiar implica aprobar.

3. La conclusión conserva la restricción a lectores. No afirma que todas las personas aprueben.

4. El objeto que pasa por las dos condiciones es el mismo: se mantiene x en los tres predicados.

**Premisas y conclusión**

$$
\forall x\,(Lx\to Ex), \forall x\,(Ex\to Ax) \vdash  \forall x\,(Lx\to Ax)
$$

<span data-extra="N-A4" data-group="f6" data-number="4"></span>

### extra-4) Un músico paciente y creativo

**Enunciado:** Formalice el razonamiento y distinga premisas de conclusión: «Todos los músicos son pacientes. Algunos músicos son creativos. Por lo tanto, alguien es paciente y creativo.»

1. Dominio y diccionario: Personas; Mx: músico, Px: paciente, Cx: creativo.

2. La primera oración es universal; la segunda aporta un mismo músico creativo. Ambas son premisas.

3. La conclusión pide un único testigo con paciencia y creatividad; no son dos existencias independientes.

4. La paciencia se obtiene aplicando la primera premisa al testigo de la segunda.

**Premisas y conclusión**

$$
\forall x\,(Mx\to Px), \exists x\,(Mx\land Cx) \vdash  \exists x\,(Px\land Cx)
$$
Los extras de este ejercicio se demuestran con el mismo número en Deducción natural, ejercicio 2.



## Forma lógica · Ejercicio 7 · Página 22 · Opcional

**Consigna:** Indique, si así lo cree, por qué no es posible formalizar adecuadamente el siguiente argumento en LPO.

<span data-original="F51"></span>

### Argumento) Rojo, Marte y las categorías del diccionario

**Enunciado:** Indique, si así lo cree, por qué no es posible formalizar adecuadamente el siguiente argumento en LPO. «El rojo es un color y el planeta Marte es de color rojo. Por lo tanto, el planeta Marte tiene color».

1. Si elegís Rx para “x es rojo”, R es un predicado. No podés usarlo además como individuo en “R es un color”: las categorías sintácticas son diferentes.
2. El problema se resuelve si el dominio incluye colores y planetas. Usá r: rojo, m: Marte, Cx: x es un color y Txy: x tiene el color y.
3. La primera premisa es Cr y la segunda Tmr. La conclusión afirma que Marte tiene algún color: ∃y(Cy∧Tmy).
4. De Cr y Tmr se obtiene Cr∧Tmr; ese caso permite afirmar ∃y(Cy∧Tmy). Por tanto, la dificultad pertenece al primer diccionario, no a una incapacidad absoluta de LPO para hablar de colores.

**Resultado:** Cr, Tmr ⊨ ∃y(Cy∧Tmy).

<span data-extra="N-F7-1" data-group="f7" data-number="1"></span>

### extra-1) Tratar un color como objeto

**Enunciado:** Formalice: «El azul es un color. La bandera tiene el color azul. Por lo tanto, la bandera tiene algún color». Explique la elección del dominio.

1. El dominio incluye objetos y colores. Usá a: azul, b: bandera, Cx: x es un color y Txy: x tiene el color y.

2. Las premisas son Ca y Tba. La conclusión es ∃y(Cy∧Tby).

3. Azul aparece siempre como el objeto nombrado por a, no unas veces como constante y otras como predicado. El testigo a satisface la conjunción y justifica la conclusión.

$$
Ca, Tba \models  \exists y\,(Cy\land Tby)
$$

<span data-extra="N-F7-2" data-group="f7" data-number="2"></span>

### extra-2) Cuantificar sobre propiedades

**Enunciado:** ¿Puede escribirse ∀P(Pa→Pb) como fórmula de la LPO de esta guía? ¿Qué cambia si se representan propiedades como objetos?

1. No es una fórmula de ese lenguaje: ∀ sólo liga variables de individuo, como x, y o z; P es letra de predicado.

2. Para representar propiedades como objetos, debe cambiarse el diccionario: Cx significa “x es una propiedad” y Hxy, “x posee la propiedad y”. Entonces puede escribirse ∀y((Cy∧Hay)→Hby).

3. Esta nueva fórmula recorre los objetos del dominio que C clasifica como propiedades. No equivale por sí sola a cuantificar sobre todos los predicados o todos los subconjuntos del dominio.
