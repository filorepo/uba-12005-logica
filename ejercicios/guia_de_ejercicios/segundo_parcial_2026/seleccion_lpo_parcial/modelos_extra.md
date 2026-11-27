# Diez modelos adicionales de nivel parcial

## Leer el modelo antes de calcular

El dominio enumera los objetos; I(P) enumera los que tienen P; I(R) enumera pares ordenados. Rxy se lee desde x hacia y: la fila representa el origen y la columna el destino. Un universal recorre todo el dominio; un existencial necesita un testigo. Para refutar ∃ hay que descartar todos los candidatos. Para refutar ∀ alcanza un contraejemplo.

En las matrices, 1 significa que el par pertenece a R y 0 que no pertenece. Las constantes nombran objetos según I: su subíndice no determina por sí solo su interpretación.


### EV-base · Modelo de referencia: tres objetos

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 1,3\rangle,\\[3pt] &\quad \langle 3,2\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 1 | 0 |

**(1)**

$$
\neg \exists x\,\forall y\,Rxy
$$

1. Para $\exists x\,\forall y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
5. Con x=1, y=3, $Rxy$ es **V**: (1,3) pertenece a $I(R)$.
6. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,Rxy$.
7. Una instancia verdadera basta para el existencial: **V**.
8. La negación invierte V a **F**.

**Resultado: falsa.**

**(2)**

$$
\exists x\,(Px\to \forall y\,\neg Rxy)
$$

1. Para $\exists x\,(Px\to \forall y\,\neg Rxy)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**(3)**

$$
\exists x\,Rxa_{2}
$$

1. Para $\exists x\,Rxa_{2}$, elegí $x=1$ como testigo.
2. Con x=1, $Rxa_{2}$ es **V**: (1,2) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**


### EV01 · Fila completa y condición sobre P

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 1,3\rangle,\\[3pt] &\quad \langle 2,3\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 2 | 0 | 0 | 1 |
| 3 | 0 | 0 | 0 |

**(1)**

$$
\neg \exists x\,\forall y\,Rxy
$$

1. Para $\exists x\,\forall y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
5. Con x=1, y=3, $Rxy$ es **V**: (1,3) pertenece a $I(R)$.
6. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,Rxy$.
7. Una instancia verdadera basta para el existencial: **V**.
8. La negación invierte V a **F**.

**Resultado: falsa.**

**(2)**

$$
\exists x\,(Px\to \forall y\,\neg Rxy)
$$

1. Para $\exists x\,(Px\to \forall y\,\neg Rxy)$, elegí $x=2$ como testigo.
2. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
3. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**(3)**

$$
\exists x\,Rxa_{2}
$$

1. Para $\exists x\,Rxa_{2}$, elegí $x=1$ como testigo.
2. Con x=1, $Rxa_{2}$ es **V**: (1,2) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**


### EV02 · Ciclo sin lazos

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,3\rangle, \langle 3,1\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 0 | 0 | 1 |
| 3 | 1 | 0 | 0 |

**(1)**

$$
\forall x\,\exists y\,Rxy
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
3. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=3$ como testigo.
6. Con x=2, y=3, $Rxy$ es **V**: (2,3) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Con x=3, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
9. Con x=3, y=1, $Rxy$ es **V**: (3,1) pertenece a $I(R)$.
10. Una instancia verdadera basta para el existencial: **V**.
11. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**(2)**

$$
\exists y\,\forall x\,Rxy
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con y=1, para $\forall x\,Rxy$, elegí $x=1$ como contraejemplo.
3. Con y=1, x=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con y=2, para $\forall x\,Rxy$, elegí $x=2$ como contraejemplo.
6. Con y=2, x=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Con y=3, para $\forall x\,Rxy$, elegí $x=1$ como contraejemplo.
9. Con y=3, x=1, $Rxy$ es **F**: (1,3) no pertenece a $I(R)$.
10. Una instancia falsa basta para refutar el universal: **F**.
11. Las instancias para y=1: F, y=2: F, y=3: F dan **F** a $\exists y\,\forall x\,Rxy$.

**Resultado: falsa.**

**(3)**

$$
\exists x\,(Px\land Rxa_{3})
$$

1. Para $\exists x\,(Px\land Rxa_{3})$, elegí $x=2$ como testigo.
2. Con x=2, $Px$ es **V**: 2 pertenece a $I(P)$.
3. Con x=2, $Rxa_{3}$ es **V**: (2,3) pertenece a $I(R)$.
4. Con x=2, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**


### EV03 · Dos fuentes y un destino

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 1, 3\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 3,2\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 1 | 0 |

**(1)**

$$
\forall x\,(Px\to Rxa_{2})
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **V**: 1 pertenece a $I(P)$.
3. Con x=1, $Rxa_{2}$ es **V**: (1,2) pertenece a $I(R)$.
4. Con x=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
5. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
6. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
7. Con x=3, $Px$ es **V**: 3 pertenece a $I(P)$.
8. Con x=3, $Rxa_{2}$ es **V**: (3,2) pertenece a $I(R)$.
9. Con x=3, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
10. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,(Px\to Rxa_{2})$.

**Resultado: verdadera.**

**(2)**

$$
\exists x\,\forall y\,Ryx
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Ryx$, elegí $y=1$ como contraejemplo.
3. Con x=1, y=1, $Ryx$ es **F**: (1,1) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con x=2, para $\forall y\,Ryx$, elegí $y=2$ como contraejemplo.
6. Con x=2, y=2, $Ryx$ es **F**: (2,2) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Con x=3, para $\forall y\,Ryx$, elegí $y=1$ como contraejemplo.
9. Con x=3, y=1, $Ryx$ es **F**: (1,3) no pertenece a $I(R)$.
10. Una instancia falsa basta para refutar el universal: **F**.
11. Las instancias para x=1: F, x=2: F, x=3: F dan **F** a $\exists x\,\forall y\,Ryx$.

**Resultado: falsa.**

**(3)**

$$
\forall x\,\exists y\,Rxy
$$

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=2$ como contraejemplo.
2. Con x=2, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
4. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
5. Con x=2, y=3, $Rxy$ es **F**: (2,3) no pertenece a $I(R)$.
6. Las instancias para y=1: F, y=2: F, y=3: F dan **F** a $\exists y\,Rxy$.
7. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**


### EV04 · Sólo lazos

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 1, 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 2,2\rangle, \langle 3,3\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 3 | 0 | 0 | 1 |

**(1)**

$$
\forall x\,Rxx
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Rxx$ es **V**: (1,1) pertenece a $I(R)$.
3. Con x=2, $Rxx$ es **V**: (2,2) pertenece a $I(R)$.
4. Con x=3, $Rxx$ es **V**: (3,3) pertenece a $I(R)$.
5. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,Rxx$.

**Resultado: verdadera.**

**(2)**

$$
\forall x\,\exists y\,Rxy
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, para $\exists y\,Rxy$, elegí $y=1$ como testigo.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Una instancia verdadera basta para el existencial: **V**.
5. Con x=2, para $\exists y\,Rxy$, elegí $y=2$ como testigo.
6. Con x=2, y=2, $Rxy$ es **V**: (2,2) pertenece a $I(R)$.
7. Una instancia verdadera basta para el existencial: **V**.
8. Con x=3, para $\exists y\,Rxy$, elegí $y=3$ como testigo.
9. Con x=3, y=3, $Rxy$ es **V**: (3,3) pertenece a $I(R)$.
10. Una instancia verdadera basta para el existencial: **V**.
11. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,\exists y\,Rxy$.

**Resultado: verdadera.**

**(3)**

$$
\exists x\,\forall y\,Rxy
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, para $\forall y\,Rxy$, elegí $y=2$ como contraejemplo.
3. Con x=1, y=2, $Rxy$ es **F**: (1,2) no pertenece a $I(R)$.
4. Una instancia falsa basta para refutar el universal: **F**.
5. Con x=2, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
6. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. Con x=3, para $\forall y\,Rxy$, elegí $y=1$ como contraejemplo.
9. Con x=3, y=1, $Rxy$ es **F**: (3,1) no pertenece a $I(R)$.
10. Una instancia falsa basta para refutar el universal: **F**.
11. Las instancias para x=1: F, x=2: F, x=3: F dan **F** a $\exists x\,\forall y\,Rxy$.

**Resultado: falsa.**


### EV05 · Relación vacía

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 2\rbrace\\[3pt]
I(R) &= \emptyset\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |

**(1)**

$$
\exists x\,Rxa_{2}
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Rxa_{2}$ es **F**: (1,2) no pertenece a $I(R)$.
3. Con x=2, $Rxa_{2}$ es **F**: (2,2) no pertenece a $I(R)$.
4. Con x=3, $Rxa_{2}$ es **F**: (3,2) no pertenece a $I(R)$.
5. Las instancias para x=1: F, x=2: F, x=3: F dan **F** a $\exists x\,Rxa_{2}$.

**Resultado: falsa.**

**(2)**

$$
\forall x\,(Px\to \forall y\,\neg Rxy)
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Con x=2, $Px$ es **V**: 2 pertenece a $I(P)$.
5. Con x=2, el universal exige verificar todos los objetos.
6. Con x=2, y=1, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
7. Con x=2, y=1, la negación invierte F a **V**.
8. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
9. Con x=2, y=2, la negación invierte F a **V**.
10. Con x=2, y=3, $Rxy$ es **F**: (2,3) no pertenece a $I(R)$.
11. Con x=2, y=3, la negación invierte F a **V**.
12. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,\neg Rxy$.
13. Con x=2, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
14. Con x=3, $Px$ es **F**: 3 no pertenece a $I(P)$.
15. Con x=3, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
16. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,(Px\to \forall y\,\neg Rxy)$.

**Resultado: verdadera.**

**(3)**

$$
\exists x\,(Px\to Rxx)
$$

1. Para $\exists x\,(Px\to Rxx)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**


### EV06 · Relación total

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 2\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 1,3\rangle,\\[3pt] &\quad \langle 2,1\rangle, \langle 2,2\rangle, \langle 2,3\rangle,\\[3pt] &\quad \langle 3,1\rangle, \langle 3,2\rangle, \langle 3,3\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 2 | 1 | 1 | 1 |
| 3 | 1 | 1 | 1 |

**(1)**

$$
\exists x\,\forall y\,Rxy
$$

1. Para $\exists x\,\forall y\,Rxy$, elegí $x=1$ como testigo.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **V**: (1,1) pertenece a $I(R)$.
4. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
5. Con x=1, y=3, $Rxy$ es **V**: (1,3) pertenece a $I(R)$.
6. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,Rxy$.
7. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**(2)**

$$
\forall x\,(Px\to Rxx)
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Con x=2, $Px$ es **V**: 2 pertenece a $I(P)$.
5. Con x=2, $Rxx$ es **V**: (2,2) pertenece a $I(R)$.
6. Con x=2, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
7. Con x=3, $Px$ es **F**: 3 no pertenece a $I(P)$.
8. Con x=3, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
9. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,(Px\to Rxx)$.

**Resultado: verdadera.**

**(3)**

$$
\neg \exists x\,Rxa_{1}
$$

1. Para $\exists x\,Rxa_{1}$, elegí $x=1$ como testigo.
2. Con x=1, $Rxa_{1}$ es **V**: (1,1) pertenece a $I(R)$.
3. Una instancia verdadera basta para el existencial: **V**.
4. La negación invierte V a **F**.

**Resultado: falsa.**


### EV07 · Un objeto sin entradas

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 3\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,2\rangle, \langle 2,3\rangle,\\[3pt] &\quad \langle 3,2\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 0 | 1 | 1 |
| 3 | 0 | 1 | 0 |

**(1)**

$$
\forall y\,\exists x\,Rxy
$$

1. Para $\forall y\,\exists x\,Rxy$, elegí $y=1$ como contraejemplo.
2. Con y=1, para descartar la existencia hay que descartar todos los candidatos.
3. Con y=1, x=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con y=1, x=2, $Rxy$ es **F**: (2,1) no pertenece a $I(R)$.
5. Con y=1, x=3, $Rxy$ es **F**: (3,1) no pertenece a $I(R)$.
6. Las instancias para x=1: F, x=2: F, x=3: F dan **F** a $\exists x\,Rxy$.
7. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**(2)**

$$
\exists y\,\forall x\,Rxy
$$

1. Para $\exists y\,\forall x\,Rxy$, elegí $y=2$ como testigo.
2. Con y=2, el universal exige verificar todos los objetos.
3. Con y=2, x=1, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
4. Con y=2, x=2, $Rxy$ es **V**: (2,2) pertenece a $I(R)$.
5. Con y=2, x=3, $Rxy$ es **V**: (3,2) pertenece a $I(R)$.
6. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,Rxy$.
7. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**(3)**

$$
\exists x\,(Px\land Rxa_{2})
$$

1. Para $\exists x\,(Px\land Rxa_{2})$, elegí $x=3$ como testigo.
2. Con x=3, $Px$ es **V**: 3 pertenece a $I(P)$.
3. Con x=3, $Rxa_{2}$ es **V**: (3,2) pertenece a $I(R)$.
4. Con x=3, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**


### EV08 · Condicional universal vacuo

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \emptyset\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |

**(1)**

$$
\forall x\,(Px\to \exists y\,Rxy)
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
5. Con x=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
6. Con x=3, $Px$ es **F**: 3 no pertenece a $I(P)$.
7. Con x=3, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
8. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,(Px\to \exists y\,Rxy)$.

**Resultado: verdadera.**

**(2)**

$$
\exists x\,(Px\land \exists y\,Rxy)
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, esa parte falsa basta para que la conjunción sea **F**.
4. Con x=2, $Px$ es **F**: 2 no pertenece a $I(P)$.
5. Con x=2, esa parte falsa basta para que la conjunción sea **F**.
6. Con x=3, $Px$ es **F**: 3 no pertenece a $I(P)$.
7. Con x=3, esa parte falsa basta para que la conjunción sea **F**.
8. Las instancias para x=1: F, x=2: F, x=3: F dan **F** a $\exists x\,(Px\land \exists y\,Rxy)$.

**Resultado: falsa.**

**(3)**

$$
\exists x\,(Px\to \forall y\,Rxy)
$$

1. Para $\exists x\,(Px\to \forall y\,Rxy)$, elegí $x=1$ como testigo.
2. Con x=1, $Px$ es **F**: 1 no pertenece a $I(P)$.
3. Con x=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
4. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**


### EV09 · Todos tienen P

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,3\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 0 | 0 | 1 |
| 3 | 0 | 0 | 0 |

**(1)**

$$
\forall x\,(Px\to \exists y\,Rxy)
$$

1. Para $\forall x\,(Px\to \exists y\,Rxy)$, elegí $x=3$ como contraejemplo.
2. Con x=3, $Px$ es **V**: 3 pertenece a $I(P)$.
3. Con x=3, para descartar la existencia hay que descartar todos los candidatos.
4. Con x=3, y=1, $Rxy$ es **F**: (3,1) no pertenece a $I(R)$.
5. Con x=3, y=2, $Rxy$ es **F**: (3,2) no pertenece a $I(R)$.
6. Con x=3, y=3, $Rxy$ es **F**: (3,3) no pertenece a $I(R)$.
7. Las instancias para y=1: F, y=2: F, y=3: F dan **F** a $\exists y\,Rxy$.
8. Con x=3, El condicional sólo es falso con antecedente V y consecuente F: V → F da **F**.
9. Una instancia falsa basta para refutar el universal: **F**.

**Resultado: falsa.**

**(2)**

$$
\exists x\,(Px\land \forall y\,\neg Rxy)
$$

1. Para $\exists x\,(Px\land \forall y\,\neg Rxy)$, elegí $x=3$ como testigo.
2. Con x=3, $Px$ es **V**: 3 pertenece a $I(P)$.
3. Con x=3, el universal exige verificar todos los objetos.
4. Con x=3, y=1, $Rxy$ es **F**: (3,1) no pertenece a $I(R)$.
5. Con x=3, y=1, la negación invierte F a **V**.
6. Con x=3, y=2, $Rxy$ es **F**: (3,2) no pertenece a $I(R)$.
7. Con x=3, y=2, la negación invierte F a **V**.
8. Con x=3, y=3, $Rxy$ es **F**: (3,3) no pertenece a $I(R)$.
9. Con x=3, y=3, la negación invierte F a **V**.
10. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,\neg Rxy$.
11. Con x=3, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
12. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**

**(3)**

$$
\neg \forall x\,\exists y\,Rxy
$$

1. Para $\forall x\,\exists y\,Rxy$, elegí $x=3$ como contraejemplo.
2. Con x=3, para descartar la existencia hay que descartar todos los candidatos.
3. Con x=3, y=1, $Rxy$ es **F**: (3,1) no pertenece a $I(R)$.
4. Con x=3, y=2, $Rxy$ es **F**: (3,2) no pertenece a $I(R)$.
5. Con x=3, y=3, $Rxy$ es **F**: (3,3) no pertenece a $I(R)$.
6. Las instancias para y=1: F, y=2: F, y=3: F dan **F** a $\exists y\,Rxy$.
7. Una instancia falsa basta para refutar el universal: **F**.
8. La negación invierte F a **V**.

**Resultado: verdadera.**


### EV10 · Una flecha y su inversa

**Enunciado:** Dado el siguiente modelo, evalúe y justifique el valor de verdad de las tres oraciones.

$$
\begin{aligned}D &= \lbrace 1, 2, 3\rbrace\\[3pt]
I(a_{1}) &= 1\\[3pt]
I(a_{2}) &= 2\\[3pt]
I(a_{3}) &= 3\\[3pt]
I(P) &= \lbrace 1\rbrace\\[3pt]
I(R) &= \lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace\end{aligned}
$$

| R: origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 0 |
| 2 | 1 | 0 | 0 |
| 3 | 0 | 0 | 0 |

**(1)**

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

1. El universal exige verificar todos los objetos.
2. Con x=1, el universal exige verificar todos los objetos.
3. Con x=1, y=1, $Rxy$ es **F**: (1,1) no pertenece a $I(R)$.
4. Con x=1, y=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
5. Con x=1, y=2, $Rxy$ es **V**: (1,2) pertenece a $I(R)$.
6. Con x=1, y=2, $Ryx$ es **V**: (2,1) pertenece a $I(R)$.
7. Con x=1, y=2, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
8. Con x=1, y=3, $Rxy$ es **F**: (1,3) no pertenece a $I(R)$.
9. Con x=1, y=3, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
10. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
11. Con x=2, el universal exige verificar todos los objetos.
12. Con x=2, y=1, $Rxy$ es **V**: (2,1) pertenece a $I(R)$.
13. Con x=2, y=1, $Ryx$ es **V**: (1,2) pertenece a $I(R)$.
14. Con x=2, y=1, El condicional sólo es falso con antecedente V y consecuente F: V → V da **V**.
15. Con x=2, y=2, $Rxy$ es **F**: (2,2) no pertenece a $I(R)$.
16. Con x=2, y=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
17. Con x=2, y=3, $Rxy$ es **F**: (2,3) no pertenece a $I(R)$.
18. Con x=2, y=3, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
19. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
20. Con x=3, el universal exige verificar todos los objetos.
21. Con x=3, y=1, $Rxy$ es **F**: (3,1) no pertenece a $I(R)$.
22. Con x=3, y=1, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
23. Con x=3, y=2, $Rxy$ es **F**: (3,2) no pertenece a $I(R)$.
24. Con x=3, y=2, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
25. Con x=3, y=3, $Rxy$ es **F**: (3,3) no pertenece a $I(R)$.
26. Con x=3, y=3, el antecedente es falso: el condicional es **V**, cualquiera sea el consecuente.
27. Las instancias para y=1: V, y=2: V, y=3: V dan **V** a $\forall y\,(Rxy\to Ryx)$.
28. Las instancias para x=1: V, x=2: V, x=3: V dan **V** a $\forall x\,\forall y\,(Rxy\to Ryx)$.

**Resultado: verdadera.**

**(2)**

$$
\exists x\,Rxx
$$

1. Para descartar la existencia hay que descartar todos los candidatos.
2. Con x=1, $Rxx$ es **F**: (1,1) no pertenece a $I(R)$.
3. Con x=2, $Rxx$ es **F**: (2,2) no pertenece a $I(R)$.
4. Con x=3, $Rxx$ es **F**: (3,3) no pertenece a $I(R)$.
5. Las instancias para x=1: F, x=2: F, x=3: F dan **F** a $\exists x\,Rxx$.

**Resultado: falsa.**

**(3)**

$$
\exists x\,(Ra_{1}x\land Rxa_{1})
$$

1. Para $\exists x\,(Ra_{1}x\land Rxa_{1})$, elegí $x=2$ como testigo.
2. Con x=2, $Ra_{1}x$ es **V**: (1,2) pertenece a $I(R)$.
3. Con x=2, $Rxa_{1}$ es **V**: (2,1) pertenece a $I(R)$.
4. Con x=2, La conjunción exige ambos miembros verdaderos: V ∧ V da **V**.
5. Una instancia verdadera basta para el existencial: **V**.

**Resultado: verdadera.**
