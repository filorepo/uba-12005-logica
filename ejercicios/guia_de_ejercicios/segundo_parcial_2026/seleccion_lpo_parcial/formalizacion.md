# Formalización en LPO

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
