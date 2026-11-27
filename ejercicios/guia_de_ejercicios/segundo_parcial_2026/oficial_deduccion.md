# Ejercicios oficiales · Deducción natural

En las tablas, **Abiertos** indica qué supuestos auxiliares siguen vigentes. Una línea interior deja de estar disponible cuando se cierra su supuesto. Las equivalencias se demuestran en las dos direcciones.

## D1a · Renombrar una universal

<span class="referencia">Página 26 · Ejercicio 1a</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,Px \vdash \forall y\,Py
$$

**Paso a paso: qué hacer y por qué.**

1. La conclusión empieza con ∀y: para usar I∀ necesitás demostrar P de un individuo arbitrario. Elegí a, que no aparece en la premisa.
2. La premisa afirma P de todos. Por E∀ podés obtener Pa: si todos tienen P, a también.
3. Aplicá I∀ a Pa y obtené ∀yPy. Es válido porque no usaste ninguna propiedad particular de a; la letra ligada y sólo indica qué variable recorre el dominio.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xPx | premisa | — |
| 2 | Pa | E∀1 | — |
| 3 | ∀yPy | I∀ 2 | — |

**Qué comprobar y por qué.** a no aparece en la premisa ni en ningún supuesto abierto: se puede generalizar.

## D1b · Renombrar una existencia

<span class="referencia">Página 26 · Ejercicio 1b</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,Px \vdash \exists y\,Py
$$

**Paso a paso: qué hacer y por qué.**

1. La premisa asegura que existe algún P, pero no dice quién es. Abrí el supuesto Pa con a nueva para razonar sobre ese testigo.
2. De Pa obtené ∃yPy por I∃: un caso con P alcanza para afirmar que existe un P.
3. La conclusión aún depende del supuesto Pa. Cerralo con I→ y escribí Pa → ∃yPy.
4. Aplicá E∃ a la premisa y a ese condicional. ∃yPy ya puede afirmarse fuera del supuesto porque no menciona a: no depende de cuál haya sido el testigo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx | premisa | — |
| 2 | Pa | supuesto | 2 |
| 3 | ∃yPy | I∃ 2 | 2 |
| 4 | Pa → ∃yPy | I→ 2-3 | — |
| 5 | ∃yPy | E∃ 1,4 | — |

**Qué comprobar y por qué.** No confundas la línea 3, todavía bajo supuesto, con la conclusión exterior de 5.

## D1c · Invertir dos existenciales

<span class="referencia">Página 26 · Ejercicio 1c</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,\exists y\,Pxy \vdash \exists y\,\exists x\,Pxy
$$

**Paso a paso: qué hacer y por qué.**

1. Eliminá primero el existencial exterior: suponé ∃yPay con a nueva. Todavía queda una existencia por analizar.
2. Para esa existencia interior, abrí Pab con b nueva. Ahora tenés un par concreto sobre el cual trabajar.
3. Construí la conclusión desde adentro: de Pab obtené ∃xPxb por I∃ y, de ahí, ∃y∃xPxy por I∃. El orden se elige para que y quede afuera, como pide la meta.
4. Cerrá primero Pab mediante I→ y E∃; después cerrá ∃yPay del mismo modo. Cada conclusión debe dejar de mencionar el nombre del testigo que eliminás.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x∃yPxy | premisa | — |
| 2 | ∃yPay | supuesto | 2 |
| 3 | Pab | supuesto | 2, 3 |
| 4 | ∃xPxb | I∃ 3 | 2, 3 |
| 5 | ∃y∃xPxy | I∃ 4 | 2, 3 |
| 6 | Pab → ∃y∃xPxy | I→ 3-5 | 2 |
| 7 | ∃y∃xPxy | E∃ 2,6 | 2 |
| 8 | ∃yPay → ∃y∃xPxy | I→ 2-7 | — |
| 9 | ∃y∃xPxy | E∃ 1,8 | — |

**Qué comprobar y por qué.** a y b son nombres auxiliares independientes; no presuponen objetos distintos ni autorizan identificarlos.

## D1d · Un testigo para todos

<span class="referencia">Página 26 · Ejercicio 1d</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,\forall y\,Pxy \vdash \forall y\,\exists x\,Pxy
$$

**Paso a paso: qué hacer y por qué.**

1. La premisa dice que existe un individuo relacionado con todos. Representalo con a nueva y suponé ∀yPay.
2. La conclusión exige demostrar algo para cada y. Elegí b arbitraria y aplicá E∀ al supuesto: obtenés Pab.
3. De Pab obtené ∃xPxb por I∃. Para ese destinatario b, a es un individuo que cumple la relación.
4. Aplicá I∀ sobre b para obtener ∀y∃xPxy. Se puede porque b no aparece en el supuesto ∀yPay; no dependiste de una característica particular de b.
5. Cerrá el supuesto sobre a y aplicá E∃. La conclusión ya no menciona a. La razón de fondo es que quien se relaciona con todos sirve como testigo para cada uno.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x∀yPxy | premisa | — |
| 2 | ∀yPay | supuesto | 2 |
| 3 | Pab | E∀ 2 | 2 |
| 4 | ∃xPxb | I∃ 3 | 2 |
| 5 | ∀y∃xPxy | I∀ 4 | 2 |
| 6 | ∀yPay → ∀y∃xPxy | I→ 2-5 | — |
| 7 | ∀y∃xPxy | E∃ 1,6 | — |

**Qué comprobar y por qué.** I∀ generaliza b, no a; el supuesto ∀yPay no menciona b.

## D1e · Combinar un universal y una existencia

<span class="referencia">Página 26 · Ejercicio 1e</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,Rxa, \exists x\,Rxb \vdash \exists x\,\exists y\,(Rxa \land  Ryb)
$$

**Paso a paso: qué hacer y por qué.**

1. De ∃xRxb abrí Rcb con c nueva: necesitás un individuo que se relacione con b.
2. La otra premisa dice que todos se relacionan con a. Elegí a mismo y obtené Raa por E∀. E∀ permite usar una constante ya presente.
3. Uní Raa y Rcb mediante I∧: ahora tenés los dos componentes que exige la meta.
4. Aplicá I∃ al segundo componente para obtener ∃y(Raa ∧ Ryb). Así c desaparece de la conclusión y podés cerrar su supuesto mediante I→ y E∃.
5. Introducí ∃x para obtener ∃x∃y(Rxa ∧ Ryb). a sirve como testigo de x; la a que ocupa el segundo lugar de R sigue siendo la constante de la premisa.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xRxa | premisa | — |
| 2 | ∃xRxb | premisa | — |
| 3 | Rcb | supuesto | 3 |
| 4 | Raa | E∀ 1 | 3 |
| 5 | Raa ∧ Rcb | I∧ 3,4 | 3 |
| 6 | ∃y(Raa ∧ Ryb) | I∃ 5 | 3 |
| 7 | Rcb → ∃y(Raa ∧ Ryb) | I→ 3-6 | — |
| 8 | ∃y(Raa ∧ Ryb) | E∃ 2,7 | — |
| 9 | ∃x∃y(Rxa ∧ Ryb) | I∃ 8 | — |

**Qué comprobar y por qué.** Al introducir ∃x al final, abstraés la primera aparición elegida de a: la matriz sigue conteniendo la constante a en Rxa. Sustituir a por x en sentido inverso recupera Raa.

## D1f · Negar un condicional y generalizar

<span class="referencia">Página 26 · Ejercicio 1f</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,(Ax \land  \neg Bx) \vdash \forall y\,\neg (Ay \to  By)
$$

**Paso a paso: qué hacer y por qué.**

1. La meta es universal: elegí a arbitraria. Para llegar a ∀y¬(Ay → By), primero buscá ¬(Aa → Ba).
2. Para demostrar esa negación por I¬, suponé Aa → Ba. Tenés que mostrar que ese supuesto lleva a contradicción.
3. Aplicá E∀ a la premisa y E∧ al resultado: obtenés Aa y ¬Ba.
4. De Aa → Ba y Aa obtené Ba por E→. Ba y ¬Ba producen ⊥ por E¬.
5. Cerrá el supuesto con I¬ y obtené ¬(Aa → Ba). Ahora aplicá I∀: el supuesto que mencionaba a ya está cerrado y la premisa no menciona a.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Ax ∧ ¬Bx) | premisa | — |
| 2 | Aa → Ba | supuesto | 2 |
| 3 | Aa ∧ ¬Ba | E∀ 1 | 2 |
| 4 | Aa | E∧ 3 | 2 |
| 5 | Ba | E→ 2,4 | 2 |
| 6 | ¬Ba | E∧ 3 | 2 |
| 7 | ⊥ | E¬ 5,6 | 2 |
| 8 | ¬(Aa → Ba) | I¬ 2-7 | — |
| 9 | ∀y¬(Ay → By) | I∀ 8 | — |

**Qué comprobar y por qué.** Antes de I∀, el supuesto que mencionaba a ya fue descargado.

## D1g · Construir disyunción y existencia

<span class="referencia">Página 26 · Ejercicio 1g</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists y\,(Qy \land  \neg Py) \vdash \exists x\,(\neg Px \lor  \neg Qx)
$$

**Paso a paso: qué hacer y por qué.**

1. Abrí Qa ∧ ¬Pa con a nueva: la premisa afirma que existe alguien que cumple ambas propiedades.
2. Extraé ¬Pa por E∧. Es la parte que necesitás para construir la disyunción de la meta.
3. Aplicá I∨ y obtené ¬Pa ∨ ¬Qa. Una disyunción es verdadera si al menos una de sus partes lo es; no necesitás demostrar ¬Qa.
4. Aplicá I∃: obtenés ∃x(¬Px ∨ ¬Qx). El mismo individuo a satisface la fórmula interior.
5. Cerrá el supuesto mediante I→ y aplicá E∃. Como la conclusión no menciona a, queda establecida sin depender de un nombre particular.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃y(Qy ∧ ¬Py) | premisa | — |
| 2 | Qa ∧ ¬Pa | supuesto | 2 |
| 3 | ¬Pa | E∧ 2 | 2 |
| 4 | ¬Pa ∨ ¬Qa | I∨ 3 | 2 |
| 5 | ∃x(¬Px ∨ ¬Qx) | I∃ 4 | 2 |
| 6 | (Qa ∧ ¬Pa) → ∃x(¬Px ∨ ¬Qx) | I→ 2-5 | — |
| 7 | ∃x(¬Px ∨ ¬Qx) | E∃ 1,6 | — |

**Qué comprobar y por qué.** I∨ permite añadir un disyunto sin demostrarlo: no estás afirmando ¬Qa por separado.

## D1h · Refutar una universal con un testigo

<span class="referencia">Página 26 · Ejercicio 1h</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,\neg (Px \to  Qx) \vdash \neg \forall x\,(Px \to  Qx)
$$

**Paso a paso: cómo elegir las reglas.** Para obtener ¬∀x(Px→Qx), suponé el universal. Abrí el testigo del existencial de la premisa. La instancia del universal contradice la propiedad del testigo. Obtené ⊥ fuera del supuesto del testigo mediante E∃ y cerrá I¬.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x¬(Px → Qx) | premisa | — |
| 2 | ∀x(Px → Qx) | supuesto | 2 |
| 3 | ¬(Pa → Qa) | supuesto | 2, 3 |
| 4 | Pa → Qa | E∀ 2 | 2, 3 |
| 5 | ⊥ | E¬ 3,4 | 2, 3 |
| 6 | ¬(Pa → Qa) → ⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 1,6 | 2 |
| 8 | ¬∀x(Px → Qx) | I¬ 2-7 | — |

**Qué comprobar y por qué.** Cerrá primero el supuesto del testigo y después el supuesto universal.

## D1i · Producir contradicción

<span class="referencia">Página 26 · Ejercicio 1i</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,(Px \to  Qx), \forall x\,(\neg Qx \land  (Rx \to  Px)), \forall x\,Rx \vdash \bot 
$$

**Paso a paso: cómo elegir las reglas.** Abrí el testigo de Px→Qx. Instanciá las dos universales en ese mismo nombre. De R obtené P, de P obtené Q; la otra universal también da ¬Q. Cerrá el testigo conservando ⊥.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px → Qx) | premisa | — |
| 2 | ∀x(¬Qx ∧ (Rx → Px)) | premisa | — |
| 3 | ∀xRx | premisa | — |
| 4 | Pa → Qa | supuesto | 4 |
| 5 | ¬Qa ∧ (Ra → Pa) | E∀ 2 | 4 |
| 6 | Ra → Pa | E∧ 5 | 4 |
| 7 | Ra | E∀ 3 | 4 |
| 8 | Pa | E→ 6,7 | 4 |
| 9 | Qa | E→ 4,8 | 4 |
| 10 | ¬Qa | E∧ 5 | 4 |
| 11 | ⊥ | E¬ 9,10 | 4 |
| 12 | (Pa → Qa) → ⊥ | I→ 4-11 | — |
| 13 | ⊥ | E∃ 1,12 | — |

**Qué comprobar y por qué.** La meta es ⊥: no hace falta aplicar explosión para fabricar otra fórmula.

## D1j · Casos con nombres ya presentes

<span class="referencia">Página 26 · Ejercicio 1j</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall z\,(Raz \lor  Rbz) \vdash \forall x\,\exists y\,(Ryx \lor  Ryx)
$$

**Paso a paso: cómo elegir las reglas.** La meta universal exige c arbitraria, distinta de las constantes a,b de la premisa. La instancia Rac∨Rbc abre dos casos. En cada uno duplicá el átomo por I∨ e introducí el mismo existencial. Cerrá ambos condicionales, aplicá E∨ y generalizá c.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀z(Raz ∨ Rbz) | premisa | — |
| 2 | Rac ∨ Rbc | E∀ 1 | — |
| 3 | Rac | supuesto | 3 |
| 4 | Rac ∨ Rac | I∨ 3 | 3 |
| 5 | ∃y(Ryc ∨ Ryc) | I∃ 4 | 3 |
| 6 | Rac → ∃y(Ryc ∨ Ryc) | I→ 3-5 | — |
| 7 | Rbc | supuesto | 7 |
| 8 | Rbc ∨ Rbc | I∨ 7 | 7 |
| 9 | ∃y(Ryc ∨ Ryc) | I∃ 8 | 7 |
| 10 | Rbc → ∃y(Ryc ∨ Ryc) | I→ 7-9 | — |
| 11 | ∃y(Ryc ∨ Ryc) | E∨ 2,6,10 | — |
| 12 | ∀x∃y(Ryx ∨ Ryx) | I∀ 11 | — |

**Qué comprobar y por qué.** No generalices a o b: ya son constantes de la premisa. Los dos casos deben producir exactamente ∃y(Ryc∨Ryc).

## D1k · Negar una existencia usando DN

<span class="referencia">Página 26 · Ejercicio 1k</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,\neg \neg (Ax \to  Bx) \vdash \neg \exists x\,(Ax \land  \neg Bx)
$$

**Paso a paso: cómo elegir las reglas.** Suponé ∃x(Ax∧¬Bx) y abrí su testigo c. La universal da ¬¬(Ac→Bc); DN da el condicional. Con Ac obtenés Bc, que contradice ¬Bc. Cerrá c y luego la negación exterior.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x¬¬(Ax → Bx) | premisa | — |
| 2 | ∃x(Ax ∧ ¬Bx) | supuesto | 2 |
| 3 | Ac ∧ ¬Bc | supuesto | 2, 3 |
| 4 | ¬¬(Ac → Bc) | E∀ 1 | 2, 3 |
| 5 | Ac → Bc | DN 4 | 2, 3 |
| 6 | Ac | E∧ 3 | 2, 3 |
| 7 | Bc | E→ 5,6 | 2, 3 |
| 8 | ¬Bc | E∧ 3 | 2, 3 |
| 9 | ⊥ | E¬ 7,8 | 2, 3 |
| 10 | (Ac ∧ ¬Bc) → ⊥ | I→ 3-9 | 2 |
| 11 | ⊥ | E∃ 2,10 | 2 |
| 12 | ¬∃x(Ax ∧ ¬Bx) | I¬ 2-11 | — |

**Qué comprobar y por qué.** DN se usa en el sistema clásico. Se instancia la universal dentro del bloque para que el papel del testigo quede claro.

## D1l · Todo P equivale a que no hay no-P · primera dirección

<span class="referencia">Página 26 · Ejercicio 1l</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,Px \dashv \vdash  \neg \exists x\,\neg Px
$$

**Paso a paso: cómo elegir las reglas.** En el primer sentido, un supuesto testigo no-P contradice la universal. En el segundo, para c arbitraria suponé ¬Pc; eso da la existencia prohibida. Cerrá ¬¬Pc, aplicá DN y generalizá.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xPx | premisa | — |
| 2 | ∃x¬Px | supuesto | 2 |
| 3 | ¬Pa | supuesto | 2, 3 |
| 4 | Pa | E∀ 1 | 2, 3 |
| 5 | ⊥ | E¬ 3,4 | 2, 3 |
| 6 | ¬Pa → ⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 2,6 | 2 |
| 8 | ¬∃x¬Px | I¬ 2-7 | — |

**Qué comprobar y por qué.** Para generalizar, el supuesto sobre el individuo debe estar cerrado.

## D1l-vuelta · Todo P equivale a que no hay no-P · dirección inversa

<span class="referencia">Página 26 · Ejercicio 1l</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,Px \dashv \vdash  \neg \exists x\,\neg Px
$$

**Paso a paso: cómo elegir las reglas.** En el primer sentido, un supuesto testigo no-P contradice la universal. En el segundo, para c arbitraria suponé ¬Pc; eso da la existencia prohibida. Cerrá ¬¬Pc, aplicá DN y generalizá.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ¬∃x¬Px | premisa | — |
| 2 | ¬Pa | supuesto | 2 |
| 3 | ∃x¬Px | I∃ 2 | 2 |
| 4 | ⊥ | E¬ 1,3 | 2 |
| 5 | ¬¬Pa | I¬ 2-4 | — |
| 6 | Pa | DN 5 | — |
| 7 | ∀xPx | I∀ 6 | — |

**Qué comprobar y por qué.** Para generalizar, el supuesto sobre el individuo debe estar cerrado.

## D1m · Existe P equivale a no todos no-P · primera dirección

<span class="referencia">Página 26 · Ejercicio 1m</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,Px \dashv \vdash  \neg \forall x\,\neg Px
$$

**Paso a paso: cómo elegir las reglas.** Primer sentido: suponé ∀x¬Px y contradecilo con el testigo P. Segundo: suponé que no existe P; para a arbitraria, Pa produciría la existencia prohibida. Así obtenés ∀x¬Px, contradicción; cerrá y aplicá DN.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx | premisa | — |
| 2 | ∀x¬Px | supuesto | 2 |
| 3 | Pa | supuesto | 2, 3 |
| 4 | ¬Pa | E∀ 2 | 2, 3 |
| 5 | ⊥ | E¬ 3,4 | 2, 3 |
| 6 | Pa → ⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 1,6 | 2 |
| 8 | ¬∀x¬Px | I¬ 2-7 | — |

**Qué comprobar y por qué.** El segundo sentido usa razonamiento clásico. Hay dos negaciones que descargar en niveles distintos.

## D1m-vuelta · Existe P equivale a no todos no-P · dirección inversa

<span class="referencia">Página 26 · Ejercicio 1m</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,Px \dashv \vdash  \neg \forall x\,\neg Px
$$

**Paso a paso: cómo elegir las reglas.** Primer sentido: suponé ∀x¬Px y contradecilo con el testigo P. Segundo: suponé que no existe P; para a arbitraria, Pa produciría la existencia prohibida. Así obtenés ∀x¬Px, contradicción; cerrá y aplicá DN.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ¬∀x¬Px | premisa | — |
| 2 | ¬∃xPx | supuesto | 2 |
| 3 | Pa | supuesto | 2, 3 |
| 4 | ∃xPx | I∃ 3 | 2, 3 |
| 5 | ⊥ | E¬ 2,4 | 2, 3 |
| 6 | ¬Pa | I¬ 3-5 | 2 |
| 7 | ∀x¬Px | I∀ 6 | 2 |
| 8 | ⊥ | E¬ 1,7 | 2 |
| 9 | ¬¬∃xPx | I¬ 2-8 | — |
| 10 | ∃xPx | DN 9 | — |

**Qué comprobar y por qué.** El segundo sentido usa razonamiento clásico. Hay dos negaciones que descargar en niveles distintos.

## D1n · Todo no-P equivale a que no existe P · primera dirección

<span class="referencia">Página 26 · Ejercicio 1n</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,\neg Px \dashv \vdash  \neg \exists x\,Px
$$

**Paso a paso: cómo elegir las reglas.** Primer sentido: un testigo P contradice ∀x¬Px. Segundo: para a arbitraria, suponer Pa contradice ¬∃xPx; obtené ¬Pa y generalizá.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x¬Px | premisa | — |
| 2 | ∃xPx | supuesto | 2 |
| 3 | Pa | supuesto | 2, 3 |
| 4 | ¬Pa | E∀ 1 | 2, 3 |
| 5 | ⊥ | E¬ 3,4 | 2, 3 |
| 6 | Pa → ⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 2,6 | 2 |
| 8 | ¬∃xPx | I¬ 2-7 | — |

**Qué comprobar y por qué.** Estas dos direcciones no necesitan DN: la meta intermedia ya es una negación.

## D1n-vuelta · Todo no-P equivale a que no existe P · dirección inversa

<span class="referencia">Página 26 · Ejercicio 1n</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,\neg Px \dashv \vdash  \neg \exists x\,Px
$$

**Paso a paso: cómo elegir las reglas.** Primer sentido: un testigo P contradice ∀x¬Px. Segundo: para a arbitraria, suponer Pa contradice ¬∃xPx; obtené ¬Pa y generalizá.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ¬∃xPx | premisa | — |
| 2 | Pa | supuesto | 2 |
| 3 | ∃xPx | I∃ 2 | 2 |
| 4 | ⊥ | E¬ 1,3 | 2 |
| 5 | ¬Pa | I¬ 2-4 | — |
| 6 | ∀x¬Px | I∀ 5 | — |

**Qué comprobar y por qué.** Estas dos direcciones no necesitan DN: la meta intermedia ya es una negación.

## D1ñ · Existe no-P equivale a no todos P · primera dirección

<span class="referencia">Página 26 · Ejercicio 1ñ</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,\neg Px \dashv \vdash  \neg \forall x\,Px
$$

**Paso a paso: cómo elegir las reglas.** Primer sentido: el testigo no-P contradice un universal P supuesto. Segundo: negá provisionalmente la meta ∃x¬Px; eso obliga a Pa para a arbitraria mediante DN, y por tanto a ∀xPx, contra la premisa.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x¬Px | premisa | — |
| 2 | ∀xPx | supuesto | 2 |
| 3 | ¬Pa | supuesto | 2, 3 |
| 4 | Pa | E∀ 2 | 2, 3 |
| 5 | ⊥ | E¬ 3,4 | 2, 3 |
| 6 | ¬Pa → ⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 1,6 | 2 |
| 8 | ¬∀xPx | I¬ 2-7 | — |

**Qué comprobar y por qué.** El segundo sentido usa dos aplicaciones de DN: una para Pa y otra para la existencia final.

## D1ñ-vuelta · Existe no-P equivale a no todos P · dirección inversa

<span class="referencia">Página 26 · Ejercicio 1ñ</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\exists x\,\neg Px \dashv \vdash  \neg \forall x\,Px
$$

**Paso a paso: cómo elegir las reglas.** Primer sentido: el testigo no-P contradice un universal P supuesto. Segundo: negá provisionalmente la meta ∃x¬Px; eso obliga a Pa para a arbitraria mediante DN, y por tanto a ∀xPx, contra la premisa.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ¬∀xPx | premisa | — |
| 2 | ¬∃x¬Px | supuesto | 2 |
| 3 | ¬Pa | supuesto | 2, 3 |
| 4 | ∃x¬Px | I∃ 3 | 2, 3 |
| 5 | ⊥ | E¬ 2,4 | 2, 3 |
| 6 | ¬¬Pa | I¬ 3-5 | 2 |
| 7 | Pa | DN 6 | 2 |
| 8 | ∀xPx | I∀ 7 | 2 |
| 9 | ⊥ | E¬ 1,8 | 2 |
| 10 | ¬¬∃x¬Px | I¬ 2-9 | — |
| 11 | ∃x¬Px | DN 10 | — |

**Qué comprobar y por qué.** El segundo sentido usa dos aplicaciones de DN: una para Pa y otra para la existencia final.

## D1o · Existencia, condicional y eliminación de disyunción

<span class="referencia">Página 26 · Ejercicio 1o</span>

**Enunciado:** pruebe el siguiente hecho utilizando el sistema de Deducción Natural.

$$
\forall x\,(Px \to  (Qx \lor  Rx)), \exists x\,(\neg Qx \land  Px) \vdash \exists x\,Rx
$$

**Paso a paso: cómo elegir las reglas.** Abrí un testigo c con ¬Qc∧Pc. La universal da Pc→(Qc∨Rc). Ya tenés Pc, así que obtenés Qc∨Rc. Bajo Qc hay contradicción y EFSQ da Rc; bajo Rc basta repetir. E∨ reúne ambos casos; I∃ y E∃ cierran el trabajo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → (Qx ∨ Rx)) | premisa | — |
| 2 | ∃x(¬Qx ∧ Px) | premisa | — |
| 3 | ¬Qc ∧ Pc | supuesto | 3 |
| 4 | Pc → (Qc ∨ Rc) | E∀ 1 | 3 |
| 5 | ¬Qc | E∧ 3 | 3 |
| 6 | Pc | E∧ 3 | 3 |
| 7 | Qc ∨ Rc | E→ 4,6 | 3 |
| 8 | Qc | supuesto | 3, 8 |
| 9 | ⊥ | E¬ 8,5 | 3, 8 |
| 10 | Rc | EFSQ 9 | 3, 8 |
| 11 | Qc → Rc | I→ 8-10 | 3 |
| 12 | Rc | supuesto | 3, 12 |
| 13 | Rc | Rep 12 | 3, 12 |
| 14 | Rc → Rc | I→ 12-13 | 3 |
| 15 | Rc | E∨ 7,11,14 | 3 |
| 16 | ∃xRx | I∃ 15 | 3 |
| 17 | (¬Qc ∧ Pc) → ∃xRx | I→ 3-16 | — |
| 18 | ∃xRx | E∃ 2,17 | — |

**Qué comprobar y por qué.** No uses silogismo disyuntivo sin desarrollarlo si sólo están autorizadas las reglas básicas. La prueba muestra los dos casos y la explosión.

<span id="argumentos-castellano"></span>

## Formalización y prueba de argumentos en castellano

En cada argumento, identificá primero las premisas y la conclusión. El diccionario permite traducirlas; después, las reglas justifican el paso de las premisas a la conclusión.

## D2a · Guillermo: dos condicionales anidados

<span class="referencia">Página 21 · Formalización 6a; página 26 · Deducción 2a</span>

**Enunciado:** Todos los niños son traviesos. Por ende, si Guillermo es un niño, entonces, si todos los seres traviesos son adorables, Guillermo es adorable.

**Tarea:** muestre que existe una derivación de la conclusión a partir de las premisas.

**Diccionario:** Dominio personas; g: Guillermo; Nx: niño; Tx: travieso; Ax: adorable.

**Formalización del argumento**

$$
\forall x\,(Nx \to  Tx) \vdash Ng \to  (\forall x\,(Tx \to  Ax) \to  Ag)
$$

**Paso a paso: cómo elegir las reglas.** La conclusión tiene dos →: abrí Ng, después ∀x(Tx→Ax). Instanciá las universales en g, encadená los dos condicionales y cerrá en orden inverso.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Nx → Tx) | premisa | — |
| 2 | Ng | supuesto | 2 |
| 3 | ∀x(Tx → Ax) | supuesto | 2, 3 |
| 4 | Ng → Tg | E∀ 1 | 2, 3 |
| 5 | Tg | E→ 4,2 | 2, 3 |
| 6 | Tg → Ag | E∀ 3 | 2, 3 |
| 7 | Ag | E→ 6,5 | 2, 3 |
| 8 | ∀x(Tx → Ax) → Ag | I→ 3-7 | 2 |
| 9 | Ng → (∀x(Tx → Ax) → Ag) | I→ 2-8 | — |

**Qué comprobar y por qué.** g es un nombre del enunciado; no hay I∀ sobre g. Los dos supuestos de la conclusión deben quedar descargados.

## D2b · Genios y compositores

<span class="referencia">Página 21 · Formalización 6b; página 26 · Deducción 2b</span>

**Enunciado:** Si existe algún genio, todos los grandes compositores son genios. Si alguien es temperamental, todos los genios son temperamentales. Por tanto, si alguien es un genio temperamental, todos los grandes compositores son temperamentales.

**Tarea:** muestre que existe una derivación de la conclusión a partir de las premisas.

**Diccionario:** Dominio personas; Gx: genio; Cx: gran compositor; Tx: temperamental.

**Formalización del argumento**

$$
\exists x\,Gx \to  \forall x\,(Cx \to  Gx), \exists x\,Tx \to  \forall x\,(Gx \to  Tx) \vdash \exists x\,(Gx \land  Tx) \to  \forall x\,(Cx \to  Tx)
$$

**Paso a paso: cómo elegir las reglas.** Suponé la existencia del antecedente y abrí su testigo c. Separá Gc y Tc e introducí dos existencias; cada una activa una premisa condicional. Eliminá el testigo obteniendo fuera del supuesto la conjunción de esas existencias. Después tomá d arbitraria: si Cd, las universales dan Gd y Td. Cerrá Cd→Td, generalizá y cerrá el condicional exterior.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xGx → ∀x(Cx → Gx) | premisa | — |
| 2 | ∃xTx → ∀x(Gx → Tx) | premisa | — |
| 3 | ∃x(Gx ∧ Tx) | supuesto | 3 |
| 4 | Gc ∧ Tc | supuesto | 3, 4 |
| 5 | Gc | E∧ 4 | 3, 4 |
| 6 | Tc | E∧ 4 | 3, 4 |
| 7 | ∃xGx | I∃ 5 | 3, 4 |
| 8 | ∃xTx | I∃ 6 | 3, 4 |
| 9 | ∃xGx ∧ ∃xTx | I∧ 7,8 | 3, 4 |
| 10 | (Gc ∧ Tc) → (∃xGx ∧ ∃xTx) | I→ 4-9 | 3 |
| 11 | ∃xGx ∧ ∃xTx | E∃ 3,10 | 3 |
| 12 | ∃xGx | E∧ 11 | 3 |
| 13 | ∃xTx | E∧ 11 | 3 |
| 14 | ∀x(Cx → Gx) | E→ 1,12 | 3 |
| 15 | ∀x(Gx → Tx) | E→ 2,13 | 3 |
| 16 | Cd | supuesto | 3, 16 |
| 17 | Cd → Gd | E∀ 14 | 3, 16 |
| 18 | Gd | E→ 17,16 | 3, 16 |
| 19 | Gd → Td | E∀ 15 | 3, 16 |
| 20 | Td | E→ 19,18 | 3, 16 |
| 21 | Cd → Td | I→ 16-20 | 3 |
| 22 | ∀x(Cx → Tx) | I∀ 21 | 3 |
| 23 | ∃x(Gx ∧ Tx) → ∀x(Cx → Tx) | I→ 3-22 | — |

**Qué comprobar y por qué.** c es testigo; d es arbitraria. Al llegar a I∀, ningún supuesto abierto contiene d. Las dos existencias se obtienen del mismo testigo, pero luego ya no dependen de su nombre.

## D2c · Estudiosos, psicólogos e inseguridad

<span class="referencia">Página 21 · Formalización 6c; página 26 · Deducción 2c</span>

**Enunciado:** Ninguna persona insegura es psicóloga. Todos los estudiosos de la conducta son psicólogos. Por tanto, ningún estudioso de la conducta es una persona insegura.

**Tarea:** muestre que existe una derivación de la conclusión a partir de las premisas.

**Diccionario:** Dominio personas; Ix: persona insegura; Px: psicóloga; Ex: estudiosa de la conducta. I representa “persona insegura”.

**Formalización del argumento**

$$
\neg \exists x\,(Ix \land  Px), \forall x\,(Ex \to  Px) \vdash \neg \exists x\,(Ex \land  Ix)
$$

**Paso a paso: cómo elegir las reglas.** La meta niega una existencia: suponé que hay un estudioso inseguro. Abrí Ec∧Ic. La universal da Pc; Ic∧Pc produce la existencia prohibida por la primera premisa. Cerrá el testigo conservando ⊥ y después negá el supuesto exterior.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ¬∃x(Ix ∧ Px) | premisa | — |
| 2 | ∀x(Ex → Px) | premisa | — |
| 3 | ∃x(Ex ∧ Ix) | supuesto | 3 |
| 4 | Ec ∧ Ic | supuesto | 3, 4 |
| 5 | Ec | E∧ 4 | 3, 4 |
| 6 | Ic | E∧ 4 | 3, 4 |
| 7 | Ec → Pc | E∀ 2 | 3, 4 |
| 8 | Pc | E→ 7,5 | 3, 4 |
| 9 | Ic ∧ Pc | I∧ 6,8 | 3, 4 |
| 10 | ∃x(Ix ∧ Px) | I∃ 9 | 3, 4 |
| 11 | ⊥ | E¬ 10,1 | 3, 4 |
| 12 | (Ec ∧ Ic) → ⊥ | I→ 4-11 | 3 |
| 13 | ⊥ | E∃ 3,12 | 3 |
| 14 | ¬∃x(Ex ∧ Ix) | I¬ 3-13 | — |

**Qué comprobar y por qué.** El diccionario cambió explícitamente, no la estructura del argumento. La contradicción debe ser entre la misma fórmula y su negación.

## D2d · Por qué los parapsicólogos no son psicólogos

<span class="referencia">Página 21 · Formalización 6d; página 26 · Deducción 2d</span>

**Enunciado:** Los parapsicólogos no son conductistas. Ningún psicólogo es competente en cuestiones extrasensoriales. Los que no son conductistas son competentes en cuestiones extrasensoriales. Por tanto, los parapsicólogos no son psicólogos.

**Tarea:** muestre que existe una derivación de la conclusión a partir de las premisas.

**Diccionario:** Dominio personas; Px: parapsicólogo; Cx: conductista; Sx: psicólogo; Ex: competente en cuestiones extrasensoriales.

**Formalización del argumento**

$$
\forall x\,(Px \to  \neg Cx), \neg \exists x\,(Sx \land  Ex), \forall x\,(\neg Cx \to  Ex) \vdash \forall x\,(Px \to  \neg Sx)
$$

**Paso a paso: cómo elegir las reglas.** Tomá c arbitraria y suponé Pc. Obtené ¬Cc y después Ec. Para demostrar ¬Sc, suponé Sc: Sc∧Ec contradice que no haya psicólogos competentes. Cerrá ¬Sc, el condicional y el universal.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → ¬Cx) | premisa | — |
| 2 | ¬∃x(Sx ∧ Ex) | premisa | — |
| 3 | ∀x(¬Cx → Ex) | premisa | — |
| 4 | Pc | supuesto | 4 |
| 5 | Pc → ¬Cc | E∀ 1 | 4 |
| 6 | ¬Cc | E→ 5,4 | 4 |
| 7 | ¬Cc → Ec | E∀ 3 | 4 |
| 8 | Ec | E→ 7,6 | 4 |
| 9 | Sc | supuesto | 4, 9 |
| 10 | Sc ∧ Ec | I∧ 9,8 | 4, 9 |
| 11 | ∃x(Sx ∧ Ex) | I∃ 10 | 4, 9 |
| 12 | ⊥ | E¬ 11,2 | 4, 9 |
| 13 | ¬Sc | I¬ 9-12 | 4 |
| 14 | Pc → ¬Sc | I→ 4-13 | — |
| 15 | ∀x(Px → ¬Sx) | I∀ 14 | — |

**Qué comprobar y por qué.** La contradicción debe reunir psicología y competencia: Sc∧Ec, exactamente las propiedades que la premisa declara incompatibles.

## D2e · Ejecutivos y poetas: dos testigos separados

<span class="referencia">Página 22 · Formalización 6e; página 26 · Deducción 2e</span>

**Enunciado:** Todo ejecutivo que sea un poeta es una persona imaginativa. Toda persona imaginativa es amante del riesgo. Si algún amante del riesgo no gusta de la poesía, ningún poeta es amante del riesgo. En conclusión, si hay alguna persona imaginativa a la que no le guste la poesía, ningún ejecutivo es poeta.

**Tarea:** muestre que existe una derivación de la conclusión a partir de las premisas.

**Diccionario:** Dominio personas; Ex: ejecutivo; Px: poeta; Ix: imaginativo; Ax: amante del riesgo; Gx: gusta de la poesía.

**Formalización del argumento**

$$
\forall x\,((Ex \land  Px) \to  Ix), \forall x\,(Ix \to  Ax), \exists x\,(Ax \land  \neg Gx) \to  \neg \exists x\,(Px \land  Ax) \vdash \exists x\,(Ix \land  \neg Gx) \to  \neg \exists x\,(Ex \land  Px)
$$

**Paso a paso: cómo elegir las reglas.** Suponé la existencia inicial. Con su testigo c obtené un amante del riesgo que no gusta de poesía; obtené esa existencia fuera del supuesto y activá la tercera premisa. Para negar que exista un ejecutivo poeta, suponé que existe y abrí otro testigo d. Éste sería poeta y amante del riesgo, contradicción. Cerrá d, la negación y el condicional exterior.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x((Ex ∧ Px) → Ix) | premisa | — |
| 2 | ∀x(Ix → Ax) | premisa | — |
| 3 | ∃x(Ax ∧ ¬Gx) → ¬∃x(Px ∧ Ax) | premisa | — |
| 4 | ∃x(Ix ∧ ¬Gx) | supuesto | 4 |
| 5 | Ic ∧ ¬Gc | supuesto | 4, 5 |
| 6 | Ic | E∧ 5 | 4, 5 |
| 7 | ¬Gc | E∧ 5 | 4, 5 |
| 8 | Ic → Ac | E∀ 2 | 4, 5 |
| 9 | Ac | E→ 8,6 | 4, 5 |
| 10 | Ac ∧ ¬Gc | I∧ 9,7 | 4, 5 |
| 11 | ∃x(Ax ∧ ¬Gx) | I∃ 10 | 4, 5 |
| 12 | (Ic ∧ ¬Gc) → ∃x(Ax ∧ ¬Gx) | I→ 5-11 | 4 |
| 13 | ∃x(Ax ∧ ¬Gx) | E∃ 4,12 | 4 |
| 14 | ¬∃x(Px ∧ Ax) | E→ 3,13 | 4 |
| 15 | ∃x(Ex ∧ Px) | supuesto | 4, 15 |
| 16 | Ed ∧ Pd | supuesto | 4, 15, 16 |
| 17 | Ed ∧ Pd → Id | E∀ 1 | 4, 15, 16 |
| 18 | Id | E→ 17,16 | 4, 15, 16 |
| 19 | Id → Ad | E∀ 2 | 4, 15, 16 |
| 20 | Ad | E→ 19,18 | 4, 15, 16 |
| 21 | Pd | E∧ 16 | 4, 15, 16 |
| 22 | Pd ∧ Ad | I∧ 21,20 | 4, 15, 16 |
| 23 | ∃x(Px ∧ Ax) | I∃ 22 | 4, 15, 16 |
| 24 | ⊥ | E¬ 23,14 | 4, 15, 16 |
| 25 | (Ed ∧ Pd) → ⊥ | I→ 16-24 | 4, 15 |
| 26 | ⊥ | E∃ 15,25 | 4, 15 |
| 27 | ¬∃x(Ex ∧ Px) | I¬ 15-26 | 4 |
| 28 | ∃x(Ix ∧ ¬Gx) → ¬∃x(Ex ∧ Px) | I→ 4-27 | — |

**Qué comprobar y por qué.** El testigo de imaginación no se identifica con el de ejecutivo-poeta. c y d desaparecen de las conclusiones que quedan fuera de sus supuestos. La conjunción inicial de cada testigo se descompone antes de usarla.
