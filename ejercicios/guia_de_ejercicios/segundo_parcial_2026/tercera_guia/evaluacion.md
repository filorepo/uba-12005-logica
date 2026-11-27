# Semántica: 20 evaluaciones paso a paso

**Cómo consultar:** con un modelo dado no elegís pertenencias nuevas. Buscá el patrón: fila, columna, diagonal, condición, negación o asignación. EV01–EV10 usan los datos del modelo del repaso y muestran distintos recorridos.

## EV01. Repaso: negar una fila completa

**Consigna:** evaluar ¬∃x∀yRxy en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| x=1 | V | V | V |
| x=2 | F | F | F |
| x=3 | F | V | F |

**Resolución:** La fila de 1 contiene (1,1), (1,2) y (1,3). Por eso ∀yRxy es V con x=1 y ∃x∀yRxy es V. La negación exterior vuelve F el resultado. Las filas de 2 y 3 no necesitan estar completas.

| Fórmula | Valor |
| --- | --- |
| ¬∃x∀yRxy | F (0) |

## EV02. Repaso: existe un condicional verdadero

**Consigna:** evaluar ∃x(Px→∀y¬Rxy) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| x=1 | V | V | V |
| x=2 | F | F | F |
| x=3 | F | V | F |

**Resolución:** Elegí x=2: P2 es V y no hay pares (2,y), de modo que ∀y¬Rxy es V; V→V da V. También x=1 sirve por antecedente F, aunque tenga salidas. El ∃ exige el condicional, no exige por separado ser P.

| Fórmula | Valor |
| --- | --- |
| ∃x(Px→∀y¬Rxy) | V (1) |

## EV03. Repaso: constante como destino

**Consigna:** evaluar ∃xRxb en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| x=1 | V | V | V |
| x=2 | F | F | F |
| x=3 | F | V | F |

**Resolución:** I(b)=2. Los pares (1,2) y (3,2) pertenecen a R: x=1 o x=3 son testigos. El 2 del subíndice de a₂ en la fuente es parte del nombre; aquí escribimos esa misma constante como b.

| Fórmula | Valor |
| --- | --- |
| ∃xRxb | V (1) |

## EV04. Cada objeto tiene una salida

**Consigna:** evaluar ∀x∃yRxy en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Resolución:** Para x=1 hay salidas; para x=3 sirve y=2. Pero para x=2 no existe ningún y con (2,y) en R. Esa fila vacía basta para que falle el universal.

| Fórmula | Valor |
| --- | --- |
| ∀x∃yRxy | F (0) |

## EV05. Cada objeto recibe alguna flecha

**Consigna:** evaluar ∀y∃xRxy en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Resolución:** Para y=1 sirve x=1; para y=2 sirve x=1 (también 3); para y=3 sirve x=1. Cada columna tiene una V. El testigo de ∃x puede elegirse de nuevo para cada y.

| Fórmula | Valor |
| --- | --- |
| ∀y∃xRxy | V (1) |

## EV06. Ryx cambia la columna examinada

**Consigna:** evaluar ∃x∀yRyx en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| x=1 | V | V | V |
| x=2 | F | F | F |
| x=3 | F | V | F |

**Resolución:** Con x=1 falta (2,1); con x=2 falta (2,2); con x=3 falta (2,3). Ninguna columna está completa. La fila completa de 1 no prueba esta fórmula: x está en el segundo argumento.

| Fórmula | Valor |
| --- | --- |
| ∃x∀yRyx | F (0) |

## EV07. Un P que no tiene lazo

**Consigna:** evaluar ∀x(Px→Rxx) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Resolución:** Para x=2, P2 es V porque 2 pertenece a P, pero R22 es F. Ese V→F vuelve falsa la instancia y refuta el universal. Los no-P dan condicionales verdaderos, pero no reparan esa excepción.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→Rxx) | F (0) |

## EV08. Un P sin ninguna salida

**Consigna:** evaluar ∃x(Px∧∀y¬Rxy) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Resolución:** El objeto 2 es P y su fila no tiene flechas: para y=1,2,3, R2y es F y ¬R2y es V. La conjunción es V para ese mismo x=2.

| Fórmula | Valor |
| --- | --- |
| ∃x(Px∧∀y¬Rxy) | V (1) |

## EV09. Simetría: una sola excepción alcanza

**Consigna:** evaluar ∀x∀y(Rxy→Ryx) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Resolución:** Tomá x=1 e y=2. R12 es V y R21 es F, así que el condicional es F. Los lazos y los pares cuyo antecedente es F no borran este contraejemplo.

| Fórmula | Valor |
| --- | --- |
| ∀x∀y(Rxy→Ryx) | F (0) |

## EV10. Transitiva: revisar los caminos de dos pasos

**Consigna:** evaluar ∀x∀y∀z((Rxy∧Ryz)→Rxz) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=1; I(b)=2; I(c)=3.

**Extensión P:** I(P)={2}.

**Extensión R:** I(R)={(1,1), (1,2), (1,3), (3,2)}.

**Resolución:** Los caminos de dos flechas posibles son 1→1→1, 1→1→2, 1→1→3 y 1→3→2. Sus atajos 1→1, 1→2 y 1→3 están en R. Los demás triples tienen antecedente F. Así todas las instancias del condicional son V.

| Fórmula | Valor |
| --- | --- |
| ∀x∀y∀z((Rxy∧Ryz)→Rxz) | V (1) |

## EV11. Ciclo: cada uno tiene alguien, ninguno todos

**Consigna:** evaluar ∀x∃yRxy en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Extensión R:** I(R)={(1,2), (2,3), (3,1)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| x=1 | F | V | F |
| x=2 | F | F | V |
| x=3 | V | F | F |

**Resolución:** Elegí y=2 para x=1, y=3 para x=2 e y=1 para x=3. Hay un testigo por fila. No se requiere una fila completa.

| Fórmula | Valor |
| --- | --- |
| ∀x∃yRxy | V (1) |

## EV12. Mismo ciclo, testigo global

**Consigna:** evaluar ∃x∀yRxy en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Extensión R:** I(R)={(1,2), (2,3), (3,1)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 | 3 |
| --- | --- | --- | --- |
| x=1 | F | V | F |
| x=2 | F | F | V |
| x=3 | V | F | F |

**Resolución:** Para x=1 falla y=1; para x=2 falla y=2; para x=3 falla y=3. Cada candidato a fuente universal tiene una excepción. Los testigos locales de EV11 no dan un testigo único para todo y.

| Fórmula | Valor |
| --- | --- |
| ∃x∀yRxy | F (0) |

## EV13. Lazos: misma variable dos veces

**Consigna:** evaluar ∀xRxx en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,2)}.

**Matriz de R:** fila = origen; columna = destino. V si el par está; F si falta.

| Origen / destino | 1 | 2 |
| --- | --- | --- |
| x=1 | V | F |
| x=2 | F | V |

**Resolución:** Para x=1 se consulta (1,1); para x=2 se consulta (2,2). Ambos están en R. No se consulta (1,2): eso requeriría variables independientes.

| Fórmula | Valor |
| --- | --- |
| ∀xRxx | V (1) |

## EV14. Propiedad vacía y verdad por vacuidad

**Consigna:** evaluar ∀x(Px→∃yRxy) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)=∅.

**Extensión R:** I(R)=∅.

**Resolución:** P está vacío. Para x=1 y x=2, Px es F. En ambos casos el condicional es V, aunque ∃yRxy sea F. La fórmula no afirma que existan P ni flechas.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→∃yRxy) | V (1) |

## EV15. Mismos datos, existencia que sí exige P

**Consigna:** evaluar ∃x(Px∧∃yRxy) en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)=∅.

**Extensión R:** I(R)=∅.

**Resolución:** Para x=1 y x=2, Px es F; la conjunción no puede ser V. Además no hay flechas. No existe testigo. Cambiar → por ∧ altera el resultado frente a EV14.

| Fórmula | Valor |
| --- | --- |
| ∃x(Px∧∃yRxy) | F (0) |

## EV16. No todos frente a ninguno

**Consigna:** evaluar ¬∀xPx en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

**Resolución:** P1 es V pero P2 es F, por lo que ∀xPx es F y su negación V. En cambio ∀x¬Px sería F por el objeto 1. Una excepción alcanza para “no todos”.

| Fórmula | Valor |
| --- | --- |
| ¬∀xPx | V (1) |

## EV17. Dos constantes pueden coincidir

**Consigna:** evaluar Pa∧Pb en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Constantes:** I(a)=1; I(b)=1.

**Extensión P:** I(P)={1}.

**Resolución:** I(a)=I(b)=1 y 1 pertenece a P. Ambas atómicas son V. El objeto 2 no tiene P pero no es nombrado por a ni b. Letras distintas no imponen objetos distintos.

| Fórmula | Valor |
| --- | --- |
| Pa∧Pb | V (1) |

## EV18. Fórmula abierta y asignación

**Consigna:** evaluar ∃yRxy en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,2)}.

**Asignación dada:** g(x)=2.

**Resolución:** La x libre conserva g(x)=2. Para y=1 y y=2 faltan (2,1) y (2,2), así que no hay testigo. Con g(x)=1 el resultado sería V por y=2, pero ésa sería otra asignación.

| Fórmula | Valor |
| --- | --- |
| ∃yRxy | F (0) |

## EV19. Relación ternaria y constante fija

**Consigna:** evaluar ∃x∃yTxya en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Constantes:** I(a)=3.

**Extensión T:** I(T)={(1,2,3)}.

**Resolución:** I(a)=3. Elegí x=1 e y=2: la terna (1,2,3) está en T. No alcanza que estén sus objetos sueltos; debe pertenecer la terna ordenada. Txay buscaría (x,3,y), otro orden.

| Fórmula | Valor |
| --- | --- |
| ∃x∃yTxya | V (1) |

## EV20. Aristóteles y Bacon: antecedente imposible

**Consigna:** evaluar ∃x∀yRyx→Pa en el siguiente modelo.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Constantes:** I(a)=1; I(b)=2.

**Extensión P:** I(P)=∅.

**Extensión R:** I(R)={(1,2)}.

**Resolución:** Usamos 1=Aristóteles, 2=Bacon y R={(1,2)}. Para x=1 falta (1,1); para x=2 falta (2,2). Nadie recibe de todos: ∃x∀yRyx es F. El condicional es V cualquiera sea Pa. Completamos P=∅: la captura no daba su extensión; con esta elección Pa es F y resulta F→F.

| Fórmula | Valor |
| --- | --- |
| ∃x∀yRyx→Pa | V (1) |
