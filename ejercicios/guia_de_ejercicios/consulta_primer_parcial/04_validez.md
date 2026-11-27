## Semántica · consecuencia lógica
### e1313 | 1.3.1.3 · Validez por tablas | Guía p. 12

**Procedimiento.** Listar letras distintas → 2ⁿ filas → calcular cada premisa Pᵢ y la conclusión C → buscar una fila con **todas** las Pᵢ=1 y C=0. Si existe, la relación escrita con ⊨ no se cumple; dar sus valores. Si no existe, sí se cumple.

**Cláusulas.** ¬A invierte A; A∧B=1 sólo con ambos 1; A∨B=1 con al menos uno 1; A→B=0 sólo con A=1 y B=0; A↔B=1 cuando coinciden. Una letra mantiene su valor en todas sus apariciones de una fila.

**Sin premisas**, revisar que C=1 en todas las filas. **Premisas incompatibles**, ninguna fila las hace todas verdaderas: la consecuencia es válida vacíamente, aunque C sea falsa en otras filas. Una premisa falsa en una fila descarta esa fila como contraejemplo; no vuelve automáticamente válido todo el argumento.

**Respuesta:** «Se cumple/no se cumple… porque no hay/hay una fila…». En las tablas siguientes, P1…Pn siguen el orden de la consigna. La columna agrupada pqrs da todos los valores atómicos; no mezclar valores entre filas. Se incluyen todas las filas, incluso las que no satisfacen las premisas.

### v-a | 1.3.1.3 a · Tabla de validez | Guía p. 12

**Consigna:** `p → q,p ⊨ q`.

| pq | P1 | P2 | C |
|---|---|---|---|
| 11 | 1 | 1 | 1 |
| 10 | 0 | 1 | 0 |
| 01 | 1 | 0 | 1 |
| 00 | 1 | 0 | 0 |

**Sí se cumple.** No hay fila con premisas verdaderas y conclusión falsa.

### v-b | 1.3.1.3 b · Tabla de validez | Guía p. 12

**Consigna:** `p → q,q ⊨ p`.

| pq | P1 | P2 | C |
|---|---|---|---|
| 11 | 1 | 1 | 1 |
| 10 | 0 | 0 | 1 |
| 01 | 1 | 1 | 0 |
| 00 | 1 | 0 | 0 |

**No se cumple.** Contraejemplo: V(p)=0, V(q)=1. Todas las premisas valen 1 y la conclusión vale 0.

### v-c | 1.3.1.3 c · Tabla de validez | Guía p. 12

**Consigna:** `p → q,¬q ⊨ ¬p`.

| pq | P1 | P2 | C |
|---|---|---|---|
| 11 | 1 | 0 | 0 |
| 10 | 0 | 1 | 0 |
| 01 | 1 | 0 | 1 |
| 00 | 1 | 1 | 1 |

**Sí se cumple.** No hay fila con premisas verdaderas y conclusión falsa.

### v-d | 1.3.1.3 d · Tabla de validez | Guía p. 12

**Consigna:** `¬(p → ¬q) ⊨ ¬(p ∧ q)`.

| pq | P1 | C |
|---|---|---|
| 11 | 1 | 0 |
| 10 | 0 | 1 |
| 01 | 0 | 1 |
| 00 | 0 | 1 |

**No se cumple.** Contraejemplo: V(p)=1, V(q)=1. Todas las premisas valen 1 y la conclusión vale 0.

### v-e | 1.3.1.3 e · Tabla de validez | Guía p. 12

**Consigna:** `⊨ ¬(p → q) → (p ∧ ¬q)`.

| pq | C |
|---|---|
| 11 | 1 |
| 10 | 1 |
| 01 | 1 |
| 00 | 1 |

**Sí se cumple.** La conclusión es verdadera en todas las filas: es tautológica.

### v-f | 1.3.1.3 f · Tabla de validez | Guía p. 12

**Consigna:** `p ⊨ (q ∧ r) → ¬p`.

| pqr | P1 | C |
|---|---|---|
| 111 | 1 | 0 |
| 110 | 1 | 1 |
| 101 | 1 | 1 |
| 100 | 1 | 1 |
| 011 | 0 | 1 |
| 010 | 0 | 1 |
| 001 | 0 | 1 |
| 000 | 0 | 1 |

**No se cumple.** Contraejemplo: V(p)=1, V(q)=1, V(r)=1. Todas las premisas valen 1 y la conclusión vale 0.

### v-g | 1.3.1.3 g · Tabla de validez | Guía p. 12

**Consigna:** `⊨ (p ∨ (q ∧ r)) → ((p ∨ q) ∧ r)`.

| pqr | C |
|---|---|
| 111 | 1 |
| 110 | 0 |
| 101 | 1 |
| 100 | 0 |
| 011 | 1 |
| 010 | 1 |
| 001 | 1 |
| 000 | 1 |

**No se cumple.** Contraejemplo: V(p)=1, V(q)=1, V(r)=0. Todas las premisas valen 1 y la conclusión vale 0.

### v-h | 1.3.1.3 h · Tabla de validez | Guía p. 12

**Consigna:** `p ∨ (q ∨ r),¬((q ∨ r) ∨ p) ⊨ ¬¬¬p`.

| pqr | P1 | P2 | C |
|---|---|---|---|
| 111 | 1 | 0 | 0 |
| 110 | 1 | 0 | 0 |
| 101 | 1 | 0 | 0 |
| 100 | 1 | 0 | 0 |
| 011 | 1 | 0 | 1 |
| 010 | 1 | 0 | 1 |
| 001 | 1 | 0 | 1 |
| 000 | 0 | 1 | 1 |

**Sí se cumple.** No existe una fila con todas las premisas 1; las premisas son conjuntamente insatisfacibles. La conclusión no necesita ser tautológica.

### v-i | 1.3.1.3 i · Tabla de validez | Guía p. 12

**Consigna:** `p → (q → r),¬¬r ⊨ ¬p`.

| pqr | P1 | P2 | C |
|---|---|---|---|
| 111 | 1 | 1 | 0 |
| 110 | 0 | 0 | 0 |
| 101 | 1 | 1 | 0 |
| 100 | 1 | 0 | 0 |
| 011 | 1 | 1 | 1 |
| 010 | 1 | 0 | 1 |
| 001 | 1 | 1 | 1 |
| 000 | 1 | 0 | 1 |

**No se cumple.** Contraejemplo: V(p)=1, V(q)=1, V(r)=1. Todas las premisas valen 1 y la conclusión vale 0.

### v-j | 1.3.1.3 j · Tabla de validez | Guía p. 12

**Consigna:** `(q ∧ s) ∨ (¬p ∨ r),(q ∧ p) ↔ r ⊨ r`.

| pqrs | P1 | P2 | C |
|---|---|---|---|
| 1111 | 1 | 1 | 1 |
| 1110 | 1 | 1 | 1 |
| 1101 | 1 | 0 | 0 |
| 1100 | 0 | 0 | 0 |
| 1011 | 1 | 0 | 1 |
| 1010 | 1 | 0 | 1 |
| 1001 | 0 | 1 | 0 |
| 1000 | 0 | 1 | 0 |
| 0111 | 1 | 0 | 1 |
| 0110 | 1 | 0 | 1 |
| 0101 | 1 | 1 | 0 |
| 0100 | 1 | 1 | 0 |
| 0011 | 1 | 0 | 1 |
| 0010 | 1 | 0 | 1 |
| 0001 | 1 | 1 | 0 |
| 0000 | 1 | 1 | 0 |

**No se cumple.** Contraejemplo: V(p)=0, V(q)=1, V(r)=0, V(s)=1. Todas las premisas valen 1 y la conclusión vale 0.

