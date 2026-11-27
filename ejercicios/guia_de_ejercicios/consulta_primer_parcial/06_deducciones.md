## Deducción natural · reglas y pruebas
### e141 | 1.4.1 · Sin supuestos | Guía p. 14

**Procedimiento.** Copiar premisas → extraer conjunciones y pares de negaciones → aplicar condicionales cuyo antecedente esté disponible → construir la conectiva de la meta. En esta consigna no se abren supuestos ni se usan I→, I¬, E¬ o EFSQ.

| Regla | Datos → resultado | Restricción |
|---|---|---|
| I∧ | A, B → A∧B | Ambos disponibles; no basta uno. |
| E∧ | A∧B → A, o B | Sólo un componente inmediato por paso. |
| I∨ | A → A∨B, o B∨A | B puede ser cualquier fórmula; no se afirma B. |
| E∨ | A∨B, A→C, B→C → C | Mismo C para los dos disyuntos completos. |
| E→ | A→B, A → B | El antecedente debe coincidir exactamente. |
| DN | ¬¬A → A | Quitar dos negaciones; regla clásica. |
| Rep | A → A | Citar una línea accesible; no alterar A. |

**Formato.** Una línea por fórmula, con regla y números anteriores. E∨ aquí usa tres fórmulas, no extrae un disyunto. La última línea debe ser la meta completa. Las letras irrelevantes de una disyunción pueden aparecer por I∨ sin probarse.

### dn-1ai | 1.4.1 a | Guía p. 14

**Meta:** `p ⊢ (p ∨ q) ∨ (r ∧ ¬¬s)`.

**Plan.** La meta es una disyunción cuyo disyunto izquierdo se obtiene de p. Introducir primero p∨q y después la disyunción exterior. No hace falta probar r ni ¬¬s.

```text
1 p  premisa
2 p∨q  I∨ 1
3 (p∨q)∨(r∧¬¬s)  I∨ 2
```

**Control.** No se abrió ningún supuesto.

### dn-1bi | 1.4.1 b | Guía p. 14

**Meta:** `p → (q → r),p,q ⊢ r`.

**Plan.** Aplicar primero el condicional externo con p; el resultado es q→r, al que se aplica q.

```text
1 p→(q→r)  premisa
2 p  premisa
3 q  premisa
4 q→r  E→ 1,2
5 r  E→ 3,4
```

**Control.** No se abrió ningún supuesto.

### dn-1ci | 1.4.1 c | Guía p. 14

**Meta:** `p ∧ (q ∧ r) ⊢ (p ∧ q) ∧ r`.

**Plan.** Extraer p y q∧r; extraer q y r; reconstruir en la nueva agrupación. La última I∧ usa p∧q y r, no q y p∧q.

```text
1 p∧(q∧r)  premisa
2 p  E∧ 1
3 q∧r  E∧ 1
4 q  E∧ 3
5 r  E∧ 3
6 p∧q  I∧ 2,4
7 (p∧q)∧r  I∧ 6,5
```

**Control.** No se abrió ningún supuesto.

### dn-1di | 1.4.1 d | Guía p. 14

**Meta:** `p ∧ q ⊢ (p ∨ r) ∧ (q ∨ r)`.

**Plan.** Extraer cada conyunto, introducir la disyunción correspondiente y reunir ambas.

```text
1 p∧q  premisa
2 p  E∧ 1
3 q  E∧ 1
4 p∨r  I∨ 2
5 q∨r  I∨ 3
6 (p∨r)∧(q∨r)  I∧ 4,5
```

**Control.** No se abrió ningún supuesto.

### dn-1ei | 1.4.1 e | Guía p. 14

**Meta:** `¬¬p ∧ q,p → r ⊢ r`.

**Plan.** Extraer ¬¬p, quitar las dos negaciones y activar p→r. No aplicar E→ directamente a ¬¬p.

```text
1 ¬¬p∧q  premisa
2 p→r  premisa
3 ¬¬p  E∧ 1
4 p  DN 3
5 r  E→ 2,4
```

**Control.** No se abrió ningún supuesto.

### dn-1fi | 1.4.1 f | Guía p. 14

**Meta:** `p,(p ∨ q) → r ⊢ r ∨ ¬s`.

**Plan.** El condicional pide p∨q. Construirlo desde p, obtener r y ampliar la conclusión por I∨.

```text
1 p  premisa
2 (p∨q)→r  premisa
3 p∨q  I∨ 1
4 r  E→ 2,3
5 r∨¬s  I∨ 4
```

**Control.** No se abrió ningún supuesto.

### dn-1gi | 1.4.1 g | Guía p. 14

**Meta:** `p,p → q,(p ∧ q) → r ⊢ r`.

**Plan.** Obtener q; el segundo condicional necesita toda la conjunción p∧q. Construirla antes de usarlo.

```text
1 p  premisa
2 p→q  premisa
3 (p∧q)→r  premisa
4 q  E→ 1,2
5 p∧q  I∧ 1,4
6 r  E→ 3,5
```

**Control.** No se abrió ningún supuesto.

### dn-1hi | 1.4.1 h | Guía p. 14

**Meta:** `¬¬¬¬¬¬p ⊢ p`.

**Plan.** Cada DN quita dos negaciones, no una ni todas sin referencia. Tres pasos eliminan las seis.

```text
1 ¬¬¬¬¬¬p  premisa
2 ¬¬¬¬p  DN 1
3 ¬¬p  DN 2
4 p  DN 3
```

**Control.** No se abrió ningún supuesto.

### dn-1ii | 1.4.1 i | Guía p. 14

**Meta:** `(p∧q)∨(q∧r),(p∧q) → s,(q∧r) → s ⊢ s∨t`.

**Plan.** Los casos son las fórmulas completas p∧q y q∧r. Ya se tienen ambos condicionales hacia s; E∨ no requiere supuestos nuevos. Luego I∨.

```text
1 (p∧q)∨(q∧r)  premisa
2 (p∧q)→s  premisa
3 (q∧r)→s  premisa
4 s  E∨ 1,2,3
5 s∨t  I∨ 4
```

**Control.** No se abrió ningún supuesto.

### dn-1ji | 1.4.1 j | Guía p. 14

**Meta:** `¬¬¬s,¬s → ¬t,¬t → ¬r,¬r → p ⊢ p`.

**Plan.** Reducir ¬¬¬s a ¬s; encadenar los tres condicionales. No reducir a s.

```text
1 ¬¬¬s  premisa
2 ¬s→¬t  premisa
3 ¬t→¬r  premisa
4 ¬r→p  premisa
5 ¬s  DN 1
6 ¬t  E→ 2,5
7 ¬r  E→ 3,6
8 p  E→ 4,7
```

**Control.** No se abrió ningún supuesto.

## Deducción natural · reglas y pruebas
### e143 | 1.4.3 · Todas las reglas básicas | Guía p. 15

**Procedimiento.** Mirar la conectiva principal de la meta: ∧ exige reunir; → suponer antecedente; ¬ suponer su interior y buscar ⊥; ∨ buscar un disyunto o hacer casos. Mirar también las premisas hacia adelante. Para una meta positiva sin ruta directa, en clásica puede suponerse su negación y usar I¬ + DN.

| Regla | Datos → resultado | Restricción |
|---|---|---|
| I∧ | A, B → A∧B | Ambos disponibles; no basta uno. |
| E∧ | A∧B → A, o B | Sólo un componente inmediato por paso. |
| I∨ | A → A∨B, o B∨A | B puede ser cualquier fórmula; no se afirma B. |
| E∨ | A∨B, A→C, B→C → C | Mismo C para los dos disyuntos completos. |
| E→ | A→B, A → B | El antecedente debe coincidir exactamente. |
| DN | ¬¬A → A | Quitar dos negaciones; regla clásica. |
| Rep | A → A | Citar una línea accesible; no alterar A. |

| Regla | Bloque o datos | Al cerrar / resultado |
|---|---|---|
| I→ | Suponer A en i; obtener B en j | A→B, referencia i–j; descargar A. |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, referencia i–j; descargar A. |
| E¬ | A y ¬A accesibles | ⊥; no descarga nada. |
| EFSQ | ⊥ accesible | Cualquiera C; no descarga nada. |

**Alcance.** Una línea es accesible si está en el bloque actual o en uno exterior todavía abierto. Las barras verticales indican supuestos abiertos. Una vez cerrado un bloque, no se pueden usar sus líneas internas fuera de él. I→ e I¬ citan el bloque que descargan; esto no es usar libremente sus líneas. Cerrar de adentro hacia afuera. Los supuestos no son nuevas premisas permanentes.

**E∨ en esta guía.** Se construyen los dos condicionales A→C y B→C y luego se aplica E∨ a esos condicionales y A∨B. Si otro formato representa directamente dos subpruebas, no mezclar sus referencias con la versión que aquí se exige.

**Formato.** Premisas rotuladas; cada supuesto con barra; cada descarga cita el inicio y el final del bloque. Con ⊢ sin premisas, al terminar no puede quedar ningún supuesto abierto. EFSQ y DN deben escribirse, no quedar como saltos tácitos.

### dn-3ai | 1.4.3 a | Guía p. 15

**Meta:** `ϕ ⊢ ϕ ∧ ϕ`.

**Plan.** Construir una conjunción cuyos componentes coinciden. Se escribe Rep para exhibir dos líneas, conforme al formato de la clave.

```text
1 ϕ  premisa
2 ϕ  Rep 1
3 ϕ∧ϕ  I∧ 1,2
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-3bi | 1.4.3 b | Guía p. 15

**Meta:** `⊢ ϕ → (ψ → ϕ)`.

**Plan.** Meta condicional anidada: suponer ϕ, luego ψ; ϕ sigue accesible desde el bloque exterior. Repetirla y cerrar en orden inverso.

```text
1 │ ϕ  supuesto
2 │ │ ψ  supuesto
3 │ │ ϕ  Rep 1
4 │ ψ→ϕ  I→ 2-3
5 ϕ→(ψ→ϕ)  I→ 1-4
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-3ci | 1.4.3 c | Guía p. 15

**Meta:** `⊢ (p → (q → r)) → (q → (p → r))`.

**Plan.** Suponer el condicional inicial, luego q y luego p. E→ produce q→r y después r. Descargar p, luego q, luego la primera hipótesis.

```text
1 │ p→(q→r)  supuesto
2 │ │ q  supuesto
3 │ │ │ p  supuesto
4 │ │ │ q→r  E→ 1,3
5 │ │ │ r  E→ 2,4
6 │ │ p→r  I→ 3-5
7 │ q→(p→r)  I→ 2-6
8 (p→(q→r))→(q→(p→r))  I→ 1-7
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-3di | 1.4.3 d | Guía p. 15

**Meta:** `⊢ (ϕ ∧ (ϕ → ψ)) → ψ`.

**Plan.** Suponer toda la conjunción del antecedente; extraer ϕ y ϕ→ψ, obtener ψ y cerrar.

```text
1 │ ϕ∧(ϕ→ψ)  supuesto
2 │ ϕ  E∧ 1
3 │ ϕ→ψ  E∧ 1
4 │ ψ  E→ 2,3
5 (ϕ∧(ϕ→ψ))→ψ  I→ 1-4
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-3ei | 1.4.3 e | Guía p. 15

**Meta:** `ϕ ∨ ϕ ⊢ ϕ`.

**Plan.** Ambas alternativas son ϕ. Construir ϕ→ϕ y repetir ese condicional para aplicar la versión de E∨ de la guía.

```text
1 ϕ∨ϕ  premisa
2 │ ϕ  supuesto
3 │ ϕ  Rep 2
4 ϕ→ϕ  I→ 2-3
5 ϕ→ϕ  Rep 4
6 ϕ  E∨ 1,4,5
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-3fi | 1.4.3 f | Guía p. 15

**Meta:** `ϕ ∨ (ϕ ∧ ψ) ⊢ ϕ`.

**Plan.** Construir ϕ→ϕ y (ϕ∧ψ)→ϕ. La disyunción sola no autoriza escoger el primer disyunto.

```text
1 ϕ∨(ϕ∧ψ)  premisa
2 │ ϕ  supuesto
3 │ ϕ  Rep 2
4 ϕ→ϕ  I→ 2-3
5 │ ϕ∧ψ  supuesto
6 │ ϕ  E∧ 5
7 (ϕ∧ψ)→ϕ  I→ 5-6
8 ϕ  E∨ 1,4,7
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-3gi | 1.4.3 g | Guía p. 15

**Meta:** `¬ϕ ⊢ ϕ → ψ`.

**Plan.** Suponer ϕ para introducir →. Choca con ¬ϕ y da ⊥; EFSQ permite ψ. Esta prueba requiere intuicionista o clásica, no minimal.

```text
1 ¬ϕ  premisa
2 │ ϕ  supuesto
3 │ ⊥  E¬ 1,2
4 │ ψ  EFSQ 3
5 ϕ→ψ  I→ 2-4
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-3hi | 1.4.3 h | Guía p. 15

**Meta:** `¬ϕ → ϕ ⊢ ϕ`.

**Plan.** Suponer ¬ϕ; la premisa produce ϕ y la contradicción permite ¬¬ϕ. DN entrega ϕ. El último paso es específicamente clásico.

```text
1 ¬ϕ→ϕ  premisa
2 │ ¬ϕ  supuesto
3 │ ϕ  E→ 1,2
4 │ ⊥  E¬ 2,3
5 ¬¬ϕ  I¬ 2-4
6 ϕ  DN 5
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-3ii | 1.4.3 i | Guía p. 15

**Meta:** `ϕ ⊢ ϕ ∧ (ϕ ∨ ψ)`.

**Plan.** Desde ϕ introducir ϕ∨ψ; combinar la premisa con esa disyunción. No usar la premisa como si ya fuera la conclusión completa.

```text
1 ϕ  premisa
2 ϕ∨ψ  I∨ 1
3 ϕ∧(ϕ∨ψ)  I∧ 1,2
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-3ji | 1.4.3 j | Guía p. 15

**Meta:** `ϕ ∨ ψ ⊢ ψ ∨ ϕ`.

**Plan.** Por casos, obtener ψ∨ϕ desde cada alternativa. Cerrar los dos condicionales y aplicar E∨. Cada I∨ cita el supuesto de su propio bloque.

```text
1 ϕ∨ψ  premisa
2 │ ϕ  supuesto
3 │ ψ∨ϕ  I∨ 2
4 ϕ→(ψ∨ϕ)  I→ 2-3
5 │ ψ  supuesto
6 │ ψ∨ϕ  I∨ 5
7 ψ→(ψ∨ϕ)  I→ 5-6
8 ψ∨ϕ  E∨ 1,4,7
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

## Deducción natural · reglas y pruebas
### e144 | 1.4.4 · Pruebas intermedias y difíciles | Guía p. 15

**Procedimiento.** Distinguir ⊢ de ⊣⊢ → fijar premisas de cada dirección → planificar regla final → descomponer metas auxiliares → justificar y descargar cada bloque. Una regla derivada nombrada en la consigna es aquí la **meta**, no un permiso para citarla.

| Regla | Datos → resultado | Restricción |
|---|---|---|
| I∧ | A, B → A∧B | Ambos disponibles; no basta uno. |
| E∧ | A∧B → A, o B | Sólo un componente inmediato por paso. |
| I∨ | A → A∨B, o B∨A | B puede ser cualquier fórmula; no se afirma B. |
| E∨ | A∨B, A→C, B→C → C | Mismo C para los dos disyuntos completos. |
| E→ | A→B, A → B | El antecedente debe coincidir exactamente. |
| DN | ¬¬A → A | Quitar dos negaciones; regla clásica. |
| Rep | A → A | Citar una línea accesible; no alterar A. |

| Regla | Bloque o datos | Al cerrar / resultado |
|---|---|---|
| I→ | Suponer A en i; obtener B en j | A→B, referencia i–j; descargar A. |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, referencia i–j; descargar A. |
| E¬ | A y ¬A accesibles | ⊥; no descarga nada. |
| EFSQ | ⊥ accesible | Cualquiera C; no descarga nada. |

**Alcance.** Una línea es accesible si está en el bloque actual o en uno exterior todavía abierto. Las barras verticales indican supuestos abiertos. Una vez cerrado un bloque, no se pueden usar sus líneas internas fuera de él. I→ e I¬ citan el bloque que descargan; esto no es usar libremente sus líneas. Cerrar de adentro hacia afuera. Los supuestos no son nuevas premisas permanentes.

**E∨ en esta guía.** Se construyen los dos condicionales A→C y B→C y luego se aplica E∨ a esos condicionales y A∨B. Si otro formato representa directamente dos subpruebas, no mezclar sus referencias con la versión que aquí se exige.

**Atajos prohibidos en estas respuestas.** No se citan como reglas MT, SD, De Morgan, transposición, tercero excluido o equivalencias semánticas. Se despliegan mediante reglas básicas. En ϕ⊣⊢ψ las pruebas tienen premisas opuestas: reiniciar numeración y distinguir los sentidos.

### dn-4ai | 1.4.4 a · ida | Guía p. 15

**Meta:** `ϕ → ψ ⊢ ¬ψ → ¬ϕ`.

**Plan.** Ida: suponer ¬ψ y luego ϕ; producir ψ y una contradicción. Vuelta: suponer ϕ y luego ¬ψ; obtener ¬ϕ, cerrar ¬¬ψ y usar DN. La vuelta usa lógica clásica.

```text
1 ϕ→ψ  premisa
2 │ ¬ψ  supuesto
3 │ │ ϕ  supuesto
4 │ │ ψ  E→ 1,3
5 │ │ ⊥  E¬ 2,4
6 │ ¬ϕ  I¬ 3-5
7 ¬ψ→¬ϕ  I→ 2-6
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4av | 1.4.4 a · vuelta | Guía p. 15

**Meta:** `¬ψ → ¬ϕ ⊢ ϕ → ψ`.

**Plan.** Ida: suponer ¬ψ y luego ϕ; producir ψ y una contradicción. Vuelta: suponer ϕ y luego ¬ψ; obtener ¬ϕ, cerrar ¬¬ψ y usar DN. La vuelta usa lógica clásica.

```text
1 ¬ψ→¬ϕ  premisa
2 │ ϕ  supuesto
3 │ │ ¬ψ  supuesto
4 │ │ ¬ϕ  E→ 1,3
5 │ │ ⊥  E¬ 2,4
6 │ ¬¬ψ  I¬ 3-5
7 │ ψ  DN 6
8 ϕ→ψ  I→ 2-7
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4bi | 1.4.4 b | Guía p. 15

**Meta:** `⊢ (¬ψ ∧ (ϕ → ψ)) → ¬ϕ`.

**Plan.** Suponer la conjunción; separar ¬ψ y ϕ→ψ. Para ¬ϕ, suponer ϕ y llegar a ψ/¬ψ.

```text
1 │ ¬ψ∧(ϕ→ψ)  supuesto
2 │ ¬ψ  E∧ 1
3 │ ϕ→ψ  E∧ 1
4 │ │ ϕ  supuesto
5 │ │ ψ  E→ 3,4
6 │ │ ⊥  E¬ 2,5
7 │ ¬ϕ  I¬ 4-6
8 (¬ψ∧(ϕ→ψ))→¬ϕ  I→ 1-7
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-4ci | 1.4.4 c · ida | Guía p. 15

**Meta:** `ϕ ∨ (ψ ∨ χ) ⊢ (ϕ ∨ ψ) ∨ χ`.

**Plan.** Hacer casos sobre la disyunción principal; cuando un caso sea otra disyunción, hacer casos internos. No citar asociatividad: es justamente lo que se demuestra. Se desarrollan los dos sentidos.

```text
1 ϕ∨(ψ∨χ)  premisa
2 │ ϕ  supuesto
3 │ ϕ∨ψ  I∨ 2
4 │ (ϕ∨ψ)∨χ  I∨ 3
5 ϕ→((ϕ∨ψ)∨χ)  I→ 2-4
6 │ ψ∨χ  supuesto
7 │ │ ψ  supuesto
8 │ │ ϕ∨ψ  I∨ 7
9 │ │ (ϕ∨ψ)∨χ  I∨ 8
10 │ ψ→((ϕ∨ψ)∨χ)  I→ 7-9
11 │ │ χ  supuesto
12 │ │ (ϕ∨ψ)∨χ  I∨ 11
13 │ χ→((ϕ∨ψ)∨χ)  I→ 11-12
14 │ (ϕ∨ψ)∨χ  E∨ 6,10,13
15 (ψ∨χ)→((ϕ∨ψ)∨χ)  I→ 6-14
16 (ϕ∨ψ)∨χ  E∨ 1,5,15
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4cv | 1.4.4 c · vuelta | Guía p. 15

**Meta:** `(ϕ ∨ ψ) ∨ χ ⊢ ϕ ∨ (ψ ∨ χ)`.

**Plan.** Hacer casos sobre la disyunción principal; cuando un caso sea otra disyunción, hacer casos internos. No citar asociatividad: es justamente lo que se demuestra. Se desarrollan los dos sentidos.

```text
1 (ϕ∨ψ)∨χ  premisa
2 │ ϕ∨ψ  supuesto
3 │ │ ϕ  supuesto
4 │ │ ϕ∨(ψ∨χ)  I∨ 3
5 │ ϕ→(ϕ∨(ψ∨χ))  I→ 3-4
6 │ │ ψ  supuesto
7 │ │ ψ∨χ  I∨ 6
8 │ │ ϕ∨(ψ∨χ)  I∨ 7
9 │ ψ→(ϕ∨(ψ∨χ))  I→ 6-8
10 │ ϕ∨(ψ∨χ)  E∨ 2,5,9
11 (ϕ∨ψ)→(ϕ∨(ψ∨χ))  I→ 2-10
12 │ χ  supuesto
13 │ ψ∨χ  I∨ 12
14 │ ϕ∨(ψ∨χ)  I∨ 13
15 χ→(ϕ∨(ψ∨χ))  I→ 12-14
16 ϕ∨(ψ∨χ)  E∨ 1,11,15
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4di | 1.4.4 d | Guía p. 15

**Meta:** `⊢ (¬p → (q ∧ r)) → (¬q → p)`.

**Plan.** Tras suponer las dos condiciones, buscar p por contradicción clásica: ¬p produce q∧r y por tanto q, contra ¬q. Cerrar y eliminar doble negación.

```text
1 │ ¬p→(q∧r)  supuesto
2 │ │ ¬q  supuesto
3 │ │ │ ¬p  supuesto
4 │ │ │ q∧r  E→ 1,3
5 │ │ │ q  E∧ 4
6 │ │ │ ⊥  E¬ 2,5
7 │ │ ¬¬p  I¬ 3-6
8 │ │ p  DN 7
9 │ ¬q→p  I→ 2-8
10 (¬p→(q∧r))→(¬q→p)  I→ 1-9
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-4ei | 1.4.4 e | Guía p. 15

**Meta:** `⊢ ¬q → (q → (r ∨ (¬q ∧ p)))`.

**Plan.** Bajo ¬q y q se obtiene ⊥. EFSQ permite toda la disyunción final sin tener que demostrar sus disyuntos.

```text
1 │ ¬q  supuesto
2 │ │ q  supuesto
3 │ │ ⊥  E¬ 1,2
4 │ │ r∨(¬q∧p)  EFSQ 3
5 │ q→(r∨(¬q∧p))  I→ 2-4
6 ¬q→(q→(r∨(¬q∧p)))  I→ 1-5
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-4fi | 1.4.4 f | Guía p. 15

**Meta:** `ϕ ∨ ψ,¬ϕ ⊢ ψ`.

**Plan.** Para SD, construir ϕ→ψ mediante contradicción y explosión, y ψ→ψ por identidad; luego E∨. No citar SD como regla básica.

```text
1 ϕ∨ψ  premisa
2 ¬ϕ  premisa
3 │ ϕ  supuesto
4 │ ⊥  E¬ 2,3
5 │ ψ  EFSQ 4
6 ϕ→ψ  I→ 3-5
7 │ ψ  supuesto
8 │ ψ  Rep 7
9 ψ→ψ  I→ 7-8
10 ψ  E∨ 1,6,9
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4gi | 1.4.4 g | Guía p. 15

**Meta:** `ϕ → ψ,¬ψ ⊢ ¬ϕ`.

**Plan.** Para MT, suponer ϕ; E→ produce ψ, que contradice ¬ψ; cerrar con I¬. No citar MT para probar MT.

```text
1 ϕ→ψ  premisa
2 ¬ψ  premisa
3 │ ϕ  supuesto
4 │ ψ  E→ 1,3
5 │ ⊥  E¬ 2,4
6 ¬ϕ  I¬ 3-5
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4hi | 1.4.4 h | Guía p. 15

**Meta:** `¬p,q ⊢ ¬(((p → q) → q) → p)`.

**Plan.** Suponer el interior de la negación. Para activar su antecedente, construir (p→q)→q usando la premisa q. Entonces obtener p y chocar con ¬p.

```text
1 ¬p  premisa
2 q  premisa
3 │ ((p→q)→q)→p  supuesto
4 │ │ p→q  supuesto
5 │ │ q  Rep 2
6 │ (p→q)→q  I→ 4-5
7 │ p  E→ 3,6
8 │ ⊥  E¬ 1,7
9 ¬(((p→q)→q)→p)  I¬ 3-8
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4ii | 1.4.4 i · ida | Guía p. 15

**Meta:** `¬(ϕ ∧ ψ) ⊢ ¬ϕ ∨ ¬ψ`.

**Plan.** Ida: negar la disyunción meta; construir ¬ϕ mediante un subargumento que primero obtiene ¬ψ; producir la disyunción y contradicción. Cerrar con doble negación y DN. Vuelta: por casos ¬ϕ/¬ψ, negar ϕ∧ψ. No usar De Morgan como atajo.

```text
1 ¬(ϕ∧ψ)  premisa
2 │ ¬(¬ϕ∨¬ψ)  supuesto
3 │ │ ϕ  supuesto
4 │ │ │ ψ  supuesto
5 │ │ │ ϕ∧ψ  I∧ 3,4
6 │ │ │ ⊥  E¬ 1,5
7 │ │ ¬ψ  I¬ 4-6
8 │ │ ¬ϕ∨¬ψ  I∨ 7
9 │ │ ⊥  E¬ 2,8
10 │ ¬ϕ  I¬ 3-9
11 │ ¬ϕ∨¬ψ  I∨ 10
12 │ ⊥  E¬ 2,11
13 ¬¬(¬ϕ∨¬ψ)  I¬ 2-12
14 ¬ϕ∨¬ψ  DN 13
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4iv | 1.4.4 i · vuelta | Guía p. 15

**Meta:** `¬ϕ ∨ ¬ψ ⊢ ¬(ϕ ∧ ψ)`.

**Plan.** Ida: negar la disyunción meta; construir ¬ϕ mediante un subargumento que primero obtiene ¬ψ; producir la disyunción y contradicción. Cerrar con doble negación y DN. Vuelta: por casos ¬ϕ/¬ψ, negar ϕ∧ψ. No usar De Morgan como atajo.

```text
1 ¬ϕ∨¬ψ  premisa
2 │ ¬ϕ  supuesto
3 │ │ ϕ∧ψ  supuesto
4 │ │ ϕ  E∧ 3
5 │ │ ⊥  E¬ 2,4
6 │ ¬(ϕ∧ψ)  I¬ 3-5
7 ¬ϕ→¬(ϕ∧ψ)  I→ 2-6
8 │ ¬ψ  supuesto
9 │ │ ϕ∧ψ  supuesto
10 │ │ ψ  E∧ 9
11 │ │ ⊥  E¬ 8,10
12 │ ¬(ϕ∧ψ)  I¬ 9-11
13 ¬ψ→¬(ϕ∧ψ)  I→ 8-12
14 ¬(ϕ∧ψ)  E∨ 1,7,13
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4ji | 1.4.4 j · ida | Guía p. 15

**Meta:** `¬(ϕ ∨ ψ) ⊢ ¬ϕ ∧ ¬ψ`.

**Plan.** Ida: negar por separado cada disyunto, pues cualquiera produciría la disyunción prohibida. Vuelta: suponer ϕ∨ψ y obtener ⊥ por casos; después I¬.

```text
1 ¬(ϕ∨ψ)  premisa
2 │ ϕ  supuesto
3 │ ϕ∨ψ  I∨ 2
4 │ ⊥  E¬ 1,3
5 ¬ϕ  I¬ 2-4
6 │ ψ  supuesto
7 │ ϕ∨ψ  I∨ 6
8 │ ⊥  E¬ 1,7
9 ¬ψ  I¬ 6-8
10 ¬ϕ∧¬ψ  I∧ 5,9
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4jv | 1.4.4 j · vuelta | Guía p. 15

**Meta:** `¬ϕ ∧ ¬ψ ⊢ ¬(ϕ ∨ ψ)`.

**Plan.** Ida: negar por separado cada disyunto, pues cualquiera produciría la disyunción prohibida. Vuelta: suponer ϕ∨ψ y obtener ⊥ por casos; después I¬.

```text
1 ¬ϕ∧¬ψ  premisa
2 ¬ϕ  E∧ 1
3 ¬ψ  E∧ 1
4 │ ϕ∨ψ  supuesto
5 │ │ ϕ  supuesto
6 │ │ ⊥  E¬ 2,5
7 │ ϕ→⊥  I→ 5-6
8 │ │ ψ  supuesto
9 │ │ ⊥  E¬ 3,8
10 │ ψ→⊥  I→ 8-9
11 │ ⊥  E∨ 4,7,10
12 ¬(ϕ∨ψ)  I¬ 4-11
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4ki | 1.4.4 k · ida | Guía p. 15

**Meta:** `ϕ → ψ ⊢ ¬(ϕ ∧ ¬ψ)`.

**Plan.** Ida: el supuesto ϕ∧¬ψ permite activar ϕ→ψ y contradecir ¬ψ. Vuelta: bajo ϕ, suponer ¬ψ y obtener la conjunción prohibida; cerrar ¬¬ψ y usar DN.

```text
1 ϕ→ψ  premisa
2 │ ϕ∧¬ψ  supuesto
3 │ ϕ  E∧ 2
4 │ ψ  E→ 1,3
5 │ ¬ψ  E∧ 2
6 │ ⊥  E¬ 4,5
7 ¬(ϕ∧¬ψ)  I¬ 2-6
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4kv | 1.4.4 k · vuelta | Guía p. 15

**Meta:** `¬(ϕ ∧ ¬ψ) ⊢ ϕ → ψ`.

**Plan.** Ida: el supuesto ϕ∧¬ψ permite activar ϕ→ψ y contradecir ¬ψ. Vuelta: bajo ϕ, suponer ¬ψ y obtener la conjunción prohibida; cerrar ¬¬ψ y usar DN.

```text
1 ¬(ϕ∧¬ψ)  premisa
2 │ ϕ  supuesto
3 │ │ ¬ψ  supuesto
4 │ │ ϕ∧¬ψ  I∧ 2,3
5 │ │ ⊥  E¬ 1,4
6 │ ¬¬ψ  I¬ 3-5
7 │ ψ  DN 6
8 ϕ→ψ  I→ 2-7
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4li | 1.4.4 l · ida | Guía p. 15

**Meta:** `ϕ → ψ ⊢ ¬ϕ ∨ ψ`.

**Plan.** Ida: negar la disyunción, obtener ¬¬ϕ, luego ϕ y ψ, y contradecir la negación inicial. Vuelta: por casos, producir ϕ→ψ; el caso ¬ϕ requiere EFSQ.

```text
1 ϕ→ψ  premisa
2 │ ¬(¬ϕ∨ψ)  supuesto
3 │ │ ¬ϕ  supuesto
4 │ │ ¬ϕ∨ψ  I∨ 3
5 │ │ ⊥  E¬ 2,4
6 │ ¬¬ϕ  I¬ 3-5
7 │ ϕ  DN 6
8 │ ψ  E→ 1,7
9 │ ¬ϕ∨ψ  I∨ 8
10 │ ⊥  E¬ 2,9
11 ¬¬(¬ϕ∨ψ)  I¬ 2-10
12 ¬ϕ∨ψ  DN 11
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4lv | 1.4.4 l · vuelta | Guía p. 15

**Meta:** `¬ϕ ∨ ψ ⊢ ϕ → ψ`.

**Plan.** Ida: negar la disyunción, obtener ¬¬ϕ, luego ϕ y ψ, y contradecir la negación inicial. Vuelta: por casos, producir ϕ→ψ; el caso ¬ϕ requiere EFSQ.

```text
1 ¬ϕ∨ψ  premisa
2 │ ¬ϕ  supuesto
3 │ │ ϕ  supuesto
4 │ │ ⊥  E¬ 2,3
5 │ │ ψ  EFSQ 4
6 │ ϕ→ψ  I→ 3-5
7 ¬ϕ→(ϕ→ψ)  I→ 2-6
8 │ ψ  supuesto
9 │ │ ϕ  supuesto
10 │ │ ψ  Rep 8
11 │ ϕ→ψ  I→ 9-10
12 ψ→(ϕ→ψ)  I→ 8-11
13 ϕ→ψ  E∨ 1,7,12
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4mi | 1.4.4 m · ida | Guía p. 15

**Meta:** `ϕ ∧ ψ ⊢ ¬(ϕ → ¬ψ)`.

**Plan.** Ida: suponer el condicional negado y confrontar su consecuente con ψ. Vuelta: obtener ϕ y ψ por dos reducciones al absurdo independientes y reunirlas.

```text
1 ϕ∧ψ  premisa
2 │ ϕ→¬ψ  supuesto
3 │ ϕ  E∧ 1
4 │ ¬ψ  E→ 2,3
5 │ ψ  E∧ 1
6 │ ⊥  E¬ 4,5
7 ¬(ϕ→¬ψ)  I¬ 2-6
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4mv | 1.4.4 m · vuelta | Guía p. 15

**Meta:** `¬(ϕ → ¬ψ) ⊢ ϕ ∧ ψ`.

**Plan.** Ida: suponer el condicional negado y confrontar su consecuente con ψ. Vuelta: obtener ϕ y ψ por dos reducciones al absurdo independientes y reunirlas.

```text
1 ¬(ϕ→¬ψ)  premisa
2 │ ¬ϕ  supuesto
3 │ │ ϕ  supuesto
4 │ │ ⊥  E¬ 2,3
5 │ │ ¬ψ  EFSQ 4
6 │ ϕ→¬ψ  I→ 3-5
7 │ ⊥  E¬ 1,6
8 ¬¬ϕ  I¬ 2-7
9 ϕ  DN 8
10 │ ¬ψ  supuesto
11 │ │ ϕ  supuesto
12 │ │ ¬ψ  Rep 10
13 │ ϕ→¬ψ  I→ 11-12
14 │ ⊥  E¬ 1,13
15 ¬¬ψ  I¬ 10-14
16 ψ  DN 15
17 ϕ∧ψ  I∧ 9,16
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4ni | 1.4.4 n · ida | Guía p. 15

**Meta:** `ϕ ∧ ¬ψ ⊢ ¬(ϕ → ψ)`.

**Plan.** Ida: desde ϕ∧¬ψ, el condicional ϕ→ψ lleva a contradicción. Vuelta: demostrar ϕ por DN y ¬ψ por I¬. No confundir este inciso con m: aquí el consecuente negado es ψ.

```text
1 ϕ∧¬ψ  premisa
2 │ ϕ→ψ  supuesto
3 │ ϕ  E∧ 1
4 │ ¬ψ  E∧ 1
5 │ ψ  E→ 2,3
6 │ ⊥  E¬ 4,5
7 ¬(ϕ→ψ)  I¬ 2-6
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4nv | 1.4.4 n · vuelta | Guía p. 15

**Meta:** `¬(ϕ → ψ) ⊢ ϕ ∧ ¬ψ`.

**Plan.** Ida: desde ϕ∧¬ψ, el condicional ϕ→ψ lleva a contradicción. Vuelta: demostrar ϕ por DN y ¬ψ por I¬. No confundir este inciso con m: aquí el consecuente negado es ψ.

```text
1 ¬(ϕ→ψ)  premisa
2 │ ¬ϕ  supuesto
3 │ │ ϕ  supuesto
4 │ │ ⊥  E¬ 2,3
5 │ │ ψ  EFSQ 4
6 │ ϕ→ψ  I→ 3-5
7 │ ⊥  E¬ 1,6
8 ¬¬ϕ  I¬ 2-7
9 ϕ  DN 8
10 │ ψ  supuesto
11 │ │ ϕ  supuesto
12 │ │ ψ  Rep 10
13 │ ϕ→ψ  I→ 11-12
14 │ ⊥  E¬ 1,13
15 ¬ψ  I¬ 10-14
16 ϕ∧¬ψ  I∧ 9,15
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4nni | 1.4.4 ñ | Guía p. 15

**Meta:** `⊢ (p → q) → ((r → q) → ((p ∨ r) → q))`.

**Plan.** Los tres antecedentes de la meta proporcionan exactamente las tres entradas de E∨. Obtener q y descargar los tres supuestos.

```text
1 │ p→q  supuesto
2 │ │ r→q  supuesto
3 │ │ │ p∨r  supuesto
4 │ │ │ q  E∨ 1,2,3
5 │ │ (p∨r)→q  I→ 3-4
6 │ (r→q)→((p∨r)→q)  I→ 2-5
7 (p→q)→((r→q)→((p∨r)→q))  I→ 1-6
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-4oi | 1.4.4 o | Guía p. 15

**Meta:** `q → r,(t ∨ u) → q,¬s → ¬¬q ⊢ (t ∨ ¬s) → r`.

**Plan.** Suponer t∨¬s. En el caso t, construir t∨u; en el caso ¬s, eliminar ¬¬q. Ambos caminos producen r. E∨ y cierre del condicional.

```text
1 q→r  premisa
2 (t∨u)→q  premisa
3 ¬s→¬¬q  premisa
4 │ t∨¬s  supuesto
5 │ │ t  supuesto
6 │ │ t∨u  I∨ 5
7 │ │ q  E→ 2,6
8 │ │ r  E→ 1,7
9 │ t→r  I→ 5-8
10 │ │ ¬s  supuesto
11 │ │ ¬¬q  E→ 3,10
12 │ │ q  DN 11
13 │ │ r  E→ 1,12
14 │ ¬s→r  I→ 10-13
15 │ r  E∨ 4,9,14
16 (t∨¬s)→r  I→ 4-15
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4pi | 1.4.4 p | Guía p. 15

**Meta:** `r → ¬¬(s → q),(s ∧ w) ∧ p ⊢ ¬¬r → q`.

**Plan.** Suponer ¬¬r, reducir a r, activar la primera premisa y reducir ¬¬(s→q). Extraer s de la segunda premisa y obtener q.

```text
1 r→¬¬(s→q)  premisa
2 (s∧w)∧p  premisa
3 │ ¬¬r  supuesto
4 │ r  DN 3
5 │ ¬¬(s→q)  E→ 1,4
6 │ s→q  DN 5
7 │ s∧w  E∧ 2
8 │ s  E∧ 7
9 │ q  E→ 6,8
10 ¬¬r→q  I→ 3-9
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4qi | 1.4.4 q | Guía p. 15

**Meta:** `(r → ¬w) → (¬q → t),¬w ∧ p,t → (m ∧ s) ⊢ ¬q → (s ∨ r)`.

**Plan.** El primer condicional requiere r→¬w, aunque no se tenga r. Construirlo suponiendo r y extrayendo ¬w de la premisa. Así se habilita ¬q→t y la cadena hacia s∨r.

```text
1 (r→¬w)→(¬q→t)  premisa
2 ¬w∧p  premisa
3 t→(m∧s)  premisa
4 │ ¬q  supuesto
5 │ │ r  supuesto
6 │ │ ¬w  E∧ 2
7 │ r→¬w  I→ 5-6
8 │ ¬q→t  E→ 1, 7
9 │ t  E→ 4,8
10 │ m∧s  E→ 3,9
11 │ s  E∧ 10
12 │ s∨r  I∨ 11
13 ¬q→(s∨r)  I→ 4-12
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4ri | 1.4.4 r | Guía p. 15

**Meta:** `(p ∧ q) → r,¬(p ∨ r) → s,p → q ⊢ ¬s → r`.

**Plan.** Con ¬s, obtener p∨r por contradicción clásica: su negación produciría s. Luego casos: desde p construir p∧q y obtener r; desde r reiterarlo. Cerrar ¬s→r.

```text
1 (p∧q)→r  premisa
2 ¬(p∨r)→s  premisa
3 p→q  premisa
4 │ ¬s  supuesto
5 │ │ ¬(p∨r)  supuesto
6 │ │ s  E→ 2,5
7 │ │ ⊥  E¬ 4,6
8 │ ¬¬(p∨r)  I¬ 5-7
9 │ p∨r  DN 8
10 │ │ p  supuesto
11 │ │ q  E→ 3,10
12 │ │ p∧q  I∧ 10,11
13 │ │ r  E→ 1,12
14 │ p→r  I→ 10-13
15 │ │ r  supuesto
16 │ │ r  Rep 15
17 │ r→r  I→ 15-16
18 │ r  E∨ 9,14,17
19 ¬s→r  I→ 4-18
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

### dn-4si | 1.4.4 s | Guía p. 15

**Meta:** `p → (q ∨ r),q → t,¬t ∨ s,s → w,r → ¬(w → ¬u) ⊢ p → w`.

**Plan.** Con p obtener q∨r. Rama q: obtener t; usar ¬t∨s para producir w en ambos casos. Rama r: obtener ¬(w→¬u); suponer ¬w, fabricar w→¬u mediante explosión y llegar a contradicción. DN da w. Unificar las dos ramas y cerrar p→w.

```text
1 p→(q∨r)  premisa
2 q→t  premisa
3 ¬t∨s  premisa
4 s→w  premisa
5 r→¬(w→¬u)  premisa
6 │ p  supuesto
7 │ q∨r  E→ 1,6
8 │ │ q  supuesto
9 │ │ t  E→ 2,8
10 │ │ │ ¬t  supuesto
11 │ │ │ ⊥  E¬ 9,10
12 │ │ │ w  EFSQ 11
13 │ │ ¬t→w  I→ 10-12
14 │ │ w  E∨ 3,4,13
15 │ q→w  I→ 8-14
16 │ │ r  supuesto
17 │ │ ¬(w→¬u)  E→ 5, 16
18 │ │ │ ¬w  supuesto
19 │ │ │ │ w  supuesto
20 │ │ │ │ ⊥  E¬ 18,19
21 │ │ │ │ ¬u  EFSQ 20
22 │ │ │ w→¬u  I→ 19-21
23 │ │ │ ⊥  E¬ 17,22
24 │ │ ¬¬w  I¬ 18-23
25 │ │ w  DN 24
26 │ r→w  I→ 16-25
27 │ w  E∨ 7,15,26
28 p→w  I→ 6-27
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

## Deducción natural · reglas y pruebas
### e145 | 1.4.5 · Pruebas con reglas prohibidas | Guía pp. 15–16

**Procedimiento.** Listar prohibiciones antes de buscar → verificar cada paso, también pasos auxiliares → exhibir una prueba que sólo use el repertorio restante. La verdad de la conclusión no demuestra que se haya respetado la restricción.

**a.** Se prohíbe Rep, pero se permiten I→, I¬, E¬ y DN: I→ descarga un supuesto A tras obtener B; I¬ descarga A tras ⊥; E¬ obtiene ⊥ de A y ¬A; DN obtiene A de ¬¬A.

**b.** Se prohíben Rep y todas las reglas de → y ¬. Usar: I∨ de A a A∨B; I∧ de A y B a A∧B; E∧ de A∧B a cada conyunto. La prueba evita incluso citar dos veces la misma línea en una I∧.

**Formato.** Prueba numerada con referencias y barras de alcance; no ocultar una repetición bajo «es obvio» ni usar equivalencias como pasos.

### dn-5ai | 1.4.5 a | Guía pp. 15–16

**Meta:** `⊢ ϕ→ϕ; sin Rep.`.

**Plan.** Sin Rep: dentro del supuesto ϕ, suponer ¬ϕ, obtener ⊥ y cerrar ¬¬ϕ; DN vuelve a ϕ. Así se puede introducir ϕ→ϕ sin repetición.

```text
1 │ ϕ  supuesto
2 │ │ ¬ϕ  supuesto
3 │ │ ⊥  E¬ 1,2
4 │ ¬¬ϕ  I¬ 2-3
5 │ ϕ  DN 4
6 ϕ→ϕ  I→ 1-5
```

**Control.** No hay premisas ni supuestos abiertos al final: se obtuvo un teorema.

### dn-5bi | 1.4.5 b | Guía pp. 15–16

**Meta:** `ϕ ⊢ ϕ∧ϕ; sin Rep, reglas de → ni de ¬.`.

**Plan.** Crear una nueva aparición de ϕ usando sólo ∨ y ∧: introducir ϕ∨ϕ, unirla con ϕ y extraer ϕ. Con esa línea y la premisa formar ϕ∧ϕ.

```text
1 ϕ  premisa
2 ϕ∨ϕ  I∨ 1
3 ϕ∧(ϕ∨ϕ)  I∧ 1,2
4 ϕ  E∧ 3
5 ϕ∧ϕ  I∧ 1,4
```

**Control.** Todos los supuestos introducidos se descargan; la última línea sólo depende de las premisas iniciales.

