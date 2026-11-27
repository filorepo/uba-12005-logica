## Práctica complementaria · TAUT
### taut-tablas | 1.3.1.1 o · Cinco tablas de práctica | Ejemplos propios equivalentes al ejercicio aleatorio

**Configuración de la consigna:** cinco fórmulas, profundidad 4 y tres letras. Las siguientes son ejemplos propios con esas características, no una supuesta clave de una sesión de TAUT.

**Procedimiento.** Escribir las ocho filas pqr; evaluar desde las partes internas; clasificar la columna principal: todos 1=T, todos 0=K, mezcla=C. ¬ invierte; ∧ requiere dos 1; ∨ alguno; → falla sólo 1→0; ↔ compara igualdad.

**F1.** `¬¬((p∧q)→r)`.

**F2.** `¬(((p∨q)∧¬r)→(p→(q∨r)))`.

**F3.** `((p→q)→r)∨¬(p∧(q∨r))`.

**F4.** `¬((p∨q)→(r∨¬r))`.

**F5.** `((p∧q)∨(p∧¬q))↔(p∧(r∨¬r))`.

| pqr | F1 | F2 | F3 | F4 | F5 |
|---|---|---|---|---|---|
| 111 | 1 | 0 | 1 | 0 | 1 |
| 110 | 0 | 0 | 0 | 0 | 1 |
| 101 | 1 | 0 | 1 | 0 | 1 |
| 100 | 1 | 1 | 1 | 0 | 1 |
| 011 | 1 | 0 | 1 | 0 | 1 |
| 010 | 1 | 0 | 1 | 0 | 1 |
| 001 | 1 | 0 | 1 | 0 | 1 |
| 000 | 1 | 0 | 1 | 0 | 1 |

**Clasificaciones:** F1: C, F2: C, F3: C, F4: K, F5: T.

**Ejemplo F5.** El miembro izquierdo vale p: si p=0, ambos disyuntos son 0; si p=1, q o ¬q hace uno verdadero. El derecho también vale p porque r∨¬r=1. El bicondicional compara valores siempre iguales: T. Para responder con tablas, escribir igualmente las columnas solicitadas, no reemplazarlas sólo por esta observación.

### taut-validez | 1.3.1.3 k · Cinco argumentos con tabla | Práctica propia · todos los valores

**Configuración:** cinco argumentos, dos premisas, profundidad máxima 3 y hasta tres letras. Ejemplos propios; la página web genera otros casos.

**Procedimiento.** Calcular P1, P2 y C en cada fila; una triple **110** es contraejemplo. Ninguna otra triple refuta. En la tabla cada casilla contiene, en ese orden, los valores P1/P2/C; pqr identifica la valuación completa. Para los argumentos sin r, su valor no altera el resultado.

**A1.** `p→q,p⊨q`.

**A2.** `p→q,q⊨p`.

**A3.** `p∨q,¬q⊨p`.

**A4.** `p→(q∧r),p⊨r`.

**A5.** `p→q,¬p⊨¬q`.

| pqr | A1 | A2 | A3 | A4 | A5 |
|---|---|---|---|---|---|
| 111 | 111 | 111 | 101 | 111 | 100 |
| 110 | 111 | 111 | 101 | 010 | 100 |
| 101 | 010 | 001 | 111 | 011 | 001 |
| 100 | 010 | 001 | 111 | 010 | 001 |
| 011 | 101 | 110 | 100 | 101 | 110 |
| 010 | 101 | 110 | 100 | 100 | 110 |
| 001 | 100 | 100 | 010 | 101 | 111 |
| 000 | 100 | 100 | 010 | 100 | 111 |

**A1, A3 y A4 válidos:** no aparece 110 en sus columnas. **A2 inválido:** p=0,q=1 (r cualquiera) da P1=P2=1,C=0. **A5 inválido:** p=0,q=1 también da premisas verdaderas y ¬q falsa. A2 afirma el consecuente; A5 niega el antecedente: ninguna es una regla válida.

### taut-valores | 1.3.1.6 f · Cinco valuaciones dadas | Práctica propia con desarrollo

**Configuración:** cinco fórmulas de profundidad 4 y tres letras, con valuaciones dadas. Se usan F1–F5 del bloque de tablas; se reproducen para que no sea necesario buscar sus definiciones.

**Procedimiento y formato.** Copiar los valores dados; calcular las subfórmulas; informar V(F)=… . ¬ invierte, ∧ pide ambos 1, ∨ alguno, → sólo falla 1→0, ↔ pide igualdad. No convertir un resultado de esta fila en una clasificación general.

**1.** `¬¬((p∧q)→r)`; p=1,q=1,r=0. **Resultado: 0.**

**2.** `¬(((p∨q)∧¬r)→(p→(q∨r)))`; p=1,q=0,r=0. **Resultado: 1.**

**3.** `((p→q)→r)∨¬(p∧(q∨r))`; p=1,q=1,r=0. **Resultado: 0.**

**4.** `¬((p∨q)→(r∨¬r))`; p=0,q=0,r=1. **Resultado: 0.**

**5.** `((p∧q)∨(p∧¬q))↔(p∧(r∨¬r))`; p=0,q=1,r=0. **Resultado: 1.**

**Desarrollo del caso 2.** p∨q=1; ¬r=1; (p∨q)∧¬r=1; q∨r=0; p→(q∨r)=0; el condicional exterior antes de negar es 1→0=0; su negación da 1. La raíz de la fórmula es esa última negación, no el condicional.

### e142 | 1.4.2 · Cinco deducciones de práctica | Guía p. 15 · ejemplos propios para TAUT

**Configuración de la consigna:** cinco argumentos de dos premisas, hasta tres letras y profundidad máxima 3. Estos ejemplos son fijos y resueltos para practicar en papel.

**Procedimiento.** Anotar premisas y meta; si la meta es A→B, suponer A y obtener B; si es conjunción, obtener las dos partes; ante una disyunción de premisas, llevar ambos casos a la misma conclusión.

**Reglas usadas aquí.** E→: A→B y A dan B. E∧: A∧B da A o B. I∧: A y B dan A∧B. Rep reitera una línea accesible. I→ descarga el bloque A…B y da A→B. E¬ de A y ¬A da ⊥; EFSQ de ⊥ da cualquier fórmula. E∨ de A∨B, A→C y B→C da C. Una línea interna de un bloque cerrado deja de estar disponible.

**Entrega.** Numeración, fórmula, regla y referencias. Las barras indican supuestos; no se admiten premisas nuevas. Un contraejemplo semántico prueba que no hay derivación clásica correcta: antes de buscar indefinidamente, revisar la validez si no viene garantizada.

### taut-dn-1 | 1.4.2 · Ejemplo 1 | Práctica propia · reglas básicas

**Meta:** `p→q,p⊢q`.

**Plan.** Activar el condicional con su antecedente.

```text
1 p→q  premisa
2 p  premisa
3 q  E→ 1,2
```

### taut-dn-2 | 1.4.2 · Ejemplo 2 | Práctica propia · reglas básicas

**Meta:** `p∨q,¬q⊢p`.

**Plan.** Construir p→p y q→p; el segundo por contradicción y EFSQ.

```text
1 p∨q  premisa
2 ¬q  premisa
3 │ p  supuesto
4 │ p  Rep 3
5 p→p  I→ 3-4
6 │ q  supuesto
7 │ ⊥  E¬ 2,6
8 │ p  EFSQ 7
9 q→p  I→ 6-8
10 p  E∨ 1,5,9
```

### taut-dn-3 | 1.4.2 · Ejemplo 3 | Práctica propia · reglas básicas

**Meta:** `p→(q∧r),p⊢q∧p`.

**Plan.** Obtener la conjunción del consecuente, extraer q y reunirlo con p.

```text
1 p→(q∧r)  premisa
2 p  premisa
3 q∧r  E→ 1,2
4 q  E∧ 3
5 q∧p  I∧ 4,2
```

### taut-dn-4 | 1.4.2 · Ejemplo 4 | Práctica propia · reglas básicas

**Meta:** `p→q,q→r⊢p→r`.

**Plan.** Suponer p, recorrer la cadena de condicionales y descargar p.

```text
1 p→q  premisa
2 q→r  premisa
3 │ p  supuesto
4 │ q  E→ 1,3
5 │ r  E→ 2,4
6 p→r  I→ 3-5
```

### taut-dn-5 | 1.4.2 · Ejemplo 5 | Práctica propia · reglas básicas

**Meta:** `p∨q,p→q⊢q`.

**Plan.** Ya hay un condicional de un caso; construir q→q para el otro.

```text
1 p∨q  premisa
2 p→q  premisa
3 │ q  supuesto
4 │ q  Rep 3
5 q→q  I→ 3-4
6 q  E∨ 1,2,5
```

