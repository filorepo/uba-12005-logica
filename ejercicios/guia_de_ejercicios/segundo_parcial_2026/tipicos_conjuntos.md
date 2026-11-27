# Un modelo común para varias oraciones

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



### extra-6) CO01 · Propagar un testigo

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists x\,Px
$$

**Oración 2**

$$
\forall x\,(Px\to Qx)
$$

**Cómo elegir el modelo:** Elegí un objeto P y agregalo también a Q para respetar la inclusión.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-7) CO02 · Testigos separados

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists x\,Px
$$

**Oración 2**

$$
\exists x\,Qx
$$

**Oración 3**

$$
\forall x\,(Px\to \neg Qx)
$$

**Cómo elegir el modelo:** Necesitás dos objetos: uno en P y otro en Q, sin superposición.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. Para $\exists x\,Qx$, elegí $x=2$ como testigo.
2. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 3**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, la negación invierte F a **V**.
5. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
6. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
7. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
8. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,(Px\to \neg Qx)$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-8) CO03 · Inclusión con excepción

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,(Px\to Qx)
$$

**Oración 2**

$$
\exists x\,(Px\land \neg Qx)
$$

**Cómo elegir el modelo:** La existencia exige P y no Q en un objeto; la universal obliga a Q en ese mismo objeto.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

La oración 2 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land \neg Qx)$.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-9) CO04 · Todos P y alguno no P

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,Px
$$

**Oración 2**

$$
\exists x\,\neg Px
$$

**Cómo elegir el modelo:** El testigo de ¬P contradice la instancia de ∀xPx para ese objeto.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,Px$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-10) CO05 · Ningún P y un Q

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,\neg Px
$$

**Oración 2**

$$
\exists x\,Qx
$$

**Cómo elegir el modelo:** P puede quedar vacío; la existencia de Q se satisface con un objeto.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, la negación invierte F a **V**.
4. Las instancias para x=1: V dan **V** a $\forall x\,\neg Px$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. Para $\exists x\,Qx$, elegí $x=1$ como testigo.
2. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

La oración 2 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Qx$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-11) CO06 · Salidas sin lazos

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,\exists y\,Rxy
$$

**Oración 2**

$$
\forall x\,\neg Rxx
$$

**Cómo elegir el modelo:** Un ciclo entre dos objetos da una salida a cada uno sin introducir lazos.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
6. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Con x=1, la negación invierte F a **V**.
4. Con x=2, $Rxx$ es **F**: (2,2) no pertenece a $I(R)$.
5. Con x=2, la negación invierte F a **V**.
6. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\neg Rxx$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Las instancias para y=1: F dan **F** a $\exists y\,Rxy$.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-12) CO07 · Simetría y una flecha

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

**Oración 2**

$$
Rab
$$

**Cómo elegir el modelo:** La flecha de a a b obliga a incorporar su inversa. Las constantes pueden coincidir si no se exige lo contrario.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=1, $Ryx$ es **V**: (1,1) pertenece a $I(R)$.
5. Con x=1, y=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
6. Las instancias para y=1: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
7. Las instancias para x=1: V dan **V** a $\forall x\,\forall y\,(Rxy\to Ryx)$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. $Rab$ es **V**: (1,1) pertenece a $I(R)$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 2 ya es falsa; la consigna no exige que lo sean todas.

1. $Rab$ es **F**: (1,1) no pertenece a $I(R)$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-13) CO08 · Simetría con inversa prohibida

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

**Oración 2**

$$
Rab
$$

**Oración 3**

$$
\neg Rba
$$

**Cómo elegir el modelo:** Rab y la simetría obligan a Rba, que la tercera oración niega.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 2 ya es falsa; la consigna no exige que lo sean todas.

1. $Rab$ es **F**: (1,1) no pertenece a $I(R)$.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-14) CO09 · Relación total sin un lazo

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,\forall y\,Rxy
$$

**Oración 2**

$$
\neg Raa
$$

**Cómo elegir el modelo:** La instancia x=a, y=a del universal exige Raa.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,\forall y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-15) CO10 · Una fila completa

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists x\,\forall y\,Rxy
$$

**Oración 2**

$$
\exists x\,Px
$$

**Cómo elegir el modelo:** Podés usar el mismo objeto como fuente completa y como miembro de P.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. Para $\exists x\,\forall y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Las instancias para y=1: V dan **V** a $\forall y\,Rxy$.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Las instancias para x=1: F dan **F** a $\exists x\,\forall y\,Rxy$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-16) CO11 · Inclusión encadenada

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists x\,Px
$$

**Oración 2**

$$
\forall x\,(Px\to Qx)
$$

**Oración 3**

$$
\forall x\,(Qx\to Sx)
$$

**Cómo elegir el modelo:** El testigo P debe pertenecer también a Q y S.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1\rbrace\\[3pt]
I(S) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.

**Resultado: verdadera.**

**Verificación de la oración 3**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
3. Con x=1, $Sx$ es **V**: 1 pertenece a $I(S)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,(Qx\to Sx)$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\\[3pt]
I(S) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-17) CO12 · Cadena y destino negado

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists x\,Px
$$

**Oración 2**

$$
\forall x\,(Px\to Qx)
$$

**Oración 3**

$$
\forall x\,(Qx\to Sx)
$$

**Oración 4**

$$
\forall x\,\neg Sx
$$

**Cómo elegir el modelo:** El testigo P queda en Q y luego en S, contra la última oración.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\\[3pt]
I(S) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-18) CO13 · Todos P o Q, con ambos presentes

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,(Px\lor Qx)
$$

**Oración 2**

$$
\exists x\,Px
$$

**Oración 3**

$$
\exists x\,Qx
$$

**Cómo elegir el modelo:** Un objeto que tenga ambas propiedades basta; las existencias no exigen individuos distintos.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, ese disyunto verdadero basta para que la disyunción sea **V**.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\lor Qx)$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 3**

1. Para $\exists x\,Qx$, elegí $x=1$ como testigo.
2. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,(Px\lor Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-19) CO14 · Cobertura que obliga a una tercera propiedad

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,(Px\lor Qx)
$$

**Oración 2**

$$
\forall x\,(Px\to Sx)
$$

**Oración 3**

$$
\forall x\,(Qx\to Sx)
$$

**Oración 4**

$$
\exists x\,\neg Sx
$$

**Cómo elegir el modelo:** El testigo de ¬S debe tener P o Q por la primera oración. Si tiene P, la segunda obliga a S; si tiene Q, lo obliga la tercera. En ambos casos contradice ¬S.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\\[3pt]
I(S) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,(Px\lor Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-20) CO15 · Un P sin salidas

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists x\,(Px\land \forall y\,\neg Rxy)
$$

**Oración 2**

$$
\forall x\,(Px\to \neg Rxx)
$$

**Cómo elegir el modelo:** Dejá sin flechas a un objeto P. En particular, ese objeto no tiene lazo.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

**Verificación de la oración 1**

1. Para $\exists x\,(Px\land \forall y\,\neg Rxy)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, el universal exige verificar todos los objetos.
4. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
5. Con x=1, y=1, la negación invierte F a **V**.
6. Las instancias para y=1: V dan **V** a $\forall y\,\neg Rxy$.
7. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
8. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, la negación invierte F a **V**.
5. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
6. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to \neg Rxx)$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land \forall y\,\neg Rxy)$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-21) CO16 · Todos con salida y alguno sin salida

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,\exists y\,Rxy
$$

**Oración 2**

$$
\exists x\,\forall y\,\neg Rxy
$$

**Cómo elegir el modelo:** El objeto sin salidas contradice la salida que el universal exige para él.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Las instancias para y=1: F dan **F** a $\exists y\,Rxy$.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-22) CO17 · Distintos valores de P en los nombres

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
Pa
$$

**Oración 2**

$$
\neg Pb
$$

**Cómo elegir el modelo:** a y b deben designar objetos distintos; no porque sus letras difieran, sino porque P no puede ser V y F del mismo objeto.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 2\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. $Pa$ es **V**: 1 pertenece a $I(P)$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. $Pb$ es **F**: 2 no pertenece a $I(P)$.
2. La negación invierte F a **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-23) CO18 · Misma pertenencia y diferencia afirmada

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
Pa\leftrightarrow Pb
$$

**Oración 2**

$$
Pa
$$

**Oración 3**

$$
\neg Pb
$$

**Cómo elegir el modelo:** Pa verdadera y Pb falsa vuelven falso el bicondicional.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

La oración 2 ya es falsa; la consigna no exige que lo sean todas.

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-24) CO19 · Una flecha sólo desde P

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
Rab
$$

**Oración 2**

$$
\forall x\,\forall y\,(Rxy\to Px)
$$

**Cómo elegir el modelo:** Hacé que el origen de cada flecha pertenezca a P; en particular, I(a).

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. $Rab$ es **V**: (1,1) pertenece a $I(R)$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=1, $Px$ es **V**: 1 pertenece a $I(P)$.
5. Con x=1, y=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
6. Las instancias para y=1: V dan **V** a $\forall y\,(Rxy\to Px)$.
7. Las instancias para x=1: V dan **V** a $\forall x\,\forall y\,(Rxy\to Px)$.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. $Rab$ es **F**: (1,1) no pertenece a $I(R)$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-25) CO20 · Flecha desde un no P

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
Rab
$$

**Oración 2**

$$
\forall x\,\forall y\,(Rxy\to Px)
$$

**Oración 3**

$$
\neg Pa
$$

**Cómo elegir el modelo:** La instancia del universal para a,b exige Pa, en conflicto con ¬Pa.

**No hay modelo común:** las exigencias anteriores son incompatibles en cualquier dominio no vacío.

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. $Rab$ es **F**: (1,1) no pertenece a $I(R)$.

**Resultado: falsa.**

**Clasificación del conjunto: insatisfacible.**


### extra-26) CO21 · Una columna completa con propiedad

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\exists y\,\forall x\,Rxy
$$

**Oración 2**

$$
\forall x\,(Px\to Rxx)
$$

**Oración 3**

$$
\exists x\,Px
$$

**Cómo elegir el modelo:** Un objeto con lazo y P puede servir como destino común.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. Para $\exists y\,\forall x\,Rxy$, elegí $y=1$ como testigo.
2. Con y=1, el universal exige verificar todos los objetos.
3. Con y=1, x=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Las instancias para x=1: V dan **V** a $\forall x\,Rxy$.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Rxx)$.

**Resultado: verdadera.**

**Verificación de la oración 3**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con y=1, para $\forall x\,Rxy$, elegí $x=1$ como contraejemplo.
3. Con y=1, x=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Las instancias para y=1: F dan **F** a $\exists y\,\forall x\,Rxy$.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-27) CO22 · Lazos y una flecha ausente

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,Rxx
$$

**Oración 2**

$$
\neg Rab
$$

**Cómo elegir el modelo:** Usá dos objetos diferentes para a y b, conservá sus lazos y omití la flecha de a a b.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 2\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,2\rangle\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Con x=2, $Rxx$ es **V**: (2,2) pertenece a $I(R)$.
4. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rxx$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. $Rab$ es **F**: (1,2) no pertenece a $I(R)$.
2. La negación invierte F a **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. Para $\forall x\,Rxx$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-28) CO23 · Condicional verdadero por antecedente falso

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
Pa\to Qa
$$

**Oración 2**

$$
\neg Pa
$$

**Oración 3**

$$
\neg Qa
$$

**Cómo elegir el modelo:** Con P y Q vacíos el condicional es verdadero aunque su consecuente sea falso.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificación de la oración 1**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. La negación invierte F a **V**.

**Resultado: verdadera.**

**Verificación de la oración 3**

1. $Qa$ es **F**: 1 no pertenece a $I(Q)$.
2. La negación invierte F a **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

La oración 3 ya es falsa; la consigna no exige que lo sean todas.

1. $Qa$ es **V**: 1 pertenece a $I(Q)$.
2. La negación invierte V a **F**.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-29) CO24 · Disyunción con un miembro descartado

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
Pa\lor Qa
$$

**Oración 2**

$$
\neg Pa
$$

**Oración 3**

$$
Qa\to Sa
$$

**Cómo elegir el modelo:** La primera y segunda obligan a Qa; el condicional obliga después a Sa.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \lbrace 1\rbrace\\[3pt]
I(S) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificación de la oración 1**

1. $Qa$ es **V**: 1 pertenece a $I(Q)$.
2. Ese disyunto verdadero basta para que la disyunción sea **V**.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. La negación invierte F a **V**.

**Resultado: verdadera.**

**Verificación de la oración 3**

1. $Qa$ es **V**: 1 pertenece a $I(Q)$.
2. $Sa$ es **V**: 1 pertenece a $I(S)$.
3. El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.

**Resultado: verdadera.**

**Modelo donde falla al menos una**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\\[3pt]
I(S) &= \emptyset\end{aligned}
$$

La oración 1 ya es falsa; la consigna no exige que lo sean todas.

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. $Qa$ es **F**: 1 no pertenece a $I(Q)$.
3. La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.

**Resultado: falsa.**

**Clasificación del conjunto: satisfacible.**


### extra-30) CO25 · Dos verdades lógicas

**Enunciado:** Halle un modelo en el que todas las oraciones sean verdaderas y otro en el que al menos una sea falsa, si es posible. Clasifique el conjunto.

**Oración 1**

$$
\forall x\,(Px\lor \neg Px)
$$

**Oración 2**

$$
\exists x\,Px\lor \neg \exists x\,Px
$$

**Cómo elegir el modelo:** La primera instancia el tercero excluido en cada objeto; la segunda es un tercero excluido sobre la oración ∃xPx. No existe modelo donde falle alguna.

**Modelo común**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\end{aligned}
$$

**Verificación de la oración 1**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, la negación invierte F a **V**.
4. Con x=1, ese disyunto verdadero basta para que la disyunción sea **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,(Px\lor \neg Px)$.

**Resultado: verdadera.**

**Verificación de la oración 2**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.
4. La negación invierte F a **V**.
5. Ese disyunto verdadero basta para que la disyunción sea **V**.

**Resultado: verdadera.**

**No hay modelo donde falle alguna:** cada oración es una verdad lógica, como se justificó arriba.

**Clasificación del conjunto: satisfacible.**
