# Clasificación y conjuntos: variantes del repaso

## CL. Cómo distinguir los tres resultados

Una fórmula es contingente si admite un modelo V y otro F. Es verdad lógica si siempre es V; falsedad lógica si siempre es F. Los ejemplos no bastan para las dos últimas: la explicación debe cubrir todos los modelos. CL01–CL12 recorren los incisos a–l del ejercicio 3 del repaso.

## CL01. a: conjunción y negación

**Fórmula:** Pa∧¬Qa

**Cómo decidir:** V: el nombre tiene P y no Q. F: quitar P al nombre hace fallar la conjunción.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)=∅.

| Fórmula | Valor |
| --- | --- |
| Pa∧¬Qa | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)=∅.

**Extensión Q:** I(Q)=∅.

| Fórmula | Valor |
| --- | --- |
| Pa∧¬Qa | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL02. b: dos nombres

**Fórmula:** Pa∧Pb

**Cómo decidir:** V: los dos nombres pueden designar 1, que tiene P. F: sin ningún P, ambas atómicas fallan.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1; I(b)=1.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| Pa∧Pb | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1; I(b)=1.

**Extensión P:** I(P)=∅.

| Fórmula | Valor |
| --- | --- |
| Pa∧Pb | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL03. c: de alguno a todos

**Fórmula:** ∃xPx→∀xPx

**Cómo decidir:** V: antecedente F. F: 1 da la existencia y 2 refuta el universal; V→F.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

| Fórmula | Valor |
| --- | --- |
| ∃xPx→∀xPx | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| ∃xPx→∀xPx | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL04. d: antecedente contradictorio

**Fórmula:** ∃x(Px∧¬Px)→¬∃xPx

**Cómo decidir:** Verdad lógica: Px∧¬Px nunca es V; el antecedente existencial siempre es F. Un condicional con antecedente F siempre es V, sin importar su consecuente. No existe modelo F.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| ∃x(Px∧¬Px)→¬∃xPx | V (1) |

**Clasificación:** verdad lógica; no hay modelo falso.

## CL05. e: P implica su propia negación

**Fórmula:** ∀x(Px→¬Px)

**Cómo decidir:** Equivale a que P esté vacío. V: P1 es F y ¬P1 es V. F: P1 V y ¬P1 F generan V→F. No es falsedad lógica: puede ser verdadera con P vacío.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→¬Px) | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→¬Px) | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL06. f: una salida del nombre

**Fórmula:** ∃zRaz

**Cómo decidir:** V: z=1 testimonia el lazo. F: la fila del nombre a no tiene ninguna flecha.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión R:** I(R)={(1,1)}.

| Fórmula | Valor |
| --- | --- |
| ∃zRaz | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión R:** I(R)=∅.

| Fórmula | Valor |
| --- | --- |
| ∃zRaz | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL07. g: simetría por bicondicional

**Fórmula:** ∀x∀y(Rxy↔Ryx)

**Cómo decidir:** V: cada comparación da F↔F. F: R12 V y R21 F, así falla el bicondicional. No hace falta llenar R para hacerla simétrica.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x∀y(Rxy↔Ryx) | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀x∀y(Rxy↔Ryx) | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL08. h: todos implica alguno

**Fórmula:** ∀xPx→∃xPx

**Cómo decidir:** Verdad lógica con D no vacío. Si el antecedente es F, el condicional es V. Si es V, elegí cualquier objeto: tiene P y prueba la existencia. No existe modelo F bajo esta convención.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| ∀xPx→∃xPx | V (1) |

**Clasificación:** verdad lógica; no hay modelo falso.

## CL09. i: cobertura y propiedad M

**Fórmula:** ∀x(Px∨Qx)→∀yMy

**Cómo decidir:** V: la cobertura del antecedente falla. F: P cubre D, pero M está vacío; antecedente V y consecuente F.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

**Extensión Q:** I(Q)=∅.

**Extensión M:** I(M)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px∨Qx)→∀yMy | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)=∅.

**Extensión M:** I(M)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px∨Qx)→∀yMy | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CL10. j: alguno P y ninguno P

**Fórmula:** ∃xPx∧∀y¬Py

**Cómo decidir:** Falsedad lógica. Si existiera un testigo P, el universal le atribuiría ¬P a ese mismo testigo. Si no hay P, falla la primera parte. Cambiar x por y no separa los dominios ni evita el conflicto.

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

| Fórmula | Valor |
| --- | --- |
| ∃xPx∧∀y¬Py | F (0) |

**Clasificación:** falsedad lógica; no hay modelo verdadero.

## CL11. k: fuente común implica fuentes locales

**Fórmula:** ∃x∀yRxy→∀y∃xRxy

**Cómo decidir:** Verdad lógica: si hay una fuente que llega a todos, esa misma fuente sirve para cada destino. Si el antecedente es F, el condicional es V. No existe modelo F.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión R:** I(R)={(1,1)}.

| Fórmula | Valor |
| --- | --- |
| ∃x∀yRxy→∀y∃xRxy | V (1) |

**Clasificación:** verdad lógica; no hay modelo falso.

## CL12. l: fuentes locales no dan fuente común

**Fórmula:** ∀y∃xRxy→∃x∀yRxy

**Cómo decidir:** V: el único lazo hace verdaderas ambas partes. F: cada destino tiene una fuente (él mismo), pero ninguna fuente llega a ambos destinos. V→F.

**Modelo verdadero:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión R:** I(R)={(1,1)}.

| Fórmula | Valor |
| --- | --- |
| ∀y∃xRxy→∃x∀yRxy | V (1) |

**Modelo falso:**

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀y∃xRxy→∃x∀yRxy | F (0) |

**Clasificación:** contingente: se exhibieron ambos valores.

## CO. Construir para varias oraciones

Para un conjunto, todas las oraciones deben ser V juntas en un único modelo. Para el segundo pedido, “al menos una falsa”, basta una F: no se requiere que todas fallen. CO01 y CO02 desarrollan los grupos 4(a) y 4(b) del repaso.

## CO01. Guía 4(a): detectar el conflicto entre 1 y 3

**Consigna:** un modelo con todas V y otro con al menos una F, de ser posible.

| Oración | Fórmula |
| --- | --- |
| (1) | ¬(Rab→Rba) |
| (2) | ∃x∃y(Rxy→Ryx) |
| (3) | ∀x(Px→Rxa)∧∀x(¬Px→Rxa) |
| (4) | ∀x∃yRxy |

**Resolución:** El conjunto es insatisfacible. La oración 1 exige Rab V y Rba F. La 3 exige Rxa para cualquier x: si Px, por la primera mitad; si ¬Px, por la segunda. En particular exige Rba, contradiciendo 1. Las otras oraciones no reparan esa incompatibilidad. Para hacer al menos una falsa, el modelo indicado da 1 F, 2 V, 3 F y 4 F.

**Todas V:** imposible por el conflicto explicado.

**Modelo donde al menos una es F:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1; I(b)=1.

**Extensión P:** I(P)=∅.

**Extensión R:** I(R)=∅.

| Fórmula | Valor |
| --- | --- |
| ¬(Rab→Rba) | F (0) |
| ∃x∃y(Rxy→Ryx) | V (1) |
| ∀x(Px→Rxa)∧∀x(¬Px→Rxa) | F (0) |
| ∀x∃yRxy | F (0) |

## CO02. Guía 4(b): un P, alguien sin salida y un condicional

**Consigna:** un modelo con todas V y otro con al menos una F, de ser posible.

| Oración | Fórmula |
| --- | --- |
| (1) | ∃xPx |
| (2) | ¬∀x∃yRxy |
| (3) | ∃x∀yRyx→Pa |

**Resolución:** Modelo de todas: 1 pertenece a P; 2 no tiene salidas; ninguna columna está completa, de modo que el antecedente de la tercera es F y el condicional V. Es satisfacible. En el segundo modelo la primera oración es F; eso ya cumple “al menos una falsa”.

**Modelo donde todas son V:**

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)={1}.

**Extensión R:** I(R)={(1,2)}.

| Fórmula | Valor |
| --- | --- |
| ∃xPx | V (1) |
| ¬∀x∃yRxy | V (1) |
| ∃x∀yRyx→Pa | V (1) |

**Modelo donde al menos una es F:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)=∅.

**Extensión R:** I(R)=∅.

| Fórmula | Valor |
| --- | --- |
| ∃xPx | F (0) |
| ¬∀x∃yRxy | V (1) |
| ∃x∀yRyx→Pa | V (1) |

## CO03. Una regla, una existencia y una excepción externa

**Consigna:** un modelo con todas V y otro con al menos una F, de ser posible.

| Oración | Fórmula |
| --- | --- |
| (1) | ∀x(Px→Qx) |
| (2) | ∃xPx |
| (3) | ∃x¬Qx |

**Resolución:** Para todas V, elegí 1 como P y Q: respeta la regla y da la existencia. Elegí 2 fuera de Q: da la excepción sin violar la regla porque tampoco es P. El conjunto es satisfacible. En el segundo modelo la regla falla por el objeto 1, aunque las dos existencias sean verdaderas.

**Modelo donde todas son V:**

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)={1}.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→Qx) | V (1) |
| ∃xPx | V (1) |
| ∃x¬Qx | V (1) |

**Modelo donde al menos una es F:**

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→Qx) | F (0) |
| ∃xPx | V (1) |
| ∃x¬Qx | V (1) |
