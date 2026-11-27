# Cheatsheet S: evaluar y construir modelos

## S1. Tabla V/F para cualquier fórmula

| Estructura | Para que sea V | Para que sea F |
| --- | --- | --- |
| Pa | I(a) pertenece a I(P) | I(a) no pertenece a I(P) |
| Rab | El par (I(a),I(b)) pertenece a I(R) | Ese par no pertenece a I(R) |
| ¬A | A debe ser F | A debe ser V |
| A∧B | Las dos V | Al menos una F |
| A∨B | Al menos una V | Las dos F |
| A→B | A F, o B V | **A V y B F** |
| A↔B | Igual valor: V/V o F/F | Distinto valor: V/F o F/V |
| ∀xA | A V para cada objeto de D | Un objeto con A F alcanza |
| ∃xA | Un objeto con A V alcanza | A F para cada objeto de D |

**Ejemplo mínimo del condicional:** si Pa es F y Qa es F, Pa→Qa es V. Si Pa es V y Qa es F, es F. Ésta es la única combinación que lo hace falso. La verdad de un condicional no prueba la verdad de su antecedente ni la de su consecuente por separado.

## S2. Evaluar un modelo dado: procedimiento

1. Copiá D, las interpretaciones de constantes y las extensiones. **No modifiques el modelo.** Si D={1,2,3}, los cuantificadores recorren esos tres objetos, incluso si alguno no tiene nombre.
2. Mirá el signo principal y separá sus partes. En ∃x(Px→∀y¬Rxy), el existencial gobierna un condicional completo; no exige que Px sea verdadera.
3. Con una relación binaria, dibujá una matriz: fila = primer argumento, columna = segundo. Escribí V si el par está en R y F si no está. Rxy busca (x,y); Ryx busca (y,x); Rxx busca un lazo.
4. Evaluá de adentro hacia afuera. Fijá el objeto del cuantificador exterior antes de recorrer el interior. Una constante mantiene siempre su interpretación.
5. Anotá el resultado y la evidencia suficiente: un testigo para ∃ V, una excepción para ∀ F; todos los casos para ∀ V o ∃ F. Si hay una negación exterior, invertí al final.

| Fórmula | Qué mirar en la matriz R |
| --- | --- |
| ∀x∃yRxy | Cada fila tiene al menos una V; y puede cambiar con x |
| ∃x∀yRxy | Alguna fila está completa de V: una misma fuente llega a todos |
| ∀y∃xRxy | Cada columna tiene alguna V |
| ∃y∀xRxy | Alguna columna está completa: todos llegan al mismo destino |
| ∃x∀yRyx | Alguna **columna** está completa; x ocupa el segundo lugar |
| ∀xRxx | Toda la diagonal tiene V |
| ∃xRxa | La columna de I(a) tiene alguna V |
| ∀yRay | La fila de I(a) está completa |
| ¬∃x∀yRxy | Ninguna fila está completa; cada fila tiene alguna F |
| ¬∀x∃yRxy | Alguna fila está vacía de flechas: sólo F |

**Plantilla para escribir:** «Para x=…, la matriz vale … porque …. Como [hay un testigo / falla este caso / se cumple para todos / no existe testigo], la fórmula cuantificada es …. Por la conectiva exterior, el valor final es …». No confundas I(P)={2} con “P vale 2”: significa que únicamente el objeto 2 tiene la propiedad.

## S3. Construir un modelo común V/F

**La tarea es satisfacer A y ¬B a la vez.** No sirve mostrar A verdadera en un modelo y B falsa en otro. Empezá por la condición que obliga a elegir objetos o flechas; a menudo es la falsedad de B.

1. Escribí A:V y B:F. Descomponé cada exigencia con S1. B=∃x(Px∧Qx) debe ser F: ningún objeto puede tener las dos propiedades. B=∀x(Px→Qx) debe ser F: necesitás un objeto P que no sea Q.
2. Probá con D={1}. Si necesitás propiedades incompatibles en testigos diferentes, usá D={1,2}. Los dos objetos no son obligatorios por tener dos variables; lo son cuando las condiciones no pueden cumplirse en uno solo.
3. Elegí las extensiones mínimas que cumplen las exigencias. P vacío es legal; D vacío no. Si hay constantes, indicá qué objeto nombra cada una.
4. Recorre todos los objetos o pares afectados. Si una universal exige nuevas pertenencias, agregalas; controlá que no arruinen la falsedad requerida.
5. Entregá M=⟨D,I⟩, D, cada constante y cada predicado de las fórmulas. Después justificá A:V y B:F por separado en **ese mismo M**.

| Exigencia | Traducción en conjuntos |
| --- | --- |
| ∀x(Px→Qx) V | P está incluido en Q; puede estar vacío |
| ∀x(Px→Qx) F | Algún objeto en P y fuera de Q |
| ∃x(Px∧Qx) F | P y Q no se intersectan |
| ∃x(Px∧¬Qx) F | Todo P también es Q |
| ∀x(Px→¬Px) V | P vacío |
| ∀x(¬Px→Qx) V | Todo no-P pertenece a Q |
| ∀x(Px∨Qx) V | P y Q juntos cubren todo D |
| ∀x(Px↔Qx) V | P y Q son la misma extensión |
| ∃xPx∧∀y¬Py V | Imposible: pide un P y prohíbe todos los P |

**Si no encontrás modelo:** buscá un conflicto concreto, no declares imposibilidad sólo porque falló tu primer intento. Si A exige un testigo P y B:F exige que P esté vacío, explicá esa incompatibilidad. Si el pedido es posible, un modelo pequeño suele bastar en estos ejercicios; esto no es un método que decida toda la lógica de primer orden.

## S4. Una fórmula, un conjunto y un argumento

| Consigna | Evidencia suficiente |
| --- | --- |
| Fórmula contingente | Un modelo V y un modelo F |
| Verdad lógica | Razón general que cubra cualquier modelo; ejemplos V no bastan |
| Falsedad lógica | Razón general por la que ningún modelo puede hacerla V |
| Conjunto satisfacible | Un mismo modelo donde todas sean V |
| Conjunto insatisfacible | Conflicto que impide que todas sean V simultáneamente |
| Argumento inválido | Un modelo con todas las premisas V y la conclusión F |
| Argumento válido | Prueba general o DN correcta; varios modelos favorables no bastan |

**Conjuntos:** para que “al menos una sea falsa”, basta elegir una integrante y hacerla F. No hace falta hacer falsas todas. Si todas son verdades lógicas, ese segundo modelo no existe.

**Fórmula abierta:** Px requiere una asignación g(x)∈D. Con D={1,2}, P={1}, g(x)=2, Px es F aunque ∃xPx sea V. Una cuantificación sólo cambia la variable que liga: ∃yRxy conserva el valor de la x libre. La sustitución escrita de letras y el cambio de asignación son operaciones distintas.

## S5. Negaciones de consulta

| Original negada | Equivalente útil |
| --- | --- |
| ¬∀xPx | ∃x¬Px |
| ¬∃xPx | ∀x¬Px |
| ¬∀x(Px→Qx) | ∃x(Px∧¬Qx) |
| ¬∃x(Px∧Qx) | ∀x(Px→¬Qx) |
| ¬∀x∃yRxy | ∃x∀y¬Rxy |
| ¬∃x∀yRxy | ∀x∃y¬Rxy |
| ¬(A→B) | A∧¬B |
| ¬(A∧B); ¬(A∨B) | ¬A∨¬B; ¬A∧¬B |

Mové la negación **un nivel por vez**. Cuando cruza un cuantificador, intercambia ∀ y ∃. No cambies Rxy por Ryx. Estas equivalencias sirven para pensar y para cálculos semánticos; si en DN sólo se admiten reglas básicas, justificá cada transformación con una derivación.
