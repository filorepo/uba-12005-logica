# Sintaxis: ejercicios resueltos

Cada ejercicio analiza cómo se construye una fórmula: sus partes, las variables y las sustituciones permitidas.

### una variable libre en una sola rama

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante S01.</span>

**Enunciado:** analizar ∃x(Px ∧ Rxy) → ∀yQy.

1. Principal →; a la izquierda ∃x alcanza Px∧Rxy; a la derecha ∀y alcanza Qy.
2. x está ligada en el antecedente; y de Rxy está libre. La y de Qy está ligada por otro cuantificador en otra rama.
3. La fórmula es **abierta**, con variable libre y. Predicados distintos: P,R,Q.
4. \[a/y\] da **∃x(Px ∧ Rxa) → ∀yQy**. No cambia la y ligada del consecuente.

### cuantificador vacuo sobre una oración

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante S02.</span>

**Enunciado:** ¿∃xPa es fórmula? ¿Es cerrada? ¿Es equivalente a Pa?

1. Pa es una fórmula atómica; ∃x puede aplicarse a una fórmula aunque no tenga x libre.
2. Es bien formada y cerrada; el cuantificador es **vacuo**.
3. En dominio no vacío, equivale a Pa: si Pa es V, cualquier objeto sirve para ∃xPa; si Pa es F, ninguno sirve.
4. Control: no confundas “vacuo” con “mal formado”. La comparación exige la convención de dominio no vacío; no agregues casos vacíos con constantes sin ajustar su denotación.

### cambio de variable ligada con captura

**Método:** [M03: sustituir sin captura](metodos.md#m03). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante S03.</span>

**Enunciado:** ¿Es legítimo convertir ∀xRxy en ∀yRyy sólo cambiando el nombre de la variable ligada?

1. En ∀xRxy, y está libre. En ∀yRyy, ambas y están ligadas.
2. El cambio capturó una variable libre y alteró el significado: **no es un renombramiento permitido**.
3. Un cambio correcto usa un nombre fresco: **∀zRzy**, donde y sigue libre.
4. Control: renombrar una variable ligada sólo cambia sus apariciones gobernadas; no debe ligar otras apariciones que antes estaban libres.

### subfórmulas y aridad

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

<span class="referencia">Variante S04.</span>

**Enunciado:** R es binario. Listar subfórmulas de ¬∀x∃yRxy. ¿Son subfórmulas Rx, x y ∀x?

1. Quitá un constructor exterior por vez: ¬∀x∃yRxy; ∀x∃yRxy; ∃yRxy; Rxy.
2. Hay **cuatro subfórmulas distintas**. Rxy es el átomo terminal del árbol.
3. Rx no es fórmula para R binario; x es un término; ∀x carece de matriz. Ninguna de esas tres expresiones es subfórmula.
4. Control: “fragmento que aparece escrito” no equivale a “subfórmula”.
