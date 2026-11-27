## Semántica · construir y evaluar
### e1312 | 1.3.1.2 · Construir con restricciones | Guía pp. 11–12

**Procedimiento.** Separar dos exigencias: comportamiento semántico y forma sintáctica → proponer una fórmula → contar letras distintas, apariciones y conectivas prohibidas → verificar la tabla. Si es imposible, probar que toda fórmula permitida tiene una propiedad incompatible con lo solicitado.

**Herramientas.** Tautología = todas las filas 1; contradicción = todas 0; contingencia = alguna de cada clase. Equivalentes = mismo valor en **toda** valuación. ¬ invierte; ∧ exige ambos 1; ∨ alguno; → sólo falla 1→0; ↔ compara valores. n letras distintas generan 2ⁿ filas. «No repetir letra» cuenta **apariciones**, no letras distintas. Se trabaja con letras y las conectivas de la guía, sin constantes 0/1 añadidas.

**Respuesta modelo.** «Es posible: F=…; cumple la restricción porque… y tiene la propiedad porque…». O «No es posible: toda fórmula de esta clase…; por lo tanto…». Un ejemplo fallido no prueba imposibilidad.

| Inciso | Una solución y su justificación |
|---|---|
| a · T con una letra | `p∨¬p`: vale 1 con p=1 y con p=0. |
| b · K con una letra | `p∧¬p`: nunca son ambos verdaderos. |
| c · T con tres letras | `(p∨¬p)∧((q∨¬q)∧(r∨¬r))`: aparecen exactamente p,q,r; todos sus conyuntos son T. |
| d · T sin negaciones | `p→p`: su antecedente y consecuente nunca difieren. |
| e · K sin negaciones | **Imposible.** La valuación que asigna 1 a todas las letras hace 1 a toda fórmula sin ¬: ∧,∨,→,↔ preservan 1 cuando ambos componentes valen 1. |
| f · C sin repetir letras | `p∧q`: 1 con p=q=1; 0 con p=q=0. |

### e1312b | 1.3.1.2 · g–m y pruebas de imposibilidad | Guía pp. 11–12

**g · T sin repetir ninguna letra: imposible.** Más fuerte: toda fórmula de ese tipo es contingente. Base: una letra admite 0 y 1. Paso ¬: invierte ambas posibilidades. Paso binario: los componentes no comparten letras; por eso sus valuaciones pueden combinarse independientemente. Para ∧,∨,→,↔ hay una combinación de entradas que da 0 y otra que da 1. Por inducción, ambas salidas son posibles. No basta inspeccionar unas pocas fórmulas.

**h · K sin conjunciones:** `¬(p→p)`. El interior siempre vale 1 y su negación siempre 0.

**i · C con una sola fila verdadera:** `p∧q∧r`, escrito estrictamente `(p∧q)∧r`. Sólo es 1 en 111; en las otras siete filas es 0.

**j · C con cuatro filas verdaderas y cuatro falsas:** `p∧(q∨(r∨¬r))`. Aparecen tres letras; el segundo conyunto siempre vale 1. F equivale a p: cuatro filas con p=1 y cuatro con p=0.

**k · Dos contingencias equivalentes:** `p→q` y `¬p∨q`. Ambas sólo son falsas con p=1,q=0; en las demás filas son verdaderas.

**l · Una fórmula sólo con → y otra sólo con ¬,∨, equivalentes:** el mismo par `p→q` y `¬p∨q`. «Sólo con» restringe sus conectivas, no prohíbe letras.

**m · Contingencias equivalentes sin letras compartidas: imposible.** Si F y G fueran contingentes y sus vocabularios fueran disjuntos, podríamos elegir una valuación de las letras de F que dé F=1 y otra de las de G que dé G=0. Al unirlas no habría conflicto. La valuación combinada haría distintos sus valores, contra la equivalencia.

**Control.** En j no se puede dar simplemente p: su tabla tiene dos filas, no ocho. La fórmula elegida conserva la dependencia sintáctica de tres letras aunque dos no afecten el resultado. En e y g, indicar la gramática importa: añadir una constante tautológica cambiaría el problema.

### e1314 | 1.3.1.4 · Proponer una consecuencia | Guía p. 12

**Procedimiento.** Suponer todas las premisas verdaderas → extraer qué queda forzado → elegir una fórmula que no sea literalmente una de las premisas → justificar que siempre es verdadera en esas condiciones.

**Herramientas.** Γ⊨F significa que no hay valuación con Γ toda verdadera y F falsa. Una premisa tautológica no restringe las valuaciones; por sí sola sólo implica tautologías. Premisas contradictorias no tienen una valuación común: implican cualquier fórmula. De A→B y A verdaderas, B es verdadera; de A∨B verdadera y B falsa, A es verdadera.

| Inciso y premisas | Elección y justificación |
|---|---|
| a · `p∨¬p` | `ϕ=q→q`. La premisa vale 1 siempre; la conclusión elegida también. No elegir q, que puede ser falsa. |
| b · `p∨q, p→r, q→r` | `ϕ=r`. Alguno de p,q vale 1; su condicional fuerza r=1. |
| c · `q, ¬q` | `ϕ=p`. Ninguna valuación satisface ambas premisas; no puede haber contraejemplo. |
| d · `p∨q, ¬q` | `ϕ=p`. q=0 y la disyunción verdadera exigen p=1. |
| e · `p→q, q→r, p` | `ϕ=r`. p=1 fuerza q=1 y luego r=1. |

**Respuesta exacta:** dar fórmula y justificación; comprobar la prohibición de repetir una premisa. Las respuestas no son únicas. En c no se está afirmando que p sea verdadera en toda valuación: se está afirmando una consecuencia vacía.

### e1315 | 1.3.1.5 · Diseñar un comportamiento semántico | Guía p. 12

**Procedimiento.** Convertir «existe una valuación» en una fila testigo y «no existe» en una condición que cubra todas las filas → elegir fórmulas → comprobar testigo, prohibición y restricciones sintácticas por separado.

**Herramientas.** «Nunca ambas falsas» significa que F∨G es T; «nunca ambas verdaderas» significa que F∧G es K. No confundirlo con F y G contradictorias entre sí: eso impediría también que compartieran un valor. Para diseñar una tabla, cada fila deseada puede representarse por una conjunción de letras positivas/negadas; unir esas conjunciones con ∨.

**a.** `ϕ=p`, `ψ=¬p∨q`. Ambas son no tautológicas. En p=q=1 ambas valen 1. Si ϕ=0, p=0 y ψ=1; por tanto nunca ambas son 0. ψ es falsa en p=1,q=0.

**b.** `ϕ=p`, `ψ=¬p∧q`. Ambas son no contradictorias: ϕ puede valer 1 y ψ vale 1 en p=0,q=1. En p=q=0 ambas valen 0. Si ϕ=1, ψ=0; por tanto nunca ambas son 1.

**c.** Sólo → y ¬, equivalente a p∧q: `¬(p→¬q)`. Un condicional es falso exactamente cuando antecedente 1 y consecuente 0; aquí eso exige p=q=1.

**d.** Sólo ∨ y ¬, equivalente a p↔q: `¬(¬p∨¬q)∨¬(p∨q)`. El primer disyunto da el caso 11 y el segundo, 00. No escribir una ∧ encubierta si la restricción pide sólo esas conectivas.

**e.** Exactamente dos de p,q,r verdaderas:

`((p∧q)∧¬r) ∨ (((p∧¬q)∧r) ∨ ((¬p∧q)∧r))`.

En el orden 111,110,101,100,011,010,001,000, su columna es **0,1,1,0,1,0,0,0**. Cada disyunto cubre una fila, y exige falsa la letra restante. `(p∧q)∨(p∧r)∨(q∧r)` expresa «al menos dos» y falla la consigna en 111.

### e1316 | 1.3.1.6 · Calcular una valuación dada | Guía pp. 12–13 · V(p)=1, V(q)=0, V(r)=1

**Procedimiento.** Fijar los valores dados → identificar las subfórmulas más internas → aplicar las cláusulas hasta la principal → expresar V(F)=resultado. Aquí se pide **una** valuación, no clasificar la fórmula en todas.

**Cláusulas.** ¬ invierte; ∧ exige ambos 1; ∨ alguno; → sólo falla 1→0; ↔ exige valores iguales. Se puede abreviar un cálculo cuando una entrada determina la salida (por ejemplo, 0∧X=0), explicando esa cláusula.

**a · `p→(q→p)`.** V(q→p)=0→1=1; V(F)=1→1=**1**.

**b · `(p∨r)∧(q↔¬r)`.** V(p∨r)=1; V(¬r)=0; V(q↔¬r)=0↔0=1; V(F)=1∧1=**1**.

**c · `¬(q∧(r→(p→¬q)))`.** V(¬q)=1; V(p→¬q)=1; V(r→(p→¬q))=1; V(q∧…)=0∧1=0; V(F)=**1**.

**d · `(p∨(q∨r))→(q∨(p∨r))`.** V(q∨r)=1, V(p∨r)=1; antecedente=1 y consecuente=1. V(F)=**1**.

**e · `r↔¬((¬p∨(q∨¬p))∧¬q)`.** V(¬p)=0; V(q∨¬p)=0; V(¬p∨(q∨¬p))=0; V(¬q)=1; conjunción=0; negación exterior=1; V(F)=1↔1=**1**.

**Formato.** Mostrar la cadena de valores y el nombre de la cláusula cuando haga falta. Que todas estas fórmulas den 1 con los datos de la consigna no demuestra que todas sean tautologías. La actividad f de TAUT se resuelve con el mismo método; sus cinco ejemplos propios están al final del bloque de práctica.

### e1317 | 1.3.1.7 · Probar con funciones de valuación | Guía p. 13

**Procedimiento.** Sea V una valuación **arbitraria** con todas las premisas 1 → usar las cláusulas para forzar los componentes → mostrar C=1. Si no puede existir esa V, probar la incompatibilidad y concluir validez vacía. Sin premisas, tomar V arbitraria y demostrar que F no puede valer 0.

**Herramientas.** V(¬A)=1 sii V(A)=0; V(A∧B)=1 sii ambos 1; V(A∨B)=0 sii ambos 0; V(A→B)=0 sii A=1,B=0. Para condicional verdadero con antecedente 1, consecuente 1; con consecuente 0, antecedente 0. No usar ese razonamiento en el sentido inverso.

**Formato de entrega:** «Sea V cualquiera tal que… Entonces… por la cláusula de… Así V(C)=1. Como V era arbitraria, Γ⊨C». Las expresiones «por modus tollens» o una derivación con ⊢ no sustituyen las cláusulas solicitadas.

### e1317a | 1.3.1.7 · a–c: valores forzados | Todas las valuaciones de las premisas

**a · `p→(q∨r), ¬q, ¬r ⊨ ¬p`.** Sea V que hace verdaderas las tres premisas. Por ¬, q=r=0; por ∨, q∨r=0. Como el condicional vale 1 y su consecuente 0, p=0; por ¬, V(¬p)=1. Luego se cumple la consecuencia.

**b · `¬p, q ⊨ ¬(((p→q)→q)→p)`.** Para V arbitraria con premisas 1: p=0, q=1. Entonces p→q=1; (p→q)→q=1→1=1; ((p→q)→q)→p=1→0=0. Su negación vale 1. Se evaluó toda V posible de las premisas, porque éstas fijan p y q.

**c · `p→(q∧¬r), s→¬r, r ⊨ ¬(p∨s)`.** De r=1, ¬r=0; así q∧¬r=0 cualquiera sea q. El primer condicional verdadero exige p=0; el segundo, s=0. Por ∨, p∨s=0; por ¬, la conclusión vale 1. No hizo falta determinar q: su valor no altera el conyunto falso.

### e1317b | 1.3.1.7 · d–f: inconsistencia y tautologías | Guía p. 13

**d · `q∨¬s, ¬r→¬q, s∧¬r ⊨ p∧¬p`.** Supongamos una V que haga verdaderas todas las premisas. La tercera exige s=1,r=0. Por ello ¬s=0 y ¬r=1. La primera exige q=1; la segunda exige ¬q=1, o sea q=0. Imposible. No hay V que satisfaga las premisas; luego no puede haber una con premisas 1 y C=0. La consecuencia es válida aunque la conclusión sea contradictoria.

**e · `⊨ (p∧q)→¬(p→¬q)`.** Sea V cualquiera. Si p∧q=0, el condicional exterior vale 1. Si p∧q=1, p=q=1, de modo que ¬q=0 y p→¬q=0; su negación vale 1. En ambos casos el condicional exterior vale 1: es tautológico.

**f · `⊨ (p→(q→r))→(q→(p→r))`.** Supongamos para contradicción semántica que una V hiciera F=0. Entonces p→(q→r)=1 y q→(p→r)=0. La segunda condición fuerza q=1 y p→r=0, o sea p=1,r=0. Así q→r=0 y p→(q→r)=1→0=0, contra lo exigido. Ninguna V hace F=0; luego es T.

**Cuidado.** El supuesto «V(F)=0» es una hipótesis **metalingüística**, no una línea de deducción natural. En d no concluir «V(p)=V(¬p)=1»: la V inicial es imposible. En e–f, sin premisas, no seleccionar solamente filas favorables.

### e1318 | 1.3.1.8 · La conectiva NAND | Guía p. 13 · barra de Sheffer

**Procedimiento.** Leer qué entradas producen 0 → reconocer la operación → construir negación repitiendo la entrada → componer esa negación con NAND para recuperar conjunción → cotejar las cuatro filas.

**Definición:** `A∣B = ¬(A∧B)`. Esta barra vertical es una **conectiva**, distinta de ⊨, ⊢ y de la barra que separa premisas/conclusión.

**a.** Expresa «no ambas A y B», «no ocurre que A y B». No expresa «ni A ni B», que excluye también los casos 10 y 01.

**b.** `¬A` equivale a `A∣A`: si A=1, NAND(1,1)=0; si A=0, NAND(0,0)=1.

**c.** `A∧B` equivale a `(A∣B)∣(A∣B)`. El primer NAND produce la negación de la conjunción; al repetirlo como ambas entradas del segundo, se niega otra vez.

| A | B | A∣B | (A∣B)∣(A∣B) | A∧B |
|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 |

**Respuesta:** dar la fórmula que sólo usa ∣ y la comprobación general para A,B. La explicación puede mencionar ¬ y ∧; la fórmula final pedida no debe contenerlas.
