# Formalización: 50 ejercicios de la guía resueltos paso a paso

## Ren y Stimpy: afirmar y negar una relación

**Método:** [M05: formalizar sin cuantificadores](metodos.md#m05). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-1a" class="referencia">Página 20 · Ejercicio 1a</span>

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

## Dinamarca: negar una conjunción

**Método:** [M05: formalizar sin cuantificadores](metodos.md#m05). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-1b" class="referencia">Página 20 · Ejercicio 1b</span>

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

## Alberto y Jorge: una condición necesaria

**Método:** [M05: formalizar sin cuantificadores](metodos.md#m05). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-1c" class="referencia">Página 20 · Ejercicio 1c</span>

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

## Superman y Luisa: un condicional compuesto

**Método:** [M05: formalizar sin cuantificadores](metodos.md#m05). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-1d" class="referencia">Página 20 · Ejercicio 1d</span>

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

## Hitler: dos propiedades en tensión

**Método:** [M05: formalizar sin cuantificadores](metodos.md#m05). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-1e" class="referencia">Página 20 · Ejercicio 1e</span>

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

## Juan y Mariela: negar un condicional

**Método:** [M05: formalizar sin cuantificadores](metodos.md#m05). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-1f" class="referencia">Página 20 · Ejercicio 1f</span>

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

## Libros: un individuo con tres propiedades

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-2a" class="referencia">Página 20 · Ejercicio 2a</span>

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

## Cefalópodos: una universal con disyunción

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-2b" class="referencia">Página 20 · Ejercicio 2b</span>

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

## Zombies: interpretar “sólo”

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-2c" class="referencia">Página 20 · Ejercicio 2c</span>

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

## Mares: negar una propiedad y afirmar otra

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-2d" class="referencia">Página 20 · Ejercicio 2d</span>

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

## Herejes: negar una existencia

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-2e" class="referencia">Página 20 · Ejercicio 2e</span>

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

## Mafiosos: una excepción a la universal

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-2f" class="referencia">Página 20 · Ejercicio 2f</span>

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

## Gene Kelly: existencia y nombre propio

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-3a" class="referencia">Página 20 · Ejercicio 3a</span>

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

## Duke Ellington: universal y nombre propio

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-3b" class="referencia">Página 20 · Ejercicio 3b</span>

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

## Roma: un destino fijo

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-3c" class="referencia">Página 20 · Ejercicio 3c</span>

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

## Raúl Portal: negar “todos”

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-3d" class="referencia">Página 20 · Ejercicio 3d</span>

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

## Kafka y Max Brod: referencias y posesivos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-3e" class="referencia">Página 20 · Ejercicio 3e</span>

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

## Paquetes de caramelos: lectura general de “un”

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4a" class="referencia">Página 20 · Ejercicio 4a</span>

**Enunciado:** Un paquete de caramelos no es comida.

**Dominio y diccionario:** Cosas; Px: paquete de caramelos; Cx: comida.

1. Aquí “un” se lee genéricamente: cualquier paquete de caramelos.
2. Si un objeto es P, no es C: Px → ¬Cx.
3. Cerrá con ∀x.

**Resultado**

$$
\forall x\,(Px \to  \neg Cx)
$$

**Por qué esta traducción:** Es la lectura general del solucionario. La lectura “hay un paquete que no es comida” usaría ∃ y diría algo diferente.

## Filósofos: un condicional entre oraciones

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4b" class="referencia">Página 20 · Ejercicio 4b</span>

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

## París: una relación de tres lugares

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4c" class="referencia">Página 20 · Ejercicio 4c</span>

**Enunciado:** Todos llevan a alguien a París.

**Dominio y diccionario:** Personas y lugares; p: París; Px: persona; Lxyz: x lleva a y a z.

1. “Todos” recorre las personas x: ∀x(Px → …).
2. Para cada x se exige una persona y y la relación Lxyp. París ocupa el tercer lugar.
3. Introducí ∃y dentro del universal: el acompañante puede cambiar con x.

**Resultado**

$$
\forall x\,(Px \to  \exists y\,(Py \land  Lxyp))
$$

**Por qué esta traducción:** Py explicita “alguien”. La clave escribe ∃yLxyp y deja esa restricción implícita en L. No inviertas los dos cuantificadores.

## Nadie tiene todo: negar una universal interior

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4d" class="referencia">Página 20 · Ejercicio 4d</span>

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

## Acciones: no causar nada

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4e" class="referencia">Página 20 · Ejercicio 4e</span>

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

## Vecinos: un individuo frente a todos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4f" class="referencia">Página 20 · Ejercicio 4f</span>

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

## Rebeldes: no todos generan alguna revolución

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4g" class="referencia">Página 20 · Ejercicio 4g</span>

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

## Argumentos: no convencer a nadie

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4h" class="referencia">Página 20 · Ejercicio 4h</span>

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

## Líneas: negar una tercera relación común

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4i" class="referencia">Página 20 · Ejercicio 4i</span>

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

## Hermanos: mantener la referencia a dos individuos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4j" class="referencia">Página 20 · Ejercicio 4j</span>

**Enunciado:** Si los hermanos se pelean, los devoran los de afuera.

**Dominio y diccionario:** Personas; Hxy: x e y son hermanos; Pxy: x e y se pelean; Axyz: x es externo a y y z; Dxy: x devora a y.

1. Tomá dos personas cualesquiera x,y. El antecedente es Hxy ∧ Pxy.
2. La lectura de la clave exige alguien z externo a ambos que devore a los dos: Azxy ∧ (Dzx ∧ Dzy).
3. Cuantificá z existencialmente en el consecuente y x,y universalmente afuera.

**Resultado**

$$
\forall x\,\forall y\,((Hxy \land  Pxy) \to  \exists z\,(Azxy \land  (Dzx \land  Dzy)))
$$

**Por qué esta traducción:** Es la lectura con un mismo agente externo para ambos hermanos. La relación ternaria A conserva a qué pareja se refiere “afuera”.

## María: el destinatario de un préstamo

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4k" class="referencia">Página 21 · Ejercicio 4k</span>

**Enunciado:** María le prestó su auto a alguien y no recuerda a quién.

**Dominio y diccionario:** Personas y cosas; m: María; a: su auto; Px: persona; Lxyz: x prestó y a z; Rxyz: x recuerda haber prestado y a z.

1. El préstamo a una persona x es Px ∧ Lmax.
2. Siguiendo la lectura de la clave, “no recuerda a quién” se expresa como ¬∃yRmay.
3. Afirmá que existe el destinatario x y uní ambas condiciones.

**Resultado**

$$
\exists x\,((Px \land  Lmax) \land  \neg \exists y\,Rmay)
$$

**Por qué esta traducción:** y recorre posibles destinatarios recordados; es independiente de x. La lectura supone que no recuerda ningún destinatario del préstamo.

## Autos: conservar los participantes de una relación

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4l" class="referencia">Página 21 · Ejercicio 4l</span>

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

## Romper y pagar: una condición general

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-4m" class="referencia">Página 21 · Ejercicio 4m</span>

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

## Baile: dos existencias

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5a(1)" class="referencia">Página 21 · Ejercicio 5a(1)</span>

**Enunciado:** Alguien sacó a bailar a alguien.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Hay un sujeto x y un destinatario y; ambos se eligen existencialmente.
2. La acción es Bxy: no inviertas quién invita.

**Resultado**

$$
\exists x\,\exists y\,Bxy
$$

**Por qué esta traducción:** No se exige que x e y sean distintos.

## Baile: un joven que invita a todos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5a(2)" class="referencia">Página 21 · Ejercicio 5a(2)</span>

**Enunciado:** Hay jóvenes que sacaron a bailar a todos.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un joven fijo x: ∃x y Jx.
2. Exigí que ese mismo x invite a cada y: ∀yBxy.

**Resultado**

$$
\exists x\,(Jx \land  \forall y\,Bxy)
$$

**Por qué esta traducción:** El existencial va afuera porque un mismo joven debe invitar a todos.

## Baile: ancianos que no invitan a jóvenes

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5a(3)" class="referencia">Página 21 · Ejercicio 5a(3)</span>

**Enunciado:** Hay ancianos que no sacaron a bailar a ningún joven.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un anciano x.
2. “Invitó a algún joven” sería ∃y(Jy ∧ Bxy); negá esa existencia.

**Resultado**

$$
\exists x\,(Ax \land  \neg \exists y\,(Jy \land  Bxy))
$$

**Por qué esta traducción:** x ocupa el primer lugar porque el anciano es quien no invita.

## Baile: ancianos que no reciben invitaciones

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5a(4)" class="referencia">Página 21 · Ejercicio 5a(4)</span>

**Enunciado:** Hay ancianos a los cuales ningún joven sacó a bailar.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un anciano x.
2. “Un joven invitó a x” sería ∃y(Jy ∧ Byx); negalo.

**Resultado**

$$
\exists x\,(Ax \land  \neg \exists y\,(Jy \land  Byx))
$$

**Por qué esta traducción:** x va en el segundo lugar: el anciano es quien no recibe invitaciones.

## Baile: una relación consigo mismo

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5a(5)" class="referencia">Página 21 · Ejercicio 5a(5)</span>

**Enunciado:** Ningún joven se sacó a bailar a sí mismo.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. El caso prohibido reúne Jx y Bxx.
2. Negá que exista un individuo con ambas propiedades.

**Resultado**

$$
\neg \exists x\,(Jx \land  Bxx)
$$

**Por qué esta traducción:** “A sí mismo” obliga a repetir x en B.

## Baile: algunos no invitan a algunos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5a(6)" class="referencia">Página 21 · Ejercicio 5a(6)</span>

**Enunciado:** Algunos ancianos no sacaron a bailar a algunos ancianos.

**Dominio y diccionario:** Personas; Bxy: x sacó a bailar a y; Jx: joven; Ax: anciano.

1. Elegí un anciano x y otro candidato anciano y; no hace falta que sean distintos.
2. La relación negada entre esas elecciones es ¬Bxy; no se niega la existencia de y.

**Resultado**

$$
\exists x\,(Ax \land  \exists y\,(Ay \land  \neg Bxy))
$$

**Por qué esta traducción:** No dice que no hayan invitado a ningún anciano: alcanza hallar una pareja sin invitación.

## Perros: un niño para cada perro

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5b(1)" class="referencia">Página 21 · Ejercicio 5b(1)</span>

**Enunciado:** Todos los perros obedecen a algún niño.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Tomá cualquier perro x: ∀x(Px → …).
2. Dentro, elegí un niño y al que x obedezca: ∃y(Ny ∧ Oxy).

**Resultado**

$$
\forall x\,(Px \to  \exists y\,(Ny \land  Oxy))
$$

**Por qué esta traducción:** y puede variar para cada perro; no tiene que ser un niño común a todos.

## Perros: negar que obedezcan a todos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5b(2)" class="referencia">Página 21 · Ejercicio 5b(2)</span>

**Enunciado:** Ningún perro obedece a todos los niños.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. “x obedece a todos los niños” es ∀y(Ny → Oxy).
2. Negá que exista un perro que cumpla esa universal.

**Resultado**

$$
\neg \exists x\,(Px \land  \forall y\,(Ny \to  Oxy))
$$

**Por qué esta traducción:** No equivale a que ningún perro obedezca a ningún niño.

## Perros: restringir a quién obedecen

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5b(3)" class="referencia">Página 21 · Ejercicio 5b(3)</span>

**Enunciado:** Los perros sólo obedecen a los niños.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Si x es perro y obedece a y, la condición necesaria es que y sea niño.
2. Escribí (Px ∧ Oxy) → Ny y cuantificá las dos variables universalmente.

**Resultado**

$$
\forall x\,\forall y\,((Px \land  Oxy) \to  Ny)
$$

**Por qué esta traducción:** No exige que un perro obedezca a alguien; restringe a quién puede obedecer.

## Niños: un amigo de todos los perros

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5b(4)" class="referencia">Página 21 · Ejercicio 5b(4)</span>

**Enunciado:** Algunos niños son amigos de todos los perros.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Elegí un niño x con ∃x y Nx.
2. Para cada perro y exigí Fxy: ∀y(Py → Fxy).

**Resultado**

$$
\exists x\,(Nx \land  \forall y\,(Py \to  Fxy))
$$

**Por qué esta traducción:** Usamos F para amistad en todo el grupo; el solucionario cambia esa letra a A por errata.

## Perros: negar una universal existencial

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5b(5)" class="referencia">Página 21 · Ejercicio 5b(5)</span>

**Enunciado:** No todos los perros son amigos de algún niño.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. “x es amigo de algún niño” es ∃y(Ny ∧ Fxy).
2. Formá la universal para todos los perros y negala entera.

**Resultado**

$$
\neg \forall x\,(Px \to  \exists y\,(Ny \land  Fxy))
$$

**Por qué esta traducción:** La excepción es un perro sin ningún amigo niño; no sólo un perro que no sea amigo de un niño particular.

## Perros: a quién se refiere “éste”

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5b(6)" class="referencia">Página 21 · Ejercicio 5b(6)</span>

**Enunciado:** Si un perro desobedece a algún amigo suyo, entonces éste no es un niño.

**Dominio y diccionario:** Personas y animales; Oxy: x obedece a y; Px: perro; Nx: niño; Fxy: x es amigo de y.

1. Tomá x e y cualesquiera: x es perro, no obedece a y y es amigo de y.
2. “Éste” refiere a y: el consecuente es ¬Ny. Cuantificá ambas variables afuera del condicional.

**Resultado**

$$
\forall x\,\forall y\,(((Px \land  \neg Oxy) \land  Fxy) \to  \neg Ny)
$$

**Por qué esta traducción:** Una ∃y limitada al antecedente dejaría sin referencia a y en el consecuente. Se representa desobedecer mediante ¬Oxy, como en la clave.

## Ciudades: dos nombres propios

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(1)" class="referencia">Página 21 · Ejercicio 5c(1)</span>

**Enunciado:** Juan visitó Roma.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Juan y Roma son individuos fijos: j y r.
2. El visitante ocupa el primer lugar y la ciudad el segundo.

**Resultado**

$$
Vjr
$$

**Por qué esta traducción:** No necesita cuantificadores porque ambos lugares ya tienen constantes.

## Ciudades: todos visitaron Roma

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(2)" class="referencia">Página 21 · Ejercicio 5c(2)</span>

**Enunciado:** Todos visitaron Roma.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. “Todos” refiere a todas las personas del dominio: Px.
2. A cada una se le exige Vxr; Roma permanece fija.

**Resultado**

$$
\forall x\,(Px \to  Vxr)
$$

**Por qué esta traducción:** Sin Px, afirmarías que también las ciudades y demás cosas visitaron Roma.

## Ciudades: nadie visitó todas

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(3)" class="referencia">Página 21 · Ejercicio 5c(3)</span>

**Enunciado:** Nadie ha visitado todas las ciudades.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. “x visitó todas las ciudades” es ∀y(Cy → Vxy).
2. Negá que exista una persona que cumpla eso.

**Resultado**

$$
\neg \exists x\,(Px \land  \forall y\,(Cy \to  Vxy))
$$

**Por qué esta traducción:** No afirma que nadie haya visitado alguna ciudad; niega que una persona las haya visitado todas.

## Ciudades: una ciudad para cada persona

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(4)" class="referencia">Página 21 · Ejercicio 5c(4)</span>

**Enunciado:** Todos han visitado alguna ciudad.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Tomá cualquier persona x.
2. Dentro del universal, elegí una ciudad y visitada por esa persona.

**Resultado**

$$
\forall x\,(Px \to  \exists y\,(Cy \land  Vxy))
$$

**Por qué esta traducción:** La ciudad elegida puede cambiar con x.

## Ciudades: una misma ciudad para todos

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(5)" class="referencia">Página 21 · Ejercicio 5c(5)</span>

**Enunciado:** Hay una ciudad que todos han visitado.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Elegí primero una ciudad x: ∃x y Cx.
2. Pedí que toda persona y la haya visitado: ∀y(Py → Vyx).

**Resultado**

$$
\exists x\,(Cx \land  \forall y\,(Py \to  Vyx))
$$

**Por qué esta traducción:** Esta vez la ciudad x queda fija para todas las personas; no intercambies ∃ y ∀.

## Ciudades: una visita implica otra

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(6)" class="referencia">Página 21 · Ejercicio 5c(6)</span>

**Enunciado:** Todos los que visitaron Roma, visitaron Londres.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Seleccioná a las personas que visitaron Roma: Px ∧ Vxr.
2. Para cada una exigí Vxl; la misma x aparece en ambas visitas.

**Resultado**

$$
\forall x\,((Px \land  Vxr) \to  Vxl)
$$

**Por qué esta traducción:** No dice que todos hayan visitado Roma ni que los visitantes de Londres hayan ido a Roma.

## Ciudades: mantener la ciudad en un condicional

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(7)" class="referencia">Página 21 · Ejercicio 5c(7)</span>

**Enunciado:** Si Pedro visitó una ciudad, entonces todos la visitaron.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. “Una ciudad” se interpreta aquí como cualquier ciudad que Pedro haya visitado: Cx ∧ Vpx.
2. “La” mantiene x: toda persona y la visitó, ∀y(Py → Vyx).

**Resultado**

$$
\forall x\,((Cx \land  Vpx) \to  \forall y\,(Py \to  Vyx))
$$

**Por qué esta traducción:** El ∀x exterior conserva la ciudad en las dos partes del condicional.

## Ciudades: de alguna ciudad a todas

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span id="formalizacion-5c(8)" class="referencia">Página 21 · Ejercicio 5c(8)</span>

**Enunciado:** Los que visitaron una ciudad, visitaron todas.

**Dominio y diccionario:** Personas y cosas; j: Juan; r: Roma; l: Londres; p: Pedro; Px: persona; Cx: ciudad; Vxy: x visitó y.

1. Seleccioná una persona x que visitó al menos una ciudad: Px ∧ ∃y(Cy ∧ Vxy).
2. Exigí que esa persona visite cada ciudad z: ∀z(Cz → Vxz).

**Resultado**

$$
\forall x\,((Px \land  \exists y\,(Cy \land  Vxy)) \to  \forall z\,(Cz \to  Vxz))
$$

**Por qué esta traducción:** y y z tienen alcances distintos; z recorre todas las ciudades, no sólo la primera elegida.


## Variantes para reconocer cambios en la consigna

### “sólo si” entre oraciones cuantificadas

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante F12.</span>

**Enunciado:** Todos los estudiantes aprueban sólo si algún tutor los ayuda a todos. Dominio personas; Ex: estudiante; Ax: aprueba; Ty: tutor; Hyx: y ayuda a x.

1. Separá dos oraciones completas: “todos los estudiantes aprueban” y “hay un tutor que ayuda a todos los estudiantes”.
2. La primera es ∀x(Ex → Ax). La segunda, ∃y(Ty ∧ ∀x(Ex → Hyx)).
3. “Sólo si” orienta de la primera a la segunda: **∀x(Ex → Ax) → ∃y(Ty ∧ ∀x(Ex → Hyx))**.
4. Control: la principal es →. No dice que todos aprueben ni que cada estudiante tenga un tutor diferente. Una lectura distributiva distinta requeriría otro enunciado o aclaración.

