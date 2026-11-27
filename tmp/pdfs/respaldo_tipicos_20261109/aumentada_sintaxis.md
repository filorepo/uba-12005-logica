# El lenguaje de LPO · Sintaxis

La abreviatura de la guía permite usar A para predicados de distinta aridad. A unario y A binario cuentan como símbolos diferentes. Se conservan las expresiones mal formadas para diagnosticar sus defectos.



## Sintaxis · Ejercicio 1 · Página 17–18

**Consigna:** ¿Cuáles de las siguientes son fórmulas de LPO? Si no lo son, indique por qué. En caso de que lo sean, especifique su árbol constructivo, signo principal, alcance de los cuantificadores, si es abierta o cerrada (y por qué) y cantidad de letras de predicado.

<span data-original="S1a"></span>

### a) Analizar Aaa

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
Aaa
$$

1. Es una fórmula atómica cerrada.
2. A es binaria y sus argumentos son dos apariciones de la constante a.
3. No tiene conectiva ni cuantificador principal.
4. Árbol: un único nodo Aaa.
5. Un predicado distinto.

<span data-original="S1b"></span>

### b) Analizar ∀x(Ax∨¬Ax)

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\forall x\,(Ax\lor \neg Ax)
$$

1. Es fórmula cerrada.
2. Principal ∀x; alcance Ax∨¬Ax.
3. Ambas x están ligadas.
4. Un predicado distinto, dos apariciones.

```text
∀x(Ax∨¬Ax)
└── Ax∨¬Ax
    ├── Ax
    └── ¬Ax
        └── Ax
```

<span data-original="S1c"></span>

### c) Analizar x∧Aa

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
x\land Aa
$$

1. No es fórmula: ∧ necesita dos fórmulas y x es un término.
2. No corresponde atribuirle un árbol constructivo completo como fórmula ni clasificarla en abierta/cerrada.

<span data-original="S1d"></span>

### d) Analizar ∃x(Ab∧Cb)

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\exists x\,(Ab\land Cb)
$$

1. Es fórmula cerrada.
2. Principal ∃x; alcance Ab∧Cb.
3. El cuantificador es vacuo: no hay x en la matriz. b es constante.
4. Dos predicados distintos.

```text
∃x(Ab∧Cb)
└── Ab∧Cb
    ├── Ab
    └── Cb
```

<span data-original="S1e"></span>

### e) Analizar Aa∧Aaa

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
Aa\land Aaa
$$

1. Es fórmula cerrada bajo la convención de la fuente.
2. Principal ∧.
3. Dos predicados distintos: A unaria y A binaria.
4. Ningún cuantificador ni variable libre.

```text
Aa∧Aaa
├── Aa
└── Aaa
```

<span data-original="S1f"></span>

### f) Analizar ∀x∃y((Ax∧∃x)→(Aya∨Ax))

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\forall x\,\exists y\,((Ax\land \exists x\,)\to (Aya\lor Ax))
$$

1. No es fórmula: el ∃x que aparece como segundo componente de Ax∧∃x carece de matriz.
2. El defecto ya está en esa conjunción; no se repara interpretando el resto como alcance del cuantificador, porque los paréntesis cierran ese componente.

<span data-original="S1g"></span>

### g) Analizar ∀x∃y((Axa∧Ax)→(Axax∨Ax))

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\forall x\,\exists y\,((Axa\land Ax)\to (Axax\lor Ax))
$$

1. Es fórmula cerrada bajo la convención de aridades.
2. Principal ∀x; alcance ∃y((Axa∧Ax)→(Axax∨Ax)). ∃y alcanza (Axa∧Ax)→(Axax∨Ax) y es vacuo.
3. Todas las x están ligadas por ∀x.
4. Tres predicados distintos: A unaria, binaria y ternaria.

```text
∀x∃y((Axa∧Ax)→(Axax∨Ax))
└── ∃y((Axa∧Ax)→(Axax∨Ax))
    └── (Axa∧Ax)→(Axax∨Ax)
        ├── Axa∧Ax
        │   ├── Axa
        │   └── Ax
        └── Axax∨Ax
            ├── Axax
            └── Ax
```

<span data-original="S1h"></span>

### h) Analizar Mx∧∃xBx

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
Mx\land \exists x\,Bx
$$

1. Es fórmula abierta.
2. Principal ∧; ∃x alcanza sólo Bx.
3. La primera x está libre y la segunda ligada.
4. Dos predicados distintos.

```text
Mx∧∃xBx
├── Mx
└── ∃xBx
    └── Bx
```

<span data-original="S1i"></span>

### i) Analizar ¬∃x(Fx∧((Gx∨Fy)∧Fz))→∀x∀zFb

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\neg \exists x\,(Fx\land ((Gx\lor Fy)\land Fz))\to \forall x\,\forall z\,Fb
$$

1. Es fórmula abierta.
2. Principal →.
3. A la izquierda, ∃x alcanza Fx∧((Gx∨Fy)∧Fz), liga las x y deja libres y,z.
4. A la derecha, ∀x alcanza ∀zFb y ∀z alcanza Fb; ambos son vacuos.
5. Dos predicados distintos, F y G.
6. Los cuantificadores de la derecha no cierran las variables de la izquierda.

```text
¬∃x(Fx∧((Gx∨Fy)∧Fz))→∀x∀zFb
├── ¬∃x(Fx∧((Gx∨Fy)∧Fz))
│   └── ∃x(Fx∧((Gx∨Fy)∧Fz))
│       └── Fx∧((Gx∨Fy)∧Fz)
│           ├── Fx
│           └── (Gx∨Fy)∧Fz
│               ├── Gx∨Fy
│               │   ├── Gx
│               │   └── Fy
│               └── Fz
└── ∀x∀zFb
    └── ∀zFb
        └── Fb
```

<span data-original="S1j"></span>

### j) Analizar Pa∧∀x¬∀y¬∃z¬(Bxz∨Bzy)

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
Pa\land \forall x\,\neg \forall y\,\neg \exists z\,\neg (Bxz\lor Bzy)
$$

1. Es fórmula cerrada.
2. Principal ∧. ∀x alcanza ¬∀y¬∃z¬(Bxz∨Bzy); ∀y alcanza ¬∃z¬(Bxz∨Bzy); ∃z alcanza ¬(Bxz∨Bzy). x,y,z quedan ligadas.
3. Dos predicados distintos: P unario y B binario.

```text
Pa∧∀x¬∀y¬∃z¬(Bxz∨Bzy)
├── Pa
└── ∀x¬∀y¬∃z¬(Bxz∨Bzy)
    └── ¬∀y¬∃z¬(Bxz∨Bzy)
        └── ∀y¬∃z¬(Bxz∨Bzy)
            └── ¬∃z¬(Bxz∨Bzy)
                └── ∃z¬(Bxz∨Bzy)
                    └── ¬(Bxz∨Bzy)
                        └── Bxz∨Bzy
                            ├── Bxz
                            └── Bzy
```

<span data-original="S1k"></span>

### k) Analizar ¬∀x→(Ax∨Bx)

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\neg \forall x\,\to (Ax\lor Bx)
$$

1. No es fórmula: ∀x carece de matriz; el signo → no puede iniciar una fórmula.
2. No confundas un cuantificador suelto con una afirmación susceptible de ser negada.

<span data-original="S1l"></span>

### l) Analizar ∀yFy∧(Gy→Pay)

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
\forall y\,Fy\land (Gy\to Pay)
$$

1. Es fórmula abierta.
2. Principal ∧. ∀y alcanza sólo Fy.
3. La y de Fy está ligada; las de Gy y Pay están libres.
4. Tres predicados distintos: F y G unarios, P binario.

```text
∀yFy∧(Gy→Pay)
├── ∀yFy
│   └── Fy
└── Gy→Pay
    ├── Gy
    └── Pay
```

<span data-original="S1m"></span>

### m) Analizar (Py→∃xPab)→∀yFz

**Enunciado:** ¿Es la siguiente expresión una fórmula de LPO? Si no lo es, indique por qué. Si lo es, especifique su árbol constructivo, signo principal, alcance de sus cuantificadores, si es abierta o cerrada (y por qué) y la cantidad de letras de predicado.

$$
(Py\to \exists x\,Pab)\to \forall y\,Fz
$$

1. Es fórmula abierta.
2. Principal → exterior. ∃x alcanza Pab y es vacuo; ∀y alcanza Fz y también es vacuo. y en Py y z en Fz están libres.
3. Tres predicados distintos: P unario, P binario y F unario.

```text
(Py→∃xPab)→∀yFz
├── Py→∃xPab
│   ├── Py
│   └── ∃xPab
│       └── Pab
└── ∀yFz
    └── Fz
```

<span data-extra="V76" data-group="s1" data-number="1"></span>

### extra-1) Un cuantificador en cada rama

**Enunciado:** Analice ∀x(Px→Rxy)∧∃yQy: árbol, signo principal, alcance y variables libres. Calcule además [a/y].

1. El signo principal es ∧. La izquierda es una universal sobre Px→Rxy; la derecha, una existencia sobre Qy.

2. La y de Rxy está libre: el ∃y de la derecha no alcanza la rama izquierda. Las x de la izquierda y la y de Qy están ligadas. La fórmula es abierta.

3. Hay tres predicados distintos: P y Q unarios, R binario.

4. Al sustituir a por y sólo cambia la aparición libre: ∀x(Px→Rxa)∧∃yQy.

```text
∀x(Px→Rxy)∧∃yQy
├── ∀x(Px→Rxy)
│   └── Px→Rxy
│       ├── Px
│       └── Rxy
└── ∃yQy
    └── Qy
```

<span data-extra="V78" data-group="s1" data-number="2"></span>

### extra-2) La aridad y el argumento que falta

**Enunciado:** En un lenguaje con R binario y P unario, determine si ∀x(Rx→Px) es fórmula. Si no, indique el defecto y muestre dos reparaciones posibles.

1. El universal necesita una matriz que sea fórmula. Para construir Rx→Px, ambos componentes deberían ser fórmulas.

2. Px está bien formado, pero Rx tiene un solo argumento y R requiere dos. La expresión completa no es fórmula.

3. Dos reparaciones posibles son ∀x(Rxa→Px) y ∀x(Rxx→Px). Son fórmulas diferentes: una relaciona x con a y otra consigo mismo. No se puede elegir cuál expresa la intención sin más información.

<span data-extra="V79" data-group="s1" data-number="3"></span>

### extra-3) Un cuantificador vacuo dentro de otro

**Enunciado:** Analice ∀x∃y(Px∧Rxx). Indique signo principal, alcances, variables libres y subfórmulas distintas.

1. El constructor exterior es ∀x y su alcance es ∃y(Px∧Rxx). El alcance de ∃y es Px∧Rxx.

2. No aparece y en la matriz: el existencial es vacuo. Todas las x quedan ligadas por ∀x. La fórmula es cerrada.

3. Al desarmar el árbol obtenés cinco subfórmulas distintas: la completa, ∃y(Px∧Rxx), Px∧Rxx, Px y Rxx.

4. Hay dos predicados distintos, P unario y R binario. Que y no aparezca no vuelve mal formada a la fórmula.

```text
∀x∃y(Px∧Rxx)
└── ∃y(Px∧Rxx)
    └── Px∧Rxx
        ├── Px
        └── Rxx
```


## Sintaxis · Ejercicio 2 · Página 18

**Consigna:** Indique si los siguientes enunciados son verdaderos o falsos justificando brevemente su respuesta.

<span data-original="S2a"></span>

### a) Conservar la validez proposicional

**Enunciado:** Indique si el siguiente enunciado es verdadero o falso justificando brevemente: «Existen argumentos que son válidos en el lenguaje de la lógica proposicional pero cuya traducción al lenguaje de la lógica de predicados resulta inválida.».

1. Una traducción debe ser uniforme: cada letra proposicional se reemplaza siempre por la misma fórmula y se conservan las conectivas.

2. Falso. Una inferencia válida por su forma proposicional conserva esa forma al sustituir sus letras. La lógica de predicados permite analizar además argumentos cuya validez depende de cuantificadores.

<span data-original="S2b"></span>

### b) Fórmula no significa oración

**Enunciado:** Indique si el siguiente enunciado es verdadero o falso justificando brevemente: «Toda fórmula del lenguaje de la lógica de predicados es una oración.».

1. Una oración es una fórmula sin variables libres. Revisá si la afirmación excluye fórmulas abiertas.

2. Falso: Px es fórmula, pero x queda libre. No es oración.

<span data-original="S2c"></span>

### c) Alcance dentro de una conjunción

**Enunciado:** Indique si el siguiente enunciado es verdadero o falso justificando brevemente: «El alcance de la aparición del cuantificador ∀y en la fórmula ∃xPax∧(∀yPy∧Ay) es la subfórmula Py∧Ay.».

1. La conjunción interior une ∀yPy con Ay; los paréntesis no están inmediatamente después del cuantificador.

2. Falso: ∀y alcanza sólo Py. La y de Ay queda libre.

<span data-original="S2d"></span>

### d) Condiciones de la ligadura

**Enunciado:** Indique si el siguiente enunciado es verdadero o falso justificando brevemente: «Para que una aparición de una variable x esté ligada por un cuantificador basta que aparezca bajo su alcance.».

1. Además del alcance, el cuantificador debe ligar esa misma variable y no quedar desplazado por uno interior de la misma variable.

2. Falso: en ∀yPx, x está dentro del alcance, pero sigue libre. En ∀x∃xPx la x del átomo está ligada por el existencial interior.

<span data-extra="N-S2-1" data-group="s2" data-number="1"></span>

### extra-1) Una oración con cuantificador vacuo

**Enunciado:** Indique si es verdadero o falso y justifique: «Toda fórmula que contiene ∃x tiene al menos una aparición de x en su matriz.»

1. Falso. En ∃xPa, la matriz Pa no contiene x y es una fórmula.

2. El cuantificador es vacuo, pero la regla de formación permite anteponerlo. No confundas “no liga ninguna aparición” con “mal formado”.

<span data-extra="N-S2-2" data-group="s2" data-number="2"></span>

### extra-2) Una variable ligada no abre la fórmula

**Enunciado:** Indique si es verdadero o falso y justifique: «Si una fórmula contiene una variable, entonces es abierta.»

1. Falso: ∀xPx contiene la variable x, pero su aparición en Px está ligada.

2. Para decidir apertura buscá apariciones libres, no sólo letras de variable. ∀xPx es una oración.

<span data-extra="N-S2-3" data-group="s2" data-number="3"></span>

### extra-3) La negación conserva las variables libres

**Enunciado:** Indique si es verdadero o falso y justifique: «A y ¬A tienen las mismas variables libres.»

1. Verdadero. La negación no liga variables ni cambia el alcance de los cuantificadores dentro de A.

2. Por ejemplo, Rxy y ¬Rxy conservan x,y libres; ∀xPx y ¬∀xPx no tienen ninguna.

<span data-extra="N-S2-4" data-group="s2" data-number="4"></span>

### extra-4) Cambiar un nombre ligado puede capturar

**Enunciado:** Indique si es verdadero o falso y justifique: «∀xRxy y ∀yRyy sólo difieren en el nombre de una variable ligada.»

1. Falso. En la primera, y está libre; en la segunda, ambas y están ligadas.

2. El cambio captura la y que antes era libre. Un renombramiento correcto sería ∀zRzy, con z nueva.

<span data-extra="N-S2-5" data-group="s2" data-number="5"></span>

### extra-5) Cerrar sólo una parte

**Enunciado:** Indique si es verdadero o falso y justifique: «Si A es abierta, ∀xA siempre es cerrada.»

1. Falso. Tomá A=Rxy. Al escribir ∀xRxy sólo se liga x; y sigue libre.

2. La cuantificación cierra la fórmula sólo si no quedan otras variables libres.

<span data-extra="N-S2-6" data-group="s2" data-number="6"></span>

### extra-6) Dos nombres no exigen dos individuos

**Enunciado:** Indique si es verdadero o falso y justifique: «Una fórmula con constantes a y b sólo puede interpretarse en dominios con al menos dos objetos.»

1. Falso. Con D={1}, ambas constantes pueden denotar 1.

2. Los nombres distintos no llevan incorporada una exigencia de objetos distintos. La sintaxis de Rab no impone que I(a) e I(b) difieran.


## Sintaxis · Ejercicio 3 · Página 18

**Consigna:** Responda las siguientes preguntas.

<span data-original="S3a"></span>

### a) Predicados y proposiciones

**Enunciado:** En el lenguaje de la lógica de predicados no hay letras proposicionales. ¿Por qué? ¿Se pierde capacidad expresiva al quitarlas?

1. En lógica proposicional una letra representa una oración completa. En predicados se analiza su estructura: por ejemplo, “Sócrates es mortal” se representa Ms.

2. No se pierde el análisis proposicional: sus letras pueden representarse mediante átomos distintos. Para impersonales como “llueve”, elegí una representación explícita: Ls, con s un lugar y momento y L la propiedad de llover allí; alternativamente, predicados de aridad cero si el lenguaje los admite.

<span data-original="S3b"></span>

### b) Definir un cuantificador con el otro

**Enunciado:** ¿Perdería capacidad expresiva del lenguaje de la lógica de predicados si quitamos del vocabulario uno de los cuantificadores? ¿Y si quitamos uno de los cuantificadores y la negación?

1. Con negación, cada cuantificador se define por el otro: ∀xA equivale a ¬∃x¬A y ∃xA a ¬∀x¬A. Por eso quitar sólo uno no reduce expresividad.

2. Si además quitás ¬ en el lenguaje de la consigna, esas definiciones ya no están disponibles y sí se pierde expresividad. Para ver una pérdida, interpretá todos los predicados como relaciones completas: todas las fórmulas construidas sin negación ni constante de falsedad son verdaderas, mientras ¬Pa es falsa.

3. La respuesta presupone que no se agrega ⊥ como símbolo disponible para definir ¬A mediante A→⊥.

<span data-original="S3c"></span>

### c) Ligadura y alcance

**Enunciado:** ¿Puede una variable estar ligada por un cuantificador pero no caer bajo su alcance?

1. La ligadura se define dentro de la fórmula gobernada por el cuantificador.

2. No: estar bajo su alcance es necesario. Una aparición exterior no resulta ligada por él.

<span data-original="S3d"></span>

### d) Apariciones libres y ligadas

**Enunciado:** ¿Puede una variable x estar libre y ligada en la misma fórmula?

1. Distinguí la variable de cada una de sus apariciones. En Ax∨∃xBx, la primera x está fuera del alcance de ∃x y la segunda dentro.

2. Sí, una misma variable puede tener apariciones libres y ligadas. Una aparición particular no es ambas cosas a la vez.

<span data-original="S3e"></span>

### e) Enumerar subfórmulas

**Enunciado:** ¿Cuántas subfórmulas tiene la fórmula ∀x∃yRxx? ¿Es Rx una de las subfórmulas?

1. Quitá el constructor exterior ∀x: queda ∃yRxx. Quitá luego ∃y: queda el átomo Rxx.

2. Hay tres subfórmulas distintas: ∀x∃yRxx, ∃yRxx y Rxx. Rx no es fórmula porque R es binario y le falta un argumento.

<span data-original="S3f"></span>

### f) Mínimo de subfórmulas

**Enunciado:** ¿Cuántas subfórmulas tiene como mínimo una fórmula de la forma ∀xφ?

1. Siempre aparecen la fórmula completa y su matriz φ. Son expresiones distintas.

2. El mínimo es dos y se alcanza, por ejemplo, con ∀xPx: sus subfórmulas son ∀xPx y Px.

<span data-original="S3g"></span>

### g) Mínimo de subfórmulas cerradas

**Enunciado:** ¿Cuántas subfórmulas que son oraciones tiene como mínimo una fórmula de la forma ∀xφ?

1. El cuantificador sólo liga x, no otras variables libres de φ. Elegí como matriz Rxy.

2. Las únicas subfórmulas de ∀xRxy son ella misma y Rxy; ambas tienen y libre. Por eso el mínimo es cero.

<span data-original="S3h"></span>

### h) Contar átomos según la aridad

**Enunciado:** ¿Cuántas fórmulas distintas pueden construirse con los elementos “x”, “a” y “R”, siendo “R” un predicado binario? ¿Y cuántas oraciones? ¿Y si R fuera un predicado n-ario?

1. No hay conectivas ni cuantificadores disponibles. Cada uno de los dos lugares puede recibir x o a: hay 2×2=4 posibilidades.

2. Son Rxx, Rxa, Rax y Raa. Sólo Raa no tiene variables libres: hay una oración.

3. Con n lugares independientes hay 2ⁿ fórmulas y una única oración, la que coloca a en todos los lugares.

<span data-original="S3i"></span>

### i) Repetir cuantificadores

**Enunciado:** ¿Cuántas fórmulas distintas pueden construirse con los elementos “x”, “∀” y “P”, siendo “P” un predicado unario? ¿Y cuántas funciones proposicionales?

1. Empezá con Px y agregá ∀x tantas veces como quieras: ∀xPx, ∀x∀xPx, etc. Son escrituras diferentes aunque a partir de la primera cuantificación sean equivalentes.

2. Hay infinitas fórmulas. Sólo Px es abierta, también llamada función proposicional aquí; todas las demás ligan su única variable.

<span data-extra="N-S3-1" data-group="s3" data-number="1"></span>

### extra-1) Identificar qué queda libre

**Enunciado:** En ∃x(Rxy∧∀yPy), ¿qué apariciones están libres y cuáles ligadas? ¿Es una oración?

1. La x de Rxy está ligada por ∃x, cuyo alcance es toda la conjunción.

2. La y de Rxy queda libre. El ∀y sólo alcanza Py, así que liga únicamente la y de ese átomo.

3. No es oración: conserva una aparición libre de y.

<span data-extra="N-S3-2" data-group="s3" data-number="2"></span>

### extra-2) Contar subfórmulas y apariciones

**Enunciado:** Enumere las subfórmulas distintas de ¬∀x(Px→Qx). ¿Cuántas hay?

1. Quitá la negación exterior: aparece ∀x(Px→Qx). Quitá ∀x: aparece Px→Qx.

2. La implicación tiene dos componentes atómicos: Px y Qx.

3. Son cinco: la completa, ∀x(Px→Qx), Px→Qx, Px y Qx. x no es subfórmula: es término.

<span data-extra="N-S3-3" data-group="s3" data-number="3"></span>

### extra-3) Eliminar el universal del vocabulario

**Enunciado:** Escriba ∀x(Px→Qx) usando sólo ∃ y las conectivas; explique la equivalencia.

1. “Todos cumplen una condición” equivale a “no existe una excepción”.

2. Una excepción tiene P y no Q. Por eso la respuesta es ¬∃x(Px∧¬Qx).

3. También sirve ¬∃x¬(Px→Qx); ambas fórmulas prohíben exactamente los mismos contraejemplos.

<span data-extra="N-S3-4" data-group="s3" data-number="4"></span>

### extra-4) Contar con tres términos disponibles

**Enunciado:** Con sólo R binario y los términos x,y,a, ¿cuántas fórmulas atómicas y cuántas oraciones pueden construirse?

1. Hay tres opciones para el primer argumento y tres para el segundo. Se obtienen 3×3=9 átomos.

2. Son Rxx,Rxy,Rxa,Ryx,Ryy,Rya,Rax,Ray,Raa.

3. Sólo Raa carece de variables libres: hay una oración. No hay cuantificadores disponibles para cerrar los demás.

<span data-extra="N-S3-5" data-group="s3" data-number="5"></span>

### extra-5) Quitar un cuantificador vacuo

**Enunciado:** Con dominio no vacío, ¿son equivalentes ∀xPa, ∃xPa y Pa?

1. Sí. La verdad de Pa no varía cuando cambia x, porque x no aparece en la matriz.

2. Si Pa es V, todas sus instancias son V y hay al menos una: ambos cuantificadores dan V. Si Pa es F, todas son F y ninguno da V.

3. El dominio no vacío importa: en el vacío, el universal sería V y el existencial F.

<span data-extra="N-S3-6" data-group="s3" data-number="6"></span>

### extra-6) Cuantificador interior de la misma variable

**Enunciado:** ¿Qué x liga cada cuantificador en ∀x(Px∧∃xQx)?

1. El ∀x exterior liga la x de Px.

2. En Qx manda el ∃x interior: la x de Qx está ligada por él, aunque también esté dentro del alcance del universal.

3. La fórmula es cerrada. Podés aclarar las ligaduras renombrando sólo el cuantificador interior: ∀x(Px∧∃yQy).


## Sintaxis · Ejercicio 4 · Página 19

**Consigna:** Para cada fórmula, indique si la propuesta es el resultado de reemplazar las apariciones libres de la variable de individuo x por la constante de individuo c, es decir, [c/x]φ.

<span data-original="S4-01"></span>

### 1) Cambiar un argumento libre

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: Axb. Propuesta: Acb.

1. La única x ocupa el primer argumento y está libre.

2. El resultado de [c/x] es Acb.

3. La propuesta es correcta.

<span data-original="S4-02"></span>

### 2) Conservar una variable universal

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ∀xAx. Propuesta: ∀xAc.

1. La x del átomo está ligada por ∀x; no se sustituye.

2. El resultado de [c/x] es ∀xAx.

3. La propuesta es incorrecta; debe usarse el resultado anterior.

<span data-original="S4-03"></span>

### 3) Conservar una variable existencial

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ∃xAx. Propuesta: ∃xAx.

1. No hay apariciones libres de x.

2. El resultado de [c/x] es ∃xAx.

3. La propuesta es correcta.

<span data-original="S4-04"></span>

### 4) Cambiar dos apariciones libres

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: Axx. Propuesta: Acc.

1. Ambos argumentos son apariciones libres: se cambian los dos.

2. El resultado de [c/x] es Acc.

3. La propuesta es correcta.

<span data-original="S4-05"></span>

### 5) Cambiar sólo el consecuente

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ¬∃x(Fx∧Gx)→Gx. Propuesta: ¬∃x(Fx∧Gx)→Gc.

1. El existencial protege las x del antecedente; la x del consecuente está libre.

2. El resultado de [c/x] es ¬∃x(Fx∧Gx)→Gc.

3. La propuesta es correcta.

<span data-original="S4-06"></span>

### 6) Cambiar las tres apariciones

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: (Fx∧Gx)→Gx. Propuesta: (Fx∧Gx)→Gc.

1. Las tres apariciones de x están libres; no basta cambiar la última.

2. El resultado de [c/x] es (Fc∧Gc)→Gc.

3. La propuesta es incorrecta; debe usarse el resultado anterior.

<span data-original="S4-07"></span>

### 7) Dos ramas sin variables libres

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ∃x∃y(Fxy∨Fyx)∨∀xFx. Propuesta: ∃x∃y(Fxy∨Fyx)∨∀xFx.

1. Cada x está ligada por el cuantificador de su propia rama.

2. El resultado de [c/x] es ∃x∃y(Fxy∨Fyx)∨∀xFx.

3. La propuesta es correcta.

<span data-original="S4-08"></span>

### 8) Detectar cambios indebidos

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ∃x∃y(Fxy∨Fyx)∨∀xFx. Propuesta: ∃x∃y(Fay∨Fyxc)∨∀xFx.

1. No hay x libre. La propuesta cambia apariciones ligadas y agrega un término.

2. El resultado de [c/x] es ∃x∃y(Fxy∨Fyx)∨∀xFx.

3. La propuesta es incorrecta; debe usarse el resultado anterior.

<span data-original="S4-09"></span>

### 9) Cambiar sólo la rama negada

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ∀x∀y(Axy→Ayx)∧¬Fx. Propuesta: ∀x∀y(Axy→Ayx)∧¬Fc.

1. El universal de la izquierda no alcanza la rama ¬Fx; sólo allí se reemplaza x.

2. El resultado de [c/x] es ∀x∀y(Axy→Ayx)∧¬Fc.

3. La propuesta es correcta.

<span data-original="S4-10"></span>

### 10) Conservar la constante existente

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: Fcx. Propuesta: Fcc.

1. La c que ya estaba se conserva; sólo cambia x.

2. El resultado de [c/x] es Fcc.

3. La propuesta es correcta.

<span data-original="S4-11"></span>

### 11) Sin apariciones libres que cambiar

**Enunciado:** Indique si la expresión propuesta es el resultado de reemplazar las apariciones libres de x por c. Fórmula: ∀xFx→Gcc. Propuesta: ∀xFx→Gcc.

1. La única x del átomo está ligada y el consecuente no contiene x.

2. El resultado de [c/x] es ∀xFx→Gcc.

3. La propuesta es correcta.

<span data-extra="V77" data-group="s4" data-number="1"></span>

### extra-1) Evitar captura al sustituir una variable

**Enunciado:** Calcule [y/x]∃y(Rxy∧Py), evitando captura.

1. La x de Rxy está libre y debe reemplazarse. Si escribieras ∃y(Ryy∧Py), la nueva y quedaría ligada y cambiarías el significado.

2. Renombrá primero la variable ligada con una nueva z: ∃z(Rxz∧Pz). Cambian las apariciones ligadas de y, no la x libre.

3. Ahora sustituí y por x: ∃z(Ryz∧Pz). La y que entró queda libre, como corresponde.

<span data-extra="N-S4-1" data-group="s4" data-number="2"></span>

### extra-2) Sustituir sin tocar la rama ligada

**Enunciado:** Calcule la sustitución $[a/x]$ en la fórmula $Rxb∧∀x(Px→Rxc)$.

1. La x de Rxb está libre, por lo que pasa a Rab.

2. Las x de la segunda rama están ligadas por ∀x: no cambian. Tampoco se altera la variable escrita junto al cuantificador.

3. Resultado: Rab∧∀x(Px→Rxc).


## Sintaxis · Ejercicio 5 · Página 19 · Opcional

**Consigna:** Determine cuáles de las expresiones son términos del lenguaje ampliado con funciones unarias, cuáles son fórmulas y cuáles no son ninguna de las dos.

El lenguaje se amplía con símbolos de función unarios f₁,f₂,… Las constantes y variables son términos; si t es término y f es una función unaria, f(t) también lo es. Sólo son términos las expresiones obtenidas por un número finito de esas aplicaciones. La definición de fórmula no cambia.

<span data-original="S5a"></span>

### a) Una aplicación de función

**Enunciado:** Determine si f(x) es término, fórmula o ninguna de las dos cosas en el lenguaje ampliado.

1. x es término y f es un símbolo de función unario. Aplicar f a un término produce otro término.

2. Es término; no es fórmula porque no tiene predicado.

<span data-original="S5b"></span>

### b) Conectiva entre términos

**Enunciado:** Determine si f(x)∧f(a) es término, fórmula o ninguna de las dos cosas en el lenguaje ampliado.

1. f(x) y f(a) son términos. La conectiva ∧ necesita fórmulas, no términos.

2. No es término ni fórmula.

<span data-original="S5c"></span>

### c) Cuantificador sin fórmula

**Enunciado:** Determine si ∃xf(x) es término, fórmula o ninguna de las dos cosas en el lenguaje ampliado.

1. La matriz que sigue a ∃x debería ser una fórmula. f(x) sólo designa un objeto.

2. No es término ni fórmula.

<span data-original="S5d"></span>

### d) Tres aplicaciones de función

**Enunciado:** Determine si f(f(f(a))) es término, fórmula o ninguna de las dos cosas en el lenguaje ampliado.

1. a es término; luego f(a), después f(f(a)) y finalmente f(f(f(a))) se obtienen aplicando tres veces la regla de formación de términos.

2. Es término; no es fórmula.

<span data-original="S5e"></span>

### e) Funciones dentro de un condicional

**Enunciado:** Determine si ∃x(Af(x)→Af(a)) es término, fórmula o ninguna de las dos cosas en el lenguaje ampliado.

1. f(x) y f(a) son términos; con A unario, Af(x) y Af(a) son átomos. Su condicional es fórmula y puede cuantificarse.

2. Es fórmula cerrada: x está ligada; a es constante.

<span data-original="S5f"></span>

### f) Función y variable libre

**Enunciado:** Determine si ∀xAaf(y) es término, fórmula o ninguna de las dos cosas en el lenguaje ampliado.

1. A binario recibe a y f(y), ambos términos. Aaf(y) es fórmula y puede anteponerse ∀x.

2. Es fórmula abierta: y sigue libre y ∀x es vacuo.

<span data-extra="V80" data-group="s5" data-number="1"></span>

### extra-1) Términos anidados y variable libre

**Enunciado:** Con f unaria, R binario y P unario, clasifique f(f(a)), Rf(a)x y ∀x(Pf(x)→Rf(x)y). Analice la última fórmula y calcule [b/y].

1. f(f(a)) es término: a es término y se aplica f dos veces. No es una fórmula.

2. Rf(a)x es fórmula atómica: sus términos son f(a) y x. Es abierta por x.

3. La última es fórmula: Pf(x) es atómica unaria y Rf(x)y es atómica binaria. El signo principal es ∀x; su alcance es el condicional completo.

4. Las x dentro de f(x) están ligadas; y queda libre. Por eso la fórmula es abierta.

5. Al sustituir b por y sólo cambia el segundo argumento de R: ∀x(Pf(x)→Rf(x)b). Los términos f(x) se conservan.

<span data-extra="N-S5-1" data-group="s5" data-number="2"></span>

### extra-2) Un término dentro de una relación

**Enunciado:** Con f unaria y R binario, determine si Rf(f(a))x es término, fórmula o ninguna de las dos.

1. a es término; f(a) y después f(f(a)) también lo son. x es otro término.

2. R recibe exactamente esos dos términos: f(f(a)) y x. La expresión es una fórmula atómica, no un término.

3. Es abierta porque x aparece libre. El anidamiento de funciones no agrega argumentos a R.


## Sintaxis · Ejercicio 6 · Página 19 · Opcional

**Consigna:** Ofrezca definiciones recursivas de las siguientes nociones.

<span data-original="S6a"></span>

### a) Cuantificadores

**Enunciado:** Ofrezca una definición recursiva de la cantidad de cuantificadores en una fórmula.

1. El átomo no cuantifica; sólo el paso que antepone ∀ o ∃ agrega uno.

2. Cubrí todos los constructores con la tabla siguiente; ◦ puede ser ∧,∨,→ o ↔. Las funciones no forman parte de este conteo de términos simples.

| Forma | q de la fórmula |
| --- | --- |
| Átomo n-ario | 0 |
| ¬A | q(A) |
| (A◦B) | q(A)+q(B) |
| ∀xA o ∃xA | q(A)+1 |

**Control:** en ∀x(Px→∃yRxy), el resultado es 2. Sumá los dos cuantificadores.

<span data-original="S6b"></span>

### b) Letras de predicado, por apariciones

**Enunciado:** Ofrezca una definición recursiva de la cantidad de letras de predicado, por apariciones en una fórmula.

1. Cada átomo aporta una aparición; las conectivas y los cuantificadores no agregan predicados.

2. Cubrí todos los constructores con la tabla siguiente; ◦ puede ser ∧,∨,→ o ↔. Las funciones no forman parte de este conteo de términos simples.

| Forma | p de la fórmula |
| --- | --- |
| Átomo n-ario | 1 |
| ¬A | p(A) |
| (A◦B) | p(A)+p(B) |
| ∀xA o ∃xA | p(A) |

**Control:** en ∀x(Px→∃yRxy), el resultado es 2. Hay dos átomos, cada uno con un predicado.

<span data-original="S6c"></span>

### c) Términos, por apariciones en argumentos

**Enunciado:** Ofrezca una definición recursiva de la cantidad de términos, por apariciones en argumentos en una fórmula.

1. Un átomo n-ario aporta n términos. La variable escrita junto al cuantificador no ocupa un lugar de argumento.

2. Cubrí todos los constructores con la tabla siguiente; ◦ puede ser ∧,∨,→ o ↔. Las funciones no forman parte de este conteo de términos simples.

| Forma | t de la fórmula |
| --- | --- |
| Átomo n-ario | n |
| ¬A | t(A) |
| (A◦B) | t(A)+t(B) |
| ∀xA o ∃xA | t(A) |

**Control:** en ∀x(Px→∃yRxy), el resultado es 3. Px aporta un término y Rxy aporta dos.

<span data-original="S6d"></span>

### d) Conectivas

**Enunciado:** Ofrezca una definición recursiva de la cantidad de conectivas en una fórmula.

1. Negación y conectivas binarias agregan una; los cuantificadores se cuentan aparte.

2. Cubrí todos los constructores con la tabla siguiente; ◦ puede ser ∧,∨,→ o ↔. Las funciones no forman parte de este conteo de términos simples.

| Forma | c de la fórmula |
| --- | --- |
| Átomo n-ario | 0 |
| ¬A | c(A)+1 |
| (A◦B) | c(A)+c(B)+1 |
| ∀xA o ∃xA | c(A) |

**Control:** en ∀x(Px→∃yRxy), el resultado es 1. Sólo aparece → como conectiva.

<span data-original="S6e"></span>

### e) Símbolos

**Enunciado:** Ofrezca una definición recursiva de la cantidad de símbolos en una fórmula.

1. Contamos un símbolo por predicado, término simple o variable, y los dos paréntesis de cada fórmula binaria. ∀x o ∃x agregan dos símbolos.

2. Cubrí todos los constructores con la tabla siguiente; ◦ puede ser ∧,∨,→ o ↔. Las funciones no forman parte de este conteo de términos simples.

| Forma | s de la fórmula |
| --- | --- |
| Átomo n-ario | n+1 |
| ¬A | s(A)+1 |
| (A◦B) | s(A)+s(B)+3 |
| ∀xA o ∃xA | s(A)+2 |

**Control:** en ∀x(Px→∃yRxy), el resultado es 12. Contá ∀,x,(,P,x,→,∃,y,R,x,y,).

<span data-extra="N-S6-1" data-group="s6" data-number="1"></span>

### extra-1) Aplicar los conteos recursivos

**Enunciado:** Cuente cuantificadores, apariciones de predicado, apariciones de término y conectivas en ∀x(Px→∃y(Qy∧Rxy)).

1. En Px hay un predicado y un término; en Qy, uno y uno; en Rxy, uno y dos. Sumás tres apariciones de predicado y cuatro de término.

2. La conjunción y el condicional aportan dos conectivas. Los átomos no aportan conectivas.

3. Hay dos cuantificadores: ∀x y ∃y. Las variables escritas junto a ellos no se cuentan como términos en lugares de argumento.

4. Resultado: 2 cuantificadores, 3 apariciones de predicado, 4 apariciones de término y 2 conectivas.

<span data-extra="N-S6-2" data-group="s6" data-number="2"></span>

### extra-2) Apariciones frente a símbolos distintos

**Enunciado:** En ∀x(Px∧Px), cuente las apariciones de predicado y explique por qué no es lo mismo que contar predicados distintos.

1. Cada átomo Px aporta una aparición del predicado. La regla recursiva de ∧ suma los conteos de ambas ramas: 1+1=2.

2. Sólo aparece un símbolo de predicado distinto, P. Repetirlo no crea otro símbolo.

3. El conteo recursivo por apariciones da 2; el conteo de predicados distintos da 1. Es necesario indicar qué se está contando.
