# Modelos del PDF: 33 evaluaciones resueltas

## Cómo evaluar las fórmulas

1. Copiá D y las interpretaciones. Poné **primer argumento en filas y segundo en columnas**. Un 1 indica que el par está en R; un 0, que no está.
2. Mirá el signo principal de la fórmula. Si es ¬, evaluá el interior y después invertí. Si es →, buscá antecedente V y consecuente F. Si es ↔, compará ambos valores.
3. Para ∃ elegí un candidato y probá toda su matriz; si falla, probá el siguiente. Para ∀ revisá todos, salvo que encuentres antes un contraejemplo.
4. Con cuantificadores anidados, **respetá el orden**. Un testigo elegido dentro de ∀ puede cambiar con el objeto exterior; el elegido fuera queda fijo.
5. Justificá el resultado: objeto o pareja que sirve, objeto o fila que falla, y la cláusula que decide. 

## Modelo: Sócrates, Platón y Aristóteles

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

### Todos se relacionan con Aristóteles

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-1">Página 22 · Ejercicio 1a(1)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,Rxa
$$

1. a nombra a Aristóteles. Como x ocupa el primer lugar, revisá quiénes se relacionan con él: la columna A.
2. Están los tres pares (S,A), (P,A) y (A,A). Por lo tanto, Rxa es verdadera para cada objeto del dominio.
3. La cláusula de ∀ exige todos los casos, y los tres se cumplen: la fórmula es verdadera.

**Resultado: verdadera.**

### Aristóteles se relaciona con alguien

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-2">Página 22 · Ejercicio 1a(2)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,Rax
$$

1. a fija el origen en Aristóteles; x puede ser cualquier destino. Buscá una casilla 1 en la fila A.
2. Elegí x=Aristóteles: el lazo (A,A) pertenece a R, así que Rax es verdadera.
3. Un objeto que cumpla la fórmula interior basta para ∃. La fórmula es verdadera.

**Resultado: verdadera.**

### Negar que todos se relacionen con Platón

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-3">Página 22 · Ejercicio 1a(3)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\neg \forall x\,Rxp
$$

1. Evaluá primero ∀xRxp: afirma que todos se relacionan con Platón.
2. Elegí x=Aristóteles. El par (A,P) no está en R, así que una instancia del universal es falsa.
3. El universal es falso por ese contraejemplo. La negación exterior invierte el valor: la fórmula completa es verdadera.

**Resultado: verdadera.**

### Un mismo destino para todos

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-4">Página 22 · Ejercicio 1a(4)</span>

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

### Una relación sin su inversa

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-5">Página 22 · Ejercicio 1a(5)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,(Rxy \land  \neg Ryx)
$$

1. Buscá x,y tales que haya flecha de x a y, pero no de y a x. Las dos condiciones deben cumplirse para el mismo par.
2. Elegí x=Platón, y=Aristóteles. (P,A) está en R y (A,P) no está: Rxy y ¬Ryx son verdaderas.
3. La conjunción es verdadera y esa elección satisface ambos existenciales. La fórmula es verdadera.

**Resultado: verdadera.**

### Universal con condicional

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-6">Página 22 · Ejercicio 1a(6)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Rxa \to  \neg Rxs)
$$

1. Para cada x tenés que evaluar Rxa → ¬Rxs. Sólo fallaría si x se relacionara con Aristóteles y también con Sócrates.
2. La columna A contiene tres unos y la columna S tres ceros. Para S, P y A, Rxa es verdadera y Rxs falsa; por eso ¬Rxs es verdadera.
3. Cada condicional es V→V, que vale V. Como recorriste todo el dominio, el universal es verdadero.

**Resultado: verdadera.**

### Refutar una disyunción dentro de un universal

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1a-7">Página 22 · Ejercicio 1a(7)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Rxx \lor  Rxp)
$$

1. Para refutar el universal buscá un x que haga falsa la disyunción. Eso exige que fallen sus dos partes.
2. Elegí x=Platón. Rxx es Rpp y Rxp también es Rpp; no existe el lazo (P,P).
3. La disyunción es F∨F, por lo que esa instancia es falsa. Un solo objeto así hace falso el universal.

**Resultado: falsa.**

## Modelo: Números 1, 2 y 3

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

### Comparar dos valores con un bicondicional

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-1">Página 22 · Ejercicio 1b(1)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
Ra₂a₃ \leftrightarrow  Pa₂
$$

1. a₂ nombra 2 y a₃ nombra 3. (2,3) pertenece a R, por lo que Ra₂a₃ es verdadera.
2. 2 no pertenece a P={1,3}; por eso Pa₂ es falsa.
3. El bicondicional requiere valores iguales. V↔F vale F, así que la fórmula es falsa.

**Resultado: falsa.**

### Evaluar un condicional con negación y disyunción

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-2">Página 22 · Ejercicio 1b(2)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\neg Pa₂ \to  (Ra₁a₁ \lor  Ra₁a₂)
$$

1. Evaluá ¬Pa₂: 2 no es P, de modo que Pa₂ es falsa y su negación verdadera.
2. En el consecuente, (1,1) no está en R y (1,2) sí: la disyunción vale F∨V=V.
3. El condicional completo vale V→V=V. No hace falta que ambos disyuntos sean verdaderos.

**Resultado: verdadera.**

### Encontrar un destino sin flecha desde 1

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-3">Página 22 · Ejercicio 1b(3)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\neg Ra₁x
$$

1. El origen a₁ queda fijo en 1. La fórmula pide algún destino al que 1 no se relacione.
2. Elegí x=1. (1,1) no pertenece a R, por lo que Ra₁x es falsa y su negación verdadera.
3. Ese objeto basta para satisfacer ∃. La fórmula es verdadera.

**Resultado: verdadera.**

### Refutar que ningún objeto tenga lazo

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-4">Página 22 · Ejercicio 1b(4)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall z\,\neg Rzz
$$

1. La universal afirma que ningún objeto tiene lazo. Buscá un z que haga falsa ¬Rzz.
2. Elegí z=3: (3,3) pertenece a R, por lo que Rzz es verdadera y ¬Rzz falsa.
3. Una instancia falsa refuta ∀z. La fórmula es falsa.

**Resultado: falsa.**

### Encontrar un destino común

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-5">Página 22 · Ejercicio 1b(5)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\forall y\,Ryx
$$

1. ∃x elige un destino fijo; ∀y revisa todos los orígenes porque la relación es Ryx.
2. Elegí x=3: (1,3), (2,3) y (3,3) están en R. La universal interior es verdadera.
3. Existe un x que satisface esa universal; por eso la fórmula es verdadera.

**Resultado: verdadera.**

### Comprobar la transitividad

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-6">Página 22 · Ejercicio 1b(6)</span>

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

### Refutar un bicondicional dentro de un universal

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-7">Página 22 · Ejercicio 1b(7)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(\neg Px \leftrightarrow  Rxa₃)
$$

1. El universal exige que ¬Px y Rxa₃ tengan el mismo valor para cada x. Buscá un objeto donde difieran.
2. Elegí x=1. Como 1∈P, ¬Px es falsa. Como (1,3)∈R, Rxa₃ es verdadera.
3. F↔V es falso. Esta instancia basta para que el universal sea falso.

**Resultado: falsa.**

### Tres existenciales no exigen tres objetos distintos

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1b-8">Página 22 · Ejercicio 1b(8)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,\exists z\,(Px \land  Py \land  Pz)
$$

1. Se piden tres elecciones que cumplan P, pero no se exige que sean objetos distintos.
2. Elegí x=y=z=1. Como 1∈P, las tres fórmulas Px, Py y Pz son verdaderas.
3. Su conjunción es verdadera. Introducir las tres existencias conserva ese resultado: la fórmula es verdadera.

**Resultado: verdadera.**

## Modelo: Frege, Husserl, Russell y Wittgenstein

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

### Descartar todos los candidatos de una existencia

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-1">Página 23 · Ejercicio 1c(1)</span>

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

### Un objeto que no se relaciona con Wittgenstein

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-2">Página 23 · Ejercicio 1c(2)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,Rxt
$$

1. t nombra a Wittgenstein. La fórmula afirma que todos se relacionan con él.
2. Husserl no tiene flecha hacia Wittgenstein: (H,W) no pertenece a R.
3. La instancia con x=Husserl es falsa; por la cláusula de ∀, la fórmula es falsa.

**Resultado: falsa.**

### Exigir una relación sólo a los miembros de P

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-3">Página 23 · Ejercicio 1c(3)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \to  Rxt)
$$

1. Sólo hay que exigir la flecha hacia Wittgenstein a quienes cumplen P: Russell y Wittgenstein.
2. Ambos tienen esa flecha: (R,W) y (W,W) están en R, así que sus condicionales son V→V.
3. Frege y Husserl no son P: sus antecedentes son falsos y sus condicionales verdaderos. Todos los casos son verdaderos; el universal es verdadero.

**Resultado: verdadera.**

### Encontrar un objeto que no sea P ni Q

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-4">Página 23 · Ejercicio 1c(4)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \lor  Qx)
$$

1. Cada objeto debería pertenecer a P o a Q. Para refutarlo necesitás uno que no esté en ninguno.
2. Frege no pertenece a P={Russell,Wittgenstein} ni a Q={Husserl}.
3. Para x=Frege, Px∨Qx es F∨F=F. Por ese caso, el universal es falso.

**Resultado: falsa.**

### Encontrar un P con lazo

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-5">Página 23 · Ejercicio 1c(5)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(Px \land  Rxx)
$$

1. Buscá un mismo objeto que pertenezca a P y tenga lazo.
2. Wittgenstein pertenece a P y (W,W) está en R. Para x=Wittgenstein, Px y Rxx son verdaderas.
3. La conjunción es verdadera y un caso basta para ∃. La fórmula es verdadera.

**Resultado: verdadera.**

### Encontrar una flecha y una propiedad negada

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-6">Página 23 · Ejercicio 1c(6)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(Rxt \land  \neg Qx)
$$

1. La conjunción exige flecha hacia Wittgenstein y no pertenecer a Q.
2. Elegí Frege: (F,W) está en R y Frege no pertenece a Q. Rxt y ¬Qx son verdaderas.
3. La elección satisface toda la conjunción, de modo que la existencia es verdadera.

**Resultado: verdadera.**

### Cada P tiene alguna salida

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-7">Página 23 · Ejercicio 1c(7)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \to  \exists y\,Rxy)
$$

1. Para cada objeto con P necesitás al menos una salida; el destino puede variar con x.
2. Los miembros de P son Russell y Wittgenstein. Para ambos sirve y=Wittgenstein, por (R,W) y (W,W). Sus existencias interiores son verdaderas.
3. Frege y Husserl tienen antecedente Px falso, así que sus condicionales son verdaderos. Los cuatro casos cumplen el condicional: la fórmula es verdadera.

**Resultado: verdadera.**

### Ningún Q tiene salidas

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-1c-8">Página 23 · Ejercicio 1c(8)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Qx \to  \forall y\,\neg Rxy)
$$

1. Si un objeto es Q, no debe relacionarse con ningún y. El único Q es Husserl.
2. Toda la fila H es 0. Por cada y del dominio, Rhy es falsa y ¬Rhy verdadera; la universal interior es verdadera.
3. Para los otros objetos Qx es falsa y el condicional verdadero. Todos los casos cumplen la condición: el universal exterior es verdadero.

**Resultado: verdadera.**

## Modelo: Objetos P₁, P₂ y P₃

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

### Cada P recibe alguna flecha

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-1">Página 23 · Ejercicio 2a(1)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \to  \exists y\,Ryx)
$$

1. La fórmula exige que cada P reciba alguna flecha: Ryx tiene y como origen y x como destino. El único P es P₁.
2. Para x=P₁ elegí y=P₃. (P₃,P₁)∈R, así que Vₘ(Rca)=1 y Vₘ(∃yRya)=1. El condicional con x=P₁ vale 1.
3. Para P₂ y P₃, Px vale 0 y el condicional vale 1. Por la cláusula de ∀, todas las instancias valen 1 y la fórmula es verdadera.

**Resultado: verdadera.**

### Un objeto no-P sin salidas refuta el universal

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-2">Página 23 · Ejercicio 2a(2)</span>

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

### Encontrar un origen relacionado con todos

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-3">Página 23 · Ejercicio 2a(3)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\forall y\,Rxy
$$

1. Buscá un origen fijo x con flechas a todos los destinos: una fila completa.
2. La fila P₃ tiene tres unos: Vₘ(Rca)=Vₘ(Rcb)=Vₘ(Rcc)=1. Por ∀, Vₘ(∀yRcy)=1.
3. P₃ satisface la fórmula interior; por ∃, Vₘ(∃x∀yRxy)=1.

**Resultado: verdadera.**

### Un origen no-P relacionado con todos

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-4">Página 23 · Ejercicio 2a(4)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,(\neg Px \land  \forall y\,Rxy)
$$

1. La misma x tiene que no ser P y relacionarse con todos. Elegí P₃.
2. P₃∉I(P), por lo que Vₘ(¬Pc)=1. Su fila completa da Vₘ(∀yRcy)=1.
3. Por ∧, Vₘ(¬Pc ∧ ∀yRcy)=1. Por ∃, existe el objeto requerido y la fórmula vale 1.

**Resultado: verdadera.**

### Combinar tres existencias y cuatro condiciones

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-5">Página 23 · Ejercicio 2a(5)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,\exists z\,(Rxz \land  Rxy \land  Px \land  Ryy)
$$

1. Px obliga a elegir x=P₁, el único miembro de I(P). Ryy obliga a elegir un objeto con lazo: y=P₃.
2. Para Rxz podés elegir también z=P₃. Entonces Rxz y Rxy se apoyan en (P₁,P₃), Px en P₁∈I(P), y Ryy en (P₃,P₃).
3. Los cuatro conyuntos valen 1, por lo que su conjunción vale 1. Esas elecciones satisfacen sucesivamente los tres existenciales: la fórmula vale 1.

**Resultado: verdadera.**

### Una disyunción puede cumplirse de distintas maneras

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-6">Página 23 · Ejercicio 2a(6)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Px \lor  Rax)
$$

1. a nombra a P₁. Revisá para cada x si cumple P o recibe una flecha desde P₁.
2. Con x=P₁, Px vale 1 y basta para la disyunción. Con x=P₂ y x=P₃, Px vale 0 pero Rax vale 1 por las flechas desde P₁.
3. Cada disyunción vale 1. Por la cláusula de ∀, la fórmula vale 1.

**Resultado: verdadera.**

### Un objeto sin lazo ni propiedad P

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-7">Página 23 · Ejercicio 2a(7)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(Rxx \lor  Px)
$$

1. Para falsear ∀x(Rxx∨Px) necesitás un objeto sin lazo y que no sea P.
2. P₂ cumple ambas condiciones: (P₂,P₂)∉R y P₂∉I(P). Entonces Vₘ(Rbb)=Vₘ(Pb)=0.
3. La disyunción vale 0∨0=0. Por la cláusula de ∀, esa instancia falsa hace que la fórmula valga 0.

**Resultado: falsa.**

### Una misma elección para dos variables

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-8">Página 23 · Ejercicio 2a(8)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\exists x\,\exists y\,(Rxy \land  Ryx \land  \neg Px \land  \neg Py)
$$

1. Los objetos elegidos deben no ser P y estar relacionados en ambas direcciones. No se exige que x e y sean distintos.
2. Elegí x=y=P₃. Rxy y Ryx usan el mismo lazo (P₃,P₃), así que ambos valen 1; ¬Px y ¬Py también valen 1 porque P₃∉I(P).
3. La conjunción vale 1. Esa elección satisface los dos existenciales, de modo que la fórmula vale 1.

**Resultado: verdadera.**

### Refutar que estén todos los pares

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-9">Página 23 · Ejercicio 2a(9)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,\forall y\,Rxy
$$

1. Dos universales exigen que estén todos los pares, incluidos los lazos.
2. Elegí x=y=P₁. No existe el par (P₁,P₁), por lo que Vₘ(Raa)=0.
3. Para x=P₁ ya falla la universal sobre y. Por lo tanto, también falla la universal exterior: la fórmula vale 0.

**Resultado: falsa.**

### Comparar entradas y salidas de cada objeto

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia" id="modelo-2a-10">Página 23 · Ejercicio 2a(10)</span>

**Enunciado: evaluar esta fórmula en el modelo anterior.**

$$
\forall x\,(\exists y\,Rxy \leftrightarrow  \exists y\,Ryx)
$$

1. Para cada x, compará “tiene alguna salida” con “recibe alguna entrada”. Un valor diferente refuta el bicondicional y el universal.
2. Elegí P₂: su fila tiene sólo ceros, por lo que Vₘ(∃yRby)=0. Recibe flecha de P₁ (y también de P₃), así que Vₘ(∃yRyb)=1.
3. El bicondicional vale 0↔1=0. Por la cláusula de ∀, esa instancia basta para que la fórmula completa valga 0.

**Resultado: falsa.**


## Variantes para reconocer cambios en la consigna

### relación vacía y verdad por antecedente falso

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M01.</span>

Datos

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \emptyset  \\
I(R) &= \emptyset 
\end{aligned}
$$

Evaluar ∀x(Px → ∃yRxy) y ∀x∃yRxy.

1. Para cualquier x, Px es F. Por eso Px → ∃yRxy es V aunque no exista ninguna flecha.
2. Todas las instancias del primer universal son V: **primera fórmula V**.
3. Para x=1 no existe y con R1y, porque R es vacío: **segunda fórmula F**.
4. Control: una condición restringida puede ser vacuamente verdadera. Quitar el restrictor cambia la fórmula.

### cada uno tiene alguien, pero no uno común

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M02.</span>

**Enunciado:** Construir contramodelo de ∀x∃yRxy ⊨ ∃y∀xRxy.

1. Pedimos una flecha por fila, sin ninguna columna completa.
2. Elegí

   $$
   \begin{aligned}
   D &= \lbrace 1,2\rbrace  \\
   I(R) &= \lbrace (1,1),(2,2)\rbrace 
   \end{aligned}
   $$

   
3. Para x=1 sirve y=1; para x=2 sirve y=2. La premisa es V. Para y=1 falla x=2; para y=2 falla x=1. Conclusión F.
4. Control: un objeto no alcanza para separar esos patrones; dos sí. Es un **contramodelo de argumento**, no sólo una fórmula falsa.

### distribuir una disyunción universal

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M03.</span>

**Enunciado:** ¿Se sigue ∀xPx ∨ ∀xQx de ∀x(Px ∨ Qx)?

1. Para refutar, cada objeto debe tener alguna de las propiedades, pero no todos la misma.
2.

   $$
   \begin{aligned}
   D &= \lbrace 1,2\rbrace  \\
   I(P) &= \lbrace 1\rbrace  \\
   I(Q) &= \lbrace 2\rbrace 
   \end{aligned}
   $$

   
3. En 1 se cumple P; en 2 se cumple Q: ∀x(Px∨Qx) es V. ∀xPx es F por 2; ∀xQx es F por 1: la disyunción de universales es F.
4. La consecuencia es **inválida**. No confundas “cada uno tiene P o Q” con “todos tienen P, o todos tienen Q”.

### dos existenciales no comparten automáticamente testigo

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M04.</span>

**Enunciado:** ¿∃xPx, ∃xQx ⊨ ∃x(Px ∧ Qx)?

1. Para refutar, buscá un P y un Q sin intersección.
2.

   $$
   \begin{aligned}
   D &= \lbrace 1,2\rbrace  \\
   I(P) &= \lbrace 1\rbrace  \\
   I(Q) &= \lbrace 2\rbrace 
   \end{aligned}
   $$

   
3. Las dos premisas son V, con testigos distintos. Ningún objeto pertenece a P y Q: la conclusión es F.
4. Es **inválida**. La conclusión que sí podemos obtener sin identificar testigos es ∃x∃y(Px ∧ Qy), desarrollada en D04.

### construir un modelo con propiedades de relación

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M05.</span>

**Enunciado:** Dar un modelo de ∀x∃yRxy ∧ ∀x¬Rxx. ¿Puede tener un solo objeto?

1. La primera parte exige una salida por objeto. La segunda prohíbe lazos.
2.

   $$
   \begin{aligned}
   D &= \lbrace 1,2\rbrace  \\
   I(R) &= \lbrace (1,2),(2,1)\rbrace 
   \end{aligned}
   $$

   cumple ambas: cada uno flecha al otro, ninguno a sí mismo.
3. Con un solo objeto, la única salida posible sería un lazo, prohibido. Por eso un objeto no alcanza.
4. Control: el modelo de dos objetos **no es transitivo**; si además pidieran transitividad, el ciclo forzaría lazos y ya no serviría. Compará con la fórmula de infinitud de la guía §8.

### asignación de variables libres

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M06.</span>

**Datos del modelo**

$$
\begin{aligned}
D &=\lbrace 1,2\rbrace  \\
I(a)&=1 \\
I(P)&=\lbrace 1\rbrace  \\
I(R)&=\lbrace \langle1,2\rangle\rbrace 
\end{aligned}
$$

$$
\begin{aligned}
g(x) &= 2 \\
g(y) &= 1
\end{aligned}
$$

Evaluar Rax, Rxy y ∃yRyx.

1. Rax interpreta a como 1 y x como 2: R12 es **V**.
2. Rxy interpreta x como 2, y como 1: R21 es **F**.
3. En ∃yRyx, el cuantificador reemplaza temporalmente el valor de y; x sigue siendo 2. y=1 sirve porque R12 es V: **existencial V**.
4. Control: el g(y) inicial no limita al cuantificador; para ∃y probás los objetos del dominio modificando y, dejando x fija.

### nombres diferentes, mismo objeto

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M07.</span>

**Datos del modelo**

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace \\
I(a) &= 1 \\
I(b) &= 1 \\
I(P) &= \lbrace 1\rbrace  \\
I(R) &= \lbrace (1,1)\rbrace 
\end{aligned}
$$

Evaluar Pa∧Pb, Rab y ∃x∃y(Px∧Py).

1. a y b designan ambos 1. Pa y Pb son V: la conjunción es **V**.
2. Rab consulta el par (1,1), que está en R: **V**.
3. x=y=1 sirve para las dos existencias: **V**.
4. Control: dos letras no garantizan dos objetos. En cambio, si la consigna fijara

   $$
   \begin{aligned}
   I(a) &= 1 \\
   I(b) &= 2
   \end{aligned}
   $$

   Pa∧Pb sería F en este mismo P.

### reflexividad, simetría y transitividad

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante M08.</span>

Datos

$$
\begin{aligned}
D &= \lbrace 1,2,3\rbrace  \\
I(R) &= \lbrace (1,2),(2,1),(2,3), \\
&\qquad (3,2)\rbrace 
\end{aligned}
$$

Clasificar las tres propiedades.

1. Reflexividad: ∀xRxx pide todos los lazos. No hay ninguno: **F**, basta x=1.
2. Simetría: ∀x∀y(Rxy→Ryx) pide la flecha inversa de cada existente. Están 1→2 y 2→1, y 2→3 y 3→2: **V**.
3. Transitividad: ∀x∀y∀z((Rxy∧Ryz)→Rxz). La cadena 1→2→3 carece de 1→3: **F**. También 1→2→1 carece de lazo.
4. Control: para refutar transitividad exhibí una terna concreta con las dos primeras flechas presentes y la tercera ausente. Una flecha ausente aislada no basta.

