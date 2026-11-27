# Práctica y dos simulacros: segundo parcial de prácticos

Primero resolvé las consignas; después buscá la solución por su número. Las respuestas están más abajo para poder practicar sin verlas al leer el enunciado.

## 1. Entrenamiento breve por operación

Usá papel. Antes de cada resolución escribí qué tipo de tarea es y qué procedimiento corresponde. Si necesitás la guía, consultala y luego repetí el ejercicio sin ayuda. No hace falta asignarte una nota: registrá qué paso faltó y comprobá si podés hacerlo al repetir.

### E1. Cuantificación simple y “sólo”

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

Dominio personas. Fx: filósofo; Lx: lee lógica. Formalizá: a) Todos los filósofos leen lógica. b) Algunos filósofos no leen lógica. c) Sólo los filósofos leen lógica. d) Ningún filósofo lee lógica. e) No todos los filósofos leen lógica. Explicá cuáles expresiones aseguran que existe un filósofo.

### E2. Orden de cuantificadores y relaciones

**Método:** [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

Dominio personas. Ex: estudiante; Px: profesor; Axy: x admira a y. Formalizá: a) Cada estudiante admira a algún profesor. b) Hay un profesor admirado por todos los estudiantes. c) Ningún estudiante admira a todos los profesores. d) Los estudiantes sólo admiran a profesores. e) Hay un profesor que no admira a ningún estudiante. f) Hay un profesor al que ningún estudiante admira.

### E3. Alcance y árbol

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

Analizá **∀x(Px → ∃yRxy) ∧ Rza**: árbol constructivo, signo principal, alcance de cada cuantificador, apariciones libres y ligadas, abierta/cerrada y cantidad de letras de predicado distintas. a es constante y P,R tienen aridad 1 y 2.

### E4. Sustitución y captura

**Método:** [M03: sustituir sin captura](metodos.md#m03). Seguí el procedimiento indicado y controlá los pasos siguientes.

Calculá a) \[c/x\](Px ∧ ∀xRxx); b) \[c/x\]∀y(Rxy → Px); c) \[c/x\]∃xPx. En d), indicá si y es libre para x en ∀yRxy; mostrá cómo evitar la captura mediante renombramiento antes de sustituir.

### E5. Universal, condicional y existencia

**Método:** [M09: testigos existenciales](metodos.md#m09). Seguí el procedimiento indicado y controlá los pasos siguientes.

Demostrá **∀x(Px → Qx), ∃xPx ⊢ ∃xQx** usando las reglas de la guía. Señalá dónde se abre y dónde se elimina el testigo.

### E6. Universal y negación

**Método:** [M08: universales y condicionales](metodos.md#m08) · [M10: negaciones, casos y equivalencias](metodos.md#m10). Seguí el procedimiento indicado y controlá los pasos siguientes.

Demostrá **∀x(Px → Qx), ∀x¬Qx ⊢ ∀x¬Px**. Identificá el nombre arbitrario y justificá por qué se puede generalizar al final.

### E7. Encontrar una prueba falsa

**Método:** [M08: universales y condicionales](metodos.md#m08) · [M12: construir modelos](metodos.md#m12). Seguí el procedimiento indicado y controlá los pasos siguientes.

Alguien escribe: 1) ∃xPx, premisa; 2) Pc, supuesto; 3) ∀xPx, I∀ 2; 4) Pc → ∀xPx, I→ 2–3; 5) ∀xPx, E∃ 1,4. ¿Cuál es el primer paso inválido? Construí un contramodelo de la supuesta consecuencia.

### E8. Evaluar con matriz y cláusulas

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

M

$$
\begin{aligned}
D &= \lbrace 1,2,3\rbrace  \\
I(a) &= 1 \\
I(P) &= \lbrace 1,2\rbrace  \\
I(R) &= \lbrace (1,2),(2,2),(3,1)\rbrace 
\end{aligned}
$$

Dibujá la matriz de R y evaluá: a) ∀x∃yRxy; b) ∃y∀xRxy; c) ∀x(Px → ∃y(Py ∧ Rxy)); d) ∃x(Px ∧ ¬Rxx); e) ∀x(Rxx → Px); f) ∀x∃yRyx. Justificá cada V con los testigos que correspondan y cada F con un fallo suficiente.

### E9. Construir modelos verdadero y falso

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

Para **∀x(Px → Qx) → (∃xPx → ∃xQx)**, decidí si puede ser falsa. Para **∃xPx → ∀xPx**, construí un modelo V y otro F. No confundas una prueba general con un modelo elegido.

### E10. Satisfacibilidad conjunta

**Método:** [M12: construir modelos](metodos.md#m12). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) Construí un modelo de {∃xPx, ∀x(Px → Qx), ∃x¬Qx}. b) Decidí si {∃xPx, ∀x(Px → Qx), ∀x¬Qx} es satisfacible. c) ¿Que cada oración tenga un modelo por separado basta para que el conjunto lo tenga?

### E11. Consecuencia semántica

**Método:** [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

Justificá en un modelo arbitrario: **∀x(Px → Qx), ∃x(Px ∧ Rx) ⊨ ∃x(Qx ∧ Rx)**. Después decidí si **∀x∃yRxy ⊨ ∃y∀xRxy**; si no, presentá un contramodelo.

### E12. Variantes opcionales

**Método:** [M04: funciones, recursión y expresividad](metodos.md#m04) · [M15: cambios de dominio](metodos.md#m15). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) Con función unaria f y predicado unario P, clasificá f(f(a)), ∀xf(x) y Pf(a) en término/fórmula/ninguna. b) Contá cuantificadores, conectivas y apariciones de predicado en ∀x(Px → ∃y(Qy ∧ Rxy)). c) Si

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \lbrace 1\rbrace 
\end{aligned}
$$

¿puede una ampliación con P⊆P′ hacer falsa ∃xPx? ¿Y ¬∀xPx? d) ¿Qué ocurre con ∀xPx → ∃xPx si se permite dominio vacío?

## 2. Simulacro A: tres preguntas

### A1. Lenguaje natural a LPO

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

Dominio personas. Ex: estudiante; Px: profesor; Cxy: x consulta a y; a: Ana.

1. Todo estudiante consulta a algún profesor.
2. Hay un profesor al que todos los estudiantes consultan.
3. Sólo los estudiantes consultan a Ana.
4. No todos los estudiantes consultan a algún profesor.
5. Ningún profesor se consulta a sí mismo.

Explicá en una frase por qué 1 y 2 no dicen lo mismo.

### A2. Deducción natural

**Método:** [M09: testigos existenciales](metodos.md#m09). Seguí el procedimiento indicado y controlá los pasos siguientes.

Demostrá **∀x(Px → Qx), ∃x(Px ∧ Rx) ⊢ ∃x(Qx ∧ Rx)**. Incluí reglas, referencias y descarga del supuesto existencial.

### A3. Semántica y modelo

**Método:** [M11: evaluar modelos](metodos.md#m11) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

$$
\begin{aligned}
D &= \lbrace 1,2,3\rbrace  \\
I(a) &= 1 \\
I(P) &= \lbrace 1,3\rbrace  \\
I(Q) &= \lbrace 2\rbrace  \\
I(R) &= \lbrace (1,2),(2,2),(3,1)\rbrace 
\end{aligned}
$$



1. Evaluá ∀x∃yRxy.
2. Evaluá ∃y∀xRxy.
3. Evaluá ∀x(Px → ∃y(Qy ∧ Rxy)).
4. Usá este mismo modelo para decidir si puede refutar ∀x∃yRxy ⊨ ∃y∀xRxy. Explicá qué condiciones requiere un contramodelo de argumento.

## 3. Simulacro B: tres preguntas con variante de sintaxis

### B1. Formalización de un argumento

**Método:** [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

Dominio personas. Ex: estudiante; Tx: tutor; Cxy: x consulta a y; Ayx: y ayuda a x. Formalizá por separado:

- Premisa 1: Cada estudiante consulta a algún tutor.
- Premisa 2: Todo tutor ayuda a cada estudiante que lo consulta.
- Conclusión: Cada estudiante recibe ayuda de algún tutor.

Conservá el mismo diccionario y el orden de argumentos. No hace falta demostrar el argumento en esta pregunta.

### B2. Sintaxis y derivación

**Método:** [M02: analizar sintaxis](metodos.md#m02) · [M03: sustituir sin captura](metodos.md#m03) · [M09: testigos existenciales](metodos.md#m09) · [M10: negaciones, casos y equivalencias](metodos.md#m10). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) Para **∀x(Px → Qx) ∧ ∃y(Rya ∧ Sx)**, indicá signo principal, alcance de cuantificadores, variables libres y \[c/x\] de la fórmula completa. P,Q,S son unarios; R es binario; a,c constantes.

b) Demostrá **∀x(Px → Qx), ∃x¬Qx ⊢ ¬∀xPx**. Marcá los dos supuestos que deben cerrarse.

### B3. Construcción y justificación semántica

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) Construí un modelo de {∃xPx, ∀x(Px → Qx), ∃x¬Qx} y verificá las tres oraciones.

b) Decidí si ∀x(Px → Qx), ∃xQx ⊨ ∃xPx. Si es inválida, construí un contramodelo; si fuera válida, necesitarías una prueba general.

c) Explicá por qué ∃x∀yRxy ⊨ ∀y∃xRxy sí es válida sin enumerar un dominio particular.

## 4. Soluciones del entrenamiento

### E1. Respuesta y decisiones

**Método:** [M06: cuantificación simple](metodos.md#m06). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) ∀x(Fx → Lx). b) ∃x(Fx ∧ ¬Lx). c) ∀x(Lx → Fx). d) ¬∃x(Fx ∧ Lx). e) ¬∀x(Fx → Lx), equivalente a b.

**Cómo llegar:** a restringe el universal a filósofos; b exige un testigo filósofo que no lea; c vuelve ser filósofo condición necesaria de leer; d prohíbe un testigo con ambas propiedades; e busca una excepción a a. Sólo b y e aseguran que hay un filósofo. a,c,d podrían ser verdaderas sin filósofos, con la interpretación adecuada de L.

### E2. Respuesta y decisiones

**Método:** [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

| Inciso | Fórmula | Decisión que la produce |
| --- | --- | --- |
| a | ∀x(Ex → ∃y(Py ∧ Axy)) | Para cada estudiante, un profesor posiblemente diferente |
| b | ∃y(Py ∧ ∀x(Ex → Axy)) | Fijar primero un profesor común |
| c | ¬∃x(Ex ∧ ∀y(Py → Axy)) | Prohibir un estudiante que admire a todos los profesores |
| d | ∀x∀y((Ex ∧ Axy) → Py) | Todo admirado por un estudiante tiene que ser profesor |
| e | ∃y(Py ∧ ¬∃x(Ex ∧ Ayx)) | El profesor es quien no admira |
| f | ∃y(Py ∧ ¬∃x(Ex ∧ Axy)) | El profesor es quien no es admirado |

En c, el equivalente ∀x(Ex → ∃y(Py ∧ ¬Axy)) ayuda a ver la mecánica: para cada estudiante hace falta un profesor que no admire. Si hay estudiantes y ningún profesor, c es falsa: ese caso es un buen control de la negación del universal interior.

### E3. Árbol y apariciones

**Método:** [M02: analizar sintaxis](metodos.md#m02). Seguí el procedimiento indicado y controlá los pasos siguientes.

```text
∀x(Px → ∃yRxy) ∧ Rza
├── ∀x(Px → ∃yRxy)
│   └── Px → ∃yRxy
│       ├── Px
│       └── ∃yRxy
│           └── Rxy
└── Rza
```

Principal ∧. ∀x alcanza Px → ∃yRxy; ∃y alcanza Rxy. Las x y la y de la izquierda están ligadas; z en Rza está libre. a es constante, no variable libre. La fórmula es abierta. Hay dos predicados distintos, P y R, y tres apariciones de predicado. No sumes los términos como predicados.

### E4. Resultados de sustitución

**Método:** [M03: sustituir sin captura](metodos.md#m03). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) Pc ∧ ∀xRxx: se modifica sólo la x libre. b) ∀y(Rcy → Pc): y no liga x, por lo que se sustituyen las dos x. c) ∃xPx: no hay x libre. d) y no es libre para x en ∀yRxy: al sustituir directamente quedaría ligada. Renombrá primero a ∀zRxz y luego sustituí, obteniendo ∀zRyz.

### E5. Deducción desarrollada

**Método:** [M09: testigos existenciales](metodos.md#m09). Seguí el procedimiento indicado y controlá los pasos siguientes.

**Elegir reglas:** el existencial de la premisa proporciona un testigo c; la universal debe instanciarse en ese mismo c. El objetivo ∃xQx sugiere buscar Qc y luego usar I∃. Al final hay que eliminar el testigo para sacar la conclusión fuera del supuesto.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Qx) | premisa | — |
| 2 | ∃xPx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc → Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 4,3 | 3 |
| 6 | ∃xQx | I∃ 5 | 3 |
| 7 | Pc → ∃xQx | I→ 3-6 | — |
| 8 | ∃xQx | E∃ 2,7 | — |

**Control:** c no figura en premisas ni conclusión. No se aplica I∀ a Qc: c es un testigo, no un individuo sin condiciones especiales.

### E6. Negación y generalización

**Método:** [M08: universales y condicionales](metodos.md#m08) · [M10: negaciones, casos y equivalencias](metodos.md#m10). Seguí el procedimiento indicado y controlá los pasos siguientes.

**Elegir reglas:** para ∀x¬Px tomá c arbitraria y buscá ¬Pc. Para esa negación, suponé Pc. Los universales darán Qc y ¬Qc. Una vez descargado Pc, c deja de aparecer en supuestos abiertos y permite I∀.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Qx) | premisa | — |
| 2 | ∀x¬Qx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc → Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 4,3 | 3 |
| 6 | ¬Qc | E∀ 2 | 3 |
| 7 | ⊥ | E¬ 5,6 | 3 |
| 8 | ¬Pc | I¬ 3-7 | — |
| 9 | ∀x¬Px | I∀ 8 | — |

### E7. Primer error y contramodelo

**Método:** [M08: universales y condicionales](metodos.md#m08) · [M12: construir modelos](metodos.md#m12). Seguí el procedimiento indicado y controlá los pasos siguientes.

El primer error es I∀ en la línea 3: Pc sigue abierto y particulariza a c. El cierre posterior no repara esa aplicación inválida. Contramodelo

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \lbrace 1\rbrace 
\end{aligned}
$$

∃xPx es V por 1; ∀xPx es F por 2. No puede existir una prueba correcta de esa consecuencia en el sistema clásico correcto para esta semántica.

### E8. Matriz y resultados

**Método:** [M11: evaluar modelos](metodos.md#m11). Seguí el procedimiento indicado y controlá los pasos siguientes.

| Rxy | y=1 | y=2 | y=3 |
| --- | --- | --- | --- |
| x=1 | F | V | F |
| x=2 | F | V | F |
| x=3 | V | F | F |

a) V: testigos y=2,2,1 para x=1,2,3. b) F: para y=1 falla x=1; para y=2 falla x=3; para y=3 fallan todos. c) V: para los P, 1 y 2, sirve y=2 que es P; para x=3 el antecedente es F. d) V: x=1 es P y no tiene lazo. e) V: el único lazo es el de 2, que es P; los otros antecedentes son F. f) F: x=3, como segundo argumento de Ryx, no recibe ninguna flecha. Ésta no pregunta si cada objeto tiene una salida sino si tiene una entrada.

### E9. Modelo frente a prueba general

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

La primera fórmula es válida. Para que fallara, tendría que ser V ∀x(Px → Qx), V ∃xPx y F ∃xQx. Pero el testigo P de la existencia tendría Q por la universal; entonces ∃xQx sería V, contradicción. Esta explicación vale para cualquier modelo.

La segunda es contingente. Un modelo donde es verdadera es:

$$
\begin{aligned}
D &=\lbrace 1\rbrace  \\
I(P)&=\emptyset
\end{aligned}
$$

El antecedente es falso, así que el condicional es verdadero. Para obtener un modelo donde sea falsa, elegí

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \lbrace 1\rbrace 
\end{aligned}
$$

porque hay P pero no todos son P. No intentes refutarla con un dominio de un solo objeto: si allí hay P, todos son P.

### E10. Compatibilidad de condiciones

**Método:** [M12: construir modelos](metodos.md#m12). Seguí el procedimiento indicado y controlá los pasos siguientes.

a)

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \lbrace 1\rbrace  \\
I(Q) &= \lbrace 1\rbrace 
\end{aligned}
$$

La primera es V por 1; todo P es Q, por lo que la segunda es V; 2 no es Q, por lo que la tercera es V. b) Insatisfacible: el testigo P tiene que ser Q por la universal condicional y no-Q por la otra universal. c) No: ∃xPx y ∀x¬Px son satisfacibles por separado, pero no juntas. El conflicto debe mostrarse dentro de un único modelo supuesto.

### E11. Generalidad y contramodelo

**Método:** [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

Sea M un modelo cualquiera de las premisas. Existe un objeto d con P y R por ∃x(Px ∧ Rx). La universal le da Q porque tiene P. Conserva R; por tanto, tiene Q y R, y hace verdadera ∃x(Qx ∧ Rx).

La segunda consecuencia es inválida

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(R) &= \lbrace (1,1),(2,2)\rbrace 
\end{aligned}
$$

Cada fila tiene una salida, por lo que ∀x∃yRxy es V; ninguna columna es completa, por lo que ∃y∀xRxy es F. No importa que las dos variables puedan coincidir: precisamente usamos los lazos como testigos individuales.

### E12. Opcionales

**Método:** [M04: funciones, recursión y expresividad](metodos.md#m04) · [M15: cambios de dominio](metodos.md#m15). Seguí el procedimiento indicado y controlá los pasos siguientes.

a) f(f(a)) es término; ∀xf(x) no es fórmula ni término; Pf(a) es fórmula atómica cerrada. b) Dos cuantificadores, dos conectivas (→,∧) y tres apariciones de predicado (P,Q,R). c) ∃xPx no se vuelve falsa porque 1 sigue en P′; ¬∀xPx sí, tomando

$$
\begin{aligned}
D′ &= D \\
P′ &= \lbrace 1,2\rbrace 
\end{aligned}
$$

d) Con el ajuste semántico para permitir dominio vacío, el antecedente universal es V y el consecuente existencial F: el condicional es F.

## 5. Soluciones del simulacro A

### A1. Traducciones y contraste

**Método:** [M06: cuantificación simple](metodos.md#m06) · [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

1. ∀x(Ex → ∃y(Py ∧ Cxy)).
2. ∃y(Py ∧ ∀x(Ex → Cxy)).
3. ∀x(Cxa → Ex).
4. ¬∀x(Ex → ∃y(Py ∧ Cxy)). Equivalentemente: ∃x(Ex ∧ ¬∃y(Py ∧ Cxy)).
5. ∀x(Px → ¬Cxx), equivalente a ¬∃x(Px ∧ Cxx).

**Control por pasos:** 1 permite un profesor distinto por estudiante; 2 exige uno fijo y afirma que existe. En 3, “sólo estudiantes” restringe a quienes consultan a Ana: no dice que todos los estudiantes la consulten. En 4, la negación alcanza toda la universal; no basta negar que exista un profesor común. En 5, “a sí mismo” repite la variable.

### A2. Deducción con conjunción

**Método:** [M09: testigos existenciales](metodos.md#m09). Seguí el procedimiento indicado y controlá los pasos siguientes.

**Estrategia:** abrir el testigo P∧R, separar sus propiedades, usar P para obtener Q y conservar R para reconstruir Q∧R. Después introducir existencia y cerrar el testigo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Qx) | premisa | — |
| 2 | ∃x(Px ∧ Rx) | premisa | — |
| 3 | Pc ∧ Rc | supuesto | 3 |
| 4 | Pc | E∧ 3 | 3 |
| 5 | Rc | E∧ 3 | 3 |
| 6 | Pc → Qc | E∀ 1 | 3 |
| 7 | Qc | E→ 6,4 | 3 |
| 8 | Qc ∧ Rc | I∧ 7,5 | 3 |
| 9 | ∃x(Qx ∧ Rx) | I∃ 8 | 3 |
| 10 | (Pc ∧ Rc) → ∃x(Qx ∧ Rx) | I→ 3-9 | — |
| 11 | ∃x(Qx ∧ Rx) | E∃ 2,10 | — |

**Revisión:** no se perdió R durante la derivación y el c auxiliar desaparece de la conclusión. Si te quedaste en ∃xQx, obtuviste algo verdadero pero más débil que lo pedido.

### A3. Tres evaluaciones y una refutación

**Método:** [M11: evaluar modelos](metodos.md#m11) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

1. V: x=1 tiene y=2; x=2 tiene y=2; x=3 tiene y=1.
2. F: y=1 no recibe de 1 ni de 2; y=2 no recibe de 3; y=3 no recibe de ninguno. Ninguna columna está completa.
3. F: x=3 es P, pero sólo flecha a 1 y 1 no es Q. El único Q es 2 y no hay ⟨3,2⟩ en R. Por tanto, para x=3 el condicional tiene antecedente V y consecuente F.
4. Sí. La premisa de ese argumento es la oración 1, V; su conclusión es la oración 2, F, en el mismo modelo. La falsedad de la oración 3 no es necesaria para esta refutación.

## 6. Soluciones del simulacro B

### B1. Mantener el objeto al que remite “lo”

**Método:** [M07: relaciones y dependencias](metodos.md#m07). Seguí el procedimiento indicado y controlá los pasos siguientes.

Premisa 1: **∀x(Ex → ∃y(Ty ∧ Cxy))**.

Premisa 2: **∀y(Ty → ∀x((Ex ∧ Cxy) → Ayx))**. También sirve ∀x∀y((Ex ∧ (Ty ∧ Cxy)) → Ayx). El mismo y es el tutor consultado y quien ayuda.

Conclusión: **∀x(Ex → ∃y(Ty ∧ Ayx))**.

**Mecánica:** fijá primero quién necesita ayuda (x), después quién puede ayudarlo (y). Cxy y Ayx conservan los papeles con el orden fijado por el diccionario. La conclusión exige que el ayudante sea tutor, por eso Ty debe mantenerse en la existencia.

### B2a. Sintaxis y sustitución

**Método:** [M02: analizar sintaxis](metodos.md#m02) · [M03: sustituir sin captura](metodos.md#m03) · [M09: testigos existenciales](metodos.md#m09) · [M10: negaciones, casos y equivalencias](metodos.md#m10). Seguí el procedimiento indicado y controlá los pasos siguientes.

Principal ∧. ∀x alcanza Px → Qx; ∃y alcanza Rya ∧ Sx. Las x del primer tramo están ligadas; la x de Sx está libre; la y de Rya está ligada. La fórmula es abierta.

\[c/x\] produce **∀x(Px → Qx) ∧ ∃y(Rya ∧ Sc)**. No se modifica el primer tramo: esas x no están libres. El cuantificador ∃y no impide sustituir la x libre de Sx porque liga otra variable.

### B2b. Deducción de una negación universal

**Método:** [M02: analizar sintaxis](metodos.md#m02) · [M03: sustituir sin captura](metodos.md#m03) · [M09: testigos existenciales](metodos.md#m09) · [M10: negaciones, casos y equivalencias](metodos.md#m10). Seguí el procedimiento indicado y controlá los pasos siguientes.

**Estrategia:** suponé ∀xPx. El testigo de ∃x¬Qx recibirá P de ese supuesto y Q de la otra premisa; contradicción. Eliminá el testigo conservando ⊥ y después cerrá la negación del universal.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Qx) | premisa | — |
| 2 | ∃x¬Qx | premisa | — |
| 3 | ∀xPx | supuesto | 3 |
| 4 | ¬Qc | supuesto | 3,4 |
| 5 | Pc | E∀ 3 | 3,4 |
| 6 | Pc → Qc | E∀ 1 | 3,4 |
| 7 | Qc | E→ 6,5 | 3,4 |
| 8 | ⊥ | E¬ 7,4 | 3,4 |
| 9 | ¬Qc → ⊥ | I→ 4-8 | 3 |
| 10 | ⊥ | E∃ 2,9 | 3 |
| 11 | ¬∀xPx | I¬ 3-10 | — |

**Control:** primero se descarga 4 y después 3. En 10 ya no se menciona el testigo c, así que la contradicción puede salir de su bloque.

### B3. Modelo, contramodelo y validez

**Método:** [M12: construir modelos](metodos.md#m12) · [M13: consecuencia semántica](metodos.md#m13). Seguí el procedimiento indicado y controlá los pasos siguientes.

a)

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \lbrace 1\rbrace  \\
I(Q) &= \lbrace 1\rbrace 
\end{aligned}
$$

1 es testigo de ∃xPx. Para x=1 el condicional P→Q es V→V; para x=2 es F→F; la universal es V. 2 es testigo de ∃x¬Qx. Las tres oraciones son verdaderas juntas.

b) Inválida.

$$
\begin{aligned}
D &= \lbrace 1\rbrace  \\
I(P) &= \emptyset  \\
I(Q) &= \lbrace 1\rbrace 
\end{aligned}
$$

∀x(Px→Qx) es V porque no hay P; ∃xQx es V por 1; ∃xPx es F porque P es vacío. Error que este modelo detecta: afirmar el consecuente. Ser Q no obliga a ser P.

c) Sea M un modelo cualquiera de ∃x∀yRxy. Existe un objeto d que se relaciona con cada objeto. Tomá cualquier objeto e: Rde es verdadera. Entonces existe un x relacionado con e, precisamente d. Como e era cualquiera, ∀y∃xRxy es verdadera. El mismo testigo sirve para todos; no se invierte ilegítimamente una dependencia.
