# Una semántica para LPO · Verdad en un modelo

## Verdad en un modelo · Ejercicio 1 · Páginas 22–23

**Consigna:** Dados los siguientes modelos para LPO y oraciones de LPO, evalúe el valor de verdad de las últimas en los modelos correspondientes.

### a) Modelo: Sócrates, Platón y Aristóteles

**Enunciado:** determinar el valor de verdad de cada fórmula en el siguiente modelo.

**Datos del modelo**

$$
\begin{aligned}
D &= \lbrace \text{Sócrates},\text{Platón},\text{Aristóteles}\rbrace  \\
I(s) &= \text{Sócrates} \\
I(p) &= \text{Platón} \\
I(a) &= \text{Aristóteles} \\
I(R) &= \lbrace (\text{Sócrates},\text{Platón}), \\
&\quad (\text{Platón},\text{Aristóteles}), \\
&\quad (\text{Sócrates},\text{Aristóteles}), \\
&\quad (\text{Aristóteles},\text{Aristóteles})\rbrace 
\end{aligned}
$$

En la matriz, S, P y A abrevian los nombres de esos objetos; no son predicados.

| R: origen / destino | S | P | A |
| --- | --- | --- | --- |
| S | 0 | 1 | 1 |
| P | 0 | 0 | 1 |
| A | 0 | 0 | 1 |

#### (1) Todos se relacionan con Aristóteles

<span id="modelo-1a-1"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,Rxa
$$

1. a nombra a Aristóteles. Como x ocupa el primer lugar, revisá quiénes se relacionan con él: la columna A.
2. Están los tres pares (S,A), (P,A) y (A,A). Por lo tanto, Rxa es verdadera para cada objeto del dominio.
3. La cláusula de ∀ exige todos los casos, y los tres se cumplen: la fórmula es verdadera.

**Resultado: verdadera.**

#### (2) Aristóteles se relaciona con alguien

<span id="modelo-1a-2"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,Rax
$$

1. a fija el origen en Aristóteles; x puede ser cualquier destino. Buscá una casilla 1 en la fila A.
2. Elegí x=Aristóteles: el lazo (A,A) pertenece a R, así que Rax es verdadera.
3. Un objeto que cumpla la fórmula interior basta para ∃. La fórmula es verdadera.

**Resultado: verdadera.**

#### (3) Negar que todos se relacionen con Platón

<span id="modelo-1a-3"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\neg \forall x\,Rxp
$$

1. Evaluá primero ∀xRxp: afirma que todos se relacionan con Platón.
2. Elegí x=Aristóteles. El par (A,P) no está en R, así que una instancia del universal es falsa.
3. El universal es falso por ese contraejemplo. La negación exterior invierte el valor: la fórmula completa es verdadera.

**Resultado: verdadera.**

#### (4) Un mismo destino para todos

<span id="modelo-1a-4"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\forall y\,Ryx
$$

1. Leé de afuera hacia adentro: “hay un x al que todos los y se relacionan”. Primero tenés que elegir **un mismo destino x**; después revisar todos los orígenes y.
2. En Ryx, y ocupa el primer lugar y x el segundo. Por eso buscás una **columna** completa, no una fila completa.
3. Elegí x=Aristóteles. Comprobá los tres casos: Sócrates→Aristóteles, Platón→Aristóteles y Aristóteles→Aristóteles. Los tres pares pertenecen a R.
4. Como revisaste todo el dominio, la universal interior es verdadera al fijar x=Aristóteles. Por lo tanto, existe un x que satisface la fórmula interior y **∃x∀yRyx es verdadera**.
5. No hace falta que otros candidatos sirvan: ∃ exige uno. Tampoco podés cambiar de destino mientras revisás los tres orígenes: elegiste x antes de recorrer y.

**Resultado: verdadera.**

#### (5) Una relación sin su inversa

<span id="modelo-1a-5"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,(Rxy \land  \neg Ryx)
$$

1. Buscá x,y tales que haya flecha de x a y, pero no de y a x. Las dos condiciones deben cumplirse para el mismo par.
2. Elegí x=Platón, y=Aristóteles. (P,A) está en R y (A,P) no está: Rxy y ¬Ryx son verdaderas.
3. La conjunción es verdadera y esa elección satisface ambos existenciales. La fórmula es verdadera.

**Resultado: verdadera.**

#### (6) Universal con condicional

<span id="modelo-1a-6"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Rxa \to  \neg Rxs)
$$

1. Para cada x tenés que evaluar Rxa → ¬Rxs. Sólo fallaría si x se relacionara con Aristóteles y también con Sócrates.
2. La columna A contiene tres unos y la columna S tres ceros. Para S, P y A, Rxa es verdadera y Rxs falsa; por eso ¬Rxs es verdadera.
3. Cada condicional es V→V, que vale V. Como recorriste todo el dominio, el universal es verdadero.

**Resultado: verdadera.**

#### (7) Refutar una disyunción dentro de un universal

<span id="modelo-1a-7"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Rxx \lor  Rxp)
$$

1. Para refutar el universal buscá un x que haga falsa la disyunción. Eso exige que fallen sus dos partes.
2. Elegí x=Platón. Rxx es Rpp y Rxp también es Rpp; no existe el lazo (P,P).
3. La disyunción es F∨F, por lo que esa instancia es falsa. Un solo objeto así hace falso el universal.

**Resultado: falsa.**

### b) Modelo: Números 1, 2 y 3

**Enunciado:** determinar el valor de verdad de cada fórmula en el siguiente modelo.



$$
\begin{aligned}
D &= \lbrace 1,2,3\rbrace  \\
I(a_{1}) &= 1 \\
I(a_{2}) &= 2 \\
I(a_{3}) &= 3 \\
I(P) &= \lbrace 1,3\rbrace  \\
I(R) &= \lbrace (1,2),(2,3),(3,3), \\
&\qquad (1,3)\rbrace 
\end{aligned}
$$



| R: origen / destino | 1 | 2 | 3 | P |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 1 |
| 2 | 0 | 0 | 1 | 0 |
| 3 | 0 | 0 | 1 | 1 |

#### (1) Comparar dos valores con un bicondicional

<span id="modelo-1b-1"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
Ra₂a₃ \leftrightarrow  Pa₂
$$

1. a₂ nombra 2 y a₃ nombra 3. (2,3) pertenece a R, por lo que Ra₂a₃ es verdadera.
2. 2 no pertenece a P={1,3}; por eso Pa₂ es falsa.
3. El bicondicional requiere valores iguales. V↔F vale F, así que la fórmula es falsa.

**Resultado: falsa.**

#### (2) Evaluar un condicional con negación y disyunción

<span id="modelo-1b-2"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\neg Pa₂ \to  (Ra₁a₁ \lor  Ra₁a₂)
$$

1. Evaluá ¬Pa₂: 2 no es P, de modo que Pa₂ es falsa y su negación verdadera.
2. En el consecuente, (1,1) no está en R y (1,2) sí: la disyunción vale F∨V=V.
3. El condicional completo vale V→V=V. No hace falta que ambos disyuntos sean verdaderos.

**Resultado: verdadera.**

#### (3) Encontrar un destino sin flecha desde 1

<span id="modelo-1b-3"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\neg Ra₁x
$$

1. El origen a₁ queda fijo en 1. La fórmula pide algún destino al que 1 no se relacione.
2. Elegí x=1. (1,1) no pertenece a R, por lo que Ra₁x es falsa y su negación verdadera.
3. Ese objeto basta para satisfacer ∃. La fórmula es verdadera.

**Resultado: verdadera.**

#### (4) Refutar que ningún objeto tenga lazo

<span id="modelo-1b-4"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall z\,\neg Rzz
$$

1. La universal afirma que ningún objeto tiene lazo. Buscá un z que haga falsa ¬Rzz.
2. Elegí z=3: (3,3) pertenece a R, por lo que Rzz es verdadera y ¬Rzz falsa.
3. Una instancia falsa refuta ∀z. La fórmula es falsa.

**Resultado: falsa.**

#### (5) Encontrar un destino común

<span id="modelo-1b-5"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\forall y\,Ryx
$$

1. ∃x elige un destino fijo; ∀y revisa todos los orígenes porque la relación es Ryx.
2. Elegí x=3: (1,3), (2,3) y (3,3) están en R. La universal interior es verdadera.
3. Existe un x que satisface esa universal; por eso la fórmula es verdadera.

**Resultado: verdadera.**

#### (6) Comprobar la transitividad

<span id="modelo-1b-6"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,\forall y\,\forall z\,((Rxy \land  Ryz) \to  Rxz)
$$

1. Hay tres universales: cada elección de x,y,z debe hacer verdadero el condicional. Un solo caso con antecedente verdadero y consecuente falso refutaría toda la fórmula.
2. Para que el antecedente sea verdadero, deben existir **dos flechas consecutivas** x→y y y→z. Buscá esas cadenas en la matriz. Si falta alguna flecha, la conjunción es falsa y el condicional ya es verdadero.
3. Las cadenas posibles son 1→2→3, 1→3→3, 2→3→3 y 3→3→3. La lista es completa: desde 1 sólo se llega a 2 o 3; desde 2 y 3 sólo se llega a 3; desde 3 sólo se vuelve a 3.
4. Para cada cadena, comprobá la flecha directa x→z: necesitás 1→3, 1→3, 2→3 y 3→3, respectivamente. Todas están en R.
5. Ningún condicional resulta falso: las cadenas tienen su flecha directa y las demás ternas tienen antecedente falso. Por eso **la fórmula es verdadera**.

**Resultado: verdadera.**

#### (7) Refutar un bicondicional dentro de un universal

<span id="modelo-1b-7"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(\neg Px \leftrightarrow  Rxa₃)
$$

1. El universal exige que ¬Px y Rxa₃ tengan el mismo valor para cada x. Buscá un objeto donde difieran.
2. Elegí x=1. Como 1∈P, ¬Px es falsa. Como (1,3)∈R, Rxa₃ es verdadera.
3. F↔V es falso. Esta instancia basta para que el universal sea falso.

**Resultado: falsa.**

#### (8) Tres existenciales no exigen tres objetos distintos

<span id="modelo-1b-8"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,\exists z\,(Px \land  Py \land  Pz)
$$

1. Se piden tres elecciones que cumplan P, pero no se exige que sean objetos distintos.
2. Elegí x=y=z=1. Como 1∈P, las tres fórmulas Px, Py y Pz son verdaderas.
3. Su conjunción es verdadera. Introducir las tres existencias conserva ese resultado: la fórmula es verdadera.

**Resultado: verdadera.**

### c) Modelo: Frege, Husserl, Russell y Wittgenstein

**Enunciado:** determinar el valor de verdad de cada fórmula en el siguiente modelo.

**Datos del modelo**

$$
\begin{aligned}
D &= \lbrace \text{Frege},\text{Husserl},\text{Russell},\text{Wittgenstein}\rbrace  \\
I(f) &= \text{Frege} \\
I(h) &= \text{Husserl} \\
I(r) &= \text{Russell} \\
I(t) &= \text{Wittgenstein} \\
I(P) &= \lbrace \text{Russell},\text{Wittgenstein}\rbrace  \\
I(Q) &= \lbrace \text{Husserl}\rbrace  \\
I(R) &= \lbrace (\text{Frege},\text{Husserl}), \\
&\quad (\text{Frege},\text{Russell}), \\
&\quad (\text{Frege},\text{Wittgenstein}), \\
&\quad (\text{Russell},\text{Wittgenstein}), \\
&\quad (\text{Wittgenstein},\text{Wittgenstein})\rbrace 
\end{aligned}
$$



| R: origen / destino | F | H | R | W | P | Q |
| --- | --- | --- | --- | --- | --- | --- |
| F | 0 | 1 | 1 | 1 | 0 | 0 |
| H | 0 | 0 | 0 | 0 | 0 | 1 |
| R | 0 | 0 | 0 | 1 | 1 | 0 |
| W | 0 | 0 | 0 | 1 | 1 | 0 |

#### (1) Descartar todos los candidatos de una existencia

<span id="modelo-1c-1"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(Qx \land  Rxr)
$$

1. La existencia exige un objeto con **las dos propiedades**: ser Q y relacionarse con Russell, que es el referente de r. No alcanza cumplir una sola.
2. Revisá Q={Husserl}. Frege, Russell y Wittgenstein quedan descartados porque no cumplen Qx; para ellos la conjunción es falsa, cualquiera sea Rxr.
3. Queda Husserl. Buscá la fila H y la columna R: la casilla es 0, por lo que Rxr es falsa bajo esa elección.
4. Husserl también falla la conjunción. Ya descartaste **todos** los objetos del dominio, así que **∃x(Qx ∧ Rxr) es falsa**.
5. Si hubiera otro miembro de Q, deberías revisarlo antes de concluir. Una existencia se refuta descartando todos los candidatos; un universal se refuta con uno solo.

**Resultado: falsa.**

#### (2) Un objeto que no se relaciona con Wittgenstein

<span id="modelo-1c-2"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,Rxt
$$

1. t nombra a Wittgenstein. La fórmula afirma que todos se relacionan con él.
2. Husserl no tiene flecha hacia Wittgenstein: (H,W) no pertenece a R.
3. La instancia con x=Husserl es falsa; por la cláusula de ∀, la fórmula es falsa.

**Resultado: falsa.**

#### (3) Exigir una relación sólo a los miembros de P

<span id="modelo-1c-3"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \to  Rxt)
$$

1. Sólo hay que exigir la flecha hacia Wittgenstein a quienes cumplen P: Russell y Wittgenstein.
2. Ambos tienen esa flecha: (R,W) y (W,W) están en R, así que sus condicionales son V→V.
3. Frege y Husserl no son P: sus antecedentes son falsos y sus condicionales verdaderos. Todos los casos son verdaderos; el universal es verdadero.

**Resultado: verdadera.**

#### (4) Encontrar un objeto que no sea P ni Q

<span id="modelo-1c-4"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \lor  Qx)
$$

1. Cada objeto debería pertenecer a P o a Q. Para refutarlo necesitás uno que no esté en ninguno.
2. Frege no pertenece a P={Russell,Wittgenstein} ni a Q={Husserl}.
3. Para x=Frege, Px∨Qx es F∨F=F. Por ese caso, el universal es falso.

**Resultado: falsa.**

#### (5) Encontrar un P con lazo

<span id="modelo-1c-5"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(Px \land  Rxx)
$$

1. Buscá un mismo objeto que pertenezca a P y tenga lazo.
2. Wittgenstein pertenece a P y (W,W) está en R. Para x=Wittgenstein, Px y Rxx son verdaderas.
3. La conjunción es verdadera y un caso basta para ∃. La fórmula es verdadera.

**Resultado: verdadera.**

#### (6) Encontrar una flecha y una propiedad negada

<span id="modelo-1c-6"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(Rxt \land  \neg Qx)
$$

1. La conjunción exige flecha hacia Wittgenstein y no pertenecer a Q.
2. Elegí Frege: (F,W) está en R y Frege no pertenece a Q. Rxt y ¬Qx son verdaderas.
3. La elección satisface toda la conjunción, de modo que la existencia es verdadera.

**Resultado: verdadera.**

#### (7) Cada P tiene alguna salida

<span id="modelo-1c-7"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \to  \exists y\,Rxy)
$$

1. Para cada objeto con P necesitás al menos una salida; el destino puede variar con x.
2. Los miembros de P son Russell y Wittgenstein. Para ambos sirve y=Wittgenstein, por (R,W) y (W,W). Sus existencias interiores son verdaderas.
3. Frege y Husserl tienen antecedente Px falso, así que sus condicionales son verdaderos. Los cuatro casos cumplen el condicional: la fórmula es verdadera.

**Resultado: verdadera.**

#### (8) Ningún Q tiene salidas

<span id="modelo-1c-8"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Qx \to  \forall y\,\neg Rxy)
$$

1. Si un objeto es Q, no debe relacionarse con ningún y. El único Q es Husserl.
2. Toda la fila H es 0. Por cada y del dominio, Rhy es falsa y ¬Rhy verdadera; la universal interior es verdadera.
3. Para los otros objetos Qx es falsa y el condicional verdadero. Todos los casos cumplen la condición: el universal exterior es verdadero.

**Resultado: verdadera.**

<span data-extra="V51" data-group="m1" data-number="1"></span>

### extra-1) Un condicional con consecuente falso

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(a)&=1 \\
I(b)&=2 \\
I(P)&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 2,1\rangle\rbrace
\end{aligned}
$$

$$
Pa\to Rab
$$

1. I(a)=1 pertenece a I(P), así que Pa es V.

2. El par necesario para Rab es (1,2). No está en I(R): Rab es F. La presencia de (2,1) no sirve porque invierte la relación.

3. Un condicional con antecedente V y consecuente F es F.

**Resultado: falsa.**

<span data-extra="V52" data-group="m1" data-number="2"></span>

### extra-2) Una fila vacía refuta una universal

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,\exists y\,Rxy
$$

1. Para x=1 sirve y=2; para x=2 sirve y=1.

2. Para x=3 no hay ningún par que empiece con 3. Todos los y del dominio fallan.

3. La instancia ∃yR3y es F; ese solo x hace falso el universal.

**Resultado: falsa.**

<span data-extra="V53" data-group="m1" data-number="3"></span>

### extra-3) Una fila completa prueba una existencia

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,3\rangle, \langle 2,1\rangle, \langle 2,2\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\exists x\,\forall y\,Rxy
$$

1. Probá x=2. Los tres pares (2,1),(2,2),(2,3) están en I(R).

2. Por eso el universal interior es V para x=2.

3. Ese testigo basta para la existencia exterior. No importa que otras filas estén incompletas.

**Resultado: verdadera.**

<span data-extra="V54" data-group="m1" data-number="4"></span>

### extra-4) Una columna completa

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,3\rangle, \langle 2,3\rangle, \langle 3,3\rangle\rbrace
\end{aligned}
$$

$$
\exists y\,\forall x\,Rxy
$$

1. Elegí y=3 y mantenelo fijo.

2. Para x=1,2,3, los pares con destino 3 pertenecen a I(R). El universal interior es V.

3. Por ∃, la fórmula es V: todos se relacionan con el mismo objeto 3.

**Resultado: verdadera.**

<span data-extra="V55" data-group="m1" data-number="5"></span>

### extra-5) Una columna que no recibe flechas

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 2,1\rangle, \langle 3,2\rangle\rbrace
\end{aligned}
$$

$$
\forall y\,\exists x\,Rxy
$$

1. Los destinos 1 y 2 reciben flechas: (1,1) y (3,2) ofrecen testigos.

2. El destino 3 no aparece como segundo componente de ningún par. Para y=3 la existencia es F.

3. Por ∀, la fórmula es F. Que todas las filas tengan salida no alcanza para que cada columna reciba una.

**Resultado: falsa.**

<span data-extra="V58" data-group="m1" data-number="6"></span>

### extra-6) Una sola flecha sin inversa

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,1\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

1. Para refutar una universal basta una pareja que falle. Probá x=2,y=3.

2. R2,3 es V porque (2,3) está en I(R); R3,2 es F porque falta (3,2).

3. El condicional de esa pareja es F. La fórmula es F: la relación no es simétrica.

**Resultado: falsa.**

<span data-extra="V59" data-group="m1" data-number="7"></span>

### extra-7) Dos pasos sin conexión directa

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,\forall y\,\forall z\,((Rxy\land Ryz)\to Rxz)
$$

1. Elegí x=1,y=2,z=3. Están las flechas 1 a 2 y 2 a 3.

2. El antecedente Rxy∧Ryz es V, pero falta (1,3), de modo que Rxz es F.

3. Ese condicional falso refuta la universal. La relación no es transitiva.

**Resultado: falsa.**

<span data-extra="V60" data-group="m1" data-number="8"></span>

### extra-8) El mayor de un dominio finito

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 1,3\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\exists x\,\forall y\,(Ryx\lor Rxx)
$$

1. R significa aquí menor que según la extensión dada. Todos los lazos Rxx son F.

2. Para cualquier candidato x, el universal incluye y=x. Allí Ryx también se vuelve Rxx y la disyunción es F.

3. Ningún x sirve, ni siquiera 3. Ser el mayor no significa ser mayor que sí mismo: la fórmula es F.

**Resultado: falsa.**

<span data-extra="V72" data-group="m1" data-number="9"></span>

### extra-9) Tres propiedades distintas de una relación

**Enunciado:** Determine si la relación del modelo es reflexiva, simétrica y transitiva. Justifique cada respuesta.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 2,2\rangle, \langle 2,3\rangle, \langle 3,3\rangle\rbrace
\end{aligned}
$$
1. Reflexiva significa ∀xRxx. Están los tres lazos: es reflexiva.

2. Simétrica significa ∀x∀y(Rxy→Ryx). Está (1,2) y falta (2,1): no es simétrica.

3. Transitiva significa ∀x∀y∀z((Rxy∧Ryz)→Rxz). Están (1,2) y (2,3), pero falta (1,3): no es transitiva.

<span data-extra="V73" data-group="m1" data-number="10"></span>

### extra-10) Una variable libre y otra ligada con el mismo nombre

**Enunciado:** Evalúe Rxy∧∃xRxy con g(x)=2 y g(y)=2 en el modelo siguiente.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle\rbrace
\end{aligned}
$$
1. En el primer átomo usá la asignación inicial: Rxy se evalúa como R2,2, que es F.

2. En el existencial se cambia sólo x. Con x=1 y manteniendo y=2, el par (1,2) está en R: ∃xRxy es V.

3. La conjunción tiene valores F y V, por lo que es F. La x ligada del segundo componente no modifica la x libre del primero.


## Verdad en un modelo · Ejercicio 2 · Páginas 23–24

**Consigna:** Dados los siguientes modelos para LPO y oraciones de LPO, evalúe el valor de verdad de las últimas en los modelos correspondientes justificando mediante las cláusulas de la función valuación (por sustitución) basada en un modelo.

### a) Modelo: objetos P₁, P₂ y P₃

**Enunciado:** determinar el valor de verdad de cada fórmula en el siguiente modelo y justificarlo mediante las cláusulas de la función valuación.

**Datos del modelo**

$$
\begin{aligned}
D &= \lbrace P_{1},P_{2},P_{3}\rbrace  \\
I(a) &= P_{1} \\
I(b) &= P_{2} \\
I(c) &= P_{3} \\
I(P) &= \lbrace P_{1}\rbrace  \\
I(R) &= \lbrace (P_{1},P_{2}),(P_{1},P_{3}),(P_{3},P_{1}),(P_{3},P_{2}),(P_{3},P_{3})\rbrace 
\end{aligned}
$$

P₁, P₂ y P₃ son nombres de objetos del dominio. P, sin subíndice, es el predicado al que la interpretación asigna un conjunto.

| R: origen / destino | P₁ | P₂ | P₃ | P |
| --- | --- | --- | --- | --- |
| P₁ | 0 | 1 | 1 | 1 |
| P₂ | 0 | 0 | 0 | 0 |
| P₃ | 1 | 1 | 1 | 0 |

#### (1) Cada P recibe alguna flecha

<span id="modelo-2a-1"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \to  \exists y\,Ryx)
$$

1. La fórmula exige que cada P reciba alguna flecha: Ryx tiene y como origen y x como destino. El único P es P₁.
2. Para x=P₁ elegí y=P₃. (P₃,P₁)∈R, así que Vₘ(Rca)=1 y Vₘ(∃yRya)=1. El condicional con x=P₁ vale 1.
3. Para P₂ y P₃, Px vale 0 y el condicional vale 1. Por la cláusula de ∀, todas las instancias valen 1 y la fórmula es verdadera.

**Resultado: verdadera.**

#### (2) Un objeto no-P sin salidas refuta el universal

<span id="modelo-2a-2"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(\neg Px \to  \exists y\,Rxy)
$$

1. El signo principal es ∀x. Buscá un objeto que haga falsa la fórmula interior; un caso basta para refutar un universal.
2. La fórmula interior es un condicional. Para que sea falso necesitás **¬Px verdadera** y **∃yRxy falsa**: un objeto que no sea P y que no se relacione con nadie.
3. Elegí x=P₂. Como I(P)={P₁}, P₂ no pertenece a I(P); por eso ¬Px es verdadera. P₂ es el referente de b: **Vₘ(¬Pb)=1**.
4. Mirá toda la fila de P₂: sus tres casillas son 0. No sirve y=P₁, ni y=P₂, ni y=P₃. Por tanto, **Vₘ(Rba)=Vₘ(Rbb)=Vₘ(Rbc)=0** y **Vₘ(∃yRby)=0**.
5. El condicional tiene antecedente verdadero y consecuente falso: **Vₘ(¬Pb → ∃yRby)=0**. Esta es la cláusula de verdad de →.
6. Encontraste una instancia falsa del universal. Por la cláusula de ∀, **Vₘ(∀x(¬Px → ∃yRxy))=0**. No necesitás evaluar los otros valores de x para concluir que la fórmula es falsa.

**Resultado: falsa.**

#### (3) Encontrar un origen relacionado con todos

<span id="modelo-2a-3"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\forall y\,Rxy
$$

1. Buscá un origen fijo x con flechas a todos los destinos: una fila completa.
2. La fila P₃ tiene tres unos: Vₘ(Rca)=Vₘ(Rcb)=Vₘ(Rcc)=1. Por ∀, Vₘ(∀yRcy)=1.
3. P₃ satisface la fórmula interior; por ∃, Vₘ(∃x∀yRxy)=1.

**Resultado: verdadera.**

#### (4) Un origen no-P relacionado con todos

<span id="modelo-2a-4"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(\neg Px \land  \forall y\,Rxy)
$$

1. La misma x tiene que no ser P y relacionarse con todos. Elegí P₃.
2. P₃∉I(P), por lo que Vₘ(¬Pc)=1. Su fila completa da Vₘ(∀yRcy)=1.
3. Por ∧, Vₘ(¬Pc ∧ ∀yRcy)=1. Por ∃, existe el objeto requerido y la fórmula vale 1.

**Resultado: verdadera.**

#### (5) Combinar tres existencias y cuatro condiciones

<span id="modelo-2a-5"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,\exists z\,(Rxz \land  Rxy \land  Px \land  Ryy)
$$

1. Px obliga a elegir x=P₁, el único miembro de I(P). Ryy obliga a elegir un objeto con lazo: y=P₃.
2. Para Rxz podés elegir también z=P₃. Entonces Rxz y Rxy se apoyan en (P₁,P₃), Px en P₁∈I(P), y Ryy en (P₃,P₃).
3. Los cuatro conyuntos valen 1, por lo que su conjunción vale 1. Esas elecciones satisfacen sucesivamente los tres existenciales: la fórmula vale 1.

**Resultado: verdadera.**

#### (6) Una disyunción puede cumplirse de distintas maneras

<span id="modelo-2a-6"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \lor  Rax)
$$

1. a nombra a P₁. Revisá para cada x si cumple P o recibe una flecha desde P₁.
2. Con x=P₁, Px vale 1 y basta para la disyunción. Con x=P₂ y x=P₃, Px vale 0 pero Rax vale 1 por las flechas desde P₁.
3. Cada disyunción vale 1. Por la cláusula de ∀, la fórmula vale 1.

**Resultado: verdadera.**

#### (7) Un objeto sin lazo ni propiedad P

<span id="modelo-2a-7"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Rxx \lor  Px)
$$

1. Para falsear ∀x(Rxx∨Px) necesitás un objeto sin lazo y que no sea P.
2. P₂ cumple ambas condiciones: (P₂,P₂)∉R y P₂∉I(P). Entonces Vₘ(Rbb)=Vₘ(Pb)=0.
3. La disyunción vale 0∨0=0. Por la cláusula de ∀, esa instancia falsa hace que la fórmula valga 0.

**Resultado: falsa.**

#### (8) Una misma elección para dos variables

<span id="modelo-2a-8"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,(Rxy \land  Ryx \land  \neg Px \land  \neg Py)
$$

1. Los objetos elegidos deben no ser P y estar relacionados en ambas direcciones. No se exige que x e y sean distintos.
2. Elegí x=y=P₃. Rxy y Ryx usan el mismo lazo (P₃,P₃), así que ambos valen 1; ¬Px y ¬Py también valen 1 porque P₃∉I(P).
3. La conjunción vale 1. Esa elección satisface los dos existenciales, de modo que la fórmula vale 1.

**Resultado: verdadera.**

#### (9) Refutar que estén todos los pares

<span id="modelo-2a-9"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,\forall y\,Rxy
$$

1. Dos universales exigen que estén todos los pares, incluidos los lazos.
2. Elegí x=y=P₁. No existe el par (P₁,P₁), por lo que Vₘ(Raa)=0.
3. Para x=P₁ ya falla la universal sobre y. Por lo tanto, también falla la universal exterior: la fórmula vale 0.

**Resultado: falsa.**

#### (10) Comparar entradas y salidas de cada objeto

<span id="modelo-2a-10"></span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(\exists y\,Rxy \leftrightarrow  \exists y\,Ryx)
$$

1. Para cada x, compará “tiene alguna salida” con “recibe alguna entrada”. Un valor diferente refuta el bicondicional y el universal.
2. Elegí P₂: su fila tiene sólo ceros, por lo que Vₘ(∃yRby)=0. Recibe flecha de P₁ (y también de P₃), así que Vₘ(∃yRyb)=1.
3. El bicondicional vale 0↔1=0. Por la cláusula de ∀, esa instancia basta para que la fórmula completa valga 0.

**Resultado: falsa.**

### b) Dos variables, un mismo testigo

**Enunciado:** Evalúe y justifique mediante las cláusulas de la función valuación (por sustitución). En el modelo siguiente se nombran 1 y 2 mediante a₁ y a₂.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(a_1)&=1 \\
I(a_2)&=2 \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

$$
\exists x\,\exists y\,(Px\land Py)
$$

1. Elegí x=1 e y=1. Cada variable puede recibir el mismo objeto: la fórmula no pide que sean distintos.

2. Como 1 pertenece a I(P), las dos instancias de P son verdaderas. Por ∧, su conjunción es verdadera.

3. Aplicá dos veces la cláusula de ∃: primero existe un y que sirve y después un x. Resultado: verdadera.

### c) Modelo: menor que e impar

Se evalúan las fórmulas por cláusulas en este modelo:
$$
\begin{aligned}
D&=\lbrace 3, 4, 5, 6\rbrace \\
I(a)&=3 \\
I(b)&=4 \\
I(c)&=5 \\
I(d)&=6 \\
I(P)&=\lbrace 3, 5\rbrace \\
I(R)&=\lbrace \langle 3,4\rangle, \langle 3,5\rangle, \langle 3,6\rangle, \\
&\quad \langle 4,5\rangle, \langle 4,6\rangle, \langle 5,6\rangle\rbrace
\end{aligned}
$$

#### (1) Evaluación con orden numérico

**Enunciado:** Evalúe en el modelo numérico anterior y justifique por cláusulas.

$$
\exists x\,(Px\land \forall y\,(\neg Py\to Ryx))
$$

1. La conjunción exige que x sea impar. Los únicos candidatos del dominio son 3 y 5.

2. Para x=3, el par 4 hace falso ¬Py→Ryx, porque 4 no es impar y no es menor que 3. Para x=5, el par 6 produce el mismo fallo.

3. Ningún candidato cumple la matriz universal; los pares tampoco cumplen Px. Por ∃, el resultado es falso.

#### (2) Evaluación con orden numérico

**Enunciado:** Evalúe en el modelo numérico anterior y justifique por cláusulas.

$$
\neg \forall x\,\exists y\,Ryx
$$

1. El universal interior dice que todo número del dominio tiene algún número menor dentro de él.

2. Para x=3, no sirve ningún y de {3,4,5,6}; por ∃, la instancia es falsa.

3. Ese fallo hace falso el universal. Su negación es verdadera.

### d) Modelo: divisibilidad (opcional)

El dominio son los naturales, incluido 0. P significa “impar” y R significa “es divisor de”. Cada aᵢ nombra i.

$$
\begin{aligned}
D&=\mathbb N=\lbrace0,1,2,\ldots\rbrace\\
I(a_i)&=i\\
I(P)&=\lbrace n\in\mathbb N:n\text{ es impar}\rbrace\\
I(R)&=\lbrace\langle d,n\rangle:d\ne0\text{ y }d\text{ divide a }n\rbrace
\end{aligned}
$$

Se usa la convención del ejercicio: la división tiene divisor no nulo. Así, 0 no divide a ningún número. Si se define divisibilidad mediante n=d·k permitiendo d=0, el inciso 6 cambia porque 0 divide a 0 con esa definición.

#### (1) Divisibilidad: inciso 1

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,Ra_{1}x
$$

1. 1 divide a cualquier natural n, incluido 0.

2. Para cada x del dominio, Ra₁x es verdadera. Por la cláusula de ∀, la fórmula es verdadera.

#### (2) Divisibilidad: inciso 2

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\exists x\,Rxa_{0}
$$

1. Elegí x=1: 0 dividido por 1 tiene resto 0.

2. El par ⟨1,0⟩ pertenece a I(R); hay un testigo y la existencia es verdadera.

#### (3) Divisibilidad: inciso 3

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,\exists y\,Ryx
$$

1. Fijá cualquier natural x. Elegí y=1, que divide a x.

2. La existencia interior es verdadera para cada x. Por ∀, el resultado es verdadero.

#### (4) Divisibilidad: inciso 4

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,(Px\to Rxx)
$$

1. Si x es impar, x no es 0 y se divide a sí mismo con resto 0.

2. Si x no es impar, el antecedente del condicional es falso. En ambos casos la instancia es verdadera; el universal es verdadero.

#### (5) Divisibilidad: inciso 5

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,(\neg Px\to Ra_{2}x)
$$

1. Si x no es impar, es par, incluido 0. Todo par es divisible por 2.

2. Si x es impar, el antecedente es falso. Todas las instancias son verdaderas; el universal es verdadero.

#### (6) Divisibilidad: inciso 6

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,\neg Ra_{0}x
$$

1. La convención del modelo excluye 0 como divisor. Por eso Ra₀x es falsa para cada x.

2. Cada negación es verdadera y el universal es verdadero. Con la definición alternativa n=0·k, x=0 lo haría falso.

#### (7) Divisibilidad: inciso 7

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,(Px\to \neg Ra_{2}x)
$$

1. Un impar no es divisible por 2: cuando Px es verdadera, Ra₂x es falsa.

2. Para un par, el antecedente Px es falso. Cada condicional es verdadero; el universal es verdadero.

#### (8) Divisibilidad: inciso 8

**Enunciado:** Evalúe y justifique por cláusulas en el modelo de divisibilidad anterior.

$$
\forall x\,\forall y\,\forall z\,((Rxy\land Ryz)\to Rxz)
$$

1. Suponé que x divide a y e y divide a z. Hay naturales k,l con y=x·k y z=y·l.

2. Entonces z=x·(k·l), y x es no nulo por la primera divisibilidad. Por eso x divide a z.

3. Si falla alguna divisibilidad del antecedente, el condicional es verdadero igualmente. Se cumple para toda terna; resultado verdadero.

### e) Modelo: primos y mayor que (opcional)

Se usa el siguiente modelo:

$$
\begin{aligned}
D&=\mathbb N\\
I(a_i)&=i\\
I(P)&=\lbrace n:n\text{ es primo}\rbrace\\
I(R)&=\lbrace\langle n,m\rangle:n>m\rbrace
\end{aligned}
$$

#### (1) Primos y orden: inciso 1

**Enunciado:** Evalúe por cláusulas en el modelo de primos anterior.

$$
\exists x\,(Px\land Rxa_{7})
$$

1. Probá x=11, que pertenece al dominio y es primo.

2. 11>7, así que ambas partes de la conjunción son verdaderas. Por ∃, resultado verdadero.

#### (2) Primos y orden: inciso 2

**Enunciado:** Evalúe por cláusulas en el modelo de primos anterior.

$$
\forall x\,\exists y\,Ryx
$$

1. Fijá un natural cualquiera n y elegí y=n+1.

2. n+1 pertenece al dominio y es mayor que n. La existencia funciona para cada x, por lo que el universal es verdadero.

#### (3) Primos y orden: inciso 3

**Enunciado:** Evalúe por cláusulas en el modelo de primos anterior.

$$
\exists x\,\forall y\,Rxy
$$

1. Un testigo x tendría que ser mayor que cada y del dominio.

2. Para cualquier candidato, elegí y=x. Nadie es mayor que sí mismo, de modo que su universal falla.

3. Todos los candidatos fallan: la existencia es falsa.

#### (4) Primos y orden: inciso 4

**Enunciado:** Evalúe por cláusulas en el modelo de primos anterior.

$$
\forall x\,\exists y\,(Ryx\land Py\land Pa_{4})
$$

1. Pa₄ es falsa porque 4 no es primo.

2. Toda conjunción que incluye esa parte es falsa, cualquiera sea y. Por tanto, cada existencia interior es falsa.

3. El dominio no es vacío: hay casos que fallan y el universal es falso.

<span data-extra="V56" data-group="m2" data-number="1"></span>

### extra-1) Un universal restringido verdadero

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique mediante las cláusulas de la valuación.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(P)&=\lbrace 1, 3\rbrace \\
I(Q)&=\lbrace 2\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 3,2\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,(Px\to \exists y\,(Qy\land Rxy))
$$

1. Los únicos objetos con P son 1 y 3. Para ambos, y=2 tiene Q y recibe una flecha desde ellos.

2. Para x=2, Px es F y su condicional es V, aunque no tenga salidas.

3. Todas las instancias son V; el universal es V.

**Resultado: verdadera.**

<span data-extra="V57" data-group="m2" data-number="2"></span>

### extra-2) Ningún testigo satisface toda la conjunción

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique mediante las cláusulas de la valuación.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 2,1\rangle, \langle 2,2\rangle\rbrace
\end{aligned}
$$

$$
\exists x\,(Px\land \forall y\,Rxy)
$$

1. x=1 tiene P, pero su fila está vacía; no cumple ∀yRxy.

2. x=2 se relaciona con todos, pero no tiene P.

3. Cada candidato falla en alguna parte de la conjunción. No se pueden combinar propiedades de distintos objetos: la existencia es F.

**Resultado: falsa.**

<span data-extra="V74" data-group="m2" data-number="3"></span>

### extra-3) Funciones dentro de una evaluación

**Enunciado:** En D={1,2}, a nombra 1, P se interpreta como {1}, y f intercambia los objetos: f(1)=2, f(2)=1. Evalúe Pf(a) y ∀xPf(f(x)).


$$
\begin{aligned}
D&=\lbrace1,2\rbrace\\
I(a)&=1 & I(P)&=\lbrace1\rbrace\\
I(f)(1)&=2 & I(f)(2)&=1
\end{aligned}
$$

1. Evaluá el término de adentro hacia afuera: a denota 1 y f(a) denota 2. Como 2 no pertenece a P, Pf(a) es F.

2. Aplicar f dos veces devuelve el objeto inicial: f(f(1))=1 y f(f(2))=2.

3. Para x=2, Pf(f(x)) es F. Esa instancia refuta la universal, que también es F.


## Verdad en un modelo · Ejercicio 3 · Página 24

**Consigna:** Para cada una de las siguientes fórmulas, dé un modelo en el cual sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es alguna de ellas una verdad lógica o una falsedad lógica? Justifique.

<span data-original="M3a"></span>

### a) Clasificar: Pa∧¬Qa

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
Pa\land \neg Qa
$$

1. Para hacer verdadera una conjunción, hacé verdaderas ambas partes: a debe tener P y no tener Q.

2. En el modelo verdadero, Pa y ¬Qa valen V. En el falso, Pa vale F, así que falla la conjunción.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\emptyset
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(P)&=\emptyset \\
I(Q)&=\emptyset
\end{aligned}
$$

<span data-original="M3b"></span>

### b) Clasificar: Pa∧Pb

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
Pa\land Pb
$$

1. Hacé P a los objetos nombrados. a y b pueden nombrar el mismo objeto; no hay una desigualdad que lo impida.

2. En el primer modelo ambos átomos son V. En el segundo son F y la conjunción es F.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(b)&=1 \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(b)&=1 \\
I(P)&=\emptyset
\end{aligned}
$$

<span data-original="M3c"></span>

### c) Clasificar: ∃xPx→∀xPx

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\exists x\,Px\to \forall x\,Px
$$

1. Para hacer falso el condicional necesitás algún P, pero no todos P. Por eso usás dos objetos, uno dentro y otro fuera de I(P).

2. En el modelo verdadero no hay P: el antecedente es F y el condicional V. En el falso, 1 prueba la existencia y 2 refuta el universal.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\emptyset
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

<span data-original="M3d"></span>

### d) Clasificar: ∃x(Px∧¬Px)→¬∃xPx

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\exists x\,(Px\land \neg Px)\to \neg \exists x\,Px
$$

1. Ningún objeto puede cumplir simultáneamente P y ¬P. La existencia del antecedente es falsa en todo modelo.

2. Un condicional con antecedente falso es verdadero, sea cual sea su consecuente. No existe modelo falso.

**Clasificación: Válida.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

<span data-original="M3e"></span>

### e) Clasificar: ∀x(Px→¬Px)

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\forall x\,(Px\to \neg Px)
$$

1. La fórmula exige que ningún objeto tenga P: si alguno lo tuviera, su condicional tendría antecedente V y consecuente F.

2. Con I(P) vacío todas las instancias son V por antecedente F. Con 1 en I(P), la instancia de 1 falla.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\emptyset
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

<span data-original="M3f"></span>

### f) Clasificar: ∃zRaz

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\exists z\,Raz
$$

1. Buscá un par cuyo primer componente sea el objeto nombrado por a.

2. En el modelo verdadero, z=1 sirve. En el falso no hay pares: ningún z sirve.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(R)&=\lbrace \langle 1,1\rangle\rbrace
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(R)&=\emptyset
\end{aligned}
$$

<span data-original="M3g"></span>

### g) Clasificar: ∀x∀y(Rxy↔Ryx)

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\forall x\,\forall y\,(Rxy\leftrightarrow Ryx)
$$

1. La fórmula exige que cada flecha tenga la flecha inversa: simetría.

2. La relación vacía cumple la exigencia porque ambos átomos son F para cada par. En el segundo modelo R1,2 es V y R2,1 es F, por lo que falla el bicondicional.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\emptyset
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle\rbrace
\end{aligned}
$$

<span data-original="M3h"></span>

### h) Clasificar: ∀xPx→∃xPx

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\forall x\,Px\to \exists x\,Px
$$

1. Si el antecedente es falso, el condicional ya es verdadero.

2. Si es verdadero, todos los objetos tienen P. Como el dominio no es vacío, elegí uno: sirve como testigo de ∃xPx.

3. No existe modelo falso con dominio no vacío.

**Clasificación: Válida.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

<span data-original="M3i"></span>

### i) Clasificar: ∀x(Px∨Qx)→∀yMy

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\forall x\,(Px\lor Qx)\to \forall y\,My
$$

1. Para falsear el condicional, cubrí el dominio con P o Q, pero dejá algún objeto fuera de M.

2. En ambos modelos el antecedente es V porque 1 tiene P. En el primero M cubre el dominio; en el segundo no, y el consecuente es F.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\emptyset \\
I(M)&=\lbrace 1\rbrace
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\emptyset \\
I(M)&=\emptyset
\end{aligned}
$$

<span data-original="M3j"></span>

### j) Clasificar: ∃xPx∧∀y¬Py

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\exists x\,Px\land \forall y\,\neg Py
$$

1. Si la existencia fuera verdadera habría un objeto d con P.

2. La universal obligaría a que ese mismo d no tenga P. Es una contradicción: no hay modelo verdadero.

3. En el modelo falso presentado no hay P y la existencia falla. Cualquier otro modelo también hace falsa la conjunción.

**Clasificación: Insatisfacible.**

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\emptyset
\end{aligned}
$$

<span data-original="M3k"></span>

### k) Clasificar: ∃x∀yRxy→∀y∃xRxy

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\exists x\,\forall y\,Rxy\to \forall y\,\exists x\,Rxy
$$

1. Si el antecedente es verdadero, hay un objeto d relacionado con todos los y.

2. Para cualquier y, elegí ese mismo d como x: la existencia interior queda satisfecha. Así se cumple el consecuente.

3. Si el antecedente era falso, el condicional es V igualmente. No existe modelo falso.

**Clasificación: Válida.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle\rbrace
\end{aligned}
$$

<span data-original="M3l"></span>

### l) Clasificar: ∀y∃xRxy→∃x∀yRxy

**Enunciado:** Dé un modelo en el cual la fórmula sea verdadera y otro en el cual sea falsa, de ser posible. ¿Es una verdad lógica o una falsedad lógica? Justifique.

$$
\forall y\,\exists x\,Rxy\to \exists x\,\forall y\,Rxy
$$

1. El antecedente permite elegir un x distinto para cada y; el consecuente exige un único x que sirva para todos.

2. Con un objeto y su lazo, ambas partes son V. Con dos lazos separados, cada y recibe una flecha, pero ninguna fila está completa.

3. Para x=1 falla y=2; para x=2 falla y=1. En el segundo modelo el antecedente es V y el consecuente F.

**Clasificación: Contingente.**

**Modelo verdadero**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle\rbrace
\end{aligned}
$$

**Modelo falso**
$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 2,2\rangle\rbrace
\end{aligned}
$$

<span data-extra="V66" data-group="m3" data-number="1"></span>

### extra-1) Un condicional entre universales

**Enunciado:** Clasifique ∀xPx→∀xQx como válida, contingente o insatisfacible. Dé los modelos necesarios.

1. Para falsearlo necesitás que todos tengan P y que alguien no tenga Q. Un objeto alcanza.

2. Para hacerlo verdadero podés hacer falso el antecedente: basta dejar P vacío.

3. Los dos modelos siguientes dan resultados diferentes; la fórmula es contingente.

**Modelo verdadero**

$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\emptyset \\
I(Q)&=\emptyset
\end{aligned}
$$

**Modelo falso**

$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\emptyset
\end{aligned}
$$

<span data-extra="V67" data-group="m3" data-number="2"></span>

### extra-2) Debilitar la propiedad de una existencia

**Enunciado:** Clasifique ∃xPx→∃x(Px∨Qx) y justifique sin limitarse a un ejemplo.

1. Sea M cualquier modelo. Si no hay P, el antecedente es F y el condicional V.

2. Si hay P, elegí un testigo d. Como Pd es V, Pd∨Qd es V aunque no sepamos Qd.

3. El mismo d prueba la existencia del consecuente. En todos los casos el condicional es V: es válida.

<span data-extra="V68" data-group="m3" data-number="3"></span>

### extra-3) Una condición universal y su excepción

**Enunciado:** Clasifique ∀x(Px→Qx)∧∃x(Px∧¬Qx).

1. Si la fórmula fuera V, su existencia daría un objeto d con Pd V y Qd F.

2. Su universal exigiría Pd→Qd V para ese mismo d. Pero ese condicional tiene antecedente V y consecuente F.

3. Las dos partes no pueden ser verdaderas a la vez: la fórmula es insatisfacible. En cualquier modelo falla al menos una.

<span data-extra="N-M3-1" data-group="m3" data-number="4"></span>

### extra-4) Existencia con propiedad reflexiva

**Enunciado:** Dé modelos verdadero y falso si existen; clasifique y justifique.

$$
\exists x\,(Px\land Rxx)
$$

1. Para hacerla verdadera necesitás un objeto con P y un lazo en ese mismo objeto.

2. Para hacerla falsa podés conservar P y quitar todos los pares de R. Así ningún candidato cumple Rxx.

3. Los modelos siguientes prueban que es contingente.

**Modelo verdadero**

$$
\begin{aligned}D&=\lbrace1\rbrace\\I(P)&=\lbrace1\rbrace\\I(R)&=\lbrace\langle1,1\rangle\rbrace\end{aligned}
$$

**Modelo falso**

$$
\begin{aligned}D&=\lbrace1\rbrace\\I(P)&=\lbrace1\rbrace\\I(R)&=\emptyset\end{aligned}
$$

<span data-extra="N-M3-2" data-group="m3" data-number="5"></span>

### extra-5) Una disyunción siempre satisfecha

**Enunciado:** Dé modelos verdadero y falso si existen; clasifique y justifique.

$$
\forall x\,(Px\lor \neg Px)
$$

1. Para cualquier objeto, Px es V o F. En el primer caso cumple el primer disyunto; en el segundo, ¬Px es V.

2. Por eso todas las instancias son V: la fórmula es válida. No existe modelo falso.

3. Un modelo verdadero concreto es D={1}, I(P)=∅; la instancia es F∨V.

<span data-extra="N-M3-3" data-group="m3" data-number="6"></span>

### extra-6) Negar y afirmar la misma existencia

**Enunciado:** Dé modelos verdadero y falso si existen; clasifique y justifique.

$$
\exists x\,Px\land \neg \exists x\,Px
$$

1. La primera parte exige que la existencia sea V; la segunda, que esa misma existencia sea F.

2. No pueden cumplirse a la vez en ningún modelo: la fórmula es insatisfacible.

3. Como ejemplo falso, D={1}, I(P)=∅: la primera parte es F, por lo que falla la conjunción. No existe modelo verdadero.


## Verdad en un modelo · Ejercicio 4 · Página 24–25

**Consigna:** Para cada grupo de oraciones dado a continuación halle un modelo en el cual todas ellas sean verdaderas y otro en el cual al menos una sea falsa, de ser posible. Clasifique los grupos de oraciones en satisfacibles e insatisfacibles.

<span data-original="M4a"></span>

### a) Satisfacibilidad conjunta

**Enunciado:** Halle un modelo en el cual todas las oraciones sean verdaderas y otro en el cual al menos una sea falsa, de ser posible. Clasifique el conjunto en satisfacible o insatisfacible.

**Oración 1**
$$
\neg (Rab\to Rba)
$$

**Oración 2**
$$
\exists x\,\exists y\,(Rxy\to Ryx)
$$

**Oración 3**
$$
\forall x\,(Px\to Rxa)\land \forall x\,(\neg Px\to Rxa)
$$

**Oración 4**
$$
\forall x\,\exists y\,Rxy
$$

1. La primera fórmula obliga a Rab verdadero y Rba falso: es la única forma de falsear el condicional interior.

2. La tercera obliga a Rxa para todo x: si x tiene P se aplica su primera mitad; si no lo tiene, la segunda.

3. En particular, para x=b exige Rba, en contradicción con la primera fórmula. No hay modelo común: conjunto insatisfacible.

4. Para un modelo donde alguna sea falsa, elegí el que se muestra abajo: Rab y Rba son F, así que Rab→Rba es V y su negación es F.

**Modelo donde falla al menos una**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(b)&=1 \\
I(P)&=\emptyset \\
I(R)&=\emptyset
\end{aligned}
$$

<span data-original="M4b"></span>

### b) Satisfacibilidad conjunta

**Enunciado:** Halle un modelo en el cual todas las oraciones sean verdaderas y otro en el cual al menos una sea falsa, de ser posible. Clasifique el conjunto en satisfacible o insatisfacible.

**Oración 1**
$$
\exists x\,Px
$$

**Oración 2**
$$
\neg \forall x\,\exists y\,Rxy
$$

**Oración 3**
$$
\exists x\,\forall y\,Ryx\to Pa
$$

1. La primera pide un P: elegí 1. La segunda pide una fila sin salidas: dejá la fila de 2 vacía.

2. La relación {(1,2)} cumple ambas decisiones. Además Pa es V si a nombra 1; por eso la tercera fórmula es V, sin importar su antecedente.

3. Las tres premisas son verdaderas en el primer modelo: el conjunto es satisfacible.

4. Para hacer fallar alguna, usá el segundo modelo: I(P) vacío vuelve falsa ∃xPx.

**Modelo común**
$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(a)&=1 \\
I(P)&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle\rbrace
\end{aligned}
$$

**Modelo donde falla al menos una**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(P)&=\emptyset \\
I(R)&=\emptyset
\end{aligned}
$$

<span data-original="M4c"></span>

### c) Satisfacibilidad conjunta

**Enunciado:** Halle un modelo en el cual todas las oraciones sean verdaderas y otro en el cual al menos una sea falsa, de ser posible. Clasifique el conjunto en satisfacible o insatisfacible.

**Oración 1**
$$
Pa\land Pb\land Pc\land \neg \forall x\,Px
$$

**Oración 2**
$$
(Rab\lor Rac)\to \exists x\,(Px\land Rax)
$$

**Oración 3**
$$
\forall x\,(Px\leftrightarrow Px)\to \forall y\,\exists z\,Ryz
$$

**Oración 4**
$$
\neg Raa\land \forall x\,(\neg Px\to \neg Rax)
$$

1. Hacé P a los nombres a,b,c, pero dejá un cuarto objeto sin P: así la primera fórmula es V.

2. La tercera exige una salida desde cada objeto, porque Px↔Px siempre es V. Elegí las flechas (1,2),(2,2),(3,3),(4,4).

3. La segunda es V: Rab es V y x=2 cumple Px∧Rax. La cuarta es V: no hay (1,1), y el único no-P es 4, hacia el cual 1 no tiene flecha.

4. Todas son V: conjunto satisfacible. En el segundo modelo todos son P; la primera falla porque ¬∀xPx es F.

**Modelo común**
$$
\begin{aligned}
D&=\lbrace 1, 2, 3, 4\rbrace \\
I(a)&=1 \\
I(b)&=2 \\
I(c)&=3 \\
I(P)&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,2\rangle, \langle 3,3\rangle, \langle 4,4\rangle\rbrace
\end{aligned}
$$

**Modelo donde falla al menos una**
$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(a)&=1 \\
I(b)&=1 \\
I(c)&=1 \\
I(P)&=\lbrace 1\rbrace \\
I(R)&=\emptyset
\end{aligned}
$$

<span data-extra="V69" data-group="m4" data-number="1"></span>

### extra-1) Satisfacer una inclusión y una excepción

**Enunciado:** Construya un modelo de las tres oraciones: ∃xPx; ∀x(Px→Qx); ∃x¬Qx. Explique por qué un solo objeto no alcanza.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\lbrace 1\rbrace
\end{aligned}
$$
1. 1 pertenece a P, así que satisface la primera existencia.

2. Todo P pertenece a Q: 1 tiene ambas propiedades y para 2 el antecedente P es F. La universal es V.

3. 2 no tiene Q y satisface la última existencia.

4. Con un único objeto, la primera y segunda oraciones le exigirían Q y la tercera ¬Q. Necesitás al menos dos objetos.

<span data-extra="V70" data-group="m4" data-number="2"></span>

### extra-2) Reflexividad sin simetría

**Enunciado:** Construya un modelo de ∀xRxx y ∃x∃y(Rxy∧¬Ryx).

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 2,2\rangle\rbrace
\end{aligned}
$$
1. Incluí los dos lazos: así cada objeto se relaciona consigo mismo y la universal es V.

2. Agregá (1,2), pero no (2,1). Para x=1,y=2, Rxy es V y Ryx es F.

3. Ese par satisface la existencia. La reflexividad no exige simetría; ambas condiciones de la consigna son compatibles.

<span data-extra="V71" data-group="m4" data-number="3"></span>

### extra-3) Un conjunto incompatible por dos pasos

**Enunciado:** Decida si {∀x(Px→Qx), ∀x(Qx→Rx), ∃x(Px∧¬Rx)} es satisfacible.

1. La existencia obligaría a tener un objeto d con P y sin R.

2. La primera universal le daría Q; la segunda, R.

3. El mismo objeto tendría R y ¬R. No puede existir un modelo común: el conjunto es insatisfacible.

<span data-extra="N-M4-1" data-group="m4" data-number="4"></span>

### extra-4) Obligar una relación de ida y vuelta

**Enunciado:** Halle un modelo común y otro donde al menos una oración sea falsa, si es posible. Clasifique el conjunto.

$$
\forall x\,\exists y\,Rxy, \forall x\,\forall y\,(Rxy\to Ryx), \forall x\,\neg Rxx
$$

1. La primera pide una salida por objeto; la segunda exige invertir cada flecha; la tercera prohíbe lazos.

2. Con dos objetos, poné (1,2) y (2,1). Cada uno tiene salida, cada flecha tiene inversa y no hay lazos: el conjunto es satisfacible.

3. Con D={1} y R vacío, la primera fórmula es falsa. Ése es el modelo donde falla al menos una.

**Modelo común**

$$
\begin{aligned}D&=\lbrace1,2\rbrace\\I(R)&=\lbrace\langle1,2\rangle,\langle2,1\rangle\rbrace\end{aligned}
$$

<span data-extra="N-M4-2" data-group="m4" data-number="5"></span>

### extra-5) Todo pertenece a P o Q, pero nadie pertenece a ellos

**Enunciado:** Halle un modelo común y otro donde al menos una oración sea falsa, si es posible. Clasifique el conjunto.

$$
\forall x\,(Px\lor Qx), \forall x\,\neg Px, \forall x\,\neg Qx
$$

1. Elegí un objeto d del dominio no vacío. Las dos últimas fórmulas exigen Pd F y Qd F.

2. La primera exige Pd∨Qd V, imposible si ambos disyuntos son F. El conjunto es insatisfacible.

3. D={1}, I(P)=I(Q)=∅ hace verdadera cada negación universal y falsa la primera fórmula: sirve para el modelo donde alguna falla.


## Verdad en un modelo · Ejercicio 5 · Página 25 · Opcional

**Consigna:** Considere las siguientes fórmulas, verdaderas en el modelo inicial, e indique si alguna puede volverse falsa en un modelo que lo extienda.

Modelo inicial:
$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(a)&=1 \\
I(b)&=2 \\
I(P)&=\lbrace 1\rbrace
\end{aligned}
$$

Una extensión admite D⊆D′ e I(P)⊆I′(P). Puede incorporar objetos a P, incluso objetos que antes no estaban en P.

<span data-original="M5a"></span>

### a) Una existencia conserva su testigo

**Enunciado:** Considere la fórmula, verdadera en el modelo inicial, e indique si puede volverse falsa en un modelo que lo extienda.

$$
\exists x\,Px
$$

1. El objeto 1 ya pertenece a I(P).

2. Como I(P)⊆I′(P), 1 sigue perteneciendo a la extensión de P y permanece en el dominio.

3. No puede volverse falsa: 1 sigue siendo testigo de la existencia.

<span data-original="M5b"></span>

### b) Una excepción puede desaparecer

**Enunciado:** Considere la fórmula, verdadera en el modelo inicial, e indique si puede volverse falsa en un modelo que lo extienda.

$$
\neg \forall x\,Px
$$

1. Al principio 2 no tiene P, lo que hace verdadera la negación universal.

2. Elegí D′={1,2} e I′(P)={1,2}, conservando I′(a)=1 e I′(b)=2. Se cumplen ambas inclusiones.

3. Ahora todos tienen P: ∀xPx es V y su negación F. Sí puede volverse falsa.

<span data-extra="N-M5-1" data-group="m5" data-number="1"></span>

### extra-1) Agregar un objeto que rompe un universal

**Enunciado:** Parta de D={1}, I(P)={1}. ¿Puede ∀xPx volverse falsa en una extensión con D⊆D′ e I(P)⊆I′(P)?

1. Sí. Agregá 2 al dominio y no lo agregues a P. Las inclusiones pedidas se conservan.

2. El objeto 2 hace falsa Px en el modelo ampliado y refuta el universal.

3. Un testigo de existencia antiguo se conserva al ampliar P; un universal puede fallar por un objeto nuevo.

**Extensión**

$$
\begin{aligned}D'&=\lbrace1,2\rbrace\\I'(P)&=\lbrace1\rbrace\end{aligned}
$$

<span data-extra="N-M5-2" data-group="m5" data-number="2"></span>

### extra-2) Agregar una propiedad que elimina una negación

**Enunciado:** Parta de D={1}, I(P)=∅. ¿Puede ¬∃xPx volverse falsa en una extensión con D⊆D′ e I(P)⊆I′(P)?

1. Al inicio no hay P y la negación existencial es verdadera.

2. Elegí D′={1} e I′(P)={1}; no hace falta ampliar estrictamente el dominio. La extensión de P sí se amplía y conserva la inclusión.

3. Ahora 1 prueba ∃xPx, por lo que su negación es falsa.


## Verdad en un modelo · Ejercicio 6 · Página 25 · Opcional

**Consigna:** Determine el valor de verdad utilizando el enfoque sustitucional y luego el asignacional.

<span data-original="M6"></span>

### Modelo y fórmula) Un objeto sin nombre y dos enfoques semánticos

**Enunciado:** Considere el siguiente modelo y determine si la fórmula es verdadera o falsa utilizando el enfoque sustitucional y luego el asignacional.

$$
\begin{aligned}
D&=\lbrace\text{Frege, Russell, Tarski, Gödel, Quine}\rbrace\\
I(a_1)&=\text{Frege} & I(a_2)&=\text{Russell}\\
I(a_3)&=\text{Tarski} & I(a_4)&=\text{Gödel}\\
I(P)&=\lbrace\text{Frege, Russell, Tarski, Gödel}\rbrace
\end{aligned}
$$

$$
\forall x\,Px\leftrightarrow(Pa_1\land Pa_2\land Pa_3\land Pa_4)
$$

1. Los cuatro átomos del lado derecho son verdaderos: cada nombre indicado designa un miembro de I(P). Su conjunción es V.
2. Si la lectura sustitucional recorre sólo los cuatro nombres indicados, todas las instancias nombradas de Px son V. Bajo esa lectura, el universal es V y el bicondicional V.
3. En el enfoque asignacional, x recorre todo el dominio. La asignación x=Quine hace falsa Px. El universal es F y el bicondicional, con lados F y V, es F.
4. La diferencia aparece porque los nombres indicados no cubren el dominio. Si se agrega un nombre para Quine, la sustitución también detecta el fallo. Si el lenguaje posee más constantes, sus interpretaciones deben fijarse antes de evaluar todas las sustituciones; no se pueden adivinar a partir de las cuatro indicadas.

<span data-extra="N-M6-1" data-group="m6" data-number="1"></span>

### extra-1) Una constante deja fuera un objeto

**Enunciado:** En D={1,2}, I(a)=1 e I(P)={1}, evalúe ∀xPx↔Pa por asignación y por sustitución restringida al único nombre a.

1. Por asignación, x=2 hace falsa Px. El universal es F, mientras Pa es V. El bicondicional es F.

2. Si se prueban sólo sustituciones con a, la única instancia es Pa, verdadera. Esa lectura restringida considera verdadero el universal y da V al bicondicional.

3. La discrepancia se debe al objeto 2 sin nombre. No autoriza a omitirlo en la semántica asignacional.

<span data-extra="N-M6-2" data-group="m6" data-number="2"></span>

### extra-2) Agregar el nombre que faltaba

**Enunciado:** En D={1,2}, I(a)=1, I(b)=2 e I(P)={1}, evalúe ∀xPx↔(Pa∧Pb) por sustitución y por asignación.

1. Pa es V y Pb es F; por ∧, el lado derecho es F.

2. El universal es F tanto por la instancia Pb como por la asignación x=2. Ambos enfoques detectan ahora el mismo contraejemplo.

3. El bicondicional tiene lados F y F: es V. Los nombres a y b cubren todo el dominio.
