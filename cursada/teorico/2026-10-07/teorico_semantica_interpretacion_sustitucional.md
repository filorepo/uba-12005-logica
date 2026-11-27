# Semántica de predicados e interpretación sustitucional

## Datos de la clase

| Campo | Información |
|---|---|
| Fecha | 2026-10-07 |
| Tipo | Teórico |
| Docente | No identificado |
| Tema | Semántica de la lógica de predicados: modelos, relaciones n-arias e interpretación por sustitución de los cuantificadores |
| Bibliografía mencionada | Gamut, [Introducción a la lógica, capítulo 3](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-3), sección 3.5 |
| Link a la ficha | No identificado |

## Objetivos de la clase

- Comprender por qué la semántica de la lógica de predicados requiere modelos y ya no alcanza con una semántica tipo tablas de verdad.
- Repasar nociones básicas de teoría de conjuntos necesarias para la semántica: pertenencia, inclusión, conjunto vacío, pares y secuencias ordenadas.
- Entender cómo una función de interpretación asigna referencia a constantes individuales y extensiones a letras de predicado.
- Distinguir el tratamiento semántico de predicados monádicos, relaciones binarias y relaciones de aridad mayor.
- Reconstruir la definición general de modelo en lógica clásica de predicados.
- Presentar la semántica por sustitución de los cuantificadores y su requisito central: que cada objeto del dominio tenga al menos un nombre.

## Mapa conceptual

| Tema | Relación | Nota |
|---|---|---|
| Teoría de conjuntos | provee herramientas para | definir dominio, pertenencia, inclusión y secuencias ordenadas |
| Dominio | es | el conjunto de objetos acerca de los que se habla |
| Modelo | se compone de | dominio + función de interpretación |
| Función de interpretación | asigna | objetos del dominio a constantes individuales |
| Función de interpretación | asigna | subconjuntos de $D^n$ a predicados $n$-arios |
| Predicado monádico | se interpreta como | subconjunto de $D$ |
| Relación binaria | se interpreta como | subconjunto de $D^2$ |
| Relación ternaria | se interpreta como | subconjunto de $D^3$ |
| Oración atómica | es verdadera sii | la secuencia ordenada de denotaciones pertenece a la extensión del predicado |
| Cuantificadores | en semántica sustitucional | se evalúan sustituyendo variables por constantes |
| Semántica sustitucional | requiere | un nombre para cada objeto del dominio |
| Semántica sustitucional | tiene un límite | falla para dominios con cardinalidad mayor que la de las constantes disponibles |

## Desarrollo

### 1. De la lógica proposicional a la lógica de predicados

La clase parte de una idea ya trabajada en encuentros anteriores: la lógica proposicional permite estudiar cómo se combinan oraciones completas mediante conectivas, pero no dice nada sobre la estructura interna de cada oración. En ese marco, lo central era la composición interoracional: negación, conjunción, disyunción, condicional, bicondicional.

La lógica de predicados introduce una complejidad nueva. Ya no trabajamos solamente con oraciones tomadas como bloques, sino con componentes suboracionales: constantes individuales, letras de predicado, cuantificadores y, en general, expresiones que aparecen dentro de la oración. Esa riqueza expresiva exige una semántica más compleja que la de la lógica proposicional.

#### Idea central

Antes no teníamos estructura suboracional; ahora sí. Por eso ya no alcanza con una asignación directa de valores de verdad a oraciones atómicas, como ocurría en tablas de verdad. Hace falta una estructura semántica que dé cuenta de qué objeto nombra cada constante y a qué objetos o secuencias de objetos se aplica cada predicado.

#### Función de los modelos

Los modelos aparecen precisamente para eso: para proporcionar la semántica de las expresiones suboracionales. Dado un modelo, será posible calcular el valor de verdad de las oraciones del lenguaje. Por eso el docente insiste en la idea de “evaluaciones basadas en modelos”.

#### Aclaración importante

La necesidad de modelos no surge por un mero refinamiento técnico, sino por una transformación en la capacidad expresiva del lenguaje. A mayor capacidad expresiva, mayores dificultades operativas. La clase vuelve varias veces sobre esta idea, especialmente al contrastar la lógica proposicional con la lógica de predicados.

### 2. Repaso de teoría de conjuntos: pertenencia, inclusión e identidad de conjuntos

Para presentar la semántica de predicados, el docente retoma algunos elementos de teoría de conjuntos trabajados previamente y subraya que Gamut introduce una breve sección sobre teoría de conjuntos antes de la semántica precisamente por esta razón.

#### Definición o idea central

La relación básica de la teoría de conjuntos es la pertenencia: algo puede pertenecer a un conjunto. Ese “algo” puede ser un objeto cualquiera; por ejemplo, una vaca puede pertenecer al conjunto de las vacas. También puede ocurrir que un conjunto sea elemento de otro conjunto, porque los conjuntos son tratados como objetos.

Se repasa además la inclusión: un conjunto $A$ está incluido en un conjunto $B$ cuando todos los elementos de $A$ son también elementos de $B$.

#### Identidad de conjuntos

Una tesis básica que se retoma es la extensionalidad: no hay dos conjuntos distintos con exactamente los mismos elementos. La identidad de los conjuntos depende exclusivamente de sus elementos. De ahí se sigue que solo hay un conjunto vacío. No puede haber dos conjuntos vacíos distintos, porque no habría nada que los diferenciara.

#### Ejemplo trabajado en clase

Si un conjunto se escribe por extensión como $\{1,2\}$, eso identifica exactamente al mismo conjunto que $\{2,1\}$. También la repetición no cambia nada: listar dos veces un elemento no produce un nuevo conjunto ni “duplica” al objeto.

#### Aclaración filosófica

El docente menciona, sin desarrollarlo en detalle, que hay un consenso bastante amplio en considerar a los conjuntos como entidades abstractas, del mismo orden que los números o las figuras geométricas, y no como objetos físicos. Esta observación no cumple una función técnica inmediata, pero ubica ontológicamente la herramienta que se está usando para la semántica.

### 3. El dominio: de qué hablamos cuando hablamos

La noción de dominio es una de las claves de la clase. La semántica de la lógica de predicados supone que siempre hablamos acerca de objetos, y esos objetos se representan como los elementos de un conjunto llamado dominio.

#### Definición o idea central

El dominio es el conjunto de objetos acerca de los cuales se habla en un modelo.

Si se quiere hacer aritmética, el dominio puede ser un conjunto de números. Si se quiere hacer geometría, el dominio puede estar formado por puntos, rectas o figuras. La elección del dominio fija de qué tipo de objetos trata el lenguaje bajo esa interpretación.

#### Restricción clásica

En lógica clásica, el dominio no puede ser vacío. La razón es intuitiva: si el dominio fuera vacío, no habría objetos acerca de los cuales hablar. El docente señala que existen lógicas que permiten dominios vacíos, pero ese no es el caso de la lógica clásica estudiada en esta materia.

#### Ejemplo trabajado en clase

El ejemplo recurrente de la clase toma como dominio:

$$
D = \{1,2,3\}
$$

Este pequeño dominio permite ilustrar con claridad cómo se interpretan predicados, relaciones y cuantificadores.

#### Aclaración importante

El dominio es un conjunto, pero no cualquier conjunto sirve como dominio en lógica clásica. El requisito de no vaciedad forma parte de la definición misma de modelo clásico.

### 4. Conjuntos y secuencias ordenadas

Una parte importante de la clase está dedicada a introducir la diferencia entre conjuntos y secuencias ordenadas. Esta distinción es decisiva para pasar de predicados monádicos a relaciones binarias y ternarias.

#### Definición o idea central

Un conjunto solo informa qué elementos contiene. No incorpora ninguna información acerca del orden. Por eso:

$$
\{1,2\} = \{2,1\}
$$

En cambio, una secuencia ordenada sí incorpora orden. Un par ordenado como $(1,2)$ no es lo mismo que $(2,1)$.

#### Ejemplo trabajado en clase

El docente contrasta explícitamente:

- el conjunto $\{1,2\}$;
- el par ordenado $(1,2)$.

En el primer caso, solo sabemos que los elementos son $1$ y $2$. En el segundo, sabemos además cuál es el primero y cuál el segundo.

También aclara que una secuencia de tres elementos, por ejemplo $(1,2,2)$, no es lo mismo que un par ordenado $(1,2)$. No solo cambia el orden: cambia también la cantidad de lugares de la secuencia.

#### Potencias cartesianas

Dado un conjunto $A$, se introduce la idea de:

- $A^2$: conjunto de todos los pares ordenados formados con elementos de $A$;
- $A^3$: conjunto de todas las ternas ordenadas;
- y en general $A^n$: conjunto de todas las secuencias ordenadas de longitud $n$.

Si $A = \{1,2\}$, entonces en $A^2$ aparecen pares como:

- $(1,1)$
- $(1,2)$
- $(2,1)$
- $(2,2)$

#### Aclaración importante

Los conjuntos se describen entre llaves; las secuencias ordenadas, con paréntesis. La diferencia no es meramente notacional: responde a una diferencia semántica fundamental. Para relaciones, el orden importa; por eso los conjuntos no alcanzan y hay que recurrir a pares o ternas ordenadas.

### 5. Predicados monádicos como particiones del dominio

Con ese trasfondo, la clase retoma primero el caso más simple: el de los predicados monádicos.

#### Definición o idea central

Un predicado monádico se interpreta como un subconjunto del dominio. Ese subconjunto es la extensión del predicado: el conjunto de los objetos del dominio a los que el predicado se aplica.

En otras palabras, un predicado monádico divide al dominio en dos grupos:

- objetos que caen bajo el predicado;
- objetos que no caen bajo el predicado.

#### Ejemplo trabajado en clase

Se toma el dominio:

$$
D = \{1,2,3\}
$$

y un predicado monádico $P$ tal que:

$$
I(P) = \{2\}
$$

El docente sugiere que, si se quiere, puede pensarse intuitivamente que $P$ significa “es par”, pero remarca que eso no es lo lógicamente importante. Lo importante es únicamente qué objetos están en su extensión.

Si además una constante individual $a$ se interpreta como:

$$
I(a)=1
$$

entonces la oración atómica $Pa$ es falsa, porque $1 \notin I(P)$.

#### Fórmula semántica

Para el caso monádico, la clase reconstruye la cláusula así:

$$
v_{\mathcal{M}}(Pa)=1 \text{ si y solo si } I(a)\in I(P)
$$

#### Pregunta planteada en clase

> **Pregunta planteada en clase:** Si al principio se decía que un predicado podía pensarse como una característica o un adjetivo, ¿por qué ahora se lo explica directamente como un conjunto?

Respuesta reconstruida: porque la semántica extensional no necesita representar la “propiedad” en sí misma, sino solamente la condición de cumplimiento. En lugar de trabajar con el contenido intensional de “ser argentino”, “ser par” o “estar sentado”, la semántica registra qué objetos del dominio satisfacen ese predicado. Eso se representa con un conjunto.

#### Aclaración importante

El docente subraya varias veces este punto: la lógica de predicados, en la semántica que se está construyendo, solo toma en cuenta la extensión del predicado, no su intensión o contenido conceptual.

### 6. Constantes individuales y referencia

Antes de pasar a relaciones binarias, la clase vuelve un momento sobre las constantes individuales.

#### Definición o idea central

Una constante individual se interpreta como un objeto del dominio. Cuando la función de interpretación asigna un objeto a una constante individual, lo que hace es convertir esa constante en un nombre de ese objeto.

#### Ejemplo trabajado en clase

Si:

$$
I(a)=1
$$

entonces $a$ es nombre del objeto $1$ en ese modelo.

Más adelante se agrega una segunda constante:

$$
I(b)=2
$$

De ese modo, $a$ nombra al $1$ y $b$ nombra al $2$.

#### Aclaración importante

La asignación es convencional y depende del modelo. Si se invirtieran las asignaciones, cambiarían los valores de verdad de las oraciones que contengan esas constantes. Esto será central cuando se analicen relaciones binarias.

### 7. Relaciones binarias: por qué hacen falta pares ordenados

La transición desde predicados monádicos a relaciones binarias es uno de los momentos conceptualmente más importantes de la clase.

#### Definición o idea central

Una relación binaria no se aplica a objetos aislados, sino a pares de objetos tomados en determinado orden. Por eso su extensión no es un subconjunto del dominio, sino un subconjunto de $D^2$.

#### Ejemplo trabajado en clase: “es menor que”

Se incorpora una letra de predicado binaria $M$ y se la interpreta intuitivamente como “es menor que”. Sobre el dominio $\{1,2,3\}$, la extensión de $M$ será el conjunto de todos los pares ordenados cuyo primer elemento es menor que el segundo.

Entonces pertenecen a $I(M)$, por ejemplo:

- $(1,2)$
- $(1,3)$
- $(2,3)$

y no pertenecen:

- $(1,1)$
- $(2,1)$
- $(3,2)$
- $(3,3)$

#### Idea pedagógica central

Del mismo modo que un predicado monádico divide el dominio entre los objetos que lo satisfacen y los que no, una relación binaria divide al conjunto $D^2$ entre los pares ordenados que caen bajo la relación y los que no.

#### Pregunta planteada en clase

> **Pregunta planteada en clase:** ¿En qué incide que a $a$ se le asigne $1$ y a $b$ se le asigne $2$?

Respuesta reconstruida: incide en el valor de verdad de las oraciones. Si $M$ significa “es menor que”, entonces $Mab$ será verdadera si $(I(a),I(b)) \in I(M)$. Si $I(a)=1$ e $I(b)=2$, entonces $(1,2)\in I(M)$ y la oración es verdadera. Si se invirtieran las asignaciones, la oración podría pasar a ser falsa.

#### Fórmula semántica

Para una relación binaria:

$$
v_{\mathcal{M}}(Mab)=1 \text{ si y solo si } (I(a),I(b))\in I(M)
$$

#### Aclaración importante

No puede usarse simplemente el conjunto $\{1,2\}$ para representar “$1$ es menor que $2$”, porque allí se pierde la información del orden. La relación exige distinguir entre primer y segundo lugar.

### 8. Relaciones ternarias y de aridad mayor

Una vez entendido el caso binario, el docente generaliza.

#### Definición o idea central

Si una letra de predicado es ternaria, su extensión será un subconjunto de $D^3$. Si es cuaternaria, un subconjunto de $D^4$, y así sucesivamente.

El principio es uniforme: un predicado $n$-ario se interpreta como un subconjunto de $D^n$.

#### Ejemplo de reconstrucción

El docente menciona expresiones intuitivas del tipo “estar entre”, que naturalmente requerirían tres argumentos. En ese caso, lo que se evaluaría ya no serían pares, sino ternas ordenadas de objetos del dominio.

#### Aclaración importante

La generalización no introduce una idea semántica nueva, sino que amplía el mismo esquema: donde antes había objetos, ahora hay secuencias ordenadas de longitud $n$.

### 9. Definición de modelo

La clase presenta luego, de manera ya más formal, la definición de modelo correspondiente a Gamut.

#### Definición o idea central

Un modelo tiene dos componentes:

1. un dominio $D$;
2. una función de interpretación $I$.

Es frecuente representarlo como un par ordenado:

$$
\mathcal{M} = \langle D, I \rangle
$$

#### Condiciones del dominio

En lógica clásica:

- $D \neq \varnothing$.

#### Condiciones sobre la función de interpretación

Si $c$ es una constante individual, entonces:

$$
I(c)\in D
$$

Si $P$ es una letra de predicado $n$-aria, entonces:

$$
I(P)\subseteq D^n
$$

Esto resume todos los casos:

- si $P$ es monádico, $I(P)\subseteq D$;
- si $P$ es binario, $I(P)\subseteq D^2$;
- si $P$ es ternario, $I(P)\subseteq D^3$;
- etc.

#### Aclaración importante

Estas restricciones cumplen una función análoga a la de las tablas de verdad en lógica proposicional, donde una valuación solo podía asignar $0$ o $1$. Aquí no todo vale: no se puede asignar a una constante algo que no sea un elemento del dominio, ni a un predicado binario algo que no sea un conjunto de pares ordenados de elementos del dominio.

### 10. Verdad de las oraciones atómicas

Una vez definido el modelo, la clase pasa a la primera cláusula semántica: la de las oraciones atómicas.

#### Definición o idea central

Sea $A$ una letra de predicado $n$-aria y $c_1,\dots,c_n$ constantes individuales. Entonces la oración atómica:

$$
Ac_1\ldots c_n
$$

es verdadera en el modelo si y solo si la secuencia ordenada formada por las denotaciones de $c_1,\dots,c_n$ pertenece a la extensión asignada a $A$.

#### Fórmula general

$$
v_{\mathcal{M}}(Ac_1\ldots c_n)=1 \text{ si y solo si } (I(c_1),\dots,I(c_n))\in I(A)
$$

#### Casos particulares

- Si $A$ es monádica, esto se reduce a verificar si $I(c_1)\in I(A)$.
- Si $A$ es binaria, se verifica si $(I(c_1),I(c_2))\in I(A)$.
- Si $A$ es ternaria, se verifica si $(I(c_1),I(c_2),I(c_3))\in I(A)$.

#### Aclaración importante

La cláusula para las oraciones atómicas concentra el núcleo de la semántica extensional. Una vez fijado qué objetos nombran las constantes y qué conjuntos se asignan a los predicados, el valor de verdad de una oración atómica queda completamente determinado.

### 11. Las conectivas conservan su comportamiento usual

Después de la cláusula para oraciones atómicas, la clase recuerda que las cláusulas correspondientes a negación, conjunción, disyunción, condicional y bicondicional funcionan igual que en lógica proposicional.

#### Idea central

La diferencia no está en el comportamiento semántico de las conectivas, sino en el hecho de que ahora sus argumentos pueden ser fórmulas mucho más ricas: atómicas con predicados, fórmulas cuantificadas, o compuestos más complejos.

#### Aclaración importante

Las conectivas operan sobre fórmulas cuyo valor de verdad ya puede determinarse por las cláusulas previas o posteriores. En ese sentido, la parte novedosa no está en $\neg$, $\land$, $\lor$, $\to$, $\leftrightarrow$, sino en la semántica de las expresiones con estructura interna y en la de los cuantificadores.

### 12. El problema de las oraciones cuantificadas

Aquí aparece el problema nuevo que motiva la semántica por sustitución.

#### Definición o idea central

Las oraciones cuantificadas se construyen a partir de funciones proposicionales, como $Px$, que por sí solas no son verdaderas ni falsas porque contienen una variable libre. El problema semántico es, entonces: ¿cómo asignar un valor de verdad a fórmulas como $\forall x Px$ o $\exists x Px$ si su base inmediata no es todavía una oración?

#### Ejemplo trabajado en clase

Sobre el dominio $\{1,2,3\}$ y con el predicado $P$ cuya extensión es $\{2\}$, el docente pregunta cómo determinar el valor de verdad de:

$$
\forall x Px
$$

y de:

$$
\exists x Px
$$

La dificultad es que $Px$ no es una oración completa: la variable $x$ no tiene todavía un referente fijo.

#### Aclaración histórica

El docente presenta este problema como una versión del desafío semántico cuya resolución clásica se asocia a Tarski en la década de 1930. No desarrolla ese contexto histórico, pero lo usa para ubicar la importancia del tema.

### 13. La estrategia de la semántica sustitucional

La solución presentada en clase es la semántica por sustitución.

#### Definición o idea central

La idea es muy simple: para evaluar fórmulas cuantificadas, se sustituyen las variables por constantes individuales del lenguaje. Esto solo funciona si cada objeto del dominio tiene al menos un nombre en el lenguaje.

#### Requisito de nombres

La condición básica es:

- todo elemento del dominio debe tener por lo menos una constante individual que lo nombre.

No hace falta que cada objeto tenga exactamente un nombre. Puede tener varios. Lo esencial es que ninguno quede sin nombre.

#### Pregunta planteada en clase

> **Dificultad frecuente:** ¿Esto significa que hay que “bautizar” una por una todas las cosas del dominio?

Respuesta reconstruida: no necesariamente con nombres propios ordinarios. Puede usarse cualquier recurso de identificación: descripciones definidas, coordenadas, posiciones, rasgos suficientes para individualizar objetos. Lo importante semánticamente es la disponibilidad de expresiones singulares capaces de nombrar cada elemento del dominio.

#### Ejemplo trabajado en clase

Si el dominio es $\{1,2,3\}$, el lenguaje necesita por lo menos tres constantes individuales, por ejemplo $a$, $b$, $c$, tales que:

$$
I(a)=1,\quad I(b)=2,\quad I(c)=3
$$

Puede haber más constantes que objetos. En ese caso, algunos objetos tendrán más de un nombre. Eso no genera problemas.

#### Aclaración importante

La restricción no es que haya un único nombre para cada objeto, sino al menos uno. Tampoco es una exigencia psicológica o social sobre cómo nombramos cosas en la vida cotidiana, sino una condición técnica de esta semántica.

### 14. Cuantificadores por sustitución

Con el requisito anterior, la evaluación de cuantificadores se vuelve manejable.

#### Definición o idea central

La semántica sustitucional transforma la evaluación de oraciones cuantificadas en la evaluación de secuencias de oraciones atómicas.

Para $\forall x \varphi(x)$, se sustituye $x$ por cada constante individual que nombre un objeto del dominio. La fórmula universal será verdadera si todas esas sustituciones son verdaderas.

Para $\exists x \varphi(x)$, la fórmula existencial será verdadera si al menos una de esas sustituciones es verdadera.

#### Ejemplo trabajado en clase

Supongamos:

- $D=\{1,2,3\}$,
- $I(a)=1$, $I(b)=2$, $I(c)=3$,
- $I(P)=\{2\}$.

Entonces:

$$
\forall x Px
$$

se evalúa revisando:

$$
Pa,\ Pb,\ Pc
$$

Como solo $Pb$ es verdadera y $Pa$, $Pc$ son falsas, se concluye que:

$$
\forall x Px \text{ es falsa}
$$

En cambio:

$$
\exists x Px
$$

es verdadera, porque al menos una de esas instancias, $Pb$, es verdadera.

#### Formulación general

La formulación del manual aparece mediante sustitución de una constante $c$ por la variable $x$ en una fórmula $\varphi$:

- $\forall x\,\varphi$ es verdadera si toda sustitución pertinente resulta verdadera;
- $\exists x\,\varphi$ es verdadera si alguna sustitución pertinente resulta verdadera.

#### Aclaración importante

El “truco” semántico consiste en reducir las cláusulas cuantificacionales a la cláusula de las oraciones atómicas, que ya sabemos aplicar. Esa es la gran ventaja pedagógica y técnica de la semántica sustitucional.

### 15. Por qué funciona la sustitución

El docente insiste en justificar el procedimiento, no solo en exponerlo.

#### Idea central

La sustitución funciona porque el requisito de nombres garantiza que, al recorrer todas las constantes adecuadas, efectivamente estamos recorriendo todos los objetos del dominio.

Si hubiera un objeto sin nombre, una cuantificación universal podría resultar falsamente verdadera: no habríamos testeado ese caso. Del mismo modo, una cuantificación existencial podría resultar falsamente falsa: tal vez el único objeto que satisface la fórmula sería precisamente uno no nombrado.

#### Ejemplo intuitivo

Si se pregunta “¿todos están sentados?” y se dispone de un nombre para cada persona del aula, la pregunta puede traducirse en una conjunción de oraciones singulares. Pero si faltan nombres para algunas personas, la traducción deja de garantizar que se haya examinado a todos.

#### Aclaración importante

La simplicidad de esta semántica depende enteramente de ese compromiso. No es una característica general de toda semántica de cuantificadores, sino de esta versión particular.

### 16. Intensión y extensión

Hacia el final de la clase, el docente introduce una distinción filosófica que sirve para entender mejor qué clase de semántica se está construyendo.

#### Definición o idea central

Siguiendo una tradición que remonta, según el docente, al menos a la Lógica de Port-Royal, puede distinguirse en un predicado:

- su intensión: la propiedad o significado asociado;
- su extensión: el conjunto de cosas a las que se aplica.

#### Ejemplo trabajado en clase

Para el predicado “argentino”:

- la intensión sería algo así como la propiedad de ser argentino;
- la extensión sería el conjunto de todas las personas argentinas.

#### Función de la distinción en esta clase

La semántica trabajada en la materia es extensional. Eso quiere decir que, al interpretar predicados, no se manipulan directamente propiedades intensionales, sino conjuntos:

- en el caso monádico, conjuntos de objetos;
- en el caso binario, conjuntos de pares ordenados;
- en el caso ternario, conjuntos de ternas ordenadas.

#### Aclaración importante

El docente menciona que existen lógicas intensionales, e incluso señala que el segundo tomo de Gamut aborda ese tema, pero esa observación solo sirve para situar teóricamente el enfoque presente. La clase se mantiene dentro de la semántica extensional clásica.

### 17. Usos lógicos de los modelos

La clase no se limita a definir modelos, sino que recuerda para qué sirven lógicamente.

#### Definición o idea central

Con modelos se puede hacer, mutatis mutandis, algo análogo a lo que se hacía con tablas de verdad:

- mostrar invalidez construyendo un modelo en que las premisas sean verdaderas y la conclusión falsa;
- caracterizar verdad lógica como verdad en todos los modelos;
- caracterizar equivalencia lógica como coincidencia de valor de verdad en los mismos modelos.

#### Ejemplo trabajado en clase

Si se logra construir un modelo en el que todas las premisas de un razonamiento sean verdaderas y su conclusión sea falsa, entonces el razonamiento es inválido.

#### Aclaración importante

La idea lógica general se mantiene respecto de la lógica proposicional, pero cambia drásticamente el panorama operativo: ya no hay una cantidad finita y prefijada de interpretaciones como en las tablas de verdad.

### 18. El problema operativo: por qué ya no hay tablas de verdad

La clase concluye con una reflexión metodológica importante.

#### Definición o idea central

En lógica proposicional, para una fórmula con cierta cantidad de letras proposicionales, hay una cantidad finita y completamente determinada de valuaciones posibles. Eso hace posible construir tablas de verdad.

En lógica de predicados, en cambio, para una fórmula dada hay infinitos modelos posibles. Por eso no existe un procedimiento análogo a la tabla de verdad que enumere exhaustivamente todos los casos en general.

#### Aclaración importante

En casos muy pequeños y con dominios finitos, pueden armarse esquemas o tablas parciales para trabajar ejercicios. Pero eso no constituye un método general semejante al de la lógica proposicional.

#### Conexión con la expresividad

La clase vuelve aquí a una tesis ya anunciada: la mayor potencia expresiva del lenguaje trae consigo mayores dificultades operativas. La lógica proposicional era más fácil de manejar porque podía decir menos. La lógica de predicados dice mucho más, y por eso su semántica es más exigente.

### 19. Límite de la semántica sustitucional: cardinalidad

El cierre anticipa el tema de la próxima clase y señala el límite estructural de la semántica por sustitución.

#### Definición o idea central

A primera vista, podría parecer que si el lenguaje tiene infinitas constantes individuales, entonces siempre habrá suficientes nombres para cualquier dominio infinito. Pero el docente subraya que no todos los infinitos tienen el mismo tamaño.

#### Idea central del cierre

Hay conjuntos infinitos más grandes que otros. Por eso puede haber dominios con más elementos que las constantes individuales disponibles en el lenguaje, incluso si estas son infinitas.

#### Consecuencia

En esos casos, la semántica sustitucional falla: no se puede garantizar un nombre para cada objeto del dominio.

#### Aclaración importante

La clase no desarrolla aún esta cuestión, pero deja planteado el punto decisivo: la limitación de la semántica sustitucional no es simplemente finita, sino cardinal. El problema aparece cuando el dominio tiene una cardinalidad mayor que la del conjunto de constantes individuales del lenguaje.

## Distinciones fundamentales

| Distinción | Primer término | Segundo término | Nota |
|---|---|---|---|
| Lógica proposicional / lógica de predicados | estudia combinaciones entre oraciones completas | estudia además estructura interna de las oraciones | La segunda requiere modelos para la semántica |
| Conjunto / secuencia ordenada | no registra orden | registra orden | Fundamental para relaciones binarias y ternarias |
| Predicado monádico / relación binaria | se aplica a objetos | se aplica a pares ordenados de objetos | Sus extensiones son subconjuntos de $D$ y $D^2$ respectivamente |
| Intensión / extensión | propiedad o contenido semántico | conjunto de casos a los que se aplica | La semántica presentada es extensional |
| Objeto del dominio / nombre del objeto | aquello de lo que se habla | constante individual que lo designa | La semántica sustitucional requiere al menos un nombre por objeto |
| Verdad en un modelo / verdad lógica | depende de un modelo particular | vale en todos los modelos | Continuidad con la lógica proposicional |
| Dominio finito / dominio infinito | permite chequeos exhaustivos manejables | impide una enumeración general de modelos | Explica por qué no hay tablas de verdad generales |
| Infinito numerable / infinito mayor | puede corresponder al tamaño de las constantes del lenguaje | puede excederlo | Aquí aparece el límite de la semántica sustitucional |

## Ejemplos centrales de la clase

### 1. Predicado monádico sobre el dominio $\{1,2,3\}$

1. Enunciado: dominio $D=\{1,2,3\}$, predicado $P$ con extensión $I(P)=\{2\}$, constante $a$ con $I(a)=1$.
2. Concepto que ilustra: interpretación extensional de un predicado monádico.
3. Análisis reconstruido: $P$ divide al dominio entre los objetos que satisfacen el predicado y los que no. Aquí solo el $2$ cae bajo $P$. Como $a$ nombra al $1$, la oración $Pa$ resulta falsa.
4. Error frecuente: creer que para interpretar un predicado hace falta especificar su “significado conceptual” en lugar de su extensión.

### 2. Relación binaria “es menor que”

1. Enunciado: sobre $D=\{1,2,3\}$, una relación binaria $M$ interpretada como “es menor que”.
2. Concepto que ilustra: necesidad de pares ordenados para interpretar relaciones binarias.
3. Análisis reconstruido: la extensión de $M$ está formada por todos los pares ordenados $(x,y)$ tales que $x<y$. Así, $(1,2)$ pertenece a la extensión y $(2,1)$ no. La diferencia no podría expresarse con el conjunto $\{1,2\}$, porque allí se pierde el orden.
4. Error frecuente: tratar una relación binaria como si fuera un simple conjunto de objetos, sin tener en cuenta el orden de los argumentos.

### 3. Verdad de $Mab$

1. Enunciado: $I(a)=1$, $I(b)=2$ y $M$ significa “es menor que”.
2. Concepto que ilustra: incidencia de la interpretación de las constantes en el valor de verdad de una oración atómica relacional.
3. Análisis reconstruido: $Mab$ es verdadera si y solo si $(I(a),I(b))\in I(M)$. Como $(1,2)$ pertenece a la extensión de “es menor que”, la oración es verdadera.
4. Error frecuente: suponer que el valor de verdad depende solo del predicado, y no también de qué objeto nombra cada constante.

### 4. Cuantificador universal por sustitución

1. Enunciado: $\forall x Px$ con $D=\{1,2,3\}$, $I(a)=1$, $I(b)=2$, $I(c)=3$, $I(P)=\{2\}$.
2. Concepto que ilustra: semántica sustitucional del cuantificador universal.
3. Análisis reconstruido: se revisan $Pa$, $Pb$, $Pc$. Como no todas son verdaderas, $\forall x Px$ es falsa.
4. Error frecuente: confundir “para todo” con “para algunos casos relevantes” o chequear solo una instancia.

### 5. Cuantificador existencial por sustitución

1. Enunciado: $\exists x Px$ en el mismo modelo anterior.
2. Concepto que ilustra: semántica sustitucional del cuantificador existencial.
3. Análisis reconstruido: basta con que una sustitución sea verdadera. Como $Pb$ lo es, entonces $\exists x Px$ es verdadera.
4. Error frecuente: creer que el existencial exige más de una instancia verdadera, o que depende de todas.

## Aspectos técnicos

### Definición de modelo

Un modelo clásico para un lenguaje de primer orden puede presentarse como:

$$
M=\langle D,I\rangle
$$

con las siguientes condiciones:

1. $D\neq\varnothing$
2. si $c$ es una constante individual, entonces $I(c)\in D$
3. si $P$ es una letra de predicado $n$-aria, entonces $I(P)\subseteq D^n$

### Potencias cartesianas

Si $D=\{1,2,3\}$, entonces:

$$
D^2=\{(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)\}
$$

Análogamente, $D^3$ es el conjunto de todas las ternas ordenadas de elementos de $D$.

### Verdad de oraciones atómicas

Para una letra de predicado $A$ de aridad $n$:

$$
v_{\mathcal{M}}(Ac_1\ldots c_n)=1 \iff (I(c_1),\ldots,I(c_n))\in I(A)
$$

Casos particulares:

- monádico:
  $$
  v_{\mathcal{M}}(Pa)=1 \iff I(a)\in I(P)
  $$
- binario:
  $$
  v_{\mathcal{M}}(Mab)=1 \iff (I(a),I(b))\in I(M)
  $$

### Cuantificadores por sustitución

Si el lenguaje contiene nombres para todos los objetos del dominio, entonces:

- $\forall x\,\varphi(x)$ es verdadera si toda sustitución relevante de $x$ por una constante individual da una oración verdadera.
- $\exists x\,\varphi(x)$ es verdadera si alguna sustitución relevante de $x$ por una constante individual da una oración verdadera.

### Esquema del ejemplo principal

```text
Dominio:
D = {1,2,3}

Constantes:
I(a)=1
I(b)=2
I(c)=3

Predicado monádico:
I(P)={2}

Relación binaria:
I(M)={(1,2),(1,3),(2,3)}   si M = "es menor que"
```

### Evaluación del ejemplo cuantificacional

```text
Pa = falso
Pb = verdadero
Pc = falso

∀x Px = falso
∃x Px = verdadero
```

### Restricción cardinal de la semántica sustitucional

La semántica sustitucional requiere:

- al menos un nombre por objeto del dominio.

Si el dominio tiene mayor cardinalidad que el conjunto de constantes individuales disponibles, el método no puede aplicarse de manera general.

## Alcance filosófico

La clase enfatiza varias consecuencias filosóficas y metodológicas de la semántica presentada.

En primer lugar, muestra que la lógica de predicados requiere una ontología mínima de objetos y estructuras. Hablar semánticamente ya no es solo asignar valores de verdad abstractos a letras oracionales; es fijar un dominio de entidades y determinar cómo las expresiones del lenguaje se conectan con ellas.

En segundo lugar, la clase insiste en el carácter extensional de la semántica clásica de predicados. Lo lógicamente relevante no es la propiedad entendida intensionalmente, sino la clase de objetos —o de pares, ternas, etc.— a los que el predicado se aplica. Esto implica una forma de abstracción semántica: dos predicados distintos en intensión pueden ser indistinguibles para esta semántica si tienen la misma extensión.

En tercer lugar, la exposición sugiere un límite interno del procedimiento. La semántica por sustitución es simple y pedagógicamente potente porque evalúa instancias obtenidas por sustitución, que en los ejemplos trabajados son oraciones atómicas, pero lo hace al costo de imponer un requisito fuerte sobre el lenguaje: debe haber recursos nominales suficientes para todos los objetos del dominio. Esa exigencia anticipa dificultades filosóficas y matemáticas vinculadas a la cardinalidad de los infinitos.

Finalmente, la clase deja claro que la lógica no se reduce a una técnica mecánica de cálculo. Aunque conserva objetivos familiares —verdad lógica, equivalencia, invalidez—, la ampliación expresiva del lenguaje transforma profundamente la teoría semántica y vuelve más compleja su aplicación operativa.

## Relación con la bibliografía

| Tema de la clase | Texto o sección mencionada |
|---|---|
| Introducción a teoría de conjuntos para la semántica | Gamut, Introducción a la lógica, capítulo 3, sección 3.5 |
| Definición de modelo | Gamut, Introducción a la lógica, capítulo 3, sección 3.5 |
| Definiciones 6 y 7 | Gamut, Introducción a la lógica, capítulo 3, sección 3.5 |
| Semántica sustitucional de los cuantificadores | Gamut, Introducción a la lógica, capítulo 3, sección 3.5 |
| Lógica intensional como contraste | Gamut, segundo tomo, mención general |

## Qué conviene saber después de esta clase

- [ ] Explicar por qué la lógica de predicados necesita modelos.
- [ ] Definir qué es un dominio y por qué no puede ser vacío en lógica clásica.
- [ ] Distinguir claramente entre conjunto y par ordenado.
- [ ] Interpretar un predicado monádico como subconjunto del dominio.
- [ ] Interpretar una relación binaria como subconjunto de $D^2$.
- [ ] Formular la definición general de modelo como $\langle D,I\rangle$.
- [ ] Evaluar la verdad de una oración atómica a partir de un modelo.
- [ ] Aplicar la semántica sustitucional a cuantificadores universales y existenciales en dominios finitos.
- [ ] Explicar por qué la semántica trabajada es extensional.
- [ ] Señalar el límite cardinal de la semántica por sustitución.

## Errores frecuentes

- confundir un conjunto con una secuencia ordenada;
- creer que $\{1,2\}$ y $(1,2)$ representan lo mismo;
- pensar que interpretar un predicado consiste en dar su definición conceptual y no su extensión;
- olvidar que el valor de verdad de una oración relacional depende del orden de los argumentos;
- suponer que una relación simétrica elimina la necesidad de pares ordenados;
- creer que la semántica sustitucional funciona aunque haya objetos del dominio sin nombre;
- pensar que en lógica de predicados hay un procedimiento general análogo a las tablas de verdad para todos los modelos.

## Preguntas de autoevaluación

1. ¿Por qué la lógica de predicados necesita modelos y la lógica proposicional no los necesitaba en el mismo sentido?
2. ¿Qué diferencia hay entre un conjunto y un par ordenado?
3. ¿Cómo se interpreta una constante individual en un modelo?
4. ¿Cómo se interpreta una letra de predicado monádica? ¿Y una binaria?
5. ¿Qué significa que la semántica presentada sea extensional?
6. ¿Cómo se determina el valor de verdad de una oración atómica binaria como $Mab$?
7. ¿Por qué la semántica sustitucional exige que cada objeto del dominio tenga un nombre?
8. ¿Cómo se evalúa $\forall x Px$ por sustitución en un dominio finito?
9. ¿Cuál es la diferencia entre que una fórmula sea verdadera en un modelo y que sea una verdad lógica?
10. ¿Por qué la existencia de infinitos de distinto tamaño representa un problema para la semántica sustitucional?

## Síntesis final

La clase estuvo dedicada a presentar la semántica de la lógica clásica de predicados a partir de la noción de modelo y, en particular, a introducir la interpretación por sustitución de los cuantificadores. El punto de partida fue la diferencia entre la lógica proposicional y la lógica de predicados. Mientras que la primera solo estudia cómo se combinan oraciones completas mediante conectivas, la segunda incorpora estructura suboracional: constantes individuales, predicados y cuantificadores. Esa ampliación del lenguaje exige una semántica más rica.

Para construirla, el docente repasa nociones básicas de teoría de conjuntos. La relación de pertenencia, la inclusión y la idea de que los conjuntos se identifican por sus elementos permiten introducir el concepto de dominio: el conjunto de objetos acerca de los cuales se habla. En lógica clásica, ese dominio no puede ser vacío. Luego aparece una herramienta nueva: las secuencias ordenadas. La diferencia entre conjuntos y pares ordenados es central, porque los predicados monádicos pueden interpretarse como subconjuntos del dominio, pero las relaciones binarias requieren subconjuntos del conjunto de pares ordenados del dominio, $D^2$, y las ternarias subconjuntos de $D^3$.

Con estos recursos se formula la definición de modelo como un par compuesto por un dominio y una función de interpretación. La función asigna objetos del dominio a las constantes individuales y extensiones a las letras de predicado: subconjuntos de $D$ para predicados monádicos, de $D^2$ para binarios, etc. A partir de ahí se explica la verdad de las oraciones atómicas: una oración es verdadera cuando la secuencia ordenada determinada por las denotaciones de sus constantes pertenece a la extensión del predicado correspondiente.

El último núcleo de la clase aborda los cuantificadores. Como las funciones proposicionales no son todavía verdaderas ni falsas, hace falta un procedimiento adicional. La semántica sustitucional resuelve esto imponiendo una condición: cada objeto del dominio debe tener al menos un nombre en el lenguaje. Bajo ese supuesto, una universal se evalúa verificando todas las sustituciones posibles y una existencial verificando si alguna lo es. La ventaja es la simplicidad; el límite, anticipado al final, aparece cuando el dominio tiene una cardinalidad mayor que la del conjunto de nombres disponibles.

## Glosario

| Término | Definición breve |
|---|---|
| Dominio | Conjunto de objetos acerca de los cuales se habla en un modelo. |
| Modelo | Estructura formada por un dominio y una función de interpretación. |
| Función de interpretación | Asignación que da referencia a constantes individuales y extensiones a predicados. |
| Constante individual | Símbolo singular del lenguaje que nombra un objeto del dominio. |
| Predicado monádico | Predicado de un lugar; se interpreta como subconjunto del dominio. |
| Relación binaria | Predicado de dos lugares; se interpreta como subconjunto de $D^2$. |
| Relación ternaria | Predicado de tres lugares; se interpreta como subconjunto de $D^3$. |
| Par ordenado | Secuencia de dos objetos en la que importa el orden. |
| Extensión | Conjunto de objetos o secuencias de objetos a los que se aplica un predicado. |
| Intensión | Propiedad o contenido semántico asociado a un predicado. |
| Semántica extensional | Semántica que interpreta predicados por sus extensiones. |
| Semántica sustitucional | Método para evaluar cuantificadores sustituyendo variables por constantes individuales. |
| Cuantificador universal | Expresión del tipo $\forall x$, verdadera cuando la fórmula vale para todos los objetos pertinentes. |
| Cuantificador existencial | Expresión del tipo $\exists x$, verdadera cuando la fórmula vale para al menos un objeto pertinente. |
| Cardinalidad | Tamaño de un conjunto, también en el caso de conjuntos infinitos. |
| Verdad lógica | Verdad en todos los modelos. |
