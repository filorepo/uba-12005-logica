# Construcción: 28 pedidos de primera V y segunda F

**Cómo consultar:** A y B son las dos fórmulas de la consigna. Las dos se evalúan en el mismo modelo. Para adaptar un modelo, mantené las condiciones sobre pertenencias y flechas; si agregás objetos, revisá otra vez todos los cuantificadores. En CM24–CM28 el pedido es imposible; la justificación explica el conflicto general.

## CM01. Foto original: no-P implica R

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(¬Px→Rx) |
| B falsa | ∃x(Px∧Rx) |

**Decisión y resolución:** Para que B sea F, evitá cualquier objeto P y R a la vez. Elegimos P1=V y R1=F. Entonces en A el antecedente ¬P1 es F, así que F→F es V. En B, P1∧R1 es F; como 1 es el único objeto, no hay testigo. Aquí R es un predicado de un lugar.

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)={1}.

**Extensión R:** I(R)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(¬Px→Rx) | V (1) |
| ∃x(Px∧Rx) | F (0) |

## CM02. Respuesta manuscrita: P implica no-R

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px→¬Rx) |
| B falsa | ∃x(¬Px∧Rx) |

**Decisión y resolución:** El único objeto tiene P y no tiene R. A da V→V y es V. Para B, ¬P1 es F y R1 es F: la conjunción es F y no hay otro testigo. Las negaciones están en lugares distintos de CM01; no copies su lectura verbal.

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)={1}.

**Extensión R:** I(R)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→¬Rx) | V (1) |
| ∃x(¬Px∧Rx) | F (0) |

## CM03. Variante: la excepción prohibida cambia

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(¬Px→Rx) |
| B falsa | ∃x(Px∧¬Rx) |

**Decisión y resolución:** B F exige que ningún P quede fuera de R. Elegí ningún P y sí R. A exige R a cada no-P: 1 cumple esa exigencia. B no tiene un testigo P. El modelo P={1}, R=∅ de CM01 no serviría: haría verdadera B.

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

**Extensión R:** I(R)={1}.

| Fórmula | Valor |
| --- | --- |
| ∀x(¬Px→Rx) | V (1) |
| ∃x(Px∧¬Rx) | F (0) |

## CM04. Alguno sin todos

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃xPx |
| B falsa | ∀xPx |

**Decisión y resolución:** A necesita un testigo P: elegí 1. B debe fallar: elegí 2 fuera de P. Un dominio de un objeto no puede ser a la vez P y no-P; por eso aquí hacen falta dos.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| ∃xPx | V (1) |
| ∀xPx | F (0) |

## CM05. La universal no afirma existencia

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px→Qx) |
| B falsa | ∃xPx |

**Decisión y resolución:** B F obliga a dejar P vacío. Eso vuelve falso el antecedente de cada instancia de A, así que A es V. Q también puede quedar vacío. El dominio conserva el objeto 1.

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

**Extensión Q:** I(Q)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→Qx) | V (1) |
| ∃xPx | F (0) |

## CM06. Inclusión sin la inclusión inversa

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px→Qx) |
| B falsa | ∀x(Qx→Px) |

**Decisión y resolución:** Para B F, necesitás Q y no-P en un objeto. Elegí 1 así. A tiene antecedente P1 falso y es V. No agregues 1 a P: eso quitaría la excepción requerida.

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

**Extensión Q:** I(Q)={1}.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→Qx) | V (1) |
| ∀x(Qx→Px) | F (0) |

## CM07. Dos existencias, dos testigos separados

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃xPx∧∃xQx |
| B falsa | ∃x(Px∧Qx) |

**Decisión y resolución:** A necesita al menos un P y al menos un Q. B F exige que no se superpongan. Con 1 sólo P y 2 sólo Q, ambas existencias son V pero nadie tiene las dos propiedades.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)={2}.

| Fórmula | Valor |
| --- | --- |
| ∃xPx∧∃xQx | V (1) |
| ∃x(Px∧Qx) | F (0) |

## CM08. Todos con alguna propiedad, sin uniformidad

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px∨Qx) |
| B falsa | ∀xPx∨∀xQx |

**Decisión y resolución:** B es una disyunción: para hacerla F deben fallar sus dos universales. 2 refuta ∀xPx y 1 refuta ∀xQx. A sigue V porque cada objeto tiene al menos una propiedad.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)={2}.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px∨Qx) | V (1) |
| ∀xPx∨∀xQx | F (0) |

## CM09. Salidas locales sin una fila completa

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x∃yRxy |
| B falsa | ∃x∀yRxy |

**Decisión y resolución:** A: cada objeto se relaciona consigo mismo. B: x=1 falla en y=2 y x=2 falla en y=1. Ninguna fila completa. Dos cuantificadores de distinto tipo no se permutan libremente.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀x∃yRxy | V (1) |
| ∃x∀yRxy | F (0) |

## CM10. Salidas locales sin destino común

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x∃yRxy |
| B falsa | ∃y∀xRxy |

**Decisión y resolución:** A usa y=x en cada fila. Para B, el destino 1 no recibe de 2 y el destino 2 no recibe de 1. Ninguna columna completa. El testigo local no se puede fijar como destino universal.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀x∃yRxy | V (1) |
| ∃y∀xRxy | F (0) |

## CM11. Una fila completa no da salida a todos

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃x∀yRxy |
| B falsa | ∀x∃yRxy |

**Decisión y resolución:** A es V por x=1, cuya fila completa incluye el lazo. B es F por x=2, que no tiene ninguna salida. La fuente universal no obliga a las otras fuentes.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (1,2)}.

| Fórmula | Valor |
| --- | --- |
| ∃x∀yRxy | V (1) |
| ∀x∃yRxy | F (0) |

## CM12. Entradas locales sin fuente común

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀y∃xRxy |
| B falsa | ∃x∀yRxy |

**Decisión y resolución:** Para cada destino y, elegí x=y: A V. Ninguna fuente llega a los dos destinos, así B F. Ésta es la dirección que no vale del intercambio entre ∀y∃x y ∃x∀y.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀y∃xRxy | V (1) |
| ∃x∀yRxy | F (0) |

## CM13. Columna completa sin fila completa

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃y∀xRxy |
| B falsa | ∃x∀yRxy |

**Decisión y resolución:** El destino y=1 recibe de todos: A V. Ninguna fila llega a 2: con y=2 falla cualquier fuente candidata, de modo que B F.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,1)}.

| Fórmula | Valor |
| --- | --- |
| ∃y∀xRxy | V (1) |
| ∃x∀yRxy | F (0) |

## CM14. Todos con lazo no equivale a todos los pares

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀xRxx |
| B falsa | ∀x∀yRxy |

**Decisión y resolución:** A recorre sólo la diagonal y es V. B también exige (1,2) y (2,1); cualquiera de los dos pares ausentes lo hace F.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,1), (2,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀xRxx | V (1) |
| ∀x∀yRxy | F (0) |

## CM15. Simetría sin lazos

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x∀y(Rxy→Ryx) |
| B falsa | ∃xRxx |

**Decisión y resolución:** Cada flecha tiene inversa, así todos los condicionales de A son V. No hay (1,1) ni (2,2), por lo que B es F. Una relación puede ser simétrica sin ser reflexiva.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión R:** I(R)={(1,2), (2,1)}.

| Fórmula | Valor |
| --- | --- |
| ∀x∀y(Rxy→Ryx) | V (1) |
| ∃xRxx | F (0) |

## CM16. Todos con salida, sin simetría

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x∃yRxy |
| B falsa | ∀x∀y(Rxy→Ryx) |

**Decisión y resolución:** Un ciclo asegura una salida por objeto: A V. R12 es V y R21 es F, de modo que B tiene una instancia V→F. No agregues todas las inversas: repararías la simetría que debe fallar.

**Modelo:** M=⟨D,I⟩; D={1, 2, 3}.

**Extensión R:** I(R)={(1,2), (2,3), (3,1)}.

| Fórmula | Valor |
| --- | --- |
| ∀x∃yRxy | V (1) |
| ∀x∀y(Rxy→Ryx) | F (0) |

## CM17. Existe P, pero el nombre no es ese testigo

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃xPx |
| B falsa | Pa |

**Decisión y resolución:** El objeto 1 hace V a A. Como a nombra al 2 y 2 no es P, B es F. ∃xPx no permite elegir una constante ya dada como si supiéramos que es P.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Constantes:** I(a)=2.

**Extensión P:** I(P)={1}.

| Fórmula | Valor |
| --- | --- |
| ∃xPx | V (1) |
| Pa | F (0) |

## CM18. Alguien llega al nombre, sin lazo

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃xRxa |
| B falsa | Raa |

**Decisión y resolución:** I(a)=2. A tiene el testigo x=1 por el par (1,2). B consulta el par (2,2), ausente. Mantener a fijo es lo que diferencia los dos pedidos.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Constantes:** I(a)=2.

**Extensión R:** I(R)={(1,2)}.

| Fórmula | Valor |
| --- | --- |
| ∃xRxa | V (1) |
| Raa | F (0) |

## CM19. Condicional verdadero, antecedente falso

| Pedido | Fórmula |
| --- | --- |
| A verdadera | Pa→Qa |
| B falsa | Pa |

**Decisión y resolución:** B F exige no-P en I(a). Con eso A ya es V por antecedente F, sin importar Q. La elección Q vacío da F→F. No confundas verdad del condicional con afirmación de su antecedente.

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)=∅.

**Extensión Q:** I(Q)=∅.

| Fórmula | Valor |
| --- | --- |
| Pa→Qa | V (1) |
| Pa | F (0) |

## CM20. Una disyunción sin conjunción

| Pedido | Fórmula |
| --- | --- |
| A verdadera | Pa∨Qa |
| B falsa | Pa∧Qa |

**Decisión y resolución:** A requiere al menos una atómica V; B debe tener alguna F. Elegí Pa V y Qa F. Así V∨F es V y V∧F es F.

**Modelo:** M=⟨D,I⟩; D={1}.

**Constantes:** I(a)=1.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)=∅.

| Fórmula | Valor |
| --- | --- |
| Pa∨Qa | V (1) |
| Pa∧Qa | F (0) |

## CM21. Bicondicional y diagonal

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px↔Rxx) |
| B falsa | ∀xPx |

**Decisión y resolución:** En 1, P y lazo son V; en 2, ambos F. Cada bicondicional tiene valores iguales y A es V. B falla por 2. Para ↔, F/F también sirve.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

**Extensión R:** I(R)={(1,1)}.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px↔Rxx) | V (1) |
| ∀xPx | F (0) |

## CM22. Cada P tiene salida, otro objeto puede no tenerla

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px→∃y(Qy∧Rxy))∧∃xPx |
| B falsa | ∀x∃yRxy |

**Decisión y resolución:** 1 es P y llega al Q que es 2: cumple la regla y aporta la existencia de A. Para x=2, el antecedente P2 es F. Ese mismo 2 no tiene salidas, lo que hace F a B.

**Modelo:** M=⟨D,I⟩; D={1, 2}.

**Extensión P:** I(P)={1}.

**Extensión Q:** I(Q)={2}.

**Extensión R:** I(R)={(1,2)}.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→∃y(Qy∧Rxy))∧∃xPx | V (1) |
| ∀x∃yRxy | F (0) |

## CM23. Los incisos e y j en un mismo modelo

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x(Px→¬Px) |
| B falsa | ∃xPx∧∀y¬Py |

**Decisión y resolución:** Para A V dejá P vacío: el condicional F→V vale para 1. En B, ∃xPx es F y ∀y¬Py V; la conjunción es F. Hacer j verdadera sería imposible, como se explica en CL10.

**Modelo:** M=⟨D,I⟩; D={1}.

**Extensión P:** I(P)=∅.

| Fórmula | Valor |
| --- | --- |
| ∀x(Px→¬Px) | V (1) |
| ∃xPx∧∀y¬Py | F (0) |

## CM24. Imposible: ningún P, pero un condicional siempre verdadero debe ser falso

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀x¬Px |
| B falsa | ∃x(Px→Qx) |

**Decisión y resolución:** A V obliga a que cada objeto sea no-P. Para cada objeto el antecedente de Px→Qx es F, y el condicional es V. Como D no está vacío, B necesariamente es V. No existe el modelo V/F pedido.

**Resultado:** no existe un modelo con A V y B F. La razón anterior vale para cualquier interpretación con dominio no vacío; no se basa sólo en probar dominios pequeños.

## CM25. Imposible: todos P sin algún P

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∀xPx |
| B falsa | ∃xPx |

**Decisión y resolución:** Tomá un objeto cualquiera del dominio no vacío. A V garantiza que tiene P, de modo que ese objeto testimonia B V. No se puede satisfacer B F.

**Resultado:** no existe un modelo con A V y B F. La razón anterior vale para cualquier interpretación con dominio no vacío; no se basa sólo en probar dominios pequeños.

## CM26. Imposible: testigo común sin testigo P

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃x(Px∧Qx) |
| B falsa | ∃xPx |

**Decisión y resolución:** El testigo que hace V a A tiene P y Q. Por tener P hace V a B. La segunda no puede ser falsa en un modelo de la primera.

**Resultado:** no existe un modelo con A V y B F. La razón anterior vale para cualquier interpretación con dominio no vacío; no se basa sólo en probar dominios pequeños.

## CM27. Imposible: pedir verdadera la contradicción j

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃xPx∧∀y¬Py |
| B falsa | Pa |

**Decisión y resolución:** La primera exige un objeto con P y simultáneamente que todos carezcan de P. Su testigo quedaría P y no-P. A nunca es V, sea cual sea la interpretación de a y el valor de B.

**Resultado:** no existe un modelo con A V y B F. La razón anterior vale para cualquier interpretación con dominio no vacío; no se basa sólo en probar dominios pequeños.

## CM28. Imposible: una fuente para todos sin fuente para cada uno

| Pedido | Fórmula |
| --- | --- |
| A verdadera | ∃x∀yRxy |
| B falsa | ∀y∃xRxy |

**Decisión y resolución:** Si c llega a todo y, para cada destino y se puede elegir ese mismo c como testigo de ∃xRxy. Por tanto A V fuerza B V. La inversa sí tiene contramodelo: CM12.

**Resultado:** no existe un modelo con A V y B F. La razón anterior vale para cualquier interpretación con dominio no vacío; no se basa sólo en probar dominios pequeños.
