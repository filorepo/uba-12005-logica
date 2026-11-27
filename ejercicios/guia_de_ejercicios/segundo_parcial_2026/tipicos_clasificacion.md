# Modelo verdadero, modelo falso y clasificación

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



### extra-7) CL01 · Dos existencias conectadas

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,Px\to \exists x\,Qx
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.
4. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.
4. Para descartar la existencia hay que descartar todos los candidatos.
5. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
6. Las instancias para x=1: F dan **F** a $\exists x\,Qx$.
7. El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-8) CL02 · Una inclusión de propiedades

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,(Px\to Qx)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,(Px\to Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-9) CL03 · Un testigo de dos propiedades

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,(Px\land Qx)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

1. Para $\exists x\,(Px\land Qx)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
4. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land Qx)$.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-10) CL04 · Dos universales juntos

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,Px\land \forall x\,Qx
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Las instancias para x=1: V dan **V** a $\forall x\,Px$.
4. El universal exige verificar todos los objetos.
5. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
6. Las instancias para x=1: V dan **V** a $\forall x\,Qx$.
7. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,Px$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.
4. Esa parte falsa basta para que la conjunción sea **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-11) CL05 · Todos P o todos no P

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,Px\lor \forall x\,\neg Px
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, la negación invierte F a **V**.
4. Las instancias para x=1: V dan **V** a $\forall x\,\neg Px$.
5. Ese disyunto verdadero basta para que la disyunción sea **V**.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

1. Para $\forall x\,Px$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.
4. Para $\forall x\,\neg Px$, elegí $x=1$ como contraejemplo.
5. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
6. Con x=1, la negación invierte V a **F**.
7. Una instancia falsa basta para refutar el universal: **F**.
8. La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-12) CL06 · Disyunción dentro y fuera del universal

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,(Px\lor Qx)\to (\forall x\,Px\lor \forall x\,Qx)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,(Px\lor Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.
6. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, ese disyunto verdadero basta para que la disyunción sea **V**.
4. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
5. Con x=2, ese disyunto verdadero basta para que la disyunción sea **V**.
6. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,(Px\lor Qx)$.
7. Para $\forall x\,Px$, elegí $x=2$ como contraejemplo.
8. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
9. Una instancia falsa basta para refutar el universal: **F**.
10. Para $\forall x\,Qx$, elegí $x=1$ como contraejemplo.
11. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
12. Una instancia falsa basta para refutar el universal: **F**.
13. La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.
14. El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-13) CL07 · Existencial y disyunción

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,(Px\lor Qx)\leftrightarrow (\exists x\,Px\lor \exists x\,Qx)
$$

**Por qué uno de los modelos es imposible:** Un testigo de P∨Q satisface al menos una propiedad; a la inversa, un testigo de cualquiera de las propiedades satisface la disyunción.

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.
5. Las instancias para x=1: F dan **F** a $\exists x\,(Px\lor Qx)$.
6. Para descartar la existencia hay que descartar todos los candidatos.
7. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
8. Las instancias para x=1: F dan **F** a $\exists x\,Px$.
9. Para descartar la existencia hay que descartar todos los candidatos.
10. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
11. Las instancias para x=1: F dan **F** a $\exists x\,Qx$.
12. La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.
13. El bicondicional exige que coincidan ambos valores: F ↔ F da **V**.

**Resultado: verdadera.**

**Clasificación: verdad lógica.** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-14) CL08 · Un testigo común permite dos existencias

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,(Px\land Qx)\to (\exists x\,Px\land \exists x\,Qx)
$$

**Por qué uno de los modelos es imposible:** El mismo testigo de P∧Q prueba ambas existencias. Si el antecedente es falso, el condicional también es verdadero.

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land Qx)$.
5. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Clasificación: verdad lógica.** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-15) CL09 · Dos testigos no tienen por qué coincidir

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
(\exists x\,Px\land \exists x\,Qx)\to \exists x\,(Px\land Qx)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.
4. Esa parte falsa basta para que la conjunción sea **F**.
5. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.
4. Para $\exists x\,Qx$, elegí $x=2$ como testigo.
5. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
6. Una instancia verdadera basta para el existencial: **V**.
7. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
8. Para descartar la existencia hay que descartar todos los candidatos.
9. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
10. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
11. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
12. Con x=2, esa parte falsa basta para que la conjunción sea **F**.
13. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,(Px\land Qx)$.
14. El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-16) CL10 · Universal y conjunción

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,(Px\land Qx)\leftrightarrow (\forall x\,Px\land \forall x\,Qx)
$$

**Por qué uno de los modelos es imposible:** Que cada objeto cumpla P y Q equivale a que todos cumplan P y todos cumplan Q. Ambas direcciones valen para cualquier dominio.

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,(Px\land Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Para $\forall x\,Px$, elegí $x=1$ como contraejemplo.
6. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Esa parte falsa basta para que la conjunción sea **F**.
9. El bicondicional exige que coincidan ambos valores: F ↔ F da **V**.

**Resultado: verdadera.**

**Clasificación: verdad lógica.** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-17) CL11 · Dos inclusiones y una excepción incompatible

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,(Px\to Qx)\land (\forall x\,(Qx\to Sx)\land \exists x\,(Px\land \neg Sx))
$$

**Por qué uno de los modelos es imposible:** El testigo de P y no S debe ser Q por la primera inclusión y S por la segunda. Eso contradice ¬S. La conjunción nunca puede ser verdadera.

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\\[3pt]
I(S) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land \neg Sx)$.
5. Esa parte falsa basta para que la conjunción sea **F**.
6. Esa parte falsa basta para que la conjunción sea **F**.

**Resultado: falsa.**

**Clasificación: falsedad lógica (insatisfacible).** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-18) CL12 · Existe P o ninguno es P

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,Px\lor \forall x\,\neg Px
$$

**Por qué uno de los modelos es imposible:** Si P tiene algún miembro, es verdadero el primer disyunto. Si no tiene ninguno, cada objeto cumple ¬P y es verdadero el segundo.

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, la negación invierte F a **V**.
4. Las instancias para x=1: V dan **V** a $\forall x\,\neg Px$.
5. Ese disyunto verdadero basta para que la disyunción sea **V**.

**Resultado: verdadera.**

**Clasificación: verdad lógica.** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-19) CL13 · Todos tienen lazo

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,Rxx
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Las instancias para x=1: V dan **V** a $\forall x\,Rxx$.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,Rxx$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-20) CL14 · Existe un lazo

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,Rxx
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

1. Para $\exists x\,Rxx$, elegí $x=1$ como testigo.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Rxx$.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-21) CL15 · Cada objeto tiene salida

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,\exists y\,Rxy
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Las instancias para y=1: F dan **F** a $\exists y\,Rxy$.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-22) CL16 · Una fuente alcanza a todos

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,\forall y\,Rxy
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

1. Para $\exists x\,\forall y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Las instancias para y=1: V dan **V** a $\forall y\,Rxy$.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Las instancias para x=1: F dan **F** a $\exists x\,\forall y\,Rxy$.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-23) CL17 · Destinos locales frente a destino común

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,\exists y\,Rxy\to \exists y\,\forall x\,Rxy
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Las instancias para y=1: F dan **F** a $\exists y\,Rxy$.
5. Una instancia falsa basta para refutar el universal: **F**.
6. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
6. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\exists y\,Rxy$.
9. Para descartar la existencia hay que descartar todos los candidatos.
10. Con y=1, para $\forall x\,Rxy$, elegí $x=1$ como contraejemplo.
11. Con y=1, x=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
12. Una instancia falsa basta para refutar el universal: **F**.
13. Con y=2, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
14. Con y=2, x=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
15. Una instancia falsa basta para refutar el universal: **F**.
16. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,\forall x\,Rxy$.
17. El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-24) CL18 · Relación total implica lazos

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,\forall y\,Rxy\to \forall x\,Rxx
$$

**Por qué uno de los modelos es imposible:** Cuando todos los pares pertenecen a R, también pertenecen todos los pares (d,d). Si el antecedente es falso, el condicional es verdadero.

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,\forall y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Una instancia falsa basta para refutar el universal: **F**.
6. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Clasificación: verdad lógica.** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-25) CL19 · Cada flecha tiene inversa

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, y=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
5. Las instancias para y=1: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
6. Las instancias para x=1: V dan **V** a $\forall x\,\forall y\,(Rxy\to Ryx)$.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

1. Para $\forall x\,\forall y\,(Rxy\to Ryx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,(Rxy\to Ryx)$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Con x=1, y=2, $Ryx$ es **F**: (2,1) no pertenece a $I(R)$.
5. Con x=1, y=2, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
6. Una instancia falsa basta para refutar el universal: **F**.
7. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-26) CL20 · Hay una flecha y no hay ninguna

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,\exists y\,Rxy\land \forall x\,\forall y\,\neg Rxy
$$

**Por qué uno de los modelos es imposible:** La existencia exige un par en R; el universal niega la pertenencia de todos los pares, incluido ése.

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Las instancias para y=1: F dan **F** a $\exists y\,Rxy$.
5. Las instancias para x=1: F dan **F** a $\exists x\,\exists y\,Rxy$.
6. Esa parte falsa basta para que la conjunción sea **F**.

**Resultado: falsa.**

**Clasificación: falsedad lógica (insatisfacible).** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-27) CL21 · Los P tienen lazo

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,(Px\to Rxx)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Rxx)$.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,(Px\to Rxx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-28) CL22 · Un P llega a todos

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\exists x\,(Px\land \forall y\,Rxy)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

1. Para $\exists x\,(Px\land \forall y\,Rxy)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, el universal exige verificar todos los objetos.
4. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
5. Las instancias para y=1: V dan **V** a $\forall y\,Rxy$.
6. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
7. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land \forall y\,Rxy)$.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-29) CL23 · Todos llegan a algún P

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,\exists y\,(Rxy\land Py)
$$

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,(Rxy\land Py)$, elegí $y=1$ como testigo.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=1, $Py$ es **V**: 1 pertenece a $I(P)$.
5. Con x=1, y=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
6. Una instancia verdadera basta para el existencial: **V**.
7. Las instancias para x=1: V dan **V** a $\forall x\,\exists y\,(Rxy\land Py)$.

**Resultado: verdadera.**

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

1. Para $\forall x\,\exists y\,(Rxy\land Py)$, elegí $x=1$ como contraejemplo.
2. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, y=1, esa parte falsa basta para que la conjunción sea **F**.
5. Las instancias para y=1: F dan **F** a $\exists y\,(Rxy\land Py)$.
6. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación: contingente.** Los dos modelos muestran que puede ser verdadera y falsa.


### extra-30) CL24 · Una regla o una excepción

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\forall x\,(Px\to Qx)\lor \exists x\,(Px\land \neg Qx)
$$

**Por qué uno de los modelos es imposible:** Si la regla universal no vale, falla en algún objeto con P verdadero y Q falso; ese objeto satisface el segundo disyunto.

**Modelo verdadero**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.
5. Ese disyunto verdadero basta para que la disyunción sea **V**.

**Resultado: verdadera.**

**Clasificación: verdad lógica.** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.


### extra-31) CL25 · No existe P pero a es P

**Enunciado:** Dé un modelo donde la fórmula sea verdadera y otro donde sea falsa, si es posible. Clasifique y justifique.

$$
\neg \exists x\,Px\land Pa
$$

**Por qué uno de los modelos es imposible:** Pa aporta el objeto I(a) que hace verdadera ∃xPx. No puede ser verdadera su negación al mismo tiempo.

**Modelo falso**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. Esa parte falsa basta para que la conjunción sea **F**.

**Resultado: falsa.**

**Clasificación: falsedad lógica (insatisfacible).** La imposibilidad se justifica por el argumento general anterior, no por haber probado unos pocos modelos.
