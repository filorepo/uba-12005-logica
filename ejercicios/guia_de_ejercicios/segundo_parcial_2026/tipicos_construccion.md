# Construir un modelo: primera verdadera y segunda falsa

## Procedimiento para imponer ambos valores

La consigna pide **un solo modelo**: el dominio y las interpretaciones deben ser los mismos al verificar las dos fórmulas. Hacer la primera verdadera en un modelo y la segunda falsa en otro no resuelve este ejercicio.

1. Separá las dos exigencias: φ debe ser V y ψ debe ser F. Es equivalente a buscar un modelo de φ∧¬ψ.
2. Convertí cada exigencia en condiciones sobre objetos, propiedades y pares. Si ψ es un universal, elegí una instancia falsa; si es un existencial, eliminá todos los testigos posibles.
3. Empezá con uno o dos objetos. Agregá otro si necesitás distinguir propiedades incompatibles o separar una fila de una columna. Elegí qué nombres designan cada objeto.
4. Escribí el dominio y todas las interpretaciones usadas. Lo que no figura en la extensión de un predicado es falso.
5. Volvé a evaluar ambas fórmulas completas en ese único modelo. La comprobación final debe dar V y F, en ese orden.

| Si necesitás… | Qué imponer en el modelo |
| --- | --- |
| ∀x A verdadera | Cada objeto debe satisfacer A. |
| ∀x A falsa | Elegí un objeto que no satisfaga A. |
| ∃x A verdadera | Elegí un objeto que satisfaga A. |
| ∃x A falsa | Ningún objeto puede satisfacer A. |
| A→B falsa | A verdadera y B falsa simultáneamente. |
| A→B verdadera | A falsa o B verdadera; no exige ambos verdaderos. |
| A∧B verdadera | Ambas verdaderas. |
| A∨B falsa | Ambas falsas. |
| A↔B falsa | Valores distintos para A y B. |

Si las condiciones se contradicen, no inventes un modelo. Por ejemplo, no puede hacerse ∀xPx verdadera y ∃xPx falsa en un dominio no vacío: el universal da P a cualquier objeto, que sirve de testigo. Los 50 ejercicios siguientes sí admiten un modelo con los valores pedidos.


### CM01 · Existencia frente a universal

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Px
$$

**Decisión de construcción:** Necesitás al menos un P y al menos un no P; un objeto solo no alcanza.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Px$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM02 · Una propiedad sin la otra

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,Qx
$$

**Decisión de construcción:** Dejá Q vacío y elegí al menos un miembro de P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Qx$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM03 · Dos existencias sin testigo común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px\land \exists x\,Qx
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,(Px\land Qx)
$$

**Decisión de construcción:** Separá los testigos: P y Q no deben compartir ningún objeto.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.
4. Para $\exists x\,Qx$, elegí $x=2$ como testigo.
5. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
6. Una instancia verdadera basta para el existencial: **V**.
7. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
5. Con x=2, esa parte falsa basta para que la conjunción sea **F**.
6. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,(Px\land Qx)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM04 · Cubrir con dos propiedades

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\lor Qx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Px\lor \forall x\,Qx
$$

**Decisión de construcción:** Cada objeto debe tener alguna propiedad, pero ninguna propiedad puede cubrir sola el dominio.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, ese disyunto verdadero basta para que la disyunción sea **V**.
4. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
5. Con x=2, ese disyunto verdadero basta para que la disyunción sea **V**.
6. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,(Px\lor Qx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Px$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.
4. Para $\forall x\,Qx$, elegí $x=1$ como contraejemplo.
5. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
6. Una instancia falsa basta para refutar el universal: **F**.
7. La disyunción es falsa sólo si ambos miembros son falsos: F ∨ F da **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM05 · Condición vacua sin existencia

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to Qx)
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,Px
$$

**Decisión de construcción:** La segunda falsa obliga a P vacío; así la primera es verdadera por antecedente falso.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM06 · Inclusión sin inclusión inversa

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to Qx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,(Qx\to Px)
$$

**Decisión de construcción:** Creá un Q que no sea P; ningún P puede quedar fuera de Q.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,(Qx\to Px)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
3. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM07 · Inclusión sin igualdad de extensiones

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to Qx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,(Px\leftrightarrow Qx)
$$

**Decisión de construcción:** Necesitás un Q no P. Un bicondicional falla cuando las propiedades difieren.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,(Px\leftrightarrow Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
4. Con x=1, El bicondicional exige que coincidan ambos valores: F ↔ V da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM08 · Algún P no Q, sin ausencia total de Q

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,(Px\land \neg Qx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\neg Qx
$$

**Decisión de construcción:** Agregá un testigo P no Q y otro objeto que sí sea Q.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,(Px\land \neg Qx)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, la negación invierte F a **V**.
5. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
6. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\neg Qx$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
3. Con x=2, la negación invierte V a **F**.
4. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM09 · Algún no P, sin ausencia total de P

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,\neg Px
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\neg Px
$$

**Decisión de construcción:** El dominio debe contener un P y un no P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,\neg Px$, elegí $x=2$ como testigo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Con x=2, la negación invierte F a **V**.
4. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\neg Px$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, la negación invierte V a **F**.
4. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM10 · Disyunción sin el disyunto elegido

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
Pa\lor Qa
$$

**Segunda fórmula: debe ser F**

$$
Pa
$$

**Decisión de construcción:** Hacé Pa falsa y Qa verdadera para sostener la disyunción.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. $Qa$ es **V**: 1 pertenece a $I(Q)$.
2. Ese disyunto verdadero basta para que la disyunción sea **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM11 · Condicional sin consecuente

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
Pa\to Qa
$$

**Segunda fórmula: debe ser F**

$$
Qa
$$

**Decisión de construcción:** Con Qa falsa, la única forma de conservar el condicional es hacer Pa falsa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Qa$ es **F**: 1 no pertenece a $I(Q)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM12 · Un nombre cumple y otro no

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
Pa
$$

**Segunda fórmula: debe ser F**

$$
Pb
$$

**Decisión de construcción:** Las dos constantes deben denotar objetos distintos y P debe distinguirlos.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 2\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. $Pa$ es **V**: 1 pertenece a $I(P)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Pb$ es **F**: 2 no pertenece a $I(P)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM13 · Una conjunción sin universal

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
Pa\land Pb
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Px
$$

**Decisión de construcción:** Reservá un objeto fuera de P; a y b pueden designar el mismo objeto P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 1\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. $Pa$ es **V**: 1 pertenece a $I(P)$.
2. $Pb$ es **V**: 1 pertenece a $I(P)$.
3. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Px$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM14 · Un bicondicional falso en ambos lados

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
Pa\leftrightarrow Qa
$$

**Segunda fórmula: debe ser F**

$$
Pa\land Qa
$$

**Decisión de construcción:** Hacé Pa y Qa falsas: coinciden, pero no cumplen la conjunción.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. $Qa$ es **F**: 1 no pertenece a $I(Q)$.
3. El bicondicional exige que coincidan ambos valores: F ↔ F da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Pa$ es **F**: 1 no pertenece a $I(P)$.
2. Esa parte falsa basta para que la conjunción sea **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM15 · Una propiedad sin conjunción universal

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,Px
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,(Px\land Qx)
$$

**Decisión de construcción:** Todos deben ser P y al menos un objeto debe no ser Q.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Las instancias para x=1: V dan **V** a $\forall x\,Px$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,(Px\land Qx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM16 · Una flecha sin inversa

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
Rab
$$

**Segunda fórmula: debe ser F**

$$
Rba
$$

**Decisión de construcción:** Usá dos objetos y una flecha orientada; no agregues su inversa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(b) &= 2\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. $Rab$ es **V**: (1,2) pertenece a $I(R)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Rba$ es **F**: (2,1) no pertenece a $I(R)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM17 · Una flecha sin lazo

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,\exists y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,Rxx
$$

**Decisión de construcción:** Incluí una flecha entre objetos diferentes y ningún lazo.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,\exists y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Con x=2, $Rxx$ es **F**: (2,2) no pertenece a $I(R)$.
4. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,Rxx$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM18 · Todos los lazos sin relación total

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,Rxx
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\forall y\,Rxy
$$

**Decisión de construcción:** Con dos objetos, conservá los lazos y omití alguna flecha cruzada.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Con x=2, $Rxx$ es **V**: (2,2) pertenece a $I(R)$.
4. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rxx$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\forall y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM19 · Algún lazo sin todos los lazos

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Rxx
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Rxx
$$

**Decisión de construcción:** Dale lazo a un objeto y dejá otro sin lazo.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Rxx$, elegí $x=1$ como testigo.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Rxx$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Rxx$ es **F**: (2,2) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM20 · Ningún lazo con alguna flecha

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\neg Rxx
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\forall y\,\neg Rxy
$$

**Decisión de construcción:** La segunda falsa exige alguna flecha; ponela entre objetos distintos.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Con x=1, la negación invierte F a **V**.
4. Con x=2, $Rxx$ es **F**: (2,2) no pertenece a $I(R)$.
5. Con x=2, la negación invierte F a **V**.
6. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\neg Rxx$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\forall y\,\neg Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,\neg Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Con x=1, y=2, la negación invierte V a **F**.
5. Una instancia falsa basta para refutar el universal: **F**.
6. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM21 · Salidas locales sin destino común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\exists y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\exists y\,\forall x\,Rxy
$$

**Decisión de construcción:** Dale una salida a cada objeto, pero no hacia una misma columna completa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
6. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con y=1, para $\forall x\,Rxy$, elegí $x=1$ como contraejemplo.
3. Con y=1, x=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con y=2, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
6. Con y=2, x=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,\forall x\,Rxy$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM22 · Entradas locales sin fuente común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall y\,\exists x\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,\forall y\,Rxy
$$

**Decisión de construcción:** Cada columna necesita una entrada; ninguna fila debe ser completa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con y=1, para $\exists x\,Rxy$, elegí $x=2$ como testigo.
3. Con y=1, x=2, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con y=2, para $\exists x\,Rxy$, elegí $x=1$ como testigo.
6. Con y=2, x=1, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para y=1: V, y=2: V dan **V** a $\forall y\,\exists x\,Rxy$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con x=2, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
6. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,\forall y\,Rxy$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM23 · Fuente común sin destino común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,\forall y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\exists y\,\forall x\,Rxy
$$

**Decisión de construcción:** Una fila completa satisface la primera; una fila vacía impide toda columna completa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,\forall y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
5. Las instancias para y=1: V, y=2: V dan **V** a $\forall y\,Rxy$.
6. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con y=1, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
3. Con y=1, x=2, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con y=2, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
6. Con y=2, x=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,\forall x\,Rxy$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM24 · Destino común sin fuente común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists y\,\forall x\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,\forall y\,Rxy
$$

**Decisión de construcción:** Una columna completa satisface la primera; una columna vacía impide toda fila completa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists y\,\forall x\,Rxy$, elegí $y=1$ como testigo.
2. Con y=1, el universal exige verificar todos los objetos.
3. Con y=1, x=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con y=1, x=2, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
5. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rxy$.
6. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con x=2, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
6. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,\forall y\,Rxy$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM25 · Salidas sin entradas para todos

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\exists y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\forall y\,\exists x\,Rxy
$$

**Decisión de construcción:** Dirigí todas las salidas a un destino y dejá otro sin entradas.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
6. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall y\,\exists x\,Rxy$, elegí $y=2$ como contraejemplo.
2. Con y=2, para descartar la existencia hay que descartar todos los candidatos.
3. Con y=2, x=1, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Con y=2, x=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
5. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,Rxy$.
6. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM26 · Entradas sin salidas para todos

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall y\,\exists x\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\exists y\,Rxy
$$

**Decisión de construcción:** Una fuente puede dar entrada a todos mientras otro objeto queda sin salidas.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con y=1, para $\exists x\,Rxy$, elegí $x=1$ como testigo.
3. Con y=1, x=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con y=2, para $\exists x\,Rxy$, elegí $x=1$ como testigo.
6. Con y=2, x=1, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para y=1: V, y=2: V dan **V** a $\forall y\,\exists x\,Rxy$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=2$ como contraejemplo.
2. Con x=2, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
4. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
5. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,Rxy$.
6. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM27 · Simetría sin lazos

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,Rxx
$$

**Decisión de construcción:** La relación vacía ya es simétrica y no tiene lazos.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, y=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
5. Las instancias para y=1: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
6. Las instancias para x=1: V dan **V** a $\forall x\,\forall y\,(Rxy\to Ryx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Rxx$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM28 · Salidas sin simetría

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\exists y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

**Decisión de construcción:** Asegurá una salida para todos e incorporá una flecha cuya inversa falte.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
6. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\forall y\,(Rxy\to Ryx)$, elegí $x=2$ como contraejemplo.
2. Con x=2, para $\forall y\,(Rxy\to Ryx)$, elegí $y=1$ como contraejemplo.
3. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
4. Con x=2, y=1, $Ryx$ es **F**: (1,2) no pertenece a $I(R)$.
5. Con x=2, y=1, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
6. Una instancia falsa basta para refutar el universal: **F**.
7. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM29 · Lazos sin simetría

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,Rxx
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

**Decisión de construcción:** Además de los lazos, agregá una flecha cruzada sin su inversa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 2,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Con x=2, $Rxx$ es **V**: (2,2) pertenece a $I(R)$.
4. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rxx$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\forall y\,(Rxy\to Ryx)$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,(Rxy\to Ryx)$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Con x=1, y=2, $Ryx$ es **F**: (2,1) no pertenece a $I(R)$.
5. Con x=1, y=2, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
6. Una instancia falsa basta para refutar el universal: **F**.
7. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM30 · Simetría con existencia, sin relación total

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\forall y\,(Rxy\to Ryx)\land \exists x\,\exists y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\forall y\,Rxy
$$

**Decisión de construcción:** Basta un lazo en un dominio de dos objetos: es simétrico, pero no cubre todos los pares.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=1, $Ryx$ es **V**: (1,1) pertenece a $I(R)$.
5. Con x=1, y=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
6. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
7. Con x=1, y=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
8. Las instancias para y=1: V, y=2: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
9. Con x=2, el universal exige verificar todos los objetos.
10. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
11. Con x=2, y=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
12. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
13. Con x=2, y=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
14. Las instancias para y=1: V, y=2: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
15. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\forall y\,(Rxy\to Ryx)$.
16. Para $\exists x\,\exists y\,Rxy$, elegí $x=1$ como testigo.
17. Con x=1, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
18. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
19. Una instancia verdadera basta para el existencial: **V**.
20. Una instancia verdadera basta para el existencial: **V**.
21. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\forall y\,Rxy$, elegí $x=1$ como contraejemplo.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM31 · Los P tienen lazo, alguien no lo tiene

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to Rxx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Rxx
$$

**Decisión de construcción:** Podés dejar fuera de P a un objeto sin lazo; la regla no lo obliga.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Rxx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Rxx$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM32 · Testigo P sin relación saliente

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,(Px\to \exists y\,Rxy)
$$

**Decisión de construcción:** La segunda debe fallar en un P sin salidas.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,(Px\to \exists y\,Rxy)$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, para descartar la existencia hay que descartar todos los candidatos.
4. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
5. Las instancias para y=1: F dan **F** a $\exists y\,Rxy$.
6. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
7. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM33 · Todos los P tienen salida, hay un P

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to \exists y\,Rxy)\land \exists x\,Px
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,(Px\land Rxx)
$$

**Decisión de construcción:** Dale salida a un P hacia otro objeto, pero no le des lazo a ningún P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
4. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
5. Una instancia verdadera basta para el existencial: **V**.
6. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
7. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
8. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
9. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,(Px\to \exists y\,Rxy)$.
10. Para $\exists x\,Px$, elegí $x=1$ como testigo.
11. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
12. Una instancia verdadera basta para el existencial: **V**.
13. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
5. Con x=2, esa parte falsa basta para que la conjunción sea **F**.
6. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,(Px\land Rxx)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM34 · Existe P con lazo, no todos son P

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,(Px\land Rxx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Px
$$

**Decisión de construcción:** Usá un testigo P con lazo y otro objeto fuera de P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,(Px\land Rxx)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Px$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM35 · Destino P común sin fuente P común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists y\,(Py\land \forall x\,Rxy)
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,(Px\land \forall y\,Rxy)
$$

**Decisión de construcción:** Una columna completa hacia un P basta; evitá que algún P tenga una fila completa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists y\,(Py\land \forall x\,Rxy)$, elegí $y=1$ como testigo.
2. Con y=1, $Py$ es **V**: 1 pertenece a $I(P)$.
3. Con y=1, el universal exige verificar todos los objetos.
4. Con y=1, x=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
5. Con y=1, x=2, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
6. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rxy$.
7. Con y=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
8. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
6. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
7. Con x=2, esa parte falsa basta para que la conjunción sea **F**.
8. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,(Px\land \forall y\,Rxy)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM36 · Fuente P común sin destino P común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,(Px\land \forall y\,Rxy)
$$

**Segunda fórmula: debe ser F**

$$
\exists y\,(Py\land \forall x\,Rxy)
$$

**Decisión de construcción:** Hacé completa una fila P, pero dejá una fila vacía para impedir cualquier destino común.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,(Px\land \forall y\,Rxy)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, el universal exige verificar todos los objetos.
4. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
5. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
6. Las instancias para y=1: V, y=2: V dan **V** a $\forall y\,Rxy$.
7. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
8. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con y=1, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
3. Con y=1, x=2, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con y=1, esa parte falsa basta para que la conjunción sea **F**.
6. Con y=2, $Py$ es **F**: 2 no pertenece a $I(P)$.
7. Con y=2, esa parte falsa basta para que la conjunción sea **F**.
8. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,(Py\land \forall x\,Rxy)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM37 · Todos llegan a un P sin un P común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\exists y\,(Py\land Rxy)
$$

**Segunda fórmula: debe ser F**

$$
\exists y\,(Py\land \forall x\,Rxy)
$$

**Decisión de construcción:** Con dos objetos P y sólo sus lazos, cada origen encuentra un P, pero no el mismo para todos.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,(Py\land Rxy)$, elegí $y=2$ como testigo.
3. Con x=1, y=2, $Py$ es **V**: 2 pertenece a $I(P)$.
4. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
5. Con x=1, y=2, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
6. Una instancia verdadera basta para el existencial: **V**.
7. Con x=2, para $\exists y\,(Py\land Rxy)$, elegí $y=1$ como testigo.
8. Con x=2, y=1, $Py$ es **V**: 1 pertenece a $I(P)$.
9. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
10. Con x=2, y=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
11. Una instancia verdadera basta para el existencial: **V**.
12. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,\exists y\,(Py\land Rxy)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con y=1, para $\forall x\,Rxy$, elegí $x=1$ como contraejemplo.
3. Con y=1, x=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con y=1, esa parte falsa basta para que la conjunción sea **F**.
6. Con y=2, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
7. Con y=2, x=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
8. Una instancia falsa basta para refutar el universal: **F**.
9. Con y=2, esa parte falsa basta para que la conjunción sea **F**.
10. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,(Py\land \forall x\,Rxy)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM38 · Un P no obliga a que el nombre lo sea

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px
$$

**Segunda fórmula: debe ser F**

$$
Pa
$$

**Decisión de construcción:** Interpretá a como un objeto distinto del testigo P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 2\\[3pt]
I(P) &= \lbrace 1\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Pa$ es **F**: 2 no pertenece a $I(P)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM39 · Una flecha al nombre sin lazo del nombre

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Rxa
$$

**Segunda fórmula: debe ser F**

$$
Raa
$$

**Decisión de construcción:** Elegí una fuente distinta de I(a) y omití el lazo de I(a).

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 2\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Rxa$, elegí $x=1$ como testigo.
2. Con x=1, $Rxa$ es **V**: (1,2) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. $Raa$ es **F**: (2,2) no pertenece a $I(R)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM40 · Una flecha desde el nombre sin llegar a todos

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Rax
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Rax
$$

**Decisión de construcción:** La fila de I(a) debe tener al menos una entrada V y una entrada F.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Rax$, elegí $x=1$ como testigo.
2. Con x=1, $Rax$ es **V**: (1,1) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Rax$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Rax$ es **F**: (1,2) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM41 · Todos llegan al nombre sin todos tener lazo

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,Rxa
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Rxx
$$

**Decisión de construcción:** Concentrá las flechas en I(a); otro objeto llega a a sin llegar a sí mismo.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxa$ es **V**: (1,1) pertenece a $I(R)$.
3. Con x=2, $Rxa$ es **V**: (2,1) pertenece a $I(R)$.
4. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rxa$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Rxx$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Rxx$ es **F**: (2,2) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM42 · El nombre llega a todos sin recibir de todos

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,Rax
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Rxa
$$

**Decisión de construcción:** Una fila completa no exige la columna completa correspondiente.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 1\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rax$ es **V**: (1,1) pertenece a $I(R)$.
3. Con x=2, $Rax$ es **V**: (1,2) pertenece a $I(R)$.
4. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Rax$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Rxa$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Rxa$ es **F**: (2,1) no pertenece a $I(R)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM43 · La diagonal coincide con P, sin todo P

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\leftrightarrow Rxx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Px
$$

**Decisión de construcción:** Dejá al menos un objeto sin P y sin lazo. Para cada objeto ambas condiciones deben coincidir.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, El bicondicional exige que coincidan ambos valores: F ↔ F da **V**.
5. Las instancias para x=1: V dan **V** a $\forall x\,(Px\leftrightarrow Rxx)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Px$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM44 · Un P fuera de Q con Q presente

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,(Px\land \neg Qx)\land \exists x\,Qx
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,(Qx\to Px)
$$

**Decisión de construcción:** Elegí un P no Q y un Q no P; así también falla la inclusión inversa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 2\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,(Px\land \neg Qx)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
4. Con x=1, la negación invierte F a **V**.
5. Con x=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
6. Una instancia verdadera basta para el existencial: **V**.
7. Para $\exists x\,Qx$, elegí $x=2$ como testigo.
8. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
9. Una instancia verdadera basta para el existencial: **V**.
10. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,(Qx\to Px)$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
3. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
4. Con x=2, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM45 · Cadena de propiedades sin todos P

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to Qx)\land \forall x\,(Qx\to Sx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,Px
$$

**Decisión de construcción:** Las inclusiones no exigen P. Pueden ser vacías mientras haya un objeto no P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\\[3pt]
I(S) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Las instancias para x=1: V dan **V** a $\forall x\,(Px\to Qx)$.
5. El universal exige verificar todos los objetos.
6. Con x=1, $Qx$ es **F**: 1 no pertenece a $I(Q)$.
7. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
8. Las instancias para x=1: V dan **V** a $\forall x\,(Qx\to Sx)$.
9. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,Px$, elegí $x=1$ como contraejemplo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM46 · Cadena con existencia sin retorno

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px\land \forall x\,(Px\to Qx)
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,(Qx\to Px)
$$

**Decisión de construcción:** Asegurá un P que sea Q y otro Q que no sea P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1, 2\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. Para $\exists x\,Px$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Una instancia verdadera basta para el existencial: **V**.
4. El universal exige verificar todos los objetos.
5. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
6. Con x=1, $Qx$ es **V**: 1 pertenece a $I(Q)$.
7. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
8. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
9. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
10. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,(Px\to Qx)$.
11. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,(Qx\to Px)$, elegí $x=2$ como contraejemplo.
2. Con x=2, $Qx$ es **V**: 2 pertenece a $I(Q)$.
3. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
4. Con x=2, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
5. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM47 · Una implicación entre existencias sin testigo común

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\exists x\,Px\to \exists x\,Qx
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,(Px\land Qx)
$$

**Decisión de construcción:** La primera puede ser verdadera con testigos separados; también puede ser vacua. El modelo mostrado usa la opción más pequeña.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(Q) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.
4. El antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Las instancias para x=1: F dan **F** a $\exists x\,(Px\land Qx)$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM48 · Todas las flechas salen de P, sin existencia P

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,\forall y\,(Rxy\to Px)
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,Px
$$

**Decisión de construcción:** Con P vacío, la primera exige R vacío; así no hay flecha que infrinja la regla.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1\rbrace\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, y=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
5. Las instancias para y=1: V dan **V** a $\forall y\,(Rxy\to Px)$.
6. Las instancias para x=1: V dan **V** a $\forall x\,\forall y\,(Rxy\to Px)$.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Las instancias para x=1: F dan **F** a $\exists x\,Px$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM49 · Todos P y alguna flecha, sin fuente completa

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,Px\land \exists x\,\exists y\,Rxy
$$

**Segunda fórmula: debe ser F**

$$
\exists x\,\forall y\,Rxy
$$

**Decisión de construcción:** Elegí dos objetos P y una sola flecha: hay relación, pero ninguna fila completa.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=2, $Px$ es **V**: 2 pertenece a $I(P)$.
4. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,Px$.
5. Para $\exists x\,\exists y\,Rxy$, elegí $x=1$ como testigo.
6. Con x=1, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
7. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
8. Una instancia verdadera basta para el existencial: **V**.
9. Una instancia verdadera basta para el existencial: **V**.
10. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con x=2, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
6. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Las instancias para x=1: F, x=2: F dan **F** a $\exists x\,\forall y\,Rxy$.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.


### CM50 · Cada P llega a Q, sin todo objeto tener salida

**Enunciado:** Construya un modelo en el cual la primera fórmula sea verdadera y la segunda falsa.

**Primera fórmula: debe ser V**

$$
\forall x\,(Px\to \exists y\,(Qy\land Rxy))\land \exists x\,Px
$$

**Segunda fórmula: debe ser F**

$$
\forall x\,\exists y\,Rxy
$$

**Decisión de construcción:** Dale salida hacia un Q al testigo P y dejá sin salida a otro objeto no P.

**Modelo único**

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(Q) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle\rbrace\end{aligned}
$$

**Verificar la primera fórmula**

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, para $\exists y\,(Qy\land Rxy)$, elegí $y=1$ como testigo.
4. Con x=1, y=1, $Qy$ es **V**: 1 pertenece a $I(Q)$.
5. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
6. Con x=1, y=1, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
7. Una instancia verdadera basta para el existencial: **V**.
8. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
9. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
10. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
11. Las instancias para x=1: V, x=2: V dan **V** a $\forall x\,(Px\to \exists y\,(Qy\land Rxy))$.
12. Para $\exists x\,Px$, elegí $x=1$ como testigo.
13. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
14. Una instancia verdadera basta para el existencial: **V**.
15. La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.

**Resultado: verdadera.**

**Verificar la segunda fórmula**

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=2$ como contraejemplo.
2. Con x=2, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
4. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
5. Las instancias para y=1: F, y=2: F dan **F** a $\exists y\,Rxy$.
6. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**Control final:** el mismo modelo da **V / F**.
