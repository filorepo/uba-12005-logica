# Lógica: conceptos y procedimientos desde el principio

Para preparar el parcial reprogramado al **miércoles 18 de noviembre de 2026**, empezá por [Práctica para el parcial](preparacion_parcial.md), seguí con [los dos simulacros](simulacros_practica.md) y consultá [las soluciones](soluciones_simulacros.md) al terminar. El [índice actualizado](README.md) reúne la propuesta de estudio, el PDF breve y el banco completo. Este documento conserva las explicaciones desde el principio para consultar los conceptos que necesites reforzar.

## 1. Qué estudia la lógica y qué cambia en este parcial

Un **argumento** presenta afirmaciones de partida, llamadas **premisas**, y una afirmación que se quiere obtener de ellas, llamada **conclusión**. Por ejemplo:

> Todos los perros son mamíferos. Luna es un perro. Por lo tanto, Luna es un mamífero.

La pregunta lógica es: **si las premisas fueran verdaderas, ¿podría ser falsa la conclusión?** En este ejemplo, no. Ser perro ya obliga a ser mamífero, y sabemos que Luna es perro. Decimos entonces que el argumento es **válido**. No hace falta investigar quién es Luna: interesa la relación entre lo que afirman las premisas y lo que afirma la conclusión.

En lógica proposicional se representan oraciones completas mediante letras. Pero si ponemos una letra distinta para cada oración de este ejemplo, se pierde la conexión entre “perro”, “mamífero” y “Luna”. La **lógica de predicados** permite mostrar esa estructura interna: de qué individuos hablamos, qué propiedades tienen, cómo se relacionan y si afirmamos algo de todos o de algunos.

Vamos a usar el mismo ejemplo para distinguir las tres tareas principales:

| Tarea | Pregunta que responde | Qué se escribe |
| --- | --- | --- |
| Formalizar | ¿Cómo represento con símbolos lo que dice la oración? | Un diccionario y una fórmula |
| Demostrar | ¿Cómo obtengo la conclusión a partir de las premisas? | Una secuencia de pasos justificados por reglas |
| Trabajar con modelos | ¿En esta situación se cumple lo que dice la fórmula? | Un dominio, una interpretación y una evaluación justificada |

**Formalizar no es probar que algo sea verdadero.** Podemos formalizar “todos los perros vuelan” aunque sea falsa en la realidad. **Demostrar tampoco es elegir un ejemplo donde la conclusión salga verdadera:** debe seguirse de las premisas. Un modelo, por su parte, describe una situación concreta con la que podemos comprobar fórmulas o buscar un caso que refute un argumento.

## 2. Cómo leer el lenguaje de predicados

### Individuos, nombres y propiedades

Empecemos con “Luna es un perro”. Elegimos una letra para nombrar a Luna y otra para representar la propiedad de ser perro. Este acuerdo se llama **diccionario**:

| Expresión | Significado |
| --- | --- |
| l | Luna: un individuo determinado |
| Px | x es un perro |
| Mx | x es un mamífero |

La letra minúscula **l** es una **constante**: funciona como un nombre. La **x** es una **variable**: deja un lugar abierto que distintos individuos pueden ocupar. **P** es un **predicado**: expresa la propiedad. Juntar el predicado con el nombre permite afirmar algo de ese individuo:

$$
Pl
$$

Se lee “Luna es un perro”. No es una multiplicación entre P y l. Del mismo modo, **Ml** dice “Luna es un mamífero”. En cambio, **Px** dice “x es un perro”: para determinar su verdad todavía necesitamos saber de quién estamos hablando o cómo se cuantifica esa x.

Un **término** designa un objeto: en estos primeros ejemplos, una constante o una variable. Una **fórmula atómica** afirma una propiedad o relación aplicando un predicado a sus términos. Así, l y x son términos; Pl y Px son fórmulas. Una x sola no afirma nada y, por eso, no es una fórmula.

### Relaciones: por qué importa el orden

Un predicado también puede relacionar individuos. Definamos **Rxy: x persigue a y**, con **g: Garfield**. Entonces:

$$
Rlg
$$

Dice “Luna persigue a Garfield”. La fórmula Rgl dice lo contrario: “Garfield persigue a Luna”. La primera letra después de R ocupa el primer lugar del diccionario; la segunda ocupa el segundo. **No se pueden intercambiar por comodidad.** Rll diría que Luna se persigue a sí misma.

La **aridad** es la cantidad de lugares de un predicado. P es unario: necesita un objeto. R es binario: necesita dos. Si Txyz significa “x presta y a z”, T es ternario y necesita tres. La aridad sirve para reconocer expresiones incompletas: si R es binario, Ra no alcanza para formar una fórmula.

### Conectivas: cómo combinar afirmaciones

Las **conectivas** unen o modifican fórmulas. En esta tabla, A y B representan fórmulas completas: podrían ser Pl, Rlg o expresiones más largas.

| Expresión | Se lee | Cuándo es verdadera |
| --- | --- | --- |
| ¬A | No A | Cuando A es falsa |
| A ∧ B | A y B | Cuando ambas son verdaderas |
| A ∨ B | A o B | Cuando al menos una es verdadera; también si lo son ambas |
| A → B | Si A, entonces B | Salvo cuando A es verdadera y B es falsa |
| A ↔ B | A si y sólo si B | Cuando las dos tienen el mismo valor de verdad |

En A → B, A es el **antecedente** y B el **consecuente**. Pensalo como una condición: cuando se cumple A, tiene que cumplirse B. El único incumplimiento es que A se cumpla pero B no. Si A es falsa, ese condicional no exige que B se cumpla. Esta última situación será importante al evaluar modelos.

**Ejemplo:** “Luna es perro y Garfield no es perro” se escribe Pl ∧ ¬Pg. Para que la conjunción sea verdadera, Pl debe ser verdadera y Pg falsa. Si una de esas dos exigencias falla, toda la conjunción es falsa.

Los **paréntesis** indican qué partes se agrupan. ¬(Pl ∧ Pg) niega que ambos sean perros; ¬Pl ∧ Pg afirma que Luna no es perro y Garfield sí. La posición de la negación cambia la afirmación.

### Dominio y cuantificadores: pasar de un individuo a todos o a alguno

El **dominio** es el conjunto de individuos de los que hablamos. Si el dominio son animales, “todos” significa todos los animales de ese dominio. Si incluye animales, personas y ciudades, necesitaremos indicar a qué grupo se aplica cada afirmación. En los modelos de esta guía el dominio siempre tiene al menos un objeto.

El **cuantificador universal** se escribe ∀ y se lee “para todo”. El **cuantificador existencial** se escribe ∃ y se lee “existe al menos uno”. La variable que los acompaña indica qué lugar recorre los objetos del dominio:

$$
\forall x\,Px
$$

Se lee “para todo individuo x, x es perro”: **todos los objetos del dominio son perros**. Para que sea verdadera, ninguno puede quedar afuera de P.

$$
\exists x\,Px
$$

Se lee “existe al menos un individuo x que es perro”. Basta encontrar uno. Ese individuo se llama **testigo** de la existencia. No significa que haya exactamente uno: podría haber varios.

Si el dominio fuera {Luna, Garfield}, la primera fórmula exigiría que Luna y Garfield fueran perros. La segunda sólo exigiría que al menos uno lo fuera. El cuantificador no nombra un objeto nuevo: recorre los que pertenecen al dominio.

### Leer una fórmula por partes

“Todos los perros son mamíferos” no dice que todos los objetos sean perros. Dice que **cualquier objeto que sea perro tiene que ser mamífero**:

$$
\forall x\,(Px \to Mx)
$$

1. **∀x:** considerá cualquier individuo del dominio.
2. **Px → Mx:** si ese individuo es perro, exigí que sea mamífero.
3. Si el individuo no es perro, esta oración no le exige nada. Por eso se usa → para restringir la afirmación a los perros.

“Hay un perro mamífero” pide algo diferente: un mismo individuo debe tener las dos propiedades.

$$
\exists x\,(Px \land Mx)
$$

Aquí se usa ∧ porque el objeto que elijamos tiene que ser perro **y** mamífero. Si usáramos ∃x(Px → Mx), podría servir un objeto que ni siquiera fuera perro: su antecedente falso volvería verdadero el condicional. Esa fórmula no aseguraría la existencia de un perro.

**Comprobación:** si en un dominio no hay perros, “todos los perros son mamíferos” resulta verdadera: no hay ningún perro que incumpla la condición. “Hay un perro mamífero” resulta falsa: no hay un objeto que reúna ambas propiedades. Esta diferencia explica por qué universal y existencial necesitan procedimientos distintos.

### Alcance, variables libres y oraciones

El **alcance** de un cuantificador es la fórmula sobre la que actúa. En ∀x(Px → Mx), su alcance es todo lo que está entre paréntesis. Las apariciones de x dentro de ese alcance están **ligadas** por ∀x.

Una aparición de variable está **libre** cuando ningún cuantificador sobre esa misma variable la liga. En Px, x está libre. En ∀xPx no queda libre. En ∀yPx, x sigue libre: cuantificar y no alcanza para ligar x.

Una fórmula sin variables libres se llama **cerrada** u **oración**. Puede evaluarse en un modelo sin elegir además un valor para una variable libre. Una fórmula abierta, como Px, necesita una **asignación**: indicar qué objeto representa x en esa evaluación. Las constantes, como l, no son variables libres; su referencia la fija la interpretación del modelo.

### Qué cambia cuando hay dos cuantificadores

Con Rxy: “x admira a y” y dominio personas, compará:

$$
\forall x\,\exists y\,Rxy
$$

“Cada persona admira a alguien”. Primero considerás una persona x; para ella buscás alguien y. Al cambiar de x, puede cambiar y.

$$
\exists y\,\forall x\,Rxy
$$

“Hay alguien a quien todos admiran”. Primero elegís una persona y; esa misma persona debe servir para todos los x. Por eso **cambiar el orden de ∀ y ∃ puede cambiar el significado**.

Si Ana sólo admira a Ana y Bruno sólo admira a Bruno, cada uno admira a alguien, pero no hay una persona admirada por ambos. La primera fórmula es verdadera y la segunda falsa en esa situación.

### Dónde encajan las funciones

Una **función** toma objetos y devuelve un objeto. Por ejemplo, si f(x) significa “la madre de x”, f(l) designa a la madre de Luna. Eso sigue siendo un término: todavía no afirma una propiedad. P(f(l)) sí es una fórmula: afirma que la madre de Luna es perro. En la notación abreviada del curso también puede escribirse Pf(l).

| Expresión | Qué es | Qué hace |
| --- | --- | --- |
| l | Término: constante | Nombra a Luna |
| x | Término: variable | Deja un lugar para un individuo |
| f(l) | Término con función | Designa un individuo a partir de otro |
| Pl | Fórmula | Afirma una propiedad de Luna |
| Rlg | Fórmula | Afirma una relación entre dos individuos |

La diferencia para resolver ejercicios es ésta: un término puede ocupar un lugar de un predicado; una fórmula puede combinarse con conectivas y cuantificadores. No escribas f(l) ∧ f(g) como si dos nombres fueran dos afirmaciones.

## 3. Formalización: pasar del castellano a una fórmula

### De la oración a la fórmula: un ejemplo completo

**Enunciado:** “Algunos libros famosos son aburridos”. Formalizar significa conservar esta afirmación y hacer visible su estructura con símbolos.

1. **Decidí de qué objetos hablás.** Elegí como dominio las cosas. Dentro de ese dominio habrá libros y cosas que no sean libros.
2. **Escribí el diccionario.** Lx significa “x es un libro”; Fx, “x es famoso”; Ax, “x es aburrido”. Cada predicado expresa una propiedad de un individuo.
3. **Identificá qué asegura la oración.** “Algunos” afirma que existe por lo menos un objeto con las características pedidas. Por eso empezás con ∃x.
4. **Reuní lo que debe cumplir ese mismo objeto.** Tiene que ser libro, famoso y aburrido. Ninguna condición es alternativa: usás ∧ para exigir las tres.
5. **Escribí el resultado y volvé a leerlo en castellano.** “Existe un x que es libro, es famoso y es aburrido”. Esa lectura recupera la oración de partida.

$$
\exists x\,((Lx \land Fx) \land Ax)
$$

> **Un error que cambia el significado.** Si escribieras tres existenciales separados, podrías tener un libro, otra cosa famosa y otra aburrida. La oración pide un mismo objeto con las tres propiedades. Por eso la misma x aparece en Lx, Fx y Ax.

En otros ejercicios, hacé las mismas preguntas: ¿de qué objetos se habla?, ¿qué se afirma de ellos?, ¿se habla de todos, de alguno o se niega algo? Después elegí símbolos. “Formalizar” no consiste en cambiar cada palabra por un signo en el mismo orden.

### Cómo formalizar las expresiones más frecuentes

| Castellano | Fórmula | Por qué |
| --- | --- | --- |
| Todo P es Q | ∀x(Px → Qx) | Sólo exige Q a los P |
| Algún P es Q | ∃x(Px ∧ Qx) | El testigo debe cumplir ambas |
| Ningún P es Q | ¬∃x(Px ∧ Qx) | Prohíbe un objeto con ambas propiedades |
| Algún P no es Q | ∃x(Px ∧ ¬Qx) | Un testigo con una propiedad y sin la otra |
| No todo P es Q | ¬∀x(Px → Qx) | Equivale a ∃x(Px ∧ ¬Qx) |
| Sólo los P son Q | ∀x(Qx → Px) | Ser P es necesario para ser Q |
| P sólo si Q | P → Q | Q es condición necesaria |
| P si Q | Q → P | Q es condición suficiente |
| P si y sólo si Q | P ↔ Q | Las dos direcciones |

No uses ∀x(Px ∧ Qx) para “todo P es Q”: eso dice que **todo el dominio** es P y Q. No uses ∃x(Px → Qx) para “algún P es Q”: podría ser verdadera gracias a un objeto que ni siquiera es P.

**Ejemplo que detecta el segundo error.** Dominio {Ana}, P = “perro”, Q = “ladra”; Ana no es perro y no ladra. Pa → Qa es verdadero porque Pa es falso. Por eso ∃x(Px → Qx) es verdadera, pero no existe ningún perro que ladre.

### Cómo elegir el orden de los cuantificadores

**Cada perro obedece a algún niño.** Primero tomás un perro cualquiera x; después elegís un niño y para ese perro. La existencia queda dentro del universal:

**∀x(Px → ∃y(Ny ∧ Oxy))**

**Hay un niño al que todos los perros obedecen.** Primero elegís un niño fijo y; después comprobás que todos los perros le obedezcan. La existencia queda afuera:

**∃y(Ny ∧ ∀x(Px → Oxy))**

La diferencia es quién puede variar. En la primera oración, un perro podría obedecer sólo a Ana y otro sólo a Bruno. Eso satisface la primera fórmula, pero no la segunda. El mismo criterio permite decidir el orden de cuantificadores en oraciones sobre visitas, amistad o invitaciones.

Las resoluciones completas están en [Formalización: ejercicios resueltos](formalizaciones_resueltas.md): cada enunciado incluye su dominio, diccionario, pasos y fórmula final.

### Cómo formalizar un argumento

Un argumento no es sólo una fórmula: separá premisas y conclusión. Por ejemplo: “Todos los niños son traviesos. Por tanto, si Guillermo es niño, entonces, si todos los traviesos son adorables, Guillermo es adorable”. Usá dominio personas, g: Guillermo, Nx: niño, Tx: travieso, Ax: adorable. La premisa es **∀x(Nx → Tx)**. La conclusión es **Ng → (∀x(Tx → Ax) → Ag)**. “Todos los traviesos son adorables” aparece dentro de la conclusión condicional, no como segunda premisa permanente.

Si piden expresar el diccionario mediante una interpretación, escribí qué asigna I a cada símbolo. Para el argumento de Guillermo:

$$
\begin{aligned}
I(g)&=\text{Guillermo} \\
I(N)&=\lbrace \text{personas que son niños}\rbrace  \\
I(T)&=\lbrace \text{personas traviesas}\rbrace  \\
I(A)&=\lbrace \text{personas adorables}\rbrace 
\end{aligned}
$$

El dominio es el conjunto de personas. Un nombre recibe un objeto; un predicado de propiedad recibe un conjunto de objetos. Si hubiera una relación binaria, recibiría un conjunto de pares ordenados. Después escribí las fórmulas del argumento: dar la interpretación no reemplaza formalizar las premisas y la conclusión.

Los cinco argumentos se presentan con su enunciado, diccionario y demostración en [Argumentos en castellano](demostraciones.md#argumentos-castellano).

## 4. Sintaxis: fórmulas, árboles, alcance y sustitución

### Qué se analiza cuando se pide sintaxis

La sintaxis estudia **cómo está construida una expresión**, antes de preguntar si es verdadera. El ejercicio puede pedirte reconocer una fórmula, dibujar su árbol, encontrar el signo principal o distinguir variables libres y ligadas. Son maneras de hacer visible la estructura que usaste al formalizar.

El **signo principal** es el que organiza toda la fórmula. En ¬(Pa ∧ Qa), primero se forma la conjunción y después se niega: el signo principal es ¬. En ¬Pa ∧ Qa, primero se niega Pa y después se une con Qa: el signo principal es ∧. El árbol muestra esas mismas operaciones en orden inverso: parte de la fórmula completa y abre sus componentes.

> **Cómo empezar.** Buscá primero qué operación afecta a toda la expresión. Separá sus componentes y repetí la pregunta en cada uno. Cuando llegás a una fórmula atómica, ya no hay otra conectiva o cuantificador que desarmar.

Para reconocer fórmulas, preguntá **qué constructor las produjo**. Para decidir si son cerradas, revisá **cada aparición** de variable. Para sustituir \[c/x\], cambiá **todas y sólo las x libres**, sin tocar las x ligadas ni el símbolo junto al cuantificador.

### Árbol completo de un ejemplo oficial

Analizá **Mx ∧ ∃xBx**. El último constructor usado fue ∧: es el signo principal. Sus dos partes son Mx y ∃xBx. El cuantificador sólo alcanza Bx.

```text
Mx ∧ ∃xBx                 principal: ∧
├── Mx                   atómica; esta x está libre
└── ∃xBx                 cuantificador ∃x
    └── Bx               atómica; esta x está ligada
```

La fórmula es abierta porque queda una aparición libre de x. Hay dos letras de predicado distintas, M y B. Tener un ∃x en alguna parte no cierra automáticamente toda la fórmula. Si te piden árbol **constructivo**, también podés leerlo de abajo hacia arriba: construís los átomos, cuantificás Bx y finalmente los unís con ∧.

**Variante: ∃x(Mx ∧ Bx).** Ahora el signo principal es ∃x y su alcance es Mx ∧ Bx. Las dos apariciones de x quedan ligadas: oración cerrada. Los paréntesis cambiaron la estructura.

**Ejemplo con varios alcances:** ¬∃x(Fx ∧ ((Gx ∨ Fy) ∧ Fz)) → ∀x∀zFb. El signo principal es →. A la izquierda, ∃x alcanza Fx ∧ ((Gx ∨ Fy) ∧ Fz); liga las x, pero no y ni z. A la derecha ∀x alcanza ∀zFb y ∀z alcanza Fb; ambos son vacuos porque b es constante. Las variables libres de la fórmula completa son y y z. Los cuantificadores de la derecha no pueden ligar apariciones de la izquierda.

### Bien formada no significa verdadera ni cerrada

**x ∧ Aa** no es fórmula: x es término, no fórmula. **∃x(Ab ∧ Cb)** sí es fórmula y es cerrada: no contiene variables libres, aunque ∃x sea vacuo. **∀yPx** está bien formada pero es abierta: y no liga x. En **∀x∃xPx**, el x de Px queda ligado por el ∃x interior; el ∀x exterior es vacuo.

**Aridad del predicado.** En los ejercicios de esta materia se aceptan Aa y Aaa como abreviaturas de **dos predicados distintos**, uno unario y otro binario. Por eso Aa ∧ Aaa no se rechaza en su clave. En un lenguaje con una única A de aridad fijada, no podrías cambiarle la aridad. Declarar esta convención evita “corregir” una expresión que la cátedra acepta.

**Contar apariciones no es contar símbolos distintos.** En Px ∧ Px hay dos apariciones de predicado y una sola letra predicativa distinta. El conteo de símbolos distintos distingue también las aridades; el conteo de apariciones incluye cada repetición. Indicá qué estás contando.

### Sustitución

En **\[c/x\](¬∃x(Fx ∧ Gx) → Gx)**, marcá primero el alcance del existencial. Las x de Fx y Gx dentro del existencial están ligadas y quedan igual. La x de la derecha está libre. Resultado: **¬∃x(Fx ∧ Gx) → Gc**.

En **\[c/x\]((Fx ∧ Gx) → Gx)**, las tres x están libres. Resultado: **(Fc ∧ Gc) → Gc**. Cambiar sólo la última es incorrecto. En **\[c/x\]∀xAx**, no hay nada que cambiar: el resultado sigue siendo ∀xAx, no ∀xAc.

**Captura de variables.** Reemplazar x por una constante c no puede hacer que ∀y capture c. Si reemplazás x por la variable y en ∀yRxy, escribir ∀yRyy captura la nueva y. Primero renombrá la variable ligada: ∀zRxz. Después sustituí: **∀zRyz**. Si el ejercicio pregunta si el término es libre para x en la fórmula original, respondé que y no lo es allí; el renombramiento muestra cómo evitar la captura, no altera retrospectivamente esa respuesta.

### Subfórmulas y verdadero/falso

Una subfórmula es un nodo que es fórmula en el árbol. En **∀x∃yRxx** hay tres: Rxx, ∃yRxx y ∀x∃yRxx. Rx no es subfórmula: R es binario y le faltaría un argumento. Una fórmula ∀xA tiene al menos dos subfórmulas distintas, A y ∀xA, pero puede tener **cero subfórmulas cerradas**: ∀xRxy conserva y libre en ambas.

Para refutar “toda fórmula es una oración”, usá Px. Para refutar “estar bajo el alcance basta para estar ligado”, usá ∀yPx. Para mostrar que x puede aparecer libre y ligada en una misma fórmula, usá Mx ∧ ∃xBx. No respondas sólo “falso”: la fórmula y una oración explicativa dan la justificación.

<span id="deduccion-natural"></span>

## 5. Deducción natural: construir una prueba

### Qué es demostrar y qué significa cada línea

Una demostración explica por qué la conclusión se sigue de las premisas. Las **reglas de deducción natural** permiten pasar de fórmulas que ya tenés a otras fórmulas. Cada paso tiene que indicar qué regla lo autoriza y qué líneas usa. No alcanza con que la conclusión parezca razonable.

Retomemos el argumento de Luna. Con Pl: “Luna es perro” y Ml: “Luna es mamífero”, queremos demostrar:

$$
\forall x\,(Px\to Mx),\quad Pl\quad\vdash\quad Ml
$$

El signo ⊢ se lee “se puede demostrar”. A su izquierda están las premisas; a su derecha está la conclusión. No es una conectiva dentro de una oración: anuncia la tarea de construir una prueba.

1. La primera premisa habla de todos los individuos. Entonces también habla de Luna: si Luna es perro, es mamífero. Este paso se llama **eliminación del universal**, abreviado E∀.
2. La segunda premisa ya nos dice que Luna es perro. Tenemos, entonces, “si Pl, Ml” y “Pl”. De esas dos fórmulas obtenemos Ml por **eliminación del condicional**, E→.
3. Escribimos esos pasos como una tabla. Los números después de cada regla indican las líneas que la justifican.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Mx) | premisa | — |
| 2 | Pl | premisa | — |
| 3 | Pl → Ml | E∀ 1 | — |
| 4 | Ml | E→ 3,2 | — |

La línea 3 dice algo de Luna porque reemplazamos **todas** las x libres de Px → Mx por l. La línea 4 usa la fórmula condicional completa y su antecedente. “Abiertos” aparece vacío porque todavía no necesitamos suponer nada adicional.

### Qué significa introducir o eliminar un signo

**Introducción** significa obtener una fórmula que tiene ese signo como principal. Por ejemplo, de Pl obtenés ∃xPx: si Luna es perro, existe un perro. **Eliminación** significa aprovechar una fórmula que tiene ese signo. De ∀xPx obtenés Pl: si todos son perros, Luna también. No se trata de borrar o agregar signos porque sí; cada regla expresa una forma válida de razonar.

Para elegir la siguiente regla, mirá dos cosas: **qué información te dan las premisas** y **qué forma tiene la conclusión que necesitás**. Si necesitás una existencia, buscá un individuo que cumpla lo pedido. Si tenés una universal, podés aplicarla al individuo con el que estás trabajando.

### Para qué sirve un supuesto temporal

A veces querés demostrar “si A, entonces B” sin tener A como premisa. Podés **suponer A por un momento** y mostrar que, bajo esa suposición, se obtiene B. Después cerrás ese razonamiento y afirmás A → B. No afirmaste A como verdad definitiva: mostraste qué se sigue de ella.

Ese cierre se llama **descargar el supuesto**. Lo que quede demostrado afuera debe estar justificado sin mantener esa suposición. En las tablas, la columna “Abiertos” muestra qué supuestos siguen vigentes. Si una fila dice “3, 5”, el resultado de esa fila todavía depende de los supuestos abiertos en las líneas 3 y 5.

> **Por qué importa cerrar el supuesto.** Si suponés “Luna vuela”, podés repetir “Luna vuela” dentro de ese razonamiento. Eso no demuestra que Luna vuele. Lo que podrías concluir al cerrar es “si Luna vuela, Luna vuela”. Una línea de un bloque cerrado no queda disponible afuera por sí sola.

### Reglas proposicionales indispensables

En esta tabla, **A, B y C representan fórmulas completas**, no nombres de individuos. El signo **⊥** representa una contradicción: por ejemplo, obtener Pl y ¬Pl a la vez. La letra **I** abrevia “introducción” y **E**, “eliminación”. Los números que acompañan una regla en las pruebas indican las líneas que estás usando.


| Regla | Datos o bloque | Resultado |
| --- | --- | --- |
| E∧ | A ∧ B | A, o B |
| I∧ | A; B | A ∧ B |
| E→ | A → B; A | B |
| I→ | Suponer A; obtener B | A → B, descargando A |
| I∨ | A | A ∨ B, o B ∨ A |
| E∨ | A ∨ B; A → C; B → C | C |
| E¬ | A; ¬A | ⊥ |
| I¬ | Suponer A; obtener ⊥ | ¬A, descargando A |
| EFSQ | ⊥ | C, cualquier fórmula |
| DN | ¬¬A | A, en el sistema clásico |
| Rep | A accesible | A |

Para E∨, construí los dos condicionales en bloques separados: ambos casos deben dar **la misma C**. De A ∨ B no se puede elegir A porque conviene. DN elimina dos negaciones, no una. De A → B y B no sale A. Si una consigna restringe reglas, respetá esa restricción: esta tabla describe el sistema clásico usado en las soluciones de LPO.

### Un individuo arbitrario no es lo mismo que un testigo

Un **individuo arbitrario** representa cualquiera del dominio. Si demostrás una propiedad sin usar ninguna característica particular de él, podés concluir que la propiedad vale para todos. Ésta es la idea de I∀.

Un **testigo** es un individuo cuya existencia está asegurada y que cumple una propiedad determinada. Si sabés que hay un perro, podés razonar temporalmente sobre “ese perro”, llamándolo c. Pero no podés concluir que todo el mundo sea perro: elegiste c precisamente porque tenía esa propiedad. Ésta es la diferencia que hay que controlar al usar E∃.

“Nombre nuevo” significa un nombre que no venía identificando a un individuo en las premisas ni en las suposiciones externas. Sirve para no confundir “alguien que existe” con Luna, Ana u otra persona conocida. No afirma que sea un objeto distinto de todos ellos: sólo evita asumir una identidad que no se dio.

### Las cuatro reglas de cuantificadores

A la fórmula que queda al reemplazar una variable por un término la llamamos **instancia**. La **matriz del cuantificador** es la fórmula sobre la que éste actúa: en ∀x(Px → Mx), la matriz es Px → Mx. Esta palabra no se refiere aquí a una tabla de relación.

**E∀: de todos a un caso.** De ∀x(Px → Qx), obtenés Pc → Qc. Debés reemplazar todas las apariciones libres de x de la matriz por el mismo término. Podés usar una constante ya presente; aquí no hace falta frescura.

**I∃: de un caso a que hay alguno.** De Pc ∧ Qc, obtenés ∃x(Px ∧ Qx). Para controlar el paso, sustituí c por x en sentido inverso: la instancia tiene que recuperar exactamente la línea anterior. No se puede pasar de Pc ∧ Qd a ∃x(Px ∧ Qx) sin información que identifique c y d.

**I∀: de un caso arbitrario a todos.** De Pc obtenido sin usar ninguna premisa o supuesto abierto que particularice c, obtenés ∀xPx. Una elección segura es tomar un nombre nuevo que no aparezca en las premisas, y descargar los supuestos que lo mencionan antes de generalizar. No se puede generalizar Pc si Pc sigue siendo un supuesto: justamente estás suponiendo que ese objeto tiene una propiedad especial.

**E∃: trabajar con un testigo sin dejar escapar su nombre.** De ∃xPx abrís temporalmente Pc con c nueva; derivás una conclusión C que no menciona c; cerrás Pc → C mediante I→; con ese condicional y la existencia inferís C por E∃. c tampoco debe aparecer en las hipótesis externas de las que depende ese condicional ni en la premisa existencial. Esta es la presentación explícita usada por el solucionario de la materia. Escribí el condicional antes de aplicar E∃.

**Testigos distintos no significa objetos distintos.** Abrir dos existenciales con c y d impide asumir que son el mismo testigo. No afirma c ≠ d: tampoco sabemos que sean distintos. El punto es no añadir una identificación injustificada.

### Una existencia: razonar sobre alguien sin saber quién es

**Enunciado:** todos los perros son mamíferos y existe algún perro. Demostrar que existe algún mamífero.

A diferencia del ejemplo de Luna, ahora ninguna premisa da el nombre del perro. Vamos a llamarlo c **sólo mientras razonamos sobre él**. Si es perro, la universal permite obtener que es mamífero. Entonces existe un mamífero. Esta última afirmación ya no depende del nombre c, y por eso puede quedar como conclusión definitiva.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Mx) | premisa | — |
| 2 | ∃xPx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc → Mc | E∀ 1 | 3 |
| 5 | Mc | E→ 4,3 | 3 |
| 6 | ∃xMx | I∃ 5 | 3 |
| 7 | Pc → ∃xMx | I→ 3-6 | — |
| 8 | ∃xMx | E∃ 2,7 | — |

1. **Línea 3:** c es un nombre nuevo. No afirmamos que Luna sea el perro de la premisa: razonamos temporalmente con un individuo que cumple P.
2. **Líneas 4–5:** aplicamos la afirmación universal a ese mismo individuo y obtenemos M de él.
3. **Línea 6:** un caso con M alcanza para introducir ∃. Todavía estamos dentro del supuesto de la línea 3.
4. **Líneas 7–8:** cerramos el supuesto como condicional. Junto con la existencia de un P, ese condicional permite obtener la existencia de un M por E∃. La conclusión final no contiene c.

> **Por qué no terminar en la línea 5.** Mc todavía depende de haber supuesto Pc, y c era sólo un nombre auxiliar. La conclusión que podemos mantener es que **existe algún mamífero**, no que una persona ya nombrada sea mamífera ni que todos lo sean.

### Una universal: razonar sobre un individuo cualquiera

**Enunciado:** si todos los individuos tienen P y Q, demostrar que todos tienen P.

La premisa no habla de una persona privilegiada: atribuye ambas propiedades a todos. Elegimos a arbitraria. Obtenemos P de a sin usar ninguna suposición especial sobre ella, por lo que podemos generalizar.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px ∧ Qx) | premisa | — |
| 2 | Pa ∧ Qa | E∀ 1 | — |
| 3 | Pa | E∧ 2 | — |
| 4 | ∀xPx | I∀ 3 | — |

La diferencia con el testigo del ejemplo anterior es decisiva. Allí elegíamos c bajo el supuesto Pc; aquí a no aparece en la premisa ni depende de un supuesto abierto que la particularice. El razonamiento de las líneas 2–3 serviría para cualquier individuo. Eso justifica I∀.

### Cómo negar y cómo resolver casos

**Para ¬A:** suponé A y buscá una fórmula B junto con ¬B. Cerrá el supuesto con I¬. Por ejemplo, para negar ∀x(Px → Qx), suponelo. El existencial de la premisa proporciona un testigo c con ¬(Pc → Qc). La universal supuesta proporciona Pc → Qc. De ambas obtenés ⊥, cerrás el testigo mediante E∃ y recién cerrás la negación del universal. El banco muestra las ocho líneas; el orden de cierres importa.

**Para una disyunción útil:** suponé que ya obtuviste Qc ∨ Rc y ¬Qc. Abrís el caso Qc: contradicción, y EFSQ da Rc. Cerrás Qc → Rc. Abrís el caso Rc: repetís Rc y cerrás Rc → Rc. E∨ da Rc; I∃ da ∃xRx. Finalmente eliminás el testigo inicial. No escribas “elimino Qc” sin regla: esas líneas justifican el descarte.

**Para ⊣⊢:** hacen falta dos pruebas independientes. Para ∀xPx ⊣⊢ ¬∃x¬Px, una prueba supone que hay un contraejemplo y lo contradice; la otra obtiene Pc por contradicción clásica para c arbitraria y luego generaliza. No vale aplicar las dualidades como una equivalencia memorizada si precisamente se pide demostrarlas.

## 6. Semántica: evaluar una fórmula en un modelo

### Un modelo es una situación descrita con precisión

Hasta ahora tradujimos oraciones y dedujimos conclusiones. En un ejercicio de modelos, la pregunta cambia: **dados estos objetos, estas propiedades y estas relaciones, ¿la fórmula es verdadera o falsa?** No respondemos según la realidad ni según lo que suele significar una letra. Usamos exclusivamente los datos del modelo.

Un modelo se escribe:

$$
\mathcal{M}=\langle D,I\rangle
$$

**D** es el dominio: los objetos disponibles. **I** es la interpretación: indica a qué objeto refiere cada constante y qué objetos o pares cumplen cada predicado. Los signos ⟨ ⟩ agrupan los dos componentes; no son una operación que haya que calcular.

Considerá esta situación: el dominio contiene a Luna, Garfield y Toby; Luna y Toby son perros; los tres son mamíferos; Luna persigue a Garfield y Toby persigue a Garfield. La descripción formal queda así:

$$
\begin{aligned}
D &= \lbrace \text{Luna},\text{Garfield},\text{Toby}\rbrace \\
I(l)&=\text{Luna}\\
I(g)&=\text{Garfield}\\
I(t)&=\text{Toby}\\
I(P)&=\lbrace \text{Luna},\text{Toby}\rbrace \\
I(M)&=\lbrace \text{Luna},\text{Garfield},\text{Toby}\rbrace \\
I(R)&=\lbrace \langle\text{Luna},\text{Garfield}\rangle,\\
&\qquad \langle\text{Toby},\text{Garfield}\rangle\rbrace 
\end{aligned}
$$

I(l) es **un objeto**: el que nombra l. I(P) es **un conjunto de objetos**: los que cumplen P. I(R) es **un conjunto de pares ordenados**: las relaciones que se cumplen. A esos conjuntos se los llama **extensiones** de los predicados. No hace falta que I(P) contenga a todos los objetos del dominio.

### Qué significan llaves, pertenencia y pares ordenados

Las llaves { } enumeran los elementos de un conjunto. El signo ∈ se lee “pertenece a”; ∉, “no pertenece a”. El conjunto vacío ∅ no tiene ningún elemento.

En una relación, ⟨Luna, Garfield⟩ es un **par ordenado**. El primero ocupa el primer lugar de R y el segundo ocupa el segundo lugar. Que ese par esté en I(R) hace verdadera Rlg. No hace verdadera Rgl: para eso tendría que estar el par inverso.

> **La regla básica de evaluación.** Pl es verdadera si el objeto nombrado por l pertenece a I(P). Rlg es verdadera si el par formado por los objetos nombrados por l y g pertenece a I(R). Si no pertenece, esa fórmula atómica es falsa.

### Primero evaluamos una afirmación sobre individuos concretos

**Enunciado:** evaluar Pl ∧ ¬Pg en este modelo.

1. I(l) es Luna. Como Luna pertenece a I(P), Pl es verdadera.
2. I(g) es Garfield. Garfield no pertenece a I(P), así que Pg es falsa y ¬Pg verdadera.
3. La conjunción exige que ambas partes sean verdaderas. Pl y ¬Pg lo son: **Pl ∧ ¬Pg es verdadera**.

En la notación del solucionario, Vₘ(A)=1 significa “la fórmula A es verdadera en M”; Vₘ(A)=0 significa “es falsa”. La **función valuación** es la regla que asigna ese valor. Sus **cláusulas** son las condiciones de verdad que venimos usando: una conjunción vale 1 cuando sus dos partes valen 1, una negación invierte el valor, etc. “Justificar por cláusulas” significa explicitar esas condiciones, no sólo escribir V o F.

### Después evaluamos una afirmación sobre todos

En las tablas, **V** abrevia “verdadero” y **F**, “falso”. Son los mismos valores que el solucionario escribe como 1 y 0.


**Enunciado:** evaluar ∀x(Px → Mx) en el mismo modelo.

| Objeto elegido para x | Px | Mx | Px → Mx | Por qué |
| --- | --- | --- | --- | --- |
| Luna | V | V | V | Es perro y es mamífero |
| Garfield | F | V | V | El antecedente es falso; no incumple la condición |
| Toby | V | V | V | Es perro y es mamífero |

Ya revisamos **todo el dominio** y las tres instancias del condicional son verdaderas. Por la cláusula del universal, **∀x(Px → Mx) es verdadera**. Si una sola fila hubiera dado F, el universal sería falso.

Ahora probá la existencia ∃x(Px ∧ R x g), donde R x g significa que x persigue a Garfield. Luna sirve: es perro y persigue a Garfield. Como ∃ exige al menos un caso, ya podemos concluir que la fórmula es verdadera. Si Luna no hubiera servido, habría que probar los demás objetos antes de afirmar que es falsa.

### Cómo pasar de los pares a una matriz

Una **matriz de relación** es una tabla para no perder de vista las flechas. Poné los posibles primeros argumentos en las filas y los segundos en las columnas. Escribí 1 si el par está en I(R) y 0 si no está.

| R: quien persigue / a quien persigue | Luna | Garfield | Toby |
| --- | --- | --- | --- |
| Luna | 0 | 1 | 0 |
| Garfield | 0 | 0 | 0 |
| Toby | 0 | 1 | 0 |

La casilla de fila Luna y columna Garfield es 1 porque Luna persigue a Garfield. La casilla inversa es 0. Una casilla de la diagonal, como fila Luna y columna Luna, representa una relación del objeto consigo mismo; en un dibujo sería un **lazo**.

Para ∃yRly recorrés la fila de Luna buscando un 1: existe alguien a quien persigue. Para ∀yRly la fila tendría que tener sólo unos: perseguiría a todos. En cambio, para ∃xRxg recorrés la columna de Garfield: buscás alguien que lo persiga. La dirección de búsqueda sale del orden de los argumentos, no de la posición del cuantificador en la página.

### Qué hay que encontrar en cada cuantificador

| Fórmula | Para justificar verdadera | Para justificar falsa |
| --- | --- | --- |
| ∀xA | A se cumple para cada objeto | Un objeto donde A falla |
| ∃xA | Un objeto donde A se cumple | A falla para cada objeto |
| ∀x∃yRxy | Para cada fila x, algún y que sirva | Una fila x sin ningún testigo y |
| ∃x∀yRxy | Una fila completa de verdaderos | Cada fila tiene algún fallo |
| ∀y∃xRxy | Cada columna y recibe alguna flecha | Una columna sin flechas entrantes |
| ∃y∀xRxy | Una columna completa | Todas las columnas tienen algún fallo |

El orden de búsqueda sigue el orden de cuantificadores. Si ∃ viene dentro de ∀, el testigo puede variar. Si ∃ está afuera, se fija antes de recorrer el universal. Para refutar ∀x∃y no basta encontrar una pareja que falle: necesitás un x para el que **todos** los y fallen.

### Variables libres y asignaciones

Para evaluar Rxy con variables libres necesitás una asignación g que indique a qué objetos remiten. Si

$$
\begin{aligned}
g(x) &= \text{Luna} \\
g(y) &= \text{Garfield}
\end{aligned}
$$

en el modelo de Luna, Garfield y Toby, Rxy es V porque (Luna, Garfield) pertenece a I(R). Para ∀xA se evalúa A cambiando el valor de x por cada objeto y dejando los demás valores fijos: se escribe g[x↦d]. La fórmula cerrada no depende de una asignación inicial particular.

No evalúes un universal mirando sólo las constantes que aparecen en la fórmula. Los cuantificadores recorren **todo el dominio**, también objetos sin nombre. La evaluación por sustitución de nombres coincide con esta evaluación cuando los nombres disponibles cubren el dominio; la sección “Objetos sin nombre” muestra qué ocurre si no los cubren.

## 7. Modelos, contramodelos y consecuencia semántica

Hasta aquí recibías un modelo y evaluabas una fórmula. Ahora el ejercicio puede pedirte **inventar un modelo que cumpla una condición**. Vos elegís el dominio y las extensiones; después tenés que comprobar que tu elección funciona. La libertad de elegir no reemplaza esa comprobación.

Una fórmula es **satisfacible** si existe algún modelo donde es verdadera. Es **lógicamente válida** si es verdadera en todos los modelos. Es **insatisfacible** si no puede ser verdadera en ninguno. Es **contingente** si puede ser verdadera en un modelo y falsa en otro. Un caso verdadero alcanza para satisfacibilidad; no alcanza para validez.

Un **contramodelo de un argumento** es una situación en la que todas las premisas son verdaderas y la conclusión es falsa. Basta uno para mostrar que la conclusión no se sigue necesariamente de las premisas. Si al evaluar tu ejemplo alguna premisa es falsa, todavía no refutaste el argumento.

Para escribir estas relaciones se usa **Γ**, la letra griega gamma, como abreviatura del conjunto de premisas. **Γ ⊨ C** dice que C es verdadera en todo modelo donde todas las premisas de Γ sean verdaderas. **Γ ⊭ C** dice que existe un contramodelo. El signo **⊢**, que usamos en las demostraciones, indica en cambio que obtenemos C aplicando reglas. La diferencia es el procedimiento pedido: razonar sobre modelos o escribir una prueba formal.

> **Qué pregunta tenés que responder.** Si te piden un modelo, buscá una situación donde se cumplan las fórmulas indicadas. Si te piden un contramodelo, hacé verdaderas todas las premisas y falsa la conclusión a la vez. Si te piden demostrar validez, un ejemplo particular no alcanza: necesitás justificar qué ocurre en cualquier modelo.


### Clasificar una fórmula: qué cuenta como respuesta

**Satisfacible:** verdadera en algún modelo. **Lógicamente verdadera o válida:** verdadera en todos los modelos admisibles. **Insatisfacible o falsedad lógica:** falsa en todos. **Contingente:** verdadera en alguno y falsa en otro. “No válida” no significa “insatisfacible”. Un único modelo verdadero prueba satisfacibilidad, no validez general.

Para demostrar que una fórmula es contingente necesitás **dos modelos explícitos**, uno V y otro F. Si es válida o insatisfacible, explicá por qué el otro modelo es imposible. Empezá con dominios pequeños y ampliá sólo cuando las condiciones lo exijan.

### Construcción paso a paso: ∃xPx → ∀xPx

Para hacer falso un condicional, el antecedente tiene que ser V y el consecuente F. Eso exige un P y un no-P: un dominio de un objeto no alcanza. Elegí

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(P) &= \lbrace 1\rbrace 
\end{aligned}
$$

1 hace verdadera ∃xPx; 2 hace falsa ∀xPx. Resultado F.

Para hacerlo verdadero alcanza

$$
\begin{aligned}
D &= \lbrace 1\rbrace  \\
I(P) &= \emptyset 
\end{aligned}
$$

el antecedente es F, así que el condicional es V. También serviría I(P)=D. Las constantes del lenguaje que no intervienen pueden interpretarse en cualquier objeto del dominio; si intervienen, declaralas explícitamente.

### El contramodelo que hay que dominar: invertir ∀ y ∃

Enunciado: clasificar la fórmula ∀y∃xRxy → ∃x∀yRxy. Para falsearlo, cada columna debe tener alguna flecha, pero ninguna fila debe estar completa. Usá

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(R) &= \lbrace \langle 1,1\rangle ,\langle 2,2\rangle \rbrace 
\end{aligned}
$$



Para y=1, x=1 sirve; para y=2, x=2 sirve: el antecedente es V. Si elegís x=1, falla y=2; si elegís x=2, falla y=1: no hay un único x que sirva para todos. El consecuente es F. Es el modelo de “cada uno se relaciona consigo mismo”.

El condicional inverso, **∃x∀yRxy → ∀y∃xRxy**, sí es válido: si existe un x fijo relacionado con todos, para cada y ese mismo x sirve. La prueba es general, no depende de que el dominio tenga dos objetos.

### Ejemplos de clasificación de fórmulas

En la tabla, P, Q, R y M significan sus extensiones; los nombres se interpretan como se indica. D es siempre no vacío. “Cualquier modelo” va acompañado por la razón general, no por una búsqueda fallida.

| Inciso | Clasificación | Modelo V | Modelo F o razón por la que no existe |
| --- | --- | --- | --- |
| a: Pa ∧ ¬Qa | Contingente | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(a) &= 1 \\ I(P) &= \lbrace 1\rbrace  \\ I(Q) &= \emptyset  \end{aligned}$ | Mismo D,a; P=Q=∅ |
| b: Pa ∧ Pb | Contingente | $\begin{aligned}D&=\lbrace 1\rbrace \\ I(a)&=1\\ I(b)&=1\\ I(P)&=\lbrace 1\rbrace \end{aligned}$ | $\begin{aligned}D&=\lbrace 1\rbrace \\ I(a)&=1\\ I(b)&=1\\ I(P)&=\emptyset\end{aligned}$ |
| c: ∃xPx → ∀xPx | Contingente | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(P) &= \emptyset  \end{aligned}$ | $\begin{aligned} D &= \lbrace 1,2\rbrace  \\ I(P) &= \lbrace 1\rbrace  \end{aligned}$ |
| d: ∃x(Px ∧ ¬Px) → ¬∃xPx | Válida | Cualquier modelo | Antecedente siempre F; imposible falsear el condicional |
| e: ∀x(Px → ¬Px) | Contingente | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(P) &= \emptyset  \end{aligned}$ | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(P) &= \lbrace 1\rbrace  \end{aligned}$ |
| f: ∃zRaz | Contingente | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(a) &= 1 \\ I(R) &= \lbrace (1,1)\rbrace  \end{aligned}$ | Mismo D,a; R=∅ |
| g: ∀x∀y(Rxy ↔ Ryx) | Contingente | $\begin{aligned} D &= \lbrace 1,2\rbrace  \\ I(R) &= \emptyset  \end{aligned}$ | Mismo D; R={(1,2)} |
| h: ∀xPx → ∃xPx | Válida en dominio no vacío | Cualquier modelo | Si todos son P y hay algún objeto, existe un P |
| i: ∀x(Px ∨ Qx) → ∀yMy | Contingente | $\begin{aligned}D&=\lbrace 1\rbrace \\ I(P)&=\lbrace 1\rbrace \\ I(M)&=\lbrace 1\rbrace \\ I(Q)&=\emptyset\end{aligned}$ | $\begin{aligned}D&=\lbrace 1\rbrace \\ I(P)&=\lbrace 1\rbrace \\ I(M)&=\emptyset\\ I(Q)&=\emptyset\end{aligned}$ |
| j: ∃xPx ∧ ∀y¬Py | Insatisfacible | Imposible: el testigo P también tendría que no ser P | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(P) &= \emptyset  \end{aligned}$; de hecho falla en todos |
| k: ∃x∀yRxy → ∀y∃xRxy | Válida | Cualquier modelo | El mismo testigo exterior sirve para cada y |
| l: ∀y∃xRxy → ∃x∀yRxy | Contingente | $\begin{aligned} D &= \lbrace 1\rbrace  \\ I(R) &= \lbrace (1,1)\rbrace  \end{aligned}$ | $\begin{aligned} D &= \lbrace 1,2\rbrace  \\ I(R) &= \lbrace (1,1),(2,2)\rbrace  \end{aligned}$ |

### Satisfacibilidad conjunta: un mismo modelo para todas las premisas

Al buscar un modelo de varias oraciones no alcanza dar un modelo distinto para cada oración. Tenés que cumplirlas **simultáneamente**. Convertí cada fórmula en una condición: añadir P, quitar una flecha, crear una fila sin salidas, etc. Al terminar, volvé a evaluar todas porque un cambio que arregla una puede romper otra.

**Un conjunto sin modelo.** Determiná si pueden ser verdaderas simultáneamente estas cuatro fórmulas:

- ¬(Rab → Rba)
- ∃x∃y(Rxy → Ryx)
- ∀x(Px → Rxa) ∧ ∀x(¬Px → Rxa)
- ∀x∃yRxy

1. La primera exige Rab verdadera y Rba falsa: es la única manera de falsear el condicional que está negado.
2. La tercera exige que cada objeto se relacione con a: si es P lo obliga el primer universal; si no es P, lo obliga el segundo.
3. En particular, b debe relacionarse con a. Eso exige Rba verdadera, contra lo que exige la primera fórmula.
4. **No existe un modelo del conjunto.** Esas dos exigencias ya son incompatibles; las otras fórmulas no pueden eliminar la contradicción.

Un conjunto con modelo. Sus condiciones son ∃xPx; ¬∀x∃yRxy; ∃x∀yRyx → Pa. Elegí

$$
\begin{aligned}
D &= \lbrace 1,2\rbrace  \\
I(a) &= 1 \\
I(P) &= \lbrace 1\rbrace  \\
I(R) &= \lbrace (1,2)\rbrace 
\end{aligned}
$$

La primera es V por 1. La segunda es V porque 2 no tiene salidas: ∃yR2y es F. La tercera es V porque Pa es V; además su antecedente es F, ya que no hay una columna completa. Para dar otro modelo donde al menos una falle, conservá D,a,R y vaciá P: la primera ya es F. No se pide que todas sean falsas.

**Construir un modelo con cuatro condiciones.** Buscá un mismo modelo para:

- (Pa ∧ Pb ∧ Pc) ∧ ¬∀xPx
- (Rab ∨ Rac) → ∃x(Px ∧ Rax)
- ∀x(Px ↔ Px) → ∀y∃zRyz
- ¬Raa ∧ ∀x(¬Px → ¬Rax)

1. La primera pide tres nombres que cumplan P y al menos un objeto que no lo cumpla. Elegí

   $$
   \begin{aligned}
   D &= \lbrace 1,2,3,4\rbrace  \\
   I(a) &= 1 \\
   I(b) &= 2 \\
   I(c) &= 3 \\
   I(P) &= \lbrace 1,2,3\rbrace 
   \end{aligned}
   $$

   El objeto 4 hace falsa ∀xPx.
2. La tercera tiene antecedente siempre verdadero. Por eso necesitás una salida desde cada objeto. Elegí I(R)={(1,2),(2,2),(3,3),(4,4)}: cada fila tiene una salida.
3. Revisá la segunda: Rab es verdadera y x=2 cumple Px ∧ Rax. Su antecedente y consecuente son verdaderos, así que el condicional se cumple.
4. Revisá la cuarta: no hay lazo en 1; el único no-P es 4 y no hay flecha de 1 a 4. Ambas partes son verdaderas.
5. El modelo satisface las cuatro fórmulas. Si se pide además un modelo donde alguna falle, elegí

   $$
   \begin{aligned}
   D &= \lbrace 1,2,3\rbrace  \\
   I(P) &= D \\
   I(R) &= \emptyset 
   \end{aligned}
   $$

   con los mismos nombres. La primera falla porque ya no hay ningún no-P.


### Probar validez sin limitarse a un modelo elegido

Para **Γ ⊨ C**, empezá: “Sea M un modelo cualquiera donde todas las premisas son verdaderas”. Aplicá cláusulas hasta obtener C. No fijes un dominio particular, porque la afirmación abarca todos. Si buscás refutar, sí alcanza elegir un modelo específico que haga todas las premisas V y C F.

**Una disyunción y una existencia:** ∀x(Px ∨ Qx), ∃x¬Px ⊨ ∃yQy. Sea M cualquier modelo de ambas premisas. Por la existencia hay un objeto d que no es P. Por la universal, ese mismo d cumple P o Q. Como no cumple P, cumple Q; por la cláusula de ∃, ∃yQy es verdadera. En la presentación por sustitución, nombrá a d mediante una constante c de una expansión si hace falta y escribí Vₘ(¬Pc)=1, Vₘ(Pc ∨ Qc)=1, de donde Vₘ(Qc)=1 y Vₘ(∃yQy)=1. No usaste un objeto elegido con una propiedad adicional ajena a las premisas.

**Encadenar propiedades universales:** de ∀xPx ∧ ∀xQx y ∀x(Px → Rx) se sigue ∀xRx. Tomá un objeto arbitrario d. La primera premisa le da P; la segunda, P→R. Entonces R. Como d fue cualquiera, todos son R. La información Q no se necesita: no estás obligado a usar cada premisa.

**Premisas imposibles de satisfacer:** ∀x(Px ∧ ¬Px) ⊨ ∃yRy. La premisa no tiene modelos con dominio no vacío: cualquier objeto tendría P y ¬P. No hay, por tanto, un modelo de la premisa donde falle la conclusión. Ésta es validez por imposibilidad de las premisas; no demuestra que ∃yRy sea una verdad lógica.

**Cuantificadores del mismo tipo:** ∀x∀yPxy y ∀y∀xPxy son equivalentes porque ambos exigen P para todos los pares del dominio. ∃x∃yPxy y ∃y∃xPxy también lo son: ambos piden que algún par cumpla P. Cambiar sólo el nombre de una variable ligada, evitando capturar variables libres, tampoco cambia la condición de verdad. Esto no autoriza a intercambiar ∀ y ∃. Si un universal es falso, existe **algún** objeto que falla; no significa que fallen todos.

## 8. Otros tipos de ejercicios de la guía

### Funciones y definiciones recursivas

Una función convierte términos en términos: f(x), f(a), f(f(a)). No convierte por sí sola un término en fórmula. Así, f(x) es término; f(x) ∧ f(a) no es término ni fórmula; ∃xf(x) tampoco es fórmula porque f(x) no afirma nada. En cambio, ∃x(Af(x) → Af(a)) sí es fórmula si A es unario. El predicado aporta la afirmación.

Para una definición recursiva, separá átomos, negación, conectivas binarias y cuantificadores. Si q(A) cuenta cuantificadores: q(átomo)=0; q(¬A)=q(A); q(A ◦ B)=q(A)+q(B); q(∀xA)=q(∃xA)=q(A)+1. ◦ representa cualquiera de ∧,∨,→,↔. No alcanza una definición que sólo cubra conjunciones.

| Conteo por apariciones | Átomo de aridad n | ¬A | A ◦ B | ∀xA / ∃xA |
| --- | --- | --- | --- | --- |
| Cuantificadores q | 0 | q(A) | q(A)+q(B) | q(A)+1 |
| Predicados p | 1 | p(A) | p(A)+p(B) | p(A) |
| Términos t, sin funciones | n | t(A) | t(A)+t(B) | t(A) |
| Conectivas c, sin contar cuantificadores | 0 | c(A)+1 | c(A)+c(B)+1 | c(A) |
| Símbolos s, con paréntesis binarios completos | n+1 | s(A)+1 | s(A)+s(B)+3 | s(A)+2 |

La variable escrita junto al cuantificador no se cuenta como término que ocupa un argumento. Si se incorporan funciones o se cuentan subíndices como caracteres, hay que especificar otra convención; esta tabla cuenta cada aparición por separado. Control: ∀x(Px → ∃yRxy) tiene 2 cuantificadores, 2 apariciones de predicados, 3 de términos y 1 conectiva.

### Conteo y expresividad

Con R binario y sólo los términos x,a, hay 2×2=4 átomos: Rxx, Rxa, Rax, Raa. Sólo Raa es oración. Con aridad n, hay 2ⁿ combinaciones y una sola cerrada. Con x,∀,P unario se pueden repetir cuantificadores: Px, ∀xPx, ∀x∀xPx…; infinitas fórmulas, pero sólo Px abierta.

En lógica clásica, un cuantificador puede definirse mediante el otro y negación: ∀xA equivale a ¬∃x¬A y ∃xA a ¬∀x¬A. Si además retirás ¬, esas traducciones dejan de estar disponibles; no las uses como respuesta sin atender al lenguaje restante. La respuesta de la clave presupone el lenguaje indicado, sin una constante ⊥ añadida que permita reconstruir negación mediante A→⊥.

El opcional del “rojo” advierte un cambio de categoría: “rojo es un color” trata rojo como objeto; “Marte es rojo”, como propiedad. Con un diccionario que usa Rojo(x) no se puede usar ese mismo predicado como individuo. Eso no es una imposibilidad absoluta de toda formalización en LPO: si admitimos colores como objetos, r: rojo, m: Marte, Cx: x es color, Txy: x tiene el color y, podemos expresar Cr, Tmr ⊨ ∃y(Cy ∧ Tmy). Hay que explicar la decisión de representación, no afirmar que LPO nunca puede hablar de colores. Es la precisión ya advertida en el catálogo de la materia.

### Modelos numéricos y cambios de dominio

**Modelo con números pares e impares**

$$
\begin{aligned}
D &=\lbrace 3,4,5,6\rbrace  \\
I(P)&=\lbrace 3,5\rbrace  \\
I(R)&=\lbrace \langle3,4\rangle,\langle3,5\rangle,\langle3,6\rangle, \\
&\quad \langle4,5\rangle,\langle4,6\rangle,\langle5,6\rangle\rbrace 
\end{aligned}
$$

P expresa “impar” y R expresa “menor que”. La fórmula ∃x(Px ∧ ∀y(¬Py → Ryx)) exige un impar mayor que todos los pares del dominio. Los candidatos son 3 y 5; 6 impide ambos: la fórmula es falsa. ¬∀x∃yRyx es verdadera porque 3 no tiene un número menor dentro de D. No uses 2 como testigo: está fuera del dominio.

**Modelo con números primos**

$$
\begin{aligned}
D &=\mathbb{N} \\
I(P)&=\lbrace n\in\mathbb{N}:n\text{ es primo}\rbrace  \\
I(R)&=\lbrace \langle n,m\rangle:n,m\in\mathbb{N},\ n>m\rbrace  \\
I(a_n)&=n
\end{aligned}
$$

P expresa “primo” y R expresa “mayor que”; cada constante aₙ nombra al número n. ∃x(Px ∧ Rxa₇) es verdadera: 11 es primo y mayor que 7. ∀x∃yRyx es verdadera porque, para cualquier n, sirve n+1. ∃x∀yRxy es falsa: ningún número es mayor que sí mismo. ∀x∃y(Ryx ∧ Py ∧ Pa₄) es falsa porque 4 no es primo, de modo que Pa₄ hace fallar cualquier conjunción. En un dominio infinito no basta probar algunos números: la justificación tiene que abarcar todos los casos.

**Divisibilidad:** la guía usa la convención de división con divisor no nulo; con ella ∀x¬Ra₀x se apoya en excluir al 0 como divisor. Si se define d|n como “existe k con n=d·k”, 0|0 resulta verdadero y ese inciso cambia. Declarar la convención evita confundir una diferencia de definición con un fallo lógico. Para los demás, 1 divide a todo natural, los pares son divisibles por 2, ningún impar lo es y la divisibilidad es transitiva.

### Qué puede cambiar al ampliar un modelo

El modelo inicial es:

$$
\begin{aligned}
D &=\lbrace 1,2\rbrace  \\
I(P)&=\lbrace 1\rbrace 
\end{aligned}
$$

Si se amplían D y P conservando P⊆P′, ∃xPx sigue V porque 1 permanece. ¬∀xPx puede pasar a F: basta

$$
\begin{aligned}
D′ &= D \\
P′ &= \lbrace 1,2\rbrace 
\end{aligned}
$$

El ejercicio usa inclusión de extensiones, no la noción más fuerte de conservar todas las verdades sobre objetos antiguos.

### Objetos sin nombre

 el dominio contiene Frege, Russell, Tarski, Gödel y Quine; sólo los cuatro primeros están en P y tienen los nombres a₁…a₄ especificados. Por asignación, ∀xPx es F por Quine; Pa₁ ∧ Pa₂ ∧ Pa₃ ∧ Pa₄ es V; el bicondicional es F. La lectura sustitucional restringida a esos nombres da V porque no alcanza a Quine. Es el problema pedagógico del ejercicio: no debe enseñarse que ambas evaluaciones sean intercambiables sin cobertura del dominio por nombres; tampoco se han fijado las restantes constantes si el lenguaje las incluye.

### Qué cambiaría si se admitiera un dominio vacío

 si excepcionalmente se admitiera D=∅, ∃x(Px ∨ ¬Px) sería F; ∀xPx sería V por vacuidad y ∃xPx F, así que ∀xPx → ∃xPx sería F. La semántica estándar de esta guía excluye el dominio vacío; además, las constantes necesitan denotación, por lo que el caso vacío requiere ajustar el lenguaje o esa condición.

### Una fórmula que obliga a infinitud

La conjunción ∀x¬Rxx ∧ ∀x∀y∀z((Rxy ∧ Ryz) → Rxz) ∧ ∀x∃yRxy exige irreflexividad, transitividad y una salida desde cada objeto. Desde un objeto d₀ debe haber d₁, después d₂, y así sucesivamente. Si se repite un objeto, hay un ciclo; la transitividad del ciclo obliga a una relación del objeto consigo mismo, contra la irreflexividad. Un dominio finito fuerza repetición, por lo que no sirve. En ℕ con R=“menor que” sí se cumple; en ℕ con R=“menor o igual” falla la irreflexividad. Necesitar un dominio infinito no significa ser verdadera en todo modelo infinito.

## 9. Cómo revisar una resolución

### Lista breve de control

- **Traducción:** dominio, diccionario y aridad; ∀ con → para restringir; ∃ con ∧ para exigir; “sólo” orientado correctamente; ninguna variable libre accidental.
- **Cuantificadores:** ∀∃ permite variar el testigo; ∃∀ fija uno; ∃x∃y no obliga a individuos distintos.
- **Prueba:** una regla por línea; referencias accesibles; supuestos descargados; I∀ sólo sobre un parámetro arbitrario; E∃ sin dejar escapar el testigo.
- **Modelo:** dominio y extensiones explícitos; orden de pares; universal V requiere todos; universal F un caso; existencial V un caso; existencial F todos.
- **Contramodelo:** todas las premisas V y conclusión F en el mismo modelo. Un modelo V no prueba validez general.


