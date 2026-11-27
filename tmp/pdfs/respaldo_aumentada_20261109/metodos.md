# Taller de métodos: cómo resolver cada tipo de ejercicio

Esta primera parte reúne las operaciones que pide la sección de lógica de predicados de la guía fuente, páginas 17–26. Cada método indica cómo reconocer la tarea, qué escribir, por qué sirve y cómo controlar la respuesta. Los bancos posteriores conservan los enunciados y desarrollos completos. Sus recuadros «Método» remiten a estas secciones y a la página de este mismo cuadernillo.

## Elegir el método antes de empezar

No empieces copiando una fórmula parecida. Subrayá el verbo de la consigna: reconocer, formalizar, analizar, sustituir, demostrar, evaluar o construir. Ese verbo decide qué cuenta como una respuesta terminada.

| La consigna pide… | Método | Producto que tenés que entregar |
| --- | --- | --- |
| Reconocer cuantificación en castellano | [M01](#m01) | Expresión cuantificadora y qué individuos recorre |
| Fórmula, árbol, alcance, variables, verdadero/falso | [M02](#m02) | Análisis estructural o contraejemplo explicado |
| Sustituir variables sin capturarlas | [M03](#m03) | Fórmula resultante y apariciones modificadas |
| Funciones, conteos recursivos y expresividad | [M04](#m04) | Clasificación, cláusulas o argumento de definibilidad |
| Traducir sin cuantificadores | [M05](#m05) | Diccionario y fórmula con alcance correcto |
| Traducir todos, algunos, ninguno y sólo | [M06](#m06) | Cuantificador, restrictor y condición |
| Traducir relaciones, dependencias o argumentos | [M07](#m07) | Fórmulas con los mismos individuos y diccionario |
| Demostrar una conclusión universal o condicional | [M08](#m08) | Prueba con parámetro arbitrario y descargas |
| Usar una o varias premisas existenciales | [M09](#m09) | Prueba que elimina los testigos auxiliares |
| Demostrar negaciones, resolver casos o equivalencias | [M10](#m10) | Prueba completa, una por cada dirección si corresponde |
| Evaluar una fórmula en un modelo finito | [M11](#m11) | V/F, testigos o fallos y cláusulas de verdad |
| Inventar modelos, clasificar o satisfacer un conjunto | [M12](#m12) | Datos completos y comprobación de cada condición |
| Probar o refutar consecuencia semántica | [M13](#m13) | Modelo arbitrario o contramodelo concreto |
| Evaluar modelos numéricos e infinitos | [M14](#m14) | Argumento que cubra todos los números necesarios |
| Extender dominios, objetos sin nombre y dominio vacío | [M15](#m15) | Comparación bajo la convención indicada |
| Decidir si una fórmula exige infinitud | [M16](#m16) | Imposibilidad finita y ejemplo infinito comprobado |

### Cómo usar el taller para aprender

Leé primero las bases del lenguaje de la sección anterior. Para cada método: tapá la solución del ejemplo, intentá anticipar el próximo paso y compará la razón. Después resolvé el pequeño desafío sin mirar la respuesta. Las claves de esos desafíos están juntas al final de este taller. Si fallás, anotá la decisión equivocada y repetí con otra fórmula, no sólo copiando la misma respuesta.

Las marcas «opcional» indican los ejercicios con asteriscos en la fuente, no una confirmación de qué se toma en el examen. Los tiempos sugeridos más adelante son de entrenamiento; no son tiempos oficiales.

## M01. Reconocer cuantificación en castellano

<span id="m01"></span>

**Ficha rápida.** Buscá si la oración afirma algo de todos los miembros de un grupo, asegura al menos uno o niega una existencia. Un cuantificador recorre individuos; una palabra como «todo» también puede estar usada como sustantivo y no cuantificar.

### Procedimiento explicado

1. Identificá de quién se habla. En «Agustina tiene un perro», Agustina es fija, pero el perro no está identificado.
2. Preguntá si podés reformular sin cambiar el sentido como «existe al menos un…» o «para cada…». Aquí: existe al menos un perro que Agustina tiene.
3. Si aparece «nada» o «nadie», construí la existencia prohibida y negala. «Nada me impresionó» niega que exista algo que me impresionara.
4. Distinguí uso y mención. «La primera oración contiene un cuantificador» habla de una oración determinada; no cuantifica porque mencione la palabra «cuantificador».
5. Indicá la lectura elegida cuando el castellano sea ambiguo: «un perro ladra» puede contar un caso o expresar una generalización según el contexto.

### Ejemplo completo y contraste

«Todos los perros van al cielo»: para cada individuo, si es perro, va al cielo. Tiene cuantificación universal. «Algunos gatos van al cielo»: existe por lo menos un gato que va al cielo. Tiene cuantificación existencial. «El todo es indivisible» predica indivisibilidad de algo llamado «el todo»; la palabra no equivale aquí a «para cada individuo».

**Para practicar sin ayuda, C01:** explicá la diferencia entre «Una persona vino de traje» y «La palabra persona tiene siete letras». No hace falta simbolizar todavía.

## M02. Analizar sintaxis y justificar verdadero o falso

<span id="m02"></span>

**Ficha rápida.** Una fórmula se construye a partir de átomos mediante conectivas y cuantificadores. Un término nombra un objeto; no puede ocupar el lugar de una afirmación. El árbol desarma los constructores desde el exterior hacia los átomos.

### Procedimiento explicado

1. Revisá el vocabulario: qué letras son constantes, variables y predicados, y cuántos argumentos requiere cada predicado. En la abreviatura de esta cátedra, A unaria y A binaria pueden representar símbolos diferentes; no supongas una sola aridad si la consigna usa esa convención.
2. Buscá el constructor exterior. Un cuantificador alcanza la fórmula inmediatamente siguiente, no todo lo que aparezca a su derecha sin atender a los paréntesis.
3. Separá los hijos de cada nodo: negación y cuantificador tienen uno; una conectiva binaria tiene dos. Si un hijo debería ser fórmula y es sólo x o un cuantificador sin matriz, la construcción falla.
4. Marcá cada aparición de variable. La liga el cuantificador más cercano sobre esa misma variable cuyo alcance la contiene. Las demás apariciones están libres.
5. La fórmula es cerrada sólo si no quedan variables libres. Contá por separado predicados distintos y apariciones: no son la misma pregunta.
6. Para una afirmación universal falsa, ofrecé un contraejemplo y explicá qué condición viola. Para una verdadera, explicá por qué vale en general; un ejemplo aislado no basta.

### Ejemplo completo

Analizar ∀x(Px → ∃yRxy) ∧ Rza, con P unario, R binario y a constante.

```text
∀x(Px → ∃yRxy) ∧ Rza
├── ∀x(Px → ∃yRxy)
│   └── Px → ∃yRxy
│       ├── Px
│       └── ∃yRxy
│           └── Rxy
└── Rza
```

El signo principal es ∧. El alcance de ∀x es Px → ∃yRxy; el de ∃y es Rxy. Las x y la y de la rama izquierda están ligadas. La z de la rama derecha está libre, por lo que la fórmula es abierta. Hay dos predicados distintos y tres apariciones de predicado. a no es una variable libre: es una constante.

Las subfórmulas son las fórmulas completas que aparecen como nodos. En este árbol son siete. Un término como z no es subfórmula. Para refutar «todo universal es cerrado», basta ∀xRxy: y sigue libre. Para refutar «basta estar bajo cualquier cuantificador», basta ∀yPx: y no liga x.

**Para practicar, C02:** analizá ∃x(Px ∧ Qx) → Qy: signo principal, variables libres, abierta/cerrada y subfórmulas. Como variante, explicá por qué x ∧ Pa no es fórmula.

## M03. Sustituir sin alterar ligaduras

<span id="m03"></span>

**Ficha rápida.** [c/x]A significa reemplazar todas las apariciones libres de x en A por c. No reemplaces la x junto al cuantificador ni las apariciones ligadas. Si el término que entra contiene variables, ninguna puede quedar capturada por un cuantificador que antes no las gobernaba.

### Procedimiento y ejemplo completo

1. Escribí la fórmula con sus alcances: (Px ∧ ∀xRxx) → ∃yRxy.
2. Marcá las x libres: la de Px y la de Rxy. Las dos x de Rxx están ligadas por ∀x.
3. Reemplazá las dos apariciones libres por c. Resultado: (Pc ∧ ∀xRxx) → ∃yRcy.
4. Controlá que no cambió ningún cuantificador y que las x ligadas siguen intactas. Una constante c no puede ser capturada por ∃y.

### Cuando el término que entra es una variable

Queremos [y/x]∀yRxy. La x está libre, pero reemplazarla directamente produce ∀yRyy: la nueva y quedaría ligada. Por eso **y no es libre para x en la fórmula original**. Para hacer una sustitución que preserve el sentido, renombrá primero la y ligada con una letra fresca: ∀zRxz. Ahora reemplazá la x libre por y: ∀zRyz. Si sólo preguntan si el término era libre para x, la respuesta sigue siendo no; el renombramiento es una reparación previa, no una justificación de la operación original.

**Para practicar, C03:** calculá $[c/x](\forall x Px\lor Rxy)$. Después decidí si y es libre para x en ∃yRxy y mostrá una reparación.

## M04. Funciones, definiciones recursivas y expresividad

<span id="m04"></span>

**Ficha rápida.** Las funciones construyen términos; los predicados construyen fórmulas atómicas. Una definición recursiva dice cómo calcular algo para un átomo y cómo continuar para cada constructor. Esta familia incluye los opcionales de sintaxis; conviene resolverla después de M02.

### Clasificar términos y fórmulas

Una constante o variable es término. Si t es término y f una función unaria, f(t) también es término. Por eso f(f(a)) es término: primero a, después f(a), después f(f(a)). En cambio, ∀xf(x) no es fórmula porque f(x) no afirma nada. Pf(a) sí es fórmula si P es unario: aplica una propiedad al objeto designado por f(a). R a f(y), con R binario, también es fórmula; sus argumentos son a y f(y), no tres argumentos separados.

### Construir y usar una definición recursiva

Para contar cuantificadores q, cubrí todos los casos: q(átomo)=0; q(¬A)=q(A); q(A ◦ B)=q(A)+q(B); q(∀xA)=q(∃xA)=q(A)+1. ◦ representa cualquier conectiva binaria. No alcanza una cláusula sólo para ∧: también pueden aparecer ∨, → y ↔.

Ejemplo: ∀x(Px → ∃y(Qy ∧ Rxy)). Los átomos tienen cero cuantificadores. Qy ∧ Rxy tiene cero; ∃y(Qy ∧ Rxy) tiene uno; Px → ∃y(Qy ∧ Rxy) conserva uno; ∀x agrega otro. Resultado: dos cuantificadores. Hay dos conectivas, tres apariciones de predicado y cuatro apariciones de términos como argumentos. La x escrita junto a ∀ no cuenta como argumento.

Para predicados distintos, usá conjuntos, no suma simple: pred(átomo)={su símbolo con aridad}; pred(¬A)=pred(A); pred(A ◦ B)=pred(A)∪pred(B); pred(∀xA)=pred(∃xA)=pred(A). La cantidad es el tamaño del conjunto. En Px ∧ Px, sumar da dos apariciones, pero la unión contiene un solo símbolo.

### Contar fórmulas y responder sobre expresividad

Con sólo x, a y R binario, cada uno de los dos lugares tiene dos opciones: Rxx, Rxa, Rax, Raa. Hay cuatro fórmulas y sólo una oración cerrada. Con aridad n hay 2ⁿ combinaciones. Si además se permite repetir ∀x, aparecen infinitas fórmulas: Rxx, ∀xRxx, ∀x∀xRxx y así sucesivamente. Son cadenas finitas de longitud arbitraria.

Quitar ∀ no reduce expresividad clásica si conservamos ∃ y ¬: ∀xA se traduce como ¬∃x¬A. Para quitar ∃ usamos ¬∀x¬A. Si se retiran también ¬ y no se dispone de ⊥, no basta señalar que esa traducción deja de funcionar: hay que atender al lenguaje restante. La imposibilidad de expresar una negación puede verse en un modelo donde todos los predicados son totales: toda fórmula construida sólo con átomos, ∧, ∨, →, ↔ y cuantificadores resulta verdadera, mientras ¬Pa sería falsa. Por tanto, ese lenguaje no expresa todo lo que expresaba el original. Si se añadiera ⊥, A→⊥ reconstruiría la negación; sería otro problema.

Las letras proposicionales no hacen falta como categoría adicional para conservar el razonamiento proposicional: podemos representar una letra mediante un átomo como Pa. Para una oración impersonal como «llueve», hay que declarar la representación elegida, por ejemplo una propiedad de un lugar y momento. No confundas este recurso con descubrir estructura interna que el enunciado no especificó.

**Para practicar, C04:** clasificá f(a), P(f(a)) y f(a)∧Pa. Contá cuantificadores y apariciones de predicado en ¬∃x(Px ∧ Px); luego contá predicados distintos.

## M05. Formalizar sin cuantificación

<span id="m05"></span>

**Ficha rápida.** Identificá los individuos fijos, definí cada predicado con sus argumentos en orden y recién después colocá conectivas. «Pero» y «aunque» afirman las dos partes; «sólo si» introduce una condición necesaria.

### Procedimiento y ejemplo completo

Enunciado: «Alberto y Jorge se aman mutuamente sólo si Jorge se ama a sí mismo».

1. Dominio: personas. Constantes: a, Alberto; j, Jorge. Predicado: Axy, x ama a y.
2. «Mutuamente» requiere Aaj y Aja. No basta uno de los sentidos: uní ambos con ∧.
3. «Jorge se ama a sí mismo» es Ajj. Repetir la constante preserva que sujeto y destinatario son el mismo individuo.
4. «P sólo si Q» prohíbe P sin Q. Por eso el resultado es (Aaj ∧ Aja) → Ajj.
5. Retraducí: si se aman mutuamente, Jorge se ama a sí mismo. La dirección inversa afirmaría algo que el enunciado no dice.

### Negación y alcance

«No es cierto que A y B» se escribe ¬(A ∧ B); no exige ¬A∧¬B. Con A verdadera y B falsa, la primera es verdadera y la segunda falsa. «No es cierto que si A, entonces B» es ¬(A→B), que exige A verdadera y B falsa. No escribas A→¬B: cuando A es falsa, ese condicional es verdadero y la negación del condicional original es falsa.

**Para practicar, C05:** con a: Ana, b: Bruno y Rxy: x respeta a y, formalizá «Ana respeta a Bruno, pero no es cierto que Bruno respete a Ana y a sí mismo».

## M06. Formalizar cuantificación simple

<span id="m06"></span>

**Ficha rápida.** ∀ con → restringe una afirmación a un grupo; ∃ con ∧ exige un mismo testigo con todas las propiedades. «Ninguno» niega una existencia; «no todos» afirma que hay una excepción.

### Procedimiento y ejemplo completo

«No todos los libros famosos son aburridos». Dominio: cosas; Lx: libro, Fx: famoso, Ax: aburrido.

1. Reconstruí primero la afirmación negada: todos los libros famosos son aburridos.
2. El grupo está dado por Lx∧Fx. La condición exigida es Ax. La universal sería ∀x((Lx∧Fx)→Ax).
3. Negala entera: ¬∀x((Lx∧Fx)→Ax).
4. Explicá qué la hace verdadera: hay un objeto que es libro, es famoso y no es aburrido. Una forma equivalente es ∃x((Lx∧Fx)∧¬Ax).
5. Comprobá el caso de ningún libro famoso: la universal sería verdadera por vacuidad y su negación falsa. La oración «no todos» sí exige una excepción existente.

### El caso de «sólo»

«Sólo los filósofos leen lógica» significa que quien lee lógica tiene que ser filósofo. Con Fx: filósofo y Lx: lee lógica, escribí ∀x(Lx→Fx). Un filósofo que no lea lógica no refuta la afirmación; alguien que lea lógica sin ser filósofo sí. No agrega por sí misma que existan lectores.

**Para practicar, C06:** traducí «Ningún músico es tímido» y «Algún músico no es tímido», con M y T. Explicá por qué no dicen lo mismo y cuál exige músicos.

## M07. Relaciones, dependencias y formalización de argumentos

<span id="m07"></span>

**Ficha rápida.** Escribí quién hace qué a quién. Elegí el orden de cuantificadores según qué individuo puede variar y cuál debe mantenerse fijo. En un argumento, separá premisas y conclusión antes de demostrar nada.

### Procedimiento y contraste completo

Dominio: personas; Ex: estudiante; Ty: tutor; Cxy: x consulta a y.

1. «Cada estudiante consulta a algún tutor»: primero considerás un estudiante x; después buscás un tutor y para él. Escribí ∀x(Ex→∃y(Ty∧Cxy)). El tutor puede cambiar con x.
2. «Hay un tutor al que consulta cada estudiante»: elegís y antes de recorrer estudiantes. Escribí ∃y(Ty∧∀x(Ex→Cxy)). Ese mismo y debe servir para todos.
3. Para comprobar la diferencia, imaginá dos estudiantes, cada uno consultando únicamente a su propio tutor, y dos tutores distintos. La primera afirmación se cumple; la segunda, no.
4. «Ningún estudiante consulta a todos los tutores»: negá la existencia de tal estudiante, ¬∃x(Ex∧∀y(Ty→Cxy)). No equivale a que no consulten a nadie.

**Control de escritura:** cerrá cada paréntesis y comprobá que toda aparición de variable quede bajo el cuantificador previsto. No uses una variable ligada en una rama como si su cuantificador alcanzara otra rama.

### Pronombres y argumentos

«Si Pedro visitó una ciudad, todos la visitaron»: el pronombre «la» conserva la ciudad. Con p: Pedro, Cx: ciudad, Hy: persona y Vxy: x visitó y, escribí ∀x((Cx∧Vpx)→∀y(Hy→Vyx)). Un ∃x encerrado sólo en el antecedente dejaría sin ligar una x del consecuente.

Para formalizar «Todos los niños son traviesos; por tanto, si Guillermo es niño, es travieso», usá g: Guillermo, Nx: niño, Tx: travieso. Premisa: ∀x(Nx→Tx). Conclusión: Ng→Tg. Si piden diccionario mediante teoría de modelos, añadí D=personas, I(g)=Guillermo, I(N)={personas que son niños}, I(T)={personas traviesas}. No inventes extensiones numéricas de ejemplo: aquí se pide explicitar el significado del vocabulario.

En relaciones de tres lugares escribí una frase con tres huecos: Lxyz, x presta y a z. Eso impide intercambiar el objeto prestado y el destinatario. En el opcional del rojo, puede tratarse el color como objeto: r: rojo, m: Marte, Cx: color y Txy: x tiene el color y. Cr y Tmr permiten ∃y(Cy∧Tmy). Explicá la decisión de representación; no uses el mismo símbolo como predicado y como individuo.

**Para practicar, C07:** traducí «Hay un estudiante que consulta a todos los tutores» y «Cada tutor es consultado por algún estudiante». Mantené el diccionario anterior y explicá quién puede variar.

## M08. Deducción con universales y condicionales

<span id="m08"></span>

**Ficha rápida.** Mirá la conclusión para elegir la última regla. Para un condicional, suponé el antecedente y buscá el consecuente. Para una universal, probá un caso arbitrario. E∀ permite obtener una instancia de una universal disponible; E→ combina un condicional con su antecedente.

### Ejemplo completo: encadenar dos universales

Demostrar ∀x(Px→Qx), ∀x(Qx→Rx) ⊢ ∀x(Px→Rx).

1. La meta exterior es universal: elegí c nueva. La meta interior es Pc→Rc.
2. Para ese condicional, abrí Pc como supuesto. No es una premisa adicional definitiva.
3. Instanciá las dos premisas en c y encadená sus consecuencias.
4. Cerrá Pc antes de generalizar. Si Pc siguiera abierto, c estaría particularizada por un supuesto.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px → Qx) | premisa | — |
| 2 | ∀x(Qx → Rx) | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc → Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 4,3 | 3 |
| 6 | Qc → Rc | E∀ 2 | 3 |
| 7 | Rc | E→ 6,5 | 3 |
| 8 | Pc → Rc | I→ 3-7 | — |
| 9 | ∀x(Px → Rx) | I∀ 8 | — |

**Control:** c no figura en las premisas, en supuestos abiertos ni en la conclusión generalizada. No confundas «nombre arbitrario» con «objeto distinto»: la prueba no afirma desigualdades. E∀, en cambio, puede usar un nombre que ya aparece en una premisa; de ∀xRxa se puede obtener Raa.

**Para practicar, C08:** demostración parcialmente guiada: de ∀x(Px∧Qx), obtené una instancia, extraé Q y generalizá a ∀yQy. Escribí todas las líneas y justificá la última.

## M09. Deducción con testigos existenciales

<span id="m09"></span>

**Ficha rápida.** Una premisa ∃xPx asegura un P, pero no identifica cuál. Abrí Pc con un nombre nuevo, obtené una conclusión C sin c, cerrá Pc→C y aplicá E∃ a la existencia y al condicional. El nombre auxiliar no puede aparecer en C, en la premisa existencial ni en las hipótesis externas relevantes.

### Ejemplo completo: conservar dos propiedades

Demostrar ∀x(Px→Qx), ∃x(Px∧Rx) ⊢ ∃x(Qx∧Rx).

1. Abrí un testigo de la conjunción, Pc∧Rc. No abras dos nombres: la premisa pide las propiedades del mismo individuo.
2. Separá P y R por E∧. P permite obtener Q mediante la universal; R debe conservarse para la meta.
3. Reconstruí Qc∧Rc e introducí la existencia. La fórmula obtenida ya no menciona c.
4. Descargá el supuesto como condicional y eliminá el existencial. La existencia de la línea 9 todavía dependía del supuesto; la de la línea 11 ya no.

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

### Si aparecen dos existenciales

De ∃xPx y ∃yQy abrí Pc y Qd, con d nueva respecto de Pc. Podés reunir Pc∧Qd e introducir ∃y y luego ∃x para obtener ∃x∃y(Px∧Qy). Cerrá primero Qd y después Pc, usando I→ y E∃ en cada cierre. No podés escribir Pc∧Qc: las premisas no aseguran un testigo común. Los nombres diferentes tampoco prueban que los objetos sean distintos.

**Para practicar, C09:** ¿qué está mal en «∃xPx; supongo Pc; por I∀ obtengo ∀xPx»? Dalo por refutado con un dominio de dos objetos y una extensión de P.

## M10. Negaciones, casos y equivalencias en deducción

<span id="m10"></span>

**Ficha rápida.** Para ¬A, suponé A y obtené ⊥, luego descargá con I¬. Para usar A∨B, necesitás A→C y B→C con la misma C; E∨ concluye C. Para A ⊣⊢ B, escribí dos pruebas independientes. La doble negación DN pertenece aquí al sistema clásico.

### Ejemplo completo: negar una universal

Demostrar ∃x¬Px ⊢ ¬∀xPx. La meta sugiere suponer ∀xPx. El existencial aporta un testigo que la contradice. Es indispensable cerrar ese testigo antes de cerrar la negación exterior.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x¬Px | premisa | — |
| 2 | ∀xPx | supuesto | 2 |
| 3 | ¬Pc | supuesto | 2,3 |
| 4 | Pc | E∀ 2 | 2,3 |
| 5 | ⊥ | E¬ 4,3 | 2,3 |
| 6 | ¬Pc → ⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 1,6 | 2 |
| 8 | ¬∀xPx | I¬ 2-7 | — |

### Ejemplo completo: resolver una disyunción

De Pa∨Qa, Pa→Ra y Qa→Ra se obtiene Ra por E∨: ambos caminos terminan en la misma fórmula. Si los condicionales no estuvieran disponibles, habría que construirlos. Para Qc∨Rc junto con ¬Qc, el primer caso Qc lleva a ⊥ y EFSQ permite Rc; el segundo caso Rc permite repetir Rc. Cerrados Qc→Rc y Rc→Rc, E∨ da Rc. EFSQ significa que de una contradicción puede inferirse cualquier fórmula en este sistema; no permite inferir Rc de Qc sin la contradicción.

### Una dirección clásica de una dualidad

Para ¬∃x¬Px ⊢ ∀xPx, elegí c arbitraria y suponé ¬Pc. I∃ produce ∃x¬Px, que contradice la premisa. I¬ da ¬¬Pc; DN da Pc; I∀ da ∀xPx. Son tres cierres conceptualmente diferentes: negar el supuesto, quitar doble negación y generalizar. En el sentido inverso, el supuesto ∃x¬Px y su testigo contradicen ∀xPx. No uses la dualidad como regla si justamente te piden demostrarla.

**Para practicar, C10:** completá la prueba de ¬∃xPx ⊢ ∀x¬Px. Primero elegí c arbitraria y suponé Pc. ¿Qué existencia contradice la premisa? ¿Necesitás DN?

## M11. Evaluar un modelo finito mediante cláusulas

<span id="m11"></span>

**Ficha rápida.** El modelo fija un dominio D y una interpretación I. Una constante recibe un objeto; un predicado unario, un conjunto de objetos; uno binario, un conjunto de pares ordenados. Primero evaluás átomos, después conectivas y cuantificadores. V y F significan verdadero y falso.

### Modelo y procedimiento completo

$$
\begin{aligned}
D&=\{1,2\}\\
I(a)&=1\\
I(P)&=\{1\}\\
I(R)&=\{(1,2),(2,2)\}
\end{aligned}
$$

1. Convertí R en una tabla: filas para el primer argumento, columnas para el segundo. Las filas son (0,1) y (0,1).
2. Para Pa, consultá I(a)=1 y 1∈I(P): es V. Para Raa, consultá (1,1): no pertenece a R, por lo que es F.
3. Para ∀x(Px→∃yRxy), recorré x. En x=1, P es V y y=2 hace verdadera la existencia; el condicional es V. En x=2, P es F y el condicional también es V. Ambas instancias son V: el universal es V.
4. Para ∃x∀yRxy, probá cada candidato a origen. x=1 falla en y=1; x=2 también falla en y=1. No queda candidato: la existencia es F.
5. Para ∃y∀xRxy, elegí el destino y=2. Ambos orígenes se relacionan con él; el universal interior es V y la existencia exterior es V. Cambiar los cuantificadores cambió la pregunta.

### Qué escribir cuando piden «por cláusulas»

Para la última fórmula, nombrá al objeto 2 mediante b, con I(b)=2. Vₘ(Rab)=Vₘ(Rbb)=1 porque los pares (1,2) y (2,2) pertenecen a I(R). Por la cláusula de ∀, Vₘ(∀xRxb)=1. Por la de ∃, Vₘ(∃y∀xRxy)=1. La justificación incluye pertenencia, cobertura del dominio y regla de verdad; no basta escribir «hay una columna completa» si se pide explicitar las cláusulas.

Para una fórmula abierta, además fijá g: por ejemplo g(x)=2 y g(y)=1 hacen Rxy falsa. Al evaluar ∃yRxy, mantené x=2 y variá y; y=2 sirve. La asignación inicial de y no limita el cuantificador. Nunca elijas un valor fuera de D.

**Para practicar, C11:** en este mismo modelo, evaluá ∀x∃yRxy, ∀y∃xRxy y ∃x(Px∧¬Rxx). Justificá cada respuesta con un caso suficiente o todos los casos necesarios.

## M12. Construir modelos y clasificar fórmulas o conjuntos

<span id="m12"></span>

**Ficha rápida.** Para un modelo, elegís los datos y después comprobás la condición. Una fórmula contingente requiere un caso V y otro F; una válida exige un argumento general; una insatisfacible no puede hacerse verdadera. Para un conjunto, todas las condiciones deben cumplirse simultáneamente en el mismo modelo.

### Ejemplo completo: buscar V y F

Clasificar ∃xPx→∀xPx. Para hacer falso un condicional necesitamos antecedente V y consecuente F: algún P, pero no todos. Un objeto no alcanza. Elegí D={1,2} e I(P)={1}. El objeto 1 verifica la existencia y 2 refuta la universal, de modo que la fórmula es F. Para un modelo V, elegí D={1} e I(P)=∅: el antecedente es F, por lo que el condicional es V. Hay ambos casos: es contingente.

### Ejemplo completo: cumplir tres condiciones

Construir un modelo de {∃xPx, ∀x(Px→Qx), ∃x¬Qx}.

1. La primera pide un objeto P: elegí 1.
2. La segunda obliga a que todo P también sea Q: agregá 1 a Q.
3. La tercera pide un no-Q: hace falta otro objeto, 2, fuera de Q.
4. Publicá D={1,2}, I(P)={1}, I(Q)={1}. No hay constantes en las fórmulas que requieran una asignación adicional.
5. Verificá: 1 satisface ∃xPx; para x=1 el condicional es V→V y para x=2 es F→F; 2 satisface ∃x¬Qx. Todas son V juntas.

Si la tercera fuera ∀x¬Qx, no habría modelo: el testigo P tendría que ser Q por la segunda y no-Q por la tercera. No es una búsqueda infructuosa en dominios pequeños: es una contradicción que impide cualquier dominio no vacío.

**Para practicar, C12:** construí un modelo de ∃xPx∧∃x¬Px y explicá por qué necesita al menos dos objetos. Después decidí si ∃x(Px∧¬Px) tiene modelo.

## M13. Consecuencia semántica y contramodelos

<span id="m13"></span>

**Ficha rápida.** Γ⊨C afirma que todos los modelos de las premisas hacen verdadera C. Para probarlo, empezá con un modelo arbitrario de las premisas. Para refutarlo, basta un modelo concreto con todas las premisas V y C F. Elegir un modelo donde C es V no demuestra consecuencia.

### Prueba general, paso a paso

Probar ∀x(Px∨Qx), ∃x¬Px ⊨ ∃yQy.

1. Sea M cualquier modelo que haga verdaderas las dos premisas. No fijamos cuántos objetos tiene.
2. La existencia asegura un objeto d que no es P.
3. La universal se aplica a ese mismo d: es P o Q.
4. Como no es P, tiene que ser Q. Por la cláusula existencial, ∃yQy es verdadera.
5. Como sólo usamos condiciones impuestas por las premisas, el argumento sirve para cualquier modelo de ellas.

Si la consigna pide sustitución, nombrá d con una constante fresca c en una expansión del lenguaje si es necesario: Vₘ(¬Pc)=1 y Vₘ(Pc∨Qc)=1; entonces Vₘ(Qc)=1 y Vₘ(∃yQy)=1. No supongas que los nombres originales cubren un dominio arbitrario.

### Refutación completa

¿∀x∃yRxy⊨∃y∀xRxy? Elegí D={1,2}, I(R)={(1,1),(2,2)}. Para cada x existe y: sirve el mismo objeto. Pero y=1 falla para x=2, y y=2 falla para x=1. Ningún destino sirve a todos. La premisa es V y la conclusión F; por tanto, la consecuencia es inválida.

### Casos que suelen confundir

∀xPx∧∀xQx, ∀x(Px→Rx)⊨∀xRx: un objeto arbitrario tiene P y, por la segunda premisa, R; Q no hace falta. ∀xRx⊨∀x(Px∨¬Px): cada objeto cumple P o no-P por la semántica clásica; la premisa no se necesita. ∀x(Px∧¬Px)⊨∃yRy: la premisa es imposible en un dominio no vacío, de modo que no puede haber contramodelo. Eso no convierte la conclusión en verdad lógica.

Renombrar una variable ligada no cambia la condición de verdad si evitás captura. ∀x∀yRxy y ∀y∀xRxy exigen todos los pares; ∃x∃yRxy y ∃y∃xRxy exigen algún par. Este razonamiento no autoriza intercambiar ∀ y ∃.

**Para practicar, C13:** refutá ∀x(Px→Qx), ∃xQx⊨∃xPx con un dominio de un objeto. Indicá el valor de cada premisa y de la conclusión.

## M14. Modelos numéricos e infinitos

<span id="m14"></span>

**Ficha rápida.** Traducí primero P y R al significado numérico fijado. En un dominio finito podés agotar los casos. En uno infinito, un universal verdadero necesita una razón general o una elección de testigo que funcione para cualquier número.

### Dominio finito: impar y menor que

Tomá D={3,4,5,6}, I(P)={3,5} y R como «menor que» restringido a D. Evaluar ∃x(Px∧∀y(¬Py→Ryx)). Se busca un impar mayor que todos los pares de D. Los candidatos a x son 3 y 5. El par 6 no es menor que ninguno de ellos: hace fallar la condición universal en ambos casos. Se agotaron los candidatos: F. No uses 7 como testigo porque está fuera de D.

### Dominio infinito: primo y mayor que

Tomá D=ℕ, I(P)=primos y Rxy como x>y. ∀x∃yRyx es V: dado cualquier n, elegí y=n+1. ∃x∀yRxy es F: cualquier candidato x falla al elegir y=x, porque ningún número es mayor que sí mismo. ∃x(Px∧Rxa₇), con I(a₇)=7, es V por el testigo 11. ∀x∃y(Ryx∧Py∧Pa₄) es F porque 4 no es primo; la conjunción falla para cualquier elección. No hace falta un teorema sobre primos grandes para ese último caso.

### Divisibilidad: declarar la convención

En el ejercicio de la fuente, P significa impar y Rxy significa que x divide a y, usando división con divisor distinto de cero. Entonces 1 divide a todo natural; existe un divisor de 0, por ejemplo 1; cada natural tiene el divisor 1; todo impar se divide a sí mismo; todo par es divisible por 2; ningún impar es divisible por 2. La divisibilidad es transitiva: si y=xk y z=yh, entonces z=x(kh). Con esta convención, ningún objeto es divisible por 0, incluido 0. Si se adoptara en cambio la definición algebraica que permite 0|0, cambiaría el inciso sobre 0: explicitar la convención evita mezclar problemas diferentes.

**Para practicar, C14:** en ℕ con Rxy como x<y, decidí ∀x∃yRxy y ∃x∀yRxy. No enumeres sólo los primeros números.

## M15. Cambios de dominio, nombres y dominio vacío

<span id="m15"></span>

**Ficha rápida.** Identificá exactamente qué permite cambiar la consigna. Ampliar D y ampliar la extensión P no significa conservar todas las propiedades de los objetos antiguos. Cuantificar sobre objetos tampoco es, en general, lo mismo que recorrer sólo nombres disponibles.

### Extensión de un modelo

Partimos de D={1,2}, I(P)={1}. Se permite D⊆D′ e I(P)⊆I′(P). ∃xPx sigue V: el testigo 1 no desaparece. ¬∀xPx puede pasar a F: conservá D′={1,2} y elegí I′(P)={1,2}. Ahora todos son P. Comprobaste ambas inclusiones y el cambio de verdad. No hacía falta agregar un objeto nuevo porque la inclusión permite igualdad.

### Objetos sin nombre

Dominio: Frege, Russell, Tarski, Gödel y Quine. P contiene a los cuatro primeros. Los nombres a₁,…,a₄ designan, respectivamente, a esos cuatro. La conjunción Pa₁∧Pa₂∧Pa₃∧Pa₄ es V, pero ∀xPx es F por Quine. Si sólo probás los cuatro nombres, no detectás el contraejemplo. La evaluación asignacional recorre todos los objetos y da F al bicondicional entre esas dos fórmulas. Una evaluación sustitucional restringida a esos cuatro nombres daría V: justamente exhibe su limitación. Si hay más constantes en el lenguaje, también hay que precisar sus interpretaciones antes de evaluar por todos los nombres.

### Dominio vacío: una convención excepcional

La semántica ordinaria del cuadernillo exige D no vacío. Si una consigna levanta esa condición, ∀xPx es V porque no hay contraejemplos y ∃xPx es F porque no hay testigos. Por eso ∀xPx→∃xPx deja de ser válida. ∃x(Px∨¬Px) también es F: que la matriz sea una verdad lógica no crea un objeto. Si el lenguaje contiene constantes que deben denotar, el dominio vacío requiere ajustar esa exigencia o usar un lenguaje sin constantes.

**Para practicar, C15:** con D={1,2}, I(P)={1}, construí una ampliación donde ∀xPx siga siendo falsa y otra donde sea verdadera, conservando D⊆D′ e I(P)⊆I′(P).

## M16. Reconocer una exigencia de infinitud

<span id="m16"></span>

**Ficha rápida.** Una fórmula puede tener modelos infinitos y ningún modelo finito, sin ser verdadera en todos los modelos infinitos. Separá esas tres preguntas.

### Ejemplo completo de la fuente

$$
\forall x\neg Rxx\ \land\ \forall x\forall y\forall z((Rxy\land Ryz)\to Rxz)\ \land\ \forall x\exists yRxy
$$

1. La primera condición es irreflexividad: ningún objeto se relaciona consigo mismo.
2. La segunda es transitividad: dos pasos consecutivos obligan a una flecha directa.
3. La tercera exige una salida desde cada objeto. Empezá con un objeto d₀ y elegí sucesores d₁, d₂, etc.
4. En un dominio finito de n objetos, una cadena de n+1 objetos repite alguno. La repetición forma un ciclo.
5. Por transitividad, el camino alrededor del ciclo produce una flecha del objeto a sí mismo. Eso contradice la primera condición. Por tanto, ningún dominio finito no vacío sirve.
6. En ℕ, con R como «menor que», las tres condiciones son verdaderas: no hay n<n, el orden es transitivo y n+1 es un sucesor para cada n.
7. No es verdadera en todo modelo infinito: en ℕ con R vacía falla la exigencia de salida. También falla con «menor o igual», porque hay lazos.

**Para practicar, C16:** quitá la transitividad y construí un modelo finito de ∀x¬Rxx∧∀x∃yRxy. Explicá por qué tu ejemplo no contradice la demostración anterior.

## Claves de los desafíos: comprobar después de intentar

### C01–C04: lenguaje y estructura

**C01.** «Una persona vino de traje» afirma al menos una persona: existencial. La segunda habla de una palabra determinada y no cuantifica sobre personas. **C02.** Principal →; y libre, x ligada; abierta. Subfórmulas: Px, Qx, Px∧Qx, ∃x(Px∧Qx), Qy y la fórmula completa: seis. x∧Pa falla porque x no es fórmula. **C03.** ∀xPx∨Rcy. En ∃yRxy no se puede insertar y directamente; renombrá a ∃zRxz y obtené ∃zRyz. **C04.** f(a) es término; P(f(a)) es fórmula; f(a)∧Pa no es ninguna. En ¬∃x(Px∧Px) hay un cuantificador, dos apariciones de predicado y un predicado distinto.

### C05–C07: traducción

**C05.** Rab∧¬(Rba∧Rbb). La negación afecta la conjunción interior. **C06.** ¬∃x(Mx∧Tx) y ∃x(Mx∧¬Tx). Sólo la segunda exige músicos; ambas son compatibles si hay músicos y ninguno es tímido. **C07.** ∃x(Ex∧∀y(Ty→Cxy)) y ∀y(Ty→∃x(Ex∧Cxy)). En la primera se fija un estudiante para todos los tutores; en la segunda el estudiante puede variar por tutor.

### C08–C10: deducción

**C08.** 1) ∀x(Px∧Qx), premisa; 2) Pc∧Qc, E∀ 1; 3) Qc, E∧ 2; 4) ∀yQy, I∀ 3. c es arbitraria y no aparece en premisas ni supuestos abiertos. **C09.** I∀ es inválida porque Pc sigue abierto y particulariza c. D={1,2}, I(P)={1} hace verdadera ∃xPx y falsa ∀xPx. **C10.** De Pc obtené ∃xPx por I∃; junto con ¬∃xPx produce ⊥; descargá Pc para obtener ¬Pc por I¬ y generalizá a ∀x¬Px por I∀. No hace falta DN.

### C11–C13: modelos

**C11.** ∀x∃yRxy es V: y=2 sirve para ambos x. ∀y∃xRxy es F: y=1 no recibe flechas. ∃x(Px∧¬Rxx) es V por x=1. **C12.** D={1,2}, I(P)={1}; un objeto debe ser P y otro no-P. Un solo objeto no puede tener ambos valores de P. ∃x(Px∧¬Px) es insatisfacible porque exige ambas propiedades del mismo objeto. **C13.** D={1}, I(P)=∅, I(Q)={1}. La universal condicional y ∃xQx son V; ∃xPx es F.

### C14–C16: ampliaciones

**C14.** ∀x∃yRxy es V eligiendo y=x+1. ∃x∀yRxy es F: para cada candidato x, y=x refuta x<y. **C15.** Para conservar F, D′={1,2,3}, I′(P)={1}; 2 sigue fuera. Para obtener V, D′={1,2}, I′(P)={1,2}. **C16.** D={1,2}, I(R)={(1,2),(2,1)}: hay salidas y no hay lazos, pero no hay transitividad. La cadena 1→2→1 exigiría (1,1).

## Cobertura de los grupos de la fuente

Los números siguientes son los de las secciones de LPO de la guía original. Se conserva el alcance de esas consignas; no se infiere el recorte del examen. Las actividades de TAUT se reemplazan aquí por práctica autónoma del mismo tipo, no por supuestas claves de ejercicios aleatorios no generados.

| Grupo de la fuente | Método para resolverlo |
| --- | --- |
| Introducción 1, p. 17 | M01 |
| Sintaxis 1–3, pp. 17–18 | M02 y M04 |
| Sintaxis 4, p. 19 | M03 |
| Sintaxis 5–6 opcionales, p. 19 | M04 |
| Forma lógica 1, p. 20 | M05 |
| Forma lógica 2, p. 20 | M06 |
| Forma lógica 3–5, pp. 20–21 | M06 y M07 |
| Forma lógica 6, pp. 21–22 | M07; M08–M10 para sus derivaciones |
| Forma lógica 7 opcional, p. 22 | M07, decisión de representación |
| Verdad en un modelo 1–2, pp. 22–24 | M11; M14 para modelos numéricos |
| Verdad en un modelo 3–4, pp. 24–25 | M12 |
| Verdad en un modelo 5–6 opcionales, p. 25 | M15 |
| Validez 1, p. 25 | M13 |
| Validez 2–3 opcionales, pp. 25–26 | M15 y M16 |
| Sistema deductivo 1–2, p. 26 | M08, M09 y M10 |
