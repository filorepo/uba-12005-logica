# Sintaxis de la fuente: análisis y sustituciones

Este bloque reproduce y resuelve los trece casos de reconocimiento del ejercicio 1 y las once sustituciones del ejercicio 4. La convención de la cátedra permite abreviar con una misma letra predicados de distinta aridad. Aquí A unaria, A binaria y A ternaria cuentan como símbolos diferentes. Las fórmulas mal formadas se conservan para diagnosticar el error.

## Ejercicio 1: reconocer, construir y analizar

**Método:** [M02](metodos.md#m02). Desarmá primero el constructor exterior; después marcá cada aparición libre. Fuente: páginas 17–18.

### 1a. Aaa

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es una fórmula atómica cerrada. A es binaria y sus argumentos son dos apariciones de la constante a. No tiene conectiva ni cuantificador principal. Árbol: un único nodo Aaa. Un predicado distinto.

### 1b. ∀x(Ax∨¬Ax)

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula cerrada. Principal ∀x; alcance Ax∨¬Ax. Ambas x están ligadas. Un predicado distinto, dos apariciones.

```text
∀x(Ax∨¬Ax)
└── Ax∨¬Ax
    ├── Ax
    └── ¬Ax
        └── Ax
```

### 1c. x∧Aa

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

No es fórmula: ∧ necesita dos fórmulas y x es un término. No corresponde atribuirle un árbol constructivo completo como fórmula ni clasificarla en abierta/cerrada.

### 1d. ∃x(Ab∧Cb)

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula cerrada. Principal ∃x; alcance Ab∧Cb. El cuantificador es vacuo: no hay x en la matriz. b es constante. Dos predicados distintos.

```text
∃x(Ab∧Cb)
└── Ab∧Cb
    ├── Ab
    └── Cb
```

### 1e. Aa∧Aaa

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula cerrada bajo la convención de la fuente. Principal ∧. Dos predicados distintos: A unaria y A binaria. Ningún cuantificador ni variable libre.

```text
Aa∧Aaa
├── Aa
└── Aaa
```

### 1f. ∀x∃y((Ax∧∃x)→(Aya∨Ax))

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

No es fórmula: el ∃x que aparece como segundo componente de Ax∧∃x carece de matriz. El defecto ya está en esa conjunción; no se repara interpretando el resto como alcance del cuantificador, porque los paréntesis cierran ese componente.

### 1g. ∀x∃y((Axa∧Ax)→(Axax∨Ax))

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula cerrada bajo la convención de aridades. Principal ∀x; alcance ∃y((Axa∧Ax)→(Axax∨Ax)). ∃y alcanza (Axa∧Ax)→(Axax∨Ax) y es vacuo. Todas las x están ligadas por ∀x. Tres predicados distintos: A unaria, binaria y ternaria.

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

### 1h. Mx∧∃xBx

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula abierta. Principal ∧; ∃x alcanza sólo Bx. La primera x está libre y la segunda ligada. Dos predicados distintos.

```text
Mx∧∃xBx
├── Mx
└── ∃xBx
    └── Bx
```

### 1i. ¬∃x(Fx∧((Gx∨Fy)∧Fz))→∀x∀zFb

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula abierta. Principal →. A la izquierda, ∃x alcanza Fx∧((Gx∨Fy)∧Fz), liga las x y deja libres y,z. A la derecha, ∀x alcanza ∀zFb y ∀z alcanza Fb; ambos son vacuos. Dos predicados distintos, F y G. Los cuantificadores de la derecha no cierran las variables de la izquierda.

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

### 1j. Pa∧∀x¬∀y¬∃z¬(Bxz∨Bzy)

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula cerrada. Principal ∧. ∀x alcanza ¬∀y¬∃z¬(Bxz∨Bzy); ∀y alcanza ¬∃z¬(Bxz∨Bzy); ∃z alcanza ¬(Bxz∨Bzy). x,y,z quedan ligadas. Dos predicados distintos: P unario y B binario.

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

### 1k. ¬∀x→(Ax∨Bx)

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

No es fórmula: ∀x carece de matriz; el signo → no puede iniciar una fórmula. No confundas un cuantificador suelto con una afirmación susceptible de ser negada.

### 1l. ∀yFy∧(Gy→Pay)

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula abierta. Principal ∧. ∀y alcanza sólo Fy. La y de Fy está ligada; las de Gy y Pay están libres. Tres predicados distintos: F y G unarios, P binario.

```text
∀yFy∧(Gy→Pay)
├── ∀yFy
│   └── Fy
└── Gy→Pay
    ├── Gy
    └── Pay
```

### 1m. (Py→∃xPab)→∀yFz

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Es fórmula abierta. Principal → exterior. ∃x alcanza Pab y es vacuo; ∀y alcanza Fz y también es vacuo. y en Py y z en Fz están libres. Tres predicados distintos: P unario, P binario y F unario.

```text
(Py→∃xPab)→∀yFz
├── Py→∃xPab
│   ├── Py
│   └── ∃xPab
│       └── Pab
└── ∀yFz
    └── Fz
```

## Ejercicio 2: cuatro afirmaciones para justificar

**Método:** [M02](metodos.md#m02) y [M04](metodos.md#m04). Fuente: página 18.

**a) «Hay argumentos válidos en lógica proposicional cuya traducción a predicados resulta inválida».** Falso para una traducción uniforme que conserve conectivas y reemplace cada letra por la misma fórmula: las inferencias proposicionalmente válidas conservan su validez. Cambiar arbitrariamente la traducción de una misma letra no sería una traducción uniforme.

**b) «Toda fórmula de predicados es una oración».** Falso: Px es fórmula y conserva x libre.

**c) «En ∃xPax∧(∀yPy∧Ay), ∀y alcanza Py∧Ay».** Falso: alcanza sólo Py. Ay queda fuera porque la conjunción junta ∀yPy con Ay.

**d) «Para que una x esté ligada basta estar bajo el alcance de un cuantificador».** Falso: ∀yPx no liga x. Además, en ∀x∃xPx, la x del átomo está ligada por el existencial interior, no por el universal exterior.

## Ejercicio 3: preguntas sobre el lenguaje

**Método:** [M02](metodos.md#m02) y [M04](metodos.md#m04). Fuente: página 18.

| Inciso y pregunta | Respuesta justificada |
| --- | --- |
| a. ¿Se pierde expresividad sin letras proposicionales? | El análisis proposicional puede representarse con átomos; para impersonales hay que declarar una representación. M04 desarrolla la decisión. |
| b. ¿Quitar un cuantificador? ¿Y además ¬? | Con ¬, las dualidades definen uno mediante el otro. Sin ¬ ni ⊥ se pierde capacidad respecto del lenguaje completo; M04 explica un modelo que impide definir negación. |
| c. ¿Ligada pero fuera del alcance? | No: estar en el alcance es condición necesaria de esa ligadura. |
| d. ¿Libre y ligada en la misma fórmula? | Distintas apariciones sí: Mx∧∃xBx. Una misma aparición no tiene ambos estados. |
| e. ¿Subfórmulas de ∀x∃yRxx? | Rxx, ∃yRxx y ∀x∃yRxx. Rx no es fórmula si R es binario. |
| f. ¿Mínimo de subfórmulas de ∀xA? | Dos distintas: A y ∀xA; el mínimo se alcanza si A es atómica. |
| g. ¿Mínimo de subfórmulas cerradas? | Cero: ∀xRxy y Rxy conservan y libre. |
| h. ¿Con x,a y R binario? | Cuatro átomos, sólo Raa cerrado. Con aridad n: 2ⁿ átomos y uno cerrado. |
| i. ¿Con x,∀ y P unario? | Infinitas fórmulas por repetición de ∀x; sólo Px es abierta. |

## Ejercicio 4: las once sustituciones

**Método:** [M03](metodos.md#m03). Fuente: página 19. La columna «Propuesta» conserva lo que hay que juzgar; no todas sus expresiones están bien formadas. «Resultado correcto» muestra [c/x] de la primera columna.

| Fórmula original | Propuesta | ¿Correcta? | Resultado correcto o motivo |
| --- | --- | --- | --- |
| Axb | Acb | Sí | La única x está libre. |
| ∀xAx | ∀xAc | No | ∀xAx; la x está ligada. |
| ∃xAx | ∃xAx | Sí | No hay x libre. |
| Axx | Acc | Sí | Se sustituyen ambas apariciones libres. |
| ¬∃x(Fx∧Gx)→Gx | ¬∃x(Fx∧Gx)→Gc | Sí | Sólo se cambia la x del consecuente. |
| (Fx∧Gx)→Gx | (Fx∧Gx)→Gc | No | (Fc∧Gc)→Gc; hay tres x libres. |
| ∃x∃y(Fxy∨Fyx)∨∀xFx | ∃x∃y(Fxy∨Fyx)∨∀xFx | Sí | Todas las x están ligadas. |
| ∃x∃y(Fxy∨Fyx)∨∀xFx | ∃x∃y(Fay∨Fyxc)∨∀xFx | No | La fórmula original queda igual; no hay x libre y la propuesta altera términos y aridad. |
| ∀x∀y(Axy→Ayx)∧¬Fx | ∀x∀y(Axy→Ayx)∧¬Fc | Sí | Sólo la x de Fx está libre. |
| Fcx | Fcc | Sí | Se cambia x; c ya presente se conserva. |
| ∀xFx→Gcc | ∀xFx→Gcc | Sí | No hay x libre. |

## Ejercicios 5 y 6: funciones y recursión, opcionales

**Método:** [M04](metodos.md#m04). Fuente: página 19.

En 5: f(x) y f(f(f(a))) son términos; f(x)∧f(a) y ∃xf(x) no son términos ni fórmulas; ∃x(Af(x)→Af(a)) es fórmula cerrada con A unario; ∀xAaf(y) es fórmula abierta con A binario, cuyos argumentos son a y f(y). El universal es vacuo y y sigue libre.

En 6, las definiciones deben cubrir átomos, negación, todas las conectivas binarias y cuantificadores. La tabla de la guía conceptual da las cinco recurrencias solicitadas bajo su convención de conteo. M04 desarrolla el cálculo y distingue contar apariciones de predicado de contar símbolos distintos. Al contar símbolos, declaramos paréntesis binarios completos y un símbolo por variable o constante; otra convención de escritura cambia ese conteo, no el árbol lógico.
