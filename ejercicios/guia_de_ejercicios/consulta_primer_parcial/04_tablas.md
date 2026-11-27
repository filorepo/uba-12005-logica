## Semántica · tablas completas
### e1311 | 1.3.1.1 · Construir y clasificar tablas | Guía p. 11

**Procedimiento.** Contar letras **distintas** n → construir 2ⁿ filas sin repetir → identificar principal y subfórmulas → calcular desde las internas → clasificar la última columna. Con p,q,r, escribir 111,110,101,100,011,010,001,000; con cuatro letras, 1111 hasta 0000.

**Cláusulas.** ¬A invierte A; A∧B=1 sólo con ambos 1; A∨B=1 con al menos uno 1; A→B=0 sólo con A=1 y B=0; A↔B=1 cuando coinciden. Una letra mantiene su valor en todas sus apariciones de una fila.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

**Criterios y formato.** Tautología (T): sólo 1; contradicción (K): sólo 0; contingencia (C): al menos un 1 y un 0. Entregar tabla y frase conclusiva. Si es C, identificar una valuación de cada clase. «Satisfacible» incluye tanto T como C; «no tautológica» no significa K.

**Cómo leer las tablas siguientes.** La primera columna agrupa, en el orden indicado, los valores de las letras: «101» bajo pqr significa p=1,q=0,r=1. A₁,A₂… nombran subfórmulas **sólo dentro del inciso**. F es la fórmula completa. Si se necesitan dos tablas, las filas con el mismo código son la misma valuación. No se omite ninguna fila ni ningún cálculo de conectiva. Para entregar la tabla en su presentación usual, desplegá una columna por letra; aquí se agrupan sus valores para ahorrar espacio sin perder información.

**Trampas.** Clasificar la principal, no una columna intermedia. Una fórmula con cuatro apariciones de p y ninguna otra letra requiere dos filas. En c, F equivale a q: la prosa de la clave invierte sus ejemplos de valores. En m, las exigencias q=0 y q=1 se contradicen.

### t-a | 1.3.1.1 a · Tabla y clasificación | Guía p. 11

**Fórmula F:** `p ∧ ¬p`.

`A₁=¬p`.

| p | `A₁` | `F` |
|---|---|---|
| 1 | 0 | 0 |
| 0 | 1 | 0 |

**Resultado: Contradicción.** La columna F contiene sólo 0.

### t-b | 1.3.1.1 b · Tabla y clasificación | Guía p. 11

**Fórmula F:** `¬p ∨ ¬q`.

`A₁=¬p`; `A₂=¬q`.

| pq | `A₁` | `A₂` | `F` |
|---|---|---|---|
| 11 | 0 | 0 | 0 |
| 10 | 0 | 1 | 1 |
| 01 | 1 | 0 | 1 |
| 00 | 1 | 1 | 1 |

**Resultado: Contingencia.** F=1 con p=1, q=0; F=0 con p=1, q=1.

### t-c | 1.3.1.1 c · Tabla y clasificación | Guía p. 11

**Fórmula F:** `¬((p ↔ p) → ¬q)`.

`A₁=(p↔p)`; `A₂=¬q`; `A₃=((p↔p)→¬q)`.

| pq | `A₁` | `A₂` | `A₃` | `F` |
|---|---|---|---|---|
| 11 | 1 | 0 | 0 | 1 |
| 10 | 1 | 1 | 1 | 0 |
| 01 | 1 | 0 | 0 | 1 |
| 00 | 1 | 1 | 1 | 0 |

**Resultado: Contingencia.** F=1 con p=1, q=1; F=0 con p=1, q=0.

### t-d | 1.3.1.1 d · Tabla y clasificación | Guía p. 11

**Fórmula F:** `¬(p → (q → p))`.

`A₁=(q→p)`; `A₂=(p→(q→p))`.

| pq | `A₁` | `A₂` | `F` |
|---|---|---|---|
| 11 | 1 | 1 | 0 |
| 10 | 1 | 1 | 0 |
| 01 | 0 | 1 | 0 |
| 00 | 1 | 1 | 0 |

**Resultado: Contradicción.** La columna F contiene sólo 0.

### t-e | 1.3.1.1 e · Tabla y clasificación | Guía p. 11

**Fórmula F:** `(q ∧ (p ∨ q)) ↔ (p → q)`.

`A₁=(p∨q)`; `A₂=(q∧(p∨q))`; `A₃=(p→q)`.

| pq | `A₁` | `A₂` | `A₃` | `F` |
|---|---|---|---|---|
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 0 | 0 | 1 |
| 01 | 1 | 1 | 1 | 1 |
| 00 | 0 | 0 | 1 | 0 |

**Resultado: Contingencia.** F=1 con p=1, q=1; F=0 con p=0, q=0.

### t-f | 1.3.1.1 f · Tabla 1/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `((q ↔ p) → (q ∧ p)) → (¬p ∨ q)`.

`A₁=(q↔p)`; `A₂=(q∧p)`; `A₃=((q↔p)→(q∧p))`; `A₄=¬p`; `A₅=(¬p∨q)`.

| pq | `A₁` | `A₂` | `A₃` | `A₄` | `A₅` |
|---|---|---|---|---|---|
| 11 | 1 | 1 | 1 | 0 | 1 |
| 10 | 0 | 0 | 1 | 0 | 0 |
| 01 | 0 | 0 | 1 | 1 | 1 |
| 00 | 1 | 0 | 0 | 1 | 1 |

**Lectura.** Estas columnas calculan subfórmulas; la columna F y la clasificación están en la segunda parte, con las mismas valuaciones.

### t-f-2 | 1.3.1.1 f · Tabla 2/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `((q ↔ p) → (q ∧ p)) → (¬p ∨ q)`.

| pq | `F` |
|---|---|
| 11 | 1 |
| 10 | 0 |
| 01 | 1 |
| 00 | 1 |

**Resultado: Contingencia.** F=1 con p=1, q=1; F=0 con p=1, q=0.

**Control.** Para buscar falsedad, forzar ¬p∨q=0: p=1,q=0. Entonces q↔p=0 y q∧p=0; el antecedente exterior vale 1 y F=0. Esta fila basta para descartar tautología, pero la tabla completa muestra también filas verdaderas.

### t-g | 1.3.1.1 g · Tabla y clasificación | Guía p. 11

**Fórmula F:** `¬((r ∧ q) → (p → r))`.

`A₁=(r∧q)`; `A₂=(p→r)`; `A₃=((r∧q)→(p→r))`.

| pqr | `A₁` | `A₂` | `A₃` | `F` |
|---|---|---|---|---|
| 111 | 1 | 1 | 1 | 0 |
| 110 | 0 | 0 | 1 | 0 |
| 101 | 0 | 1 | 1 | 0 |
| 100 | 0 | 0 | 1 | 0 |
| 011 | 1 | 1 | 1 | 0 |
| 010 | 0 | 1 | 1 | 0 |
| 001 | 0 | 1 | 1 | 0 |
| 000 | 0 | 1 | 1 | 0 |

**Resultado: Contradicción.** La columna F contiene sólo 0.

### t-h | 1.3.1.1 h · Tabla y clasificación | Guía p. 11

**Fórmula F:** `(p → q) ∨ (q → r)`.

`A₁=(p→q)`; `A₂=(q→r)`.

| pqr | `A₁` | `A₂` | `F` |
|---|---|---|---|
| 111 | 1 | 1 | 1 |
| 110 | 1 | 0 | 1 |
| 101 | 0 | 1 | 1 |
| 100 | 0 | 1 | 1 |
| 011 | 1 | 1 | 1 |
| 010 | 1 | 0 | 1 |
| 001 | 1 | 1 | 1 |
| 000 | 1 | 1 | 1 |

**Resultado: Tautología.** La columna F contiene sólo 1.

### t-i | 1.3.1.1 i · Tabla y clasificación | Guía p. 11

**Fórmula F:** `(p ∧ (q ∨ r)) ∧ (q ↔ r)`.

`A₁=(q∨r)`; `A₂=(p∧(q∨r))`; `A₃=(q↔r)`.

| pqr | `A₁` | `A₂` | `A₃` | `F` |
|---|---|---|---|---|
| 111 | 1 | 1 | 1 | 1 |
| 110 | 1 | 1 | 0 | 0 |
| 101 | 1 | 1 | 0 | 0 |
| 100 | 0 | 0 | 1 | 0 |
| 011 | 1 | 0 | 1 | 0 |
| 010 | 1 | 0 | 0 | 0 |
| 001 | 1 | 0 | 0 | 0 |
| 000 | 0 | 0 | 1 | 0 |

**Resultado: Contingencia.** F=1 con p=1, q=1, r=1; F=0 con p=1, q=1, r=0.

### t-j | 1.3.1.1 j · Tabla y clasificación | Guía p. 11

**Fórmula F:** `¬¬r ∨ ((q ∧ p) → p)`.

`A₁=¬r`; `A₂=¬¬r`; `A₃=(q∧p)`; `A₄=((q∧p)→p)`.

| pqr | `A₁` | `A₂` | `A₃` | `A₄` | `F` |
|---|---|---|---|---|---|
| 111 | 0 | 1 | 1 | 1 | 1 |
| 110 | 1 | 0 | 1 | 1 | 1 |
| 101 | 0 | 1 | 0 | 1 | 1 |
| 100 | 1 | 0 | 0 | 1 | 1 |
| 011 | 0 | 1 | 0 | 1 | 1 |
| 010 | 1 | 0 | 0 | 1 | 1 |
| 001 | 0 | 1 | 0 | 1 | 1 |
| 000 | 1 | 0 | 0 | 1 | 1 |

**Resultado: Tautología.** La columna F contiene sólo 1.

### t-k | 1.3.1.1 k · Tabla 1/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `(q ∨ p) ∨ (¬(r ↔ q) → (¬q ∧ r))`.

`A₁=(q∨p)`; `A₂=(r↔q)`; `A₃=¬(r↔q)`; `A₄=¬q`; `A₅=(¬q∧r)`.

| pqr | `A₁` | `A₂` | `A₃` | `A₄` | `A₅` |
|---|---|---|---|---|---|
| 111 | 1 | 1 | 0 | 0 | 0 |
| 110 | 1 | 0 | 1 | 0 | 0 |
| 101 | 1 | 0 | 1 | 1 | 1 |
| 100 | 1 | 1 | 0 | 1 | 0 |
| 011 | 1 | 1 | 0 | 0 | 0 |
| 010 | 1 | 0 | 1 | 0 | 0 |
| 001 | 0 | 0 | 1 | 1 | 1 |
| 000 | 0 | 1 | 0 | 1 | 0 |

**Lectura.** Estas columnas calculan subfórmulas; la columna F y la clasificación están en la segunda parte, con las mismas valuaciones.

### t-k-2 | 1.3.1.1 k · Tabla 2/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `(q ∨ p) ∨ (¬(r ↔ q) → (¬q ∧ r))`.

`A₆=(¬(r↔q)→(¬q∧r))`.

| pqr | `A₆` | `F` |
|---|---|---|
| 111 | 1 | 1 |
| 110 | 0 | 1 |
| 101 | 1 | 1 |
| 100 | 1 | 1 |
| 011 | 1 | 1 |
| 010 | 0 | 1 |
| 001 | 1 | 1 |
| 000 | 1 | 1 |

**Resultado: Tautología.** La columna F contiene sólo 1.

### t-l | 1.3.1.1 l · Tabla y clasificación | Guía p. 11

**Fórmula F:** `q ∨ ((r ↔ s) → (q ∧ p))`.

`A₁=(r↔s)`; `A₂=(q∧p)`; `A₃=((r↔s)→(q∧p))`.

| pqrs | `A₁` | `A₂` | `A₃` | `F` |
|---|---|---|---|---|
| 1111 | 1 | 1 | 1 | 1 |
| 1110 | 0 | 1 | 1 | 1 |
| 1101 | 0 | 1 | 1 | 1 |
| 1100 | 1 | 1 | 1 | 1 |
| 1011 | 1 | 0 | 0 | 0 |
| 1010 | 0 | 0 | 1 | 1 |
| 1001 | 0 | 0 | 1 | 1 |
| 1000 | 1 | 0 | 0 | 0 |
| 0111 | 1 | 0 | 0 | 1 |
| 0110 | 0 | 0 | 1 | 1 |
| 0101 | 0 | 0 | 1 | 1 |
| 0100 | 1 | 0 | 0 | 1 |
| 0011 | 1 | 0 | 0 | 0 |
| 0010 | 0 | 0 | 1 | 1 |
| 0001 | 0 | 0 | 1 | 1 |
| 0000 | 1 | 0 | 0 | 0 |

**Resultado: Contingencia.** F=1 con p=1, q=1, r=1, s=1; F=0 con p=1, q=0, r=1, s=1.

### t-m | 1.3.1.1 m · Tabla 1/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `¬(s → q) ∧ (p ∧ ¬(q → r))`.

`A₁=(s→q)`; `A₂=¬(s→q)`; `A₃=(q→r)`; `A₄=¬(q→r)`; `A₅=(p∧¬(q→r))`.

| pqrs | `A₁` | `A₂` | `A₃` | `A₄` | `A₅` |
|---|---|---|---|---|---|
| 1111 | 1 | 0 | 1 | 0 | 0 |
| 1110 | 1 | 0 | 1 | 0 | 0 |
| 1101 | 1 | 0 | 0 | 1 | 1 |
| 1100 | 1 | 0 | 0 | 1 | 1 |
| 1011 | 0 | 1 | 1 | 0 | 0 |
| 1010 | 1 | 0 | 1 | 0 | 0 |
| 1001 | 0 | 1 | 1 | 0 | 0 |
| 1000 | 1 | 0 | 1 | 0 | 0 |
| 0111 | 1 | 0 | 1 | 0 | 0 |
| 0110 | 1 | 0 | 1 | 0 | 0 |
| 0101 | 1 | 0 | 0 | 1 | 0 |
| 0100 | 1 | 0 | 0 | 1 | 0 |
| 0011 | 0 | 1 | 1 | 0 | 0 |
| 0010 | 1 | 0 | 1 | 0 | 0 |
| 0001 | 0 | 1 | 1 | 0 | 0 |
| 0000 | 1 | 0 | 1 | 0 | 0 |

**Lectura.** Estas columnas calculan subfórmulas; la columna F y la clasificación están en la segunda parte, con las mismas valuaciones.

### t-m-2 | 1.3.1.1 m · Tabla 2/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `¬(s → q) ∧ (p ∧ ¬(q → r))`.

| pqrs | `F` |
|---|---|
| 1111 | 0 |
| 1110 | 0 |
| 1101 | 0 |
| 1100 | 0 |
| 1011 | 0 |
| 1010 | 0 |
| 1001 | 0 |
| 1000 | 0 |
| 0111 | 0 |
| 0110 | 0 |
| 0101 | 0 |
| 0100 | 0 |
| 0011 | 0 |
| 0010 | 0 |
| 0001 | 0 |
| 0000 | 0 |

**Resultado: Contradicción.** La columna F contiene sólo 0.

**Control.** ¬(s→q) exige s=1,q=0; ¬(q→r) exige q=1,r=0. Ninguna fila satisface ambas; no puede ser contingente.

### t-n | 1.3.1.1 n · Tabla y clasificación | Guía p. 11

**Fórmula F:** `r ↔ ((q → s) ∨ ((s → r) → p))`.

`A₁=(q→s)`; `A₂=(s→r)`; `A₃=((s→r)→p)`; `A₄=((q→s)∨((s→r)→p))`.

| pqrs | `A₁` | `A₂` | `A₃` | `A₄` | `F` |
|---|---|---|---|---|---|
| 1111 | 1 | 1 | 1 | 1 | 1 |
| 1110 | 0 | 1 | 1 | 1 | 1 |
| 1101 | 1 | 0 | 1 | 1 | 0 |
| 1100 | 0 | 1 | 1 | 1 | 0 |
| 1011 | 1 | 1 | 1 | 1 | 1 |
| 1010 | 1 | 1 | 1 | 1 | 1 |
| 1001 | 1 | 0 | 1 | 1 | 0 |
| 1000 | 1 | 1 | 1 | 1 | 0 |
| 0111 | 1 | 1 | 0 | 1 | 1 |
| 0110 | 0 | 1 | 0 | 0 | 0 |
| 0101 | 1 | 0 | 1 | 1 | 0 |
| 0100 | 0 | 1 | 0 | 0 | 1 |
| 0011 | 1 | 1 | 0 | 1 | 1 |
| 0010 | 1 | 1 | 0 | 1 | 1 |
| 0001 | 1 | 0 | 1 | 1 | 0 |
| 0000 | 1 | 1 | 0 | 1 | 0 |

**Resultado: Contingencia.** F=1 con p=1, q=1, r=1, s=1; F=0 con p=1, q=1, r=0, s=1.

### t-nn | 1.3.1.1 ñ · Tabla 1/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `((q ∨ (r → q)) → (s → q)) ↔ (¬q ∧ p)`.

`A₁=(r→q)`; `A₂=(q∨(r→q))`; `A₃=(s→q)`; `A₄=((q∨(r→q))→(s→q))`; `A₅=¬q`.

| pqrs | `A₁` | `A₂` | `A₃` | `A₄` | `A₅` |
|---|---|---|---|---|---|
| 1111 | 1 | 1 | 1 | 1 | 0 |
| 1110 | 1 | 1 | 1 | 1 | 0 |
| 1101 | 1 | 1 | 1 | 1 | 0 |
| 1100 | 1 | 1 | 1 | 1 | 0 |
| 1011 | 0 | 0 | 0 | 1 | 1 |
| 1010 | 0 | 0 | 1 | 1 | 1 |
| 1001 | 1 | 1 | 0 | 0 | 1 |
| 1000 | 1 | 1 | 1 | 1 | 1 |
| 0111 | 1 | 1 | 1 | 1 | 0 |
| 0110 | 1 | 1 | 1 | 1 | 0 |
| 0101 | 1 | 1 | 1 | 1 | 0 |
| 0100 | 1 | 1 | 1 | 1 | 0 |
| 0011 | 0 | 0 | 0 | 1 | 1 |
| 0010 | 0 | 0 | 1 | 1 | 1 |
| 0001 | 1 | 1 | 0 | 0 | 1 |
| 0000 | 1 | 1 | 1 | 1 | 1 |

**Lectura.** Estas columnas calculan subfórmulas; la columna F y la clasificación están en la segunda parte, con las mismas valuaciones.

### t-nn-2 | 1.3.1.1 ñ · Tabla 2/2 | Guía p. 11 · códigos de fila idénticos en ambas partes

**Fórmula F:** `((q ∨ (r → q)) → (s → q)) ↔ (¬q ∧ p)`.

`A₆=(¬q∧p)`.

| pqrs | `A₆` | `F` |
|---|---|---|
| 1111 | 0 | 0 |
| 1110 | 0 | 0 |
| 1101 | 0 | 0 |
| 1100 | 0 | 0 |
| 1011 | 1 | 1 |
| 1010 | 1 | 1 |
| 1001 | 1 | 0 |
| 1000 | 1 | 1 |
| 0111 | 0 | 0 |
| 0110 | 0 | 0 |
| 0101 | 0 | 0 |
| 0100 | 0 | 0 |
| 0011 | 0 | 0 |
| 0010 | 0 | 0 |
| 0001 | 0 | 1 |
| 0000 | 0 | 0 |

**Resultado: Contingencia.** F=1 con p=1, q=0, r=1, s=1; F=0 con p=1, q=1, r=1, s=1.

**Control.** No pasar por alto que la principal es ↔. Su miembro derecho ¬q∧p no niega toda la equivalencia; sólo forma uno de sus componentes.

