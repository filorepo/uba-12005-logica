**Nota previa:** esta primera parte cubre las secciones 3.1 a 3.4. La copia adjunta tiene algunos incisos ausentes: el ejercicio 1 comienza en b y el ejercicio 5 salta de xi a xvii. Incluyo todo el contenido disponible de estas secciones y corrijo las erratas evidentes, pero no invento esos incisos faltantes.

---

# Lógica de predicados
## Parte 1 — El lenguaje, los cuantificadores y la traducción

Esta primera parte desarrolla las herramientas necesarias para **construir, leer y traducir fórmulas de la lógica de predicados**. El objetivo es que puedas comprender qué afirma una fórmula, cómo se organiza y qué errores pueden modificar su significado.

El recorrido parte de conocimientos de lógica proposicional. Recordaremos las conectivas y sus reglas cuando sean necesarias, pero el contenido nuevo será el análisis de **individuos, propiedades, relaciones y cuantificadores**.

La exposición está pensada para leer y escuchar al mismo tiempo. Las fórmulas importantes aparecen acompañadas de una explicación en palabras. En las prácticas, conviene detener la narración, intentar una respuesta y después continuar con la solución.

Los rótulos **LP** identifican ejercicios de lógica proposicional y los rótulos **LPO**, ejercicios de lógica de predicados de primer orden. Las consignas utilizadas están incluidas: no necesitás consultar otro documento para resolverlas.

Las tres partes tendrán este recorrido:

1. **El lenguaje y la traducción:** oraciones atómicas, cuantificadores, fórmulas y traducción del lenguaje natural.
2. **La semántica:** conjuntos, modelos, interpretación por sustitución e interpretación mediante asignaciones.
3. **La validez y las ampliaciones del lenguaje:** validez universal, reglas semánticas, identidad, propiedades de las relaciones y símbolos de función.

# 1. Por qué necesitamos la lógica de predicados

## 1.1. Lo que la lógica proposicional deja sin analizar

En lógica proposicional, una oración como:

> Sócrates es mortal.

puede representarse mediante una letra proposicional, por ejemplo, **p**.

Esa representación nos permite combinarla con otras oraciones. Podemos negar p, colocarla en una conjunción o usarla como antecedente de un condicional. Sin embargo, **no muestra nada de su estructura interna**.

No distingue entre:

- el individuo del que hablamos: Sócrates;
- la propiedad que le atribuimos: ser mortal.

Esto limita los razonamientos que podemos representar.

Consideremos:

> Todos los hombres son mortales.  
> Sócrates es un hombre.  
> Por lo tanto, Sócrates es mortal.

Si representamos las tres oraciones mediante p, q y r, obtenemos:

> p; q; por lo tanto, r.

Ese esquema proposicional es inválido. Las letras no muestran la conexión entre ser hombre y ser mortal.

La lógica de predicados permite expresar esa conexión:

- identifica los individuos;
- representa las propiedades y las relaciones;
- expresa afirmaciones sobre todos o algunos individuos.

Por eso permite analizar argumentos cuya validez depende de la estructura interna de las oraciones.

## 1.2. Qué conservamos de la lógica proposicional

Las conectivas siguen siendo las mismas:

| Símbolo | Lectura | Condición de verdad |
|---|---|---|
| ¬ | No es el caso que | Invierte el valor de verdad |
| ∧ | Y | Ambos componentes son verdaderos |
| ∨ | O, en sentido inclusivo | Al menos uno es verdadero |
| → | Si, entonces | Es falso únicamente cuando el antecedente es verdadero y el consecuente es falso |
| ↔ | Si y solo si | Ambos componentes tienen el mismo valor de verdad |

Lo que cambia es el análisis de las fórmulas más simples.

En vez de tratar «Sócrates es mortal» como una unidad indivisible, representaremos su estructura mediante una letra de predicado y una constante de individuo.

# 2. Individuos, propiedades y relaciones

## 2.1. Constantes de individuo

Una **constante de individuo** es un símbolo que, dentro de una interpretación, designa un individuo determinado.

Ese individuo no tiene que ser una persona. Puede ser:

- una gallina;
- una tetera;
- una ciudad;
- un libro;
- un número.

Usaremos letras minúsculas para las constantes. También pueden llevar subíndices cuando necesitamos más símbolos.

Por ejemplo:

> p: Platón.  
> s: Sócrates.  
> g: la gallina.  
> t: esta tetera.

Una letra no tiene por naturaleza ese significado. **El diccionario establece a qué se refiere.**

Podríamos usar a para Sócrates y b para Platón. Lo importante es mantener la asignación de manera consistente.

## 2.2. Letras de predicado

Una **letra de predicado** representa una propiedad o una relación.

Usaremos letras mayúsculas.

Por ejemplo:

> Hx: x es un hombre.  
> Mx: x es mortal.  
> Cx: x está cacareando.  
> Gx: x gotea.

Leído en voz alta, “Hx” puede expresarse como:

> H se aplica a equis.

Pero, una vez fijado el diccionario, conviene leerlo directamente como:

> Equis es un hombre.

Las variables del diccionario indican los lugares que deben ocupar los individuos.

Así obtenemos cuatro ejemplos:

| Oración | Fórmula |
|---|---|
| Platón es un hombre | Hp |
| Sócrates es mortal | Ms |
| La gallina está cacareando | Cg |
| Esta tetera gotea | Gt |

Cada fórmula atribuye una propiedad al individuo nombrado por la constante.

**Hp** dice que Platón tiene la propiedad H.  
**Ms** dice que Sócrates tiene la propiedad M.

## 2.3. Una distinción terminológica importante

Las constantes de individuo y las letras de predicado son **símbolos no lógicos**: su interpretación puede variar entre modelos.

En un sentido amplio, puede decirse que son reemplazables cuando estudiamos la forma lógica. Pero no debemos confundir eso con ser una **variable de individuo**.

Dentro de un modelo fijo:

- una constante tiene una denotación fija;
- una variable de individuo puede recibir distintos valores;
- una letra de predicado tiene una interpretación que determina a qué objetos o secuencias de objetos se aplica.

Por lo tanto, **constante de individuo** y **variable de individuo** son categorías diferentes.

## 2.4. Predicados de más de un lugar

No todas las oraciones simples atribuyen una propiedad a un único individuo.

Consideremos:

> Gaspar es más grande que Juan.  
> Pedro está desplumando la gallina.  
> Alcibíades admira a Sócrates.

Estas oraciones relacionan dos individuos.

Podemos usar el siguiente diccionario:

> Gxy: x es más grande que y.  
> Dxy: x está desplumando a y.  
> Axy: x admira a y.

Y estas constantes:

> g: Gaspar.  
> j: Juan.  
> p: Pedro.  
> h: la gallina.  
> a: Alcibíades.  
> s: Sócrates.

Las traducciones son:

- **Ggj:** Gaspar es más grande que Juan.
- **Dph:** Pedro despluma a la gallina.
- **Aas:** Alcibíades admira a Sócrates.

Estas letras de predicado tienen dos lugares. Son **predicados binarios**.

## 2.5. La aridad

La **aridad** de una letra de predicado es la cantidad de lugares de individuo que admite.

| Aridad | Tipo de predicado | Ejemplo |
|---|---|---|
| Uno | Unario | x es mortal |
| Dos | Binario | x admira a y |
| Tres | Ternario | x está entre y y z |
| Cuatro | Cuaternario | x viajó con y en z hacia w |
| n | n-ario | Una relación con n lugares |

Cada letra de predicado tiene **una aridad fija** en un lenguaje.

Si A es binario, Aab puede ser una fórmula atómica, pero Aa y Aabc no lo son en ese mismo lenguaje.

Esto no depende de si la oración tendría algún sentido en español. Depende de la sintaxis del lenguaje formal.

### Los argumentos pueden repetirse

Si A es cuaternario, las siguientes expresiones pueden ser oraciones atómicas:

> Aabcd  
> Adabc  
> Addaa  
> Abbbc

Todas tienen cuatro lugares ocupados.

Que haya cuatro lugares **no implica que haya cuatro individuos distintos**. Una constante puede aparecer varias veces.

Por ejemplo, Aaa, con A binario, puede decir:

> Alcibíades admira a Alcibíades.

El mismo individuo ocupa los dos lugares.

## 2.6. Notación prefija e infija

Cuando escribimos primero la letra de predicado y después sus argumentos, empleamos **notación prefija**:

> Aab.

También puede escribirse A(a,b), si esa convención facilita la lectura.

Algunas relaciones se escriben habitualmente mediante **notación infija**, colocando el símbolo entre los términos.

La identidad es un ejemplo:

> a = b.

La identidad se estudiará en la tercera parte. Por ahora, alcanza con reconocer esta diferencia de notación.

# 3. Por qué el orden de los argumentos importa

## 3.1. Cambiar el orden puede cambiar lo afirmado

Con:

> Gxy: x es más grande que y,

las fórmulas:

> Ggj  
> Gjg

dicen cosas diferentes.

La primera dice:

> Gaspar es más grande que Juan.

La segunda dice:

> Juan es más grande que Gaspar.

Lo mismo sucede con:

> Axy: x admira a y.

**Aas** dice que Alcibíades admira a Sócrates.  
**Asa** dice que Sócrates admira a Alcibíades.

Una relación no es automáticamente simétrica. Admirar a alguien no implica ser admirado por esa persona.

## 3.2. Un diccionario debe fijar los lugares

El siguiente diccionario es insuficiente:

> E: estar entre.

No indica qué posición ocupa la entidad situada entre las otras dos.

Supongamos:

> b: Breda.  
> t: Tilburg.  
> e: Eindhoven.

¿Ebte dice que Breda está entre Tilburg y Eindhoven? ¿O que Tilburg está entre Breda y Eindhoven?

Para evitar esa ambigüedad, escribimos:

> **Exyz: x está entre y y z.**

Entonces:

- **Etbe:** Tilburg está entre Breda y Eindhoven.
- **Ebte:** Breda está entre Tilburg y Eindhoven.

El diccionario debe indicar **quién cumple qué papel**.

## 3.3. Las variables indican posiciones

Estos diccionarios representan el mismo esquema:

> Exyz: x está entre y y z.  
> Eyxz: y está entre x y z.  
> Ezxy: z está entre x e y.

En los tres, **el primer argumento** de E es el individuo que está entre los otros dos.

También:

> Ezyx: z está entre y y x

mantiene ese papel para el primer argumento.

En cambio:

> Exyz: y está entre x y z

establece otro significado: ahora la entidad situada entre las otras ocupa el **segundo lugar**.

La conclusión práctica es:

> No te guíes únicamente por las letras x, y y z. Compará sus posiciones en la expresión formal con sus posiciones en la explicación.

# 4. Qué gana el análisis relacional

Consideremos:

> Gaspar es más grande que Juan.  
> Juan es más grande que Pedro.  
> Por lo tanto, Gaspar es más grande que Pedro.

Podríamos intentar un análisis de sujeto y predicado:

> Jx: x es más grande que Juan.  
> Px: x es más grande que Pedro.

Obtendríamos:

> Jg.  
> Pj.  
> Por lo tanto, Pg.

Esta representación no muestra por qué debería seguirse la conclusión. Las premisas parecen atribuir propiedades diferentes sin conexión explícita.

El análisis relacional conserva la relación compartida:

> Ggj.  
> Gjp.  
> Por lo tanto, Ggp.

Pero necesitamos una advertencia: **el carácter transitivo de “ser más grande que” no viene incluido en la letra G**.

Una relación binaria cualquiera puede cumplirse entre g y j, y entre j y p, sin cumplirse entre g y p.

Para justificar la inferencia por su forma, agregamos:

> **∀x∀y∀z((Gxy ∧ Gyz) → Gxz).**

Lectura:

> Para cualesquiera individuos equis, ye y zeta, si equis es más grande que ye y ye es más grande que zeta, entonces equis es más grande que zeta.

Esta fórmula expresa la **transitividad**.

Con ella, las dos premisas anteriores permiten obtener la conclusión.

La idea es importante para toda formalización:

> Cuando una inferencia depende de una propiedad de la relación utilizada, hay que expresar esa propiedad. La lógica no incorpora automáticamente todo lo que sabemos del significado cotidiano de las palabras.

# 5. Combinar predicados con conectivas

Fijemos este diccionario:

> Gxy: x es más grande que y.  
> Dxy: x despluma a y.  
> Axy: x admira a y.  
> Cx: x cacarea.  
> Hx: x es hombre.  
> Mx: x es mortal.

Y las constantes:

> g: Gaspar; j: Juan; p: Pedro; h: la gallina; a: Alcibíades; s: Sócrates.

## 5.1. Disyunción

> Juan es más grande que Pedro o Pedro es más grande que Juan.

Traducción:

> **Gjp ∨ Gpj.**

Lectura:

> Juan es más grande que Pedro, o Pedro es más grande que Juan.

La conectiva es la disyunción inclusiva. El significado particular de “más grande que” puede impedir que ambos componentes sean verdaderos, pero eso pertenece a la relación interpretada, no a la definición de ∨.

## 5.2. Condicional y referencia pronominal

> Si la gallina está cacareando, entonces Gaspar la está desplumando.

Traducción:

> **Ch → Dgh.**

El pronombre “la” se interpreta como una referencia a la gallina. Por eso usamos h en el consecuente.

Otro ejemplo:

> Si Juan está cacareando, entonces Gaspar es más grande que Juan.

Traducción:

> **Cj → Ggj.**

Aunque resulte extraña por su contenido, la fórmula puede estar perfectamente bien formada.

## 5.3. Negación dentro del consecuente

> Si Pedro admira a Gaspar, entonces no lo está desplumando.

Traducción:

> **Apg → ¬Dpg.**

La lectura elegida supone que:

- el sujeto del consecuente sigue siendo Pedro;
- “lo” se refiere a Gaspar.

En otro contexto, un pronombre podría referirse a otro individuo. La traducción debe fijar la lectura adoptada.

## 5.4. Reflexivos

> Alcibíades se admira a sí mismo.

Traducción:

> **Aaa.**

El mismo individuo ocupa los dos lugares.

No necesitamos un símbolo especial para “sí mismo”. Repetimos la constante.

## 5.5. Reciprocidad

> Gaspar y Juan se están desplumando mutuamente.

Traducción:

> **Dgj ∧ Djg.**

Lectura:

> Gaspar despluma a Juan y Juan despluma a Gaspar.

“Mutuamente” exige expresar las dos direcciones.

## 5.6. Dos propiedades en una oración gramaticalmente simple

> Si Sócrates es hombre, entonces él es mortal.

Traducción:

> **Hs → Ms.**

En cambio:

> Sócrates es un hombre mortal.

se traduce como:

> **Hs ∧ Ms.**

La última oración es gramaticalmente simple, pero atribuye dos propiedades. La formalización hace explícita esa conjunción.

**La estructura gramatical no coincide necesariamente con la estructura lógica.**

## 5.7. Expresiones descriptivas

Expresiones como:

> esta tetera;  
> la nueva bicicleta de María;  
> su automóvil

pueden tratarse inicialmente como nombres de objetos determinados por el contexto.

Por ejemplo:

> b: la nueva bicicleta de María.

Eso nos permite usar b sin analizar todavía la posesión, la novedad y la identificación de la bicicleta.

Este tratamiento supone que el contexto permite determinar el objeto. Un análisis más detallado de las descripciones puede exigir recursos adicionales.

## 5.8. Diferencias que la representación no conserva

Si ambos nombres se refieren al mismo individuo:

> Alcibíades se admira a sí mismo.

y:

> Alcibíades admira a Alcibíades.

reciben la misma fórmula.

También:

> Si Onno molesta a Pedro, entonces le odia.

puede recibir la misma traducción que:

> Si Onno molesta a Pedro, entonces Onno odia a Pedro.

Con:

> Mxy: x molesta a y.  
> Oxy: x odia a y.  
> o: Onno.  
> p: Pedro.

la fórmula es:

> **Mop → Oop.**

Esto depende de interpretar el pronombre de la primera oración en ese sentido.

La lógica de primer orden conserva las referencias y las relaciones pertinentes para este análisis, pero no todas las diferencias gramaticales entre las expresiones.

# 6. Práctica de oraciones sin cuantificación

**Cómo practicar:** leé cada consigna, detené la narración y escribí primero el diccionario. Después construí la fórmula. Las letras se reinician en cada actividad.

## 6.1. Traducciones básicas

### b. Carlos es agradable, pero Elsa no lo es

Diccionario:

> Ax: x es agradable.  
> c: Carlos.  
> e: Elsa.

Traducción:

> **Ac ∧ ¬Ae.**

“Pero” introduce un contraste discursivo. Su componente veritativofuncional es una conjunción.

### c. Pedro se fue con Carlos en la nueva bicicleta de María a Zandvoort

Diccionario:

> Vxyzw: x se fue con y en z hacia w.  
> p: Pedro.  
> c: Carlos.  
> b: la nueva bicicleta de María.  
> z: Zandvoort.

Traducción:

> **Vpcbz.**

La relación tiene cuatro lugares: viajero, acompañante, medio de transporte y destino.

### d. Si Pedro no oyó las novedades por boca de Carlos, las oyó por boca de Elsa

Diccionario:

> Oxy: x oyó las novedades por boca de y.  
> p: Pedro; c: Carlos; e: Elsa.

Traducción:

> **¬Opc → Ope.**

También podríamos emplear una relación ternaria que incluya las novedades como un argumento explícito.

### e. Carlos es aburrido o irritante

Diccionario:

> Ax: x es aburrido.  
> Ix: x es irritante.  
> c: Carlos.

Traducción:

> **Ac ∨ Ic.**

Se disyuntan dos propiedades del mismo individuo.

### f. María es una mujer feliz

Diccionario:

> Mx: x es mujer.  
> Fx: x es feliz.  
> m: María.

Traducción:

> **Mm ∧ Fm.**

### g. Bee es el autor más vendido

En un análisis inicial:

> Vx: x es el autor más vendido.  
> b: Bee.

Traducción:

> **Vb.**

Aquí conservamos la atribución completa como una propiedad. Descomponer el superlativo y la unicidad requiere un análisis adicional.

### h. Carlos y Elsa son hermanos o primos

Diccionario:

> Hxy: x es hermano de y.  
> Pxy: x es primo de y.  
> c: Carlos; e: Elsa.

Traducción:

> **Hce ∨ Pce.**

Se afirma una relación entre ambos, no dos propiedades independientes.

### i. Juan y Pedro son amigos íntimos

Diccionario:

> Axy: x es amigo íntimo de y.  
> j: Juan; p: Pedro.

Traducción:

> **Ajp.**

Si necesitamos utilizar formalmente la dirección inversa, podemos agregar la simetría de la relación o expresar también Apj. La letra A, por sí sola, no implica simetría.

### j. Si Juan arriesga, entonces se lastimará a sí mismo

Diccionario:

> Rx: x arriesga.  
> Lxy: x lastima a y.  
> j: Juan.

Traducción:

> **Rj → Ljj.**

El reflexivo exige repetir j.

### l. A pesar de que Juan y María se aman profundamente, se hacen infelices mutuamente

Diccionario:

> Axy: x ama profundamente a y.  
> Ixy: x hace infeliz a y.  
> j: Juan; m: María.

Traducción:

> **(Ajm ∧ Amj) ∧ (Ijm ∧ Imj).**

Lectura:

> Juan y María se aman en ambas direcciones y se hacen infelices en ambas direcciones.

“A pesar de que” no modifica aquí las condiciones de verdad de la conjunción.

## 6.2. Puente con los ejercicios de lógica proposicional

### Práctica LP 1.2.2.1 e

Consigna:

> Tanto Simba como Mufasa son felinos.

En lógica proposicional:

> p: Simba es felino.  
> q: Mufasa es felino.

Traducción:

> **p ∧ q.**

En lógica de predicados:

> Fx: x es felino.  
> s: Simba.  
> m: Mufasa.

Traducción:

> **Fs ∧ Fm.**

La conjunción permanece. Ahora se hace visible que una misma propiedad se atribuye a dos individuos.

### Práctica LP 1.2.2.1 g y h

Consignas:

> No es el caso que Martín y Susana sean cordobeses.

> Ni Martín ni Susana son cordobeses.

Con Cx para “x es cordobés”, m para Martín y s para Susana:

Primera oración:

> **¬(Cm ∧ Cs).**

Lectura:

> No ocurre que ambos sean cordobeses.

Basta con que uno no lo sea.

Segunda oración:

> **¬Cm ∧ ¬Cs.**

Lectura:

> Martín no es cordobés y Susana tampoco.

No son equivalentes.

Por De Morgan:

> ¬(Cm ∧ Cs)

equivale a:

> ¬Cm ∨ ¬Cs.

La diferencia entre negar una conjunción y conjugar dos negaciones sigue siendo fundamental en predicados.

### Práctica LP 1.2.2.4 f

Consigna:

> Luisana y Michael se quieren mutuamente.

En lógica proposicional podemos representarla mediante una atómica p.

En lógica de predicados, con Qxy para “x quiere a y”:

> **Qlm ∧ Qml.**

El análisis nuevo recupera las dos direcciones de la relación.

## 6.3. Práctica LPO 2.2.2.1

### a. Ren escupió a Stimpy, pero Stimpy no escupió a Ren

Con Exy para “x escupió a y”:

> **Ers ∧ ¬Esr.**

El punto es conservar el orden de los argumentos.

### b. No es cierto que Dinamarca esté entre Alemania y Francia y sea hexagonal

Con Exyz para “x está entre y y z” y Hx para “x es hexagonal”:

> **¬(Edaf ∧ Hd).**

Se niega la conjunción completa. No se afirma necesariamente que ambos componentes sean falsos.

### c. Alberto y Jorge se aman mutuamente solo si Jorge se ama a sí mismo

Con Axy para “x ama a y”:

> **(Aaj ∧ Aja) → Ajj.**

“Solo si” introduce una condición necesaria. Lo que sigue a “solo si” ocupa el consecuente.

### d. Si Superman es un extraterrestre valiente, entonces Luisa Lane no es valiente y ama a Clark Kent

Con Ex para extraterrestre, Vx para valiente y Axy para amar:

> **(Es ∧ Vs) → (¬Vl ∧ Alc).**

Que Superman y Clark Kent puedan designar al mismo individuo pertenece a la interpretación de las constantes. Dos constantes diferentes pueden tener la misma denotación.

### e. Hitler fue un general alemán, aunque no era alemán

Con Gx para general y Ax para alemán:

> **(Gh ∧ Ah) ∧ ¬Ah.**

Esta lectura es contradictoria, pero la fórmula está bien formada.

**Estar bien formada no significa ser verdadera ni consistente.**

### f. Juan y Mariela son hermanos, y no es cierto que si Juan es más grande que Mariela, entonces es más alto que ella

Con Hxy para hermano de, Gxy para más grande que y Axy para más alto que:

> **Hjm ∧ ¬(Gjm → Ajm).**

Por la tabla del condicional, esto equivale a:

> **Hjm ∧ Gjm ∧ ¬Ajm.**

Lectura:

> Son hermanos, Juan es más grande que Mariela y no es más alto que ella.

# 7. Los cuantificadores

## 7.1. Nadie no es una persona

Comparemos:

> Pedro es tolerante.

> Nadie es tolerante.

La primera atribuye una propiedad a Pedro.

La segunda no atribuye tolerancia a una persona llamada “Nadie”. Afirma que **no existe ningún individuo pertinente que sea tolerante**.

Por eso no debemos representar “nadie” mediante una constante n y escribir Tn.

La diferencia también aparece en construcciones del lenguaje corriente:

> ninguno de ustedes;  
> nadie excepto Juan.

Estas expresiones no funcionan como un nombre propio ordinario.

“Alguien”, “nadie” y “todos” modifican cuántos individuos satisfacen una condición. Esa es su función cuantificadora.

## 7.2. El dominio o universo de discurso

El **dominio de discurso** es el conjunto de individuos acerca de los cuales estamos hablando.

Cuando decimos:

> Todos son tolerantes,

“todos” puede referirse a:

- todos los seres humanos;
- todos los integrantes de una comisión;
- todos los participantes de una reunión.

La elección del dominio puede cambiar la verdad de la oración.

La oración puede ser verdadera en un grupo de personas y falsa al considerar toda la humanidad.

Por eso una traducción debe acompañarse de un dominio adecuado.

Si una oración habla de personas y libros, un dominio formado solamente por personas resulta insuficiente para el análisis habitual.

Trabajaremos con **dominios no vacíos**, como es usual en la semántica clásica de primer orden. Todas las constantes deben designar individuos pertenecientes al dominio.

## 7.3. El cuantificador universal

El cuantificador universal se escribe:

> **∀**

Aparece unido a una variable:

> **∀x**

Lectura:

> Para todo equis.

Si Tx significa “x es tolerante”, entonces:

> **∀xTx**

dice:

> Todos los individuos del dominio son tolerantes.

Para que sea verdadera, **cada individuo** debe satisfacer la condición.

Un solo contraejemplo alcanza para hacerla falsa.

## 7.4. El cuantificador existencial

El cuantificador existencial se escribe:

> **∃**

Aparece unido a una variable:

> **∃x**

Lectura:

> Existe al menos un equis.

La fórmula:

> **∃xTx**

dice:

> Hay al menos un individuo del dominio que es tolerante.

Puede haber uno, varios o todos. El existencial afirma un mínimo de uno, pero no fija un máximo.

## 7.5. Generalización universal y existencial

Si ϕ es una fórmula:

> **∀xϕ**

es su **generalización universal** respecto de x.

Y:

> **∃xϕ**

es su **generalización existencial** respecto de x.

Aquí ϕ se lee “fi” y representa cualquier fórmula apropiada.

Por ejemplo, puede representar:

> Tx;  
> Ax ∧ Bx;  
> ∃yAxy.

Cuantificar no se limita a colocar un símbolo delante de una propiedad simple. Podemos cuantificar fórmulas complejas.

## 7.6. Cuatro ejemplos iniciales

Con un dominio de personas y Tx para “x es tolerante”:

| Oración | Fórmula |
|---|---|
| Todos son tolerantes | ∀xTx |
| Alguien es tolerante | ∃xTx |
| Nadie es tolerante | ¬∃xTx |
| Todos son no tolerantes | ∀x¬Tx |

Las dos últimas fórmulas son equivalentes:

> No existe un tolerante.

significa:

> Cada individuo no es tolerante.

Si usamos “intolerante” como abreviatura de “no tolerante”, podemos leer la última como “Todos son intolerantes”. El diccionario debe fijar esa lectura.

# 8. Cuantificación restringida

## 8.1. Las cuatro formas tradicionales

Tomemos un dominio de personas:

> Mx: x es maestro.  
> Tx: x es tolerante.

Las cuatro formas básicas son:

| Oración | Fórmula |
|---|---|
| Todos los maestros son tolerantes | ∀x(Mx → Tx) |
| Algunos maestros son tolerantes | ∃x(Mx ∧ Tx) |
| Ningún maestro es tolerante | ∀x(Mx → ¬Tx) |
| Algunos maestros no son tolerantes | ∃x(Mx ∧ ¬Tx) |

La tercera también puede expresarse diciendo “Todos los maestros son no tolerantes”.

El universal usa un condicional y el existencial una conjunción. Entender por qué es esencial.

## 8.2. Por qué el universal usa un condicional

“Todos los maestros son tolerantes” no dice que todas las personas sean maestras.

Dice:

> Para cada individuo, si es maestro, entonces es tolerante.

Por eso:

> **∀x(Mx → Tx).**

Imaginá que recorrés el dominio persona por persona.

- Si Pedro es maestro, debe ser tolerante.
- Si Pedro no es maestro, la oración no exige nada sobre su tolerancia.

Eso coincide con la tabla del condicional material:

| Mx | Tx | Mx → Tx |
|---|---|---|
| Verdadero | Verdadero | Verdadero |
| Verdadero | Falso | Falso |
| Falso | Verdadero | Verdadero |
| Falso | Falso | Verdadero |

**El único contraejemplo es un maestro que no sea tolerante.**

Una persona no maestra no refuta el enunciado, cualquiera sea su tolerancia.

### Por qué no usamos una conjunción

La fórmula:

> **∀x(Mx ∧ Tx)**

diría:

> Todos los individuos del dominio son maestros y tolerantes.

Eso es mucho más fuerte.

Si el dominio incluye alumnos, médicos y carpinteros, les atribuiría a todos la condición de maestros.

No expresa la oración original.

## 8.3. Repaso de “si” y “solo si”

### Práctica LP 1.2.2.2 a, c y d

Diccionario:

> p: saco más de cuatro.  
> q: apruebo el examen.

Consignas y respuestas:

**Si saco más de cuatro, apruebo el examen:**

> p → q.

**Apruebo el examen solo si saco más de cuatro:**

> q → p.

**Apruebo el examen si y solo si saco más de cuatro:**

> q ↔ p.

El primer enunciado da una condición suficiente para aprobar. El segundo da una condición necesaria. El tercero da ambas.

En predicados conservamos exactamente esa orientación:

> Todos los maestros son tolerantes.

coloca ser maestro como condición suficiente para ser tolerante dentro de la afirmación:

> ∀x(Mx → Tx).

No afirma la dirección inversa.

## 8.4. Por qué el existencial usa una conjunción

“Algunos maestros son tolerantes” exige encontrar al menos un individuo que tenga **ambas propiedades**.

Por eso:

> **∃x(Mx ∧ Tx).**

Lectura:

> Existe al menos un individuo que es maestro y tolerante.

La repetición de x asegura que se trata del mismo individuo.

### Primer error frecuente

> **∃x(Mx → Tx).**

Esta fórmula puede ser verdadera porque existe alguien que no es maestro.

Para esa persona, Mx es falso y el condicional resulta verdadero. No habríamos encontrado ningún maestro tolerante.

### Segundo error frecuente

> **∃xMx ∧ ∃xTx.**

Esta fórmula afirma:

> Existe un maestro y existe un tolerante.

Pueden ser personas diferentes.

Por ejemplo:

- Pedro es maestro, pero no tolerante.
- Juan es tolerante, pero no maestro.

La fórmula anterior es verdadera y, sin embargo, no hay ningún maestro tolerante.

### Qué es un testigo

Un **testigo** de una fórmula existencial es un individuo que satisface su condición.

Para:

> ∃x(Mx ∧ Tx),

el testigo tiene que ser maestro y tolerante.

No basta con que cumpla solo una de esas propiedades.

## 8.5. Existencia y verdad vacua

La fórmula:

> **∀x(Mx → Tx)**

es verdadera si no hay maestros en el dominio.

Para cada individuo, el antecedente Mx es falso. Por la tabla del condicional, cada instancia resulta verdadera.

Se dice que la universal es **vacuamente verdadera**: no existe un individuo que viole la condición.

Por eso:

> Todos los maestros son tolerantes.

no implica por sí solo:

> Algún maestro es tolerante.

Para obtener la segunda afirmación necesitamos agregar que existe al menos un maestro.

Si queremos afirmar ambas cosas:

> **∀x(Mx → Tx) ∧ ∃xMx.**

Lectura:

> Todos los maestros son tolerantes y existe al menos un maestro.

Este tratamiento difiere del enfoque tradicional que exige términos no vacíos en los silogismos.

### Dominio vacío y predicado vacío

No confundas dos situaciones:

- Un **dominio vacío** no contiene ningún individuo.
- Un **predicado con extensión vacía** no se aplica a ningún individuo del dominio.

Podemos tener un dominio con muchas personas y ningún maestro.

La segunda situación es perfectamente admisible en la semántica que utilizaremos.

## 8.6. Algunos significa al menos uno

En este análisis:

> ∃x(Mx ∧ Tx)

exige un mínimo de un maestro tolerante.

El plural cotidiano “algunos” puede sugerir más de uno, pero esa sugerencia no está incluida en la fórmula.

Para expresar que hay varios individuos **distintos**, necesitaremos identidad y desigualdad.

Además:

> ∃x(Mx ∧ Tx)

es equivalente a:

> ∃x(Tx ∧ Mx).

La conjunción es conmutativa.

Por eso “Algunos maestros son tolerantes” y “Algunas personas tolerantes son maestros” comparten estas condiciones de verdad.

Pueden destacar información diferente en una conversación, pero afirman la existencia de un individuo con ambas propiedades.

# 9. Negar una cuantificación

## 9.1. Las equivalencias fundamentales

Las negaciones y los cuantificadores se relacionan mediante estas equivalencias:

| Fórmula | Equivalente |
|---|---|
| ¬∀xϕ | ∃x¬ϕ |
| ¬∃xϕ | ∀x¬ϕ |
| ∀xϕ | ¬∃x¬ϕ |
| ∃xϕ | ¬∀x¬ϕ |

Leídas en palabras:

- **No todos** satisfacen una condición si y solo si **alguno no** la satisface.
- **Ninguno** satisface una condición si y solo si **todos dejan de** satisfacerla.
- **Todos** la satisfacen si y solo si **no hay un contraejemplo**.
- **Alguno** la satisface si y solo si **no ocurre que todos la incumplan**.

Al introducir la negación hacia adentro:

1. cambia el cuantificador;
2. se niega la condición interna.

Hay que hacer ambas cosas.

## 9.2. Ningún maestro es tolerante

Podemos escribir:

> **¬∃x(Mx ∧ Tx).**

Lectura:

> No existe un individuo que sea maestro y tolerante.

Por la dualidad:

> **∀x¬(Mx ∧ Tx).**

Y por equivalencias proposicionales:

> **∀x(Mx → ¬Tx).**

La cadena utiliza:

> ¬(ϕ ∧ ψ) equivale a ¬ϕ ∨ ¬ψ,

y:

> ϕ → ¬ψ equivale a ¬ϕ ∨ ¬ψ.

Así vemos cómo las herramientas de lógica proposicional siguen trabajando dentro de fórmulas cuantificadas.

## 9.3. No todos no significa ninguno

“No todos los maestros son tolerantes” se traduce como:

> **¬∀x(Mx → Tx).**

Equivale a:

> **∃x(Mx ∧ ¬Tx).**

Lectura:

> Existe al menos un maestro que no es tolerante.

Puede haber otros maestros tolerantes.

En cambio:

> Ningún maestro es tolerante

excluye a todos los maestros tolerantes.

Una sola excepción alcanza para negar una universal. No hace falta que fallen todos.

# 10. Más de un cuantificador

## 10.1. Construir la traducción por etapas

Consideremos:

> Todos admiran a alguien.

Dominio:

> Personas.

Diccionario:

> Axy: x admira a y.  
> p: Platón.

Construyamos la traducción desde adentro.

**Primero:**

> Apy.

Lectura:

> Platón admira a ye.

Todavía no hemos determinado quién es ye.

**Segundo:**

> ∃yApy.

Lectura:

> Platón admira a alguien.

**Tercero:**

> ∃yAxy.

Lectura:

> Equis admira a alguien.

**Cuarto:**

> **∀x∃yAxy.**

Lectura:

> Para cada persona equis, existe al menos una persona ye a la que equis admira.

El individuo admirado puede variar según quién admire.

## 10.2. El orden de los cuantificadores puede cambiar el significado

Comparemos:

> **∀x∃yAxy.**

con:

> **∃y∀xAxy.**

La primera dice:

> Cada persona admira a alguien.

La segunda dice:

> Existe una persona a la que todos admiran.

En la segunda hay un mismo testigo que sirve para todas las personas.

### Un ejemplo concreto

Supongamos que solo hay tres personas:

- Ana admira a Bruno.
- Bruno admira a Carla.
- Carla admira a Ana.
- No hay otras admiraciones.

Todos admiran a alguien.

Pero no existe una persona admirada por todos.

Por lo tanto:

> ∀x∃yAxy

puede ser verdadera mientras:

> ∃y∀xAxy

es falsa.

**Los cuantificadores universal y existencial no se intercambian libremente.**

## 10.3. Alguien no significa necesariamente otro

La fórmula:

> ∀x∃yAxy

no exige que x e y sean diferentes.

Si cada persona se admira a sí misma, la fórmula puede ser verdadera.

“Alguien” exige un individuo; “otro” exige además que sea distinto del individuo ya considerado. Esa diferencia se expresará con identidad.

# 11. Práctica de cuantificación simple

## 11.1. Identificar expresiones cuantificadoras

### Práctica LPO 2.1.1

Consigna:

> Identificá qué oraciones contienen una expresión con función cuantificadora.

No busques solamente palabras como “todos” o “algunos”. Preguntate qué se afirma acerca de la cantidad de individuos que satisfacen una condición.

**Todos los perros van al cielo.**  
Contiene una cuantificación universal.

**Algunos gatos van al cielo.**  
Contiene una cuantificación existencial.

**Agustina tiene un perro.**  
El artículo indefinido “un” tiene aquí una función existencial.

**El todo es indivisible.**  
“El todo” funciona como expresión nominal; no como cuantificador sobre los individuos de un dominio.

**El perro de Agustina va a la escuela.**  
Se identifica un individuo mediante una descripción. No tiene la forma de una cuantificación explícita en el análisis inicial.

**Hay un mundo mejor.**  
Afirma existencia.

**Los colectiveros de la línea cuarenta y cuatro están de paro.**  
Admite una lectura distributiva, según la cual cada colectivero pertinente está de paro. También puede tener matices colectivos. Hay que fijar la lectura.

**Los primeros días de enero los vamos a pasar en Mendoza.**  
La expresión designa un período determinado. No debe confundirse automáticamente con “Todos los días de enero”.

**Una persona vino vestida de traje.**  
Afirma la existencia de al menos una persona con esa característica.

**Nada me impresionó demasiado.**  
Niega que exista algo que me haya impresionado demasiado.

**No todos los gatos van al cielo.**  
Niega una universal; equivale a afirmar que algún gato no va al cielo.

**La primera oración contiene un cuantificador.**  
Habla de una oración determinada. La palabra “cuantificador” no cumple aquí una función cuantificadora.

**Algunas oraciones contienen cuantificadores.**  
Sí contiene una cuantificación existencial sobre oraciones.

## 11.2. Traducciones desarrolladas

### a. Todos aman a María

Dominio: personas.

> Axy: x ama a y.  
> m: María.

Traducción:

> **∀xAxm.**

Cada persona ama a María.

Si María pertenece al dominio, la fórmula incluye el caso de María. Para excluirlo habría que introducir una restricción adicional.

### b. Algunos políticos son honestos

Dominio: personas.

> Px: x es político.  
> Hx: x es honesto.

Traducción:

> **∃x(Px ∧ Hx).**

Un mismo testigo debe satisfacer las dos propiedades.

### c. Nadie es un político y no es ambicioso

Dominio: personas.

> Px: x es político.  
> Ax: x es ambicioso.

Traducción:

> **¬∃x(Px ∧ ¬Ax).**

Lectura:

> No existe una persona que sea política y no sea ambiciosa.

Equivale a:

> **∀x(Px → Ax).**

Es decir:

> Todos los políticos son ambiciosos.

### d. No se da el caso que todas las personas ambiciosas no sean honestas

Con Ax para ambicioso y Hx para honesto:

> **¬∀x(Ax → ¬Hx).**

Equivale a:

> **∃x(Ax ∧ Hx).**

Lectura:

> Hay al menos una persona ambiciosa que es honesta.

Negar que todas sean deshonestas no implica que todas sean honestas.

### e. Todos los autores rubios son inteligentes

Dominio: personas.

> Ax: x es autor.  
> Rx: x es rubio.  
> Ix: x es inteligente.

Traducción:

> **∀x((Ax ∧ Rx) → Ix).**

Ser autor y ser rubio forman conjuntamente la restricción del universal.

### f. Algunos de los autores más vendidos son ciegos

Dominio: personas.

> Vx: x es uno de los autores más vendidos.  
> Cx: x es ciego.

Traducción:

> **∃x(Vx ∧ Cx).**

### g. Pedro es un autor que ha escrito algunos de los libros más vendidos

Dominio: personas y libros.

> Ax: x es autor.  
> Lx: x es libro.  
> Vx: x es uno de los libros más vendidos.  
> Exy: x escribió y.  
> p: Pedro.

Traducción:

> **Ap ∧ ∃y(Ly ∧ Vy ∧ Epy).**

Lectura:

> Pedro es autor y existe al menos un libro de los más vendidos que Pedro escribió.

## 11.3. Dos ejercicios adicionales

### Práctica LPO 2.2.2.2 c

> Solo los muertos son zombies.

Con Mx para muerto y Zx para zombie:

> **∀x(Zx → Mx).**

Lectura:

> Todo zombie está muerto.

No dice que todos los muertos sean zombies.

La orientación general es:

> Solo los A son B: todo B es A.

### Práctica LPO 2.2.2.2 f

> No todos los mafiosos se dañan a sí mismos.

Con Mx para mafioso y Dxy para dañar:

> **¬∀x(Mx → Dxx).**

Equivale a:

> **∃x(Mx ∧ ¬Dxx).**

Lectura:

> Algún mafioso no se daña a sí mismo.

# 12. La sintaxis de la lógica de predicados

## 12.1. Por qué necesitamos una definición precisa

Hasta ahora construimos fórmulas intuitivamente. Necesitamos precisar cuáles expresiones pertenecen al lenguaje.

También debemos distinguir:

- **fórmulas** en general;
- **oraciones**, que son ciertas fórmulas;
- **fórmulas abiertas**, que contienen variables libres.

En lógica proposicional esta diferencia no aparecía del mismo modo. Una fórmula proposicional podía recibir directamente un valor de verdad mediante una valuación.

En predicados, una expresión como:

> Ax

todavía no determina de quién se afirma A.

## 12.2. El vocabulario

Cada lenguaje de predicados tiene:

1. Su provisión de constantes de individuo.
2. Su provisión de letras de predicado, cada una con aridad fija.
3. Las conectivas.
4. Los cuantificadores ∀ y ∃.
5. Los paréntesis.
6. Una provisión infinita de variables de individuo.

Cada fórmula concreta es finita y usa una cantidad finita de variables.

La provisión general es infinita porque no queremos establecer un límite fijo para la longitud y complejidad de las fórmulas posibles.

Por ahora, llamaremos **términos** a las constantes y variables de individuo. Más adelante, los símbolos de función permitirán construir términos más complejos.

## 12.3. Definición recursiva de fórmula

**Definición 1.** Las fórmulas se generan mediante estas reglas.

### Primera regla: fórmulas atómicas

Si A es una letra de predicado de aridad n y t₁, …, tₙ son términos, entonces:

> **At₁…tₙ**

es una fórmula.

Ejemplos:

> Bxyz;  
> Mp;  
> Apx.

Una fórmula atómica puede contener constantes, variables o ambas.

### Segunda regla: negación

Si ϕ es una fórmula, entonces:

> **¬ϕ**

también es una fórmula.

### Tercera regla: conectivas binarias

Si ϕ y ψ son fórmulas, también lo son:

> (ϕ ∧ ψ)  
> (ϕ ∨ ψ)  
> (ϕ → ψ)  
> (ϕ ↔ ψ)

### Cuarta regla: cuantificación

Si ϕ es una fórmula y x es una variable, entonces:

> **∀xϕ**

y:

> **∃xϕ**

son fórmulas.

### Quinta regla: cláusula de cierre

Solo son fórmulas las expresiones que pueden generarse mediante las reglas anteriores en una cantidad finita de pasos.

Esta última cláusula evita que aceptemos expresiones por intuición cuando no se pueden construir mediante las reglas.

## 12.4. Consecuencias de la definición

La expresión:

> x ∧ Aa

no es una fórmula, porque x es un término, no una fórmula.

La conjunción necesita dos fórmulas.

La expresión:

> ∀x

tampoco es una fórmula: le falta la fórmula sobre la cual cuantificar.

Si A es unario:

> Aaa

no es una fórmula de ese lenguaje.

Si A es binario, sí puede serlo.

No se puede usar A como unario en una aparición y como binario en otra dentro del mismo lenguaje.

## 12.5. Fórmulas extrañas que sí están permitidas

La definición admite:

> **∀xAy.**

El cuantificador tiene la variable x, pero la fórmula Ay contiene y.

También admite:

> **∀x(Ax ∧ ∃xBx).**

La misma letra x aparece en dos cuantificadores anidados.

Estas expresiones pueden ser difíciles de leer, pero no están prohibidas.

Una definición sencilla tiene ventajas teóricas: permite afirmar que, para cualquier fórmula ϕ y cualquier variable x, ∀xϕ y ∃xϕ son fórmulas, sin agregar excepciones.

Cuando traducimos lenguaje natural, conviene elegir expresiones claras y evitar estas complicaciones si no aportan nada.

# 13. Árboles constructivos y subfórmulas

## 13.1. El signo principal

El **signo principal** muestra cuál fue la última operación utilizada para construir una fórmula.

Por ejemplo:

> ¬∃xAx

tiene como signo principal la negación.

> ∃xAx ∧ Bx

tiene como signo principal la conjunción.

> ∃x(Ax ∧ Bx)

tiene como signo principal el cuantificador existencial.

No alcanza con mirar si la fórmula contiene ∧ o ∃. Hay que identificar la operación más externa.

## 13.2. Repaso proposicional

### Práctica LP 1.2.1.1 j

Consigna:

> Identificá la construcción de p ∨ ¬(p → q).

La operación más externa es una disyunción.

Sus componentes son:

- p;
- ¬(p → q).

La negación se aplica a p → q.

El condicional se construye a partir de p y q.

En predicados hacemos lo mismo, agregando las operaciones de cuantificación.

## 13.3. Un ejemplo completo

Consideremos:

> **¬∃x∃y(∀z(∃wAzw → Ayz) ∧ Axy).**

Podemos leerla estructuralmente así:

> No existen equis e ye tales que se cumplan dos cosas: primero, para todo zeta, si zeta admira a alguien, entonces ye admira a zeta; segundo, equis admira a ye.

Su árbol de operaciones es:

![Árbol sintáctico de ¬∃x∃y(∀z(∃wAzw → Ayz) ∧ Axy): negación, cuantificadores, conjunción y condicional](.assets/lpo_resumen_caps_3_4/lpo_diagrama_sintaxis.svg)

<details>
<summary>Código fuente Mermaid</summary>
<pre><code>flowchart TD
    N["¬"] --&gt; X["∃x"]
    X --&gt; Y["∃y"]
    Y --&gt; C["∧"]
    C --&gt; Z["∀z"]
    C --&gt; A["Axy"]
    Z --&gt; I["→"]
    I --&gt; W["∃w"]
    I --&gt; B["Ayz"]
    W --&gt; D["Azw"]</code></pre>
</details>

Para seguirlo escuchando, recorré esta secuencia:

> Negación; existencial sobre equis; existencial sobre ye; conjunción. El primer conyunto es una universal sobre zeta que contiene un condicional. El antecedente de ese condicional es un existencial sobre doble ve aplicado a Azw. El consecuente es Ayz. El segundo conyunto es Axy.

El diagrama muestra operadores y fórmulas atómicas. Podemos reconstruir la fórmula completa de cada nodo reuniendo lo que aparece debajo de él.

## 13.4. Las subfórmulas

Una **subfórmula** es una fórmula que aparece como parte de la construcción de otra.

La fórmula anterior tiene estas subfórmulas:

1. ¬∃x∃y(∀z(∃wAzw → Ayz) ∧ Axy).
2. ∃x∃y(∀z(∃wAzw → Ayz) ∧ Axy).
3. ∃y(∀z(∃wAzw → Ayz) ∧ Axy).
4. ∀z(∃wAzw → Ayz) ∧ Axy.
5. ∀z(∃wAzw → Ayz).
6. ∃wAzw → Ayz.
7. ∃wAzw.
8. Azw.
9. Ayz.
10. Axy.

La fórmula completa cuenta como subfórmula de sí misma.

En este lenguaje, las subfórmulas corresponden a fragmentos consecutivos de la expresión que son fórmulas por sí mismos, atendiendo a la aridad y las convenciones sintácticas.

### Los términos no son subfórmulas

En Axy:

- A es una letra de predicado;
- x e y son términos;
- Axy es una fórmula.

Pero x e y, por separado, no son fórmulas y por eso no son subfórmulas.

Podemos representar la construcción interna de una atómica a partir de su predicado y sus términos, pero eso no convierte a sus términos en fórmulas.

# 14. El alcance de los cuantificadores

## 14.1. Definición

**Definición 2.** Si ∀xψ es una subfórmula, entonces ψ es el **alcance** de esa aparición de ∀x.

Lo mismo vale para ∃xψ.

El alcance es la fórmula sobre la que opera el cuantificador.

No incluye al propio cuantificador.

## 14.2. Un contraste esencial

En:

> **∃x(Axy ∧ Bx)**

el alcance de ∃x es:

> Axy ∧ Bx.

En:

> **∃xAxy ∧ Bx**

el alcance de ∃x es solamente:

> Axy.

En la segunda fórmula, Bx queda fuera del alcance.

Los paréntesis cambian la estructura, no son una decoración.

## 14.3. El alcance en el ejemplo complejo

En:

> ¬∃x∃y(∀z(∃wAzw → Ayz) ∧ Axy),

tenemos:

| Cuantificador | Alcance |
|---|---|
| ∃w | Azw |
| ∀z | ∃wAzw → Ayz |
| ∃y | ∀z(∃wAzw → Ayz) ∧ Axy |
| ∃x | ∃y(∀z(∃wAzw → Ayz) ∧ Axy) |

La negación externa no está en el alcance de estos cuantificadores. Es la operación que se aplica a toda la fórmula existencial.

## 14.4. Apariciones distintas del mismo cuantificador

Consideremos:

> **∀xAx ∧ ∀xBx.**

Hay dos apariciones de ∀x.

- La primera tiene como alcance Ax.
- La segunda tiene como alcance Bx.

No hay un único cuantificador que controle toda la fórmula.

Por eso hablamos del alcance de **una aparición particular** del cuantificador.

# 15. Variables libres y ligadas

## 15.1. La distinción se aplica a apariciones

Es fundamental hablar de **apariciones de una variable**, no solamente de la letra en general.

En una misma fórmula, x puede tener una aparición libre y otra ligada.

Por ejemplo:

> **Ax ∧ ∃xBx.**

- La x de Ax está libre.
- La x de Bx está ligada por ∃x.

No hay contradicción. Son apariciones distintas.

La x que forma parte del propio símbolo ∃x indica qué variable cuantifica. Al clasificar apariciones libres y ligadas, nos referimos a las apariciones en los términos de la fórmula.

## 15.2. Definición de aparición libre

**Definición 3 a.** Una aparición de x está libre si no cae dentro del alcance de un cuantificador ∀x o ∃x que pueda ligarla.

El cuantificador debe ser de la misma variable.

En:

> **∀yAxy**

la aparición de y está ligada, pero la aparición de x está libre.

Estar dentro del alcance de algún cuantificador no alcanza. Tiene que ser el cuantificador correspondiente.

## 15.3. Definición de ligadura

**Definición 3 b.** Si ∀xψ o ∃xψ es una subfórmula y una aparición de x está libre en ψ, esa aparición queda ligada por el cuantificador que se agrega.

La condición “está libre en ψ” resuelve qué sucede cuando se reutiliza la misma variable en cuantificadores anidados.

Consideremos:

> **∀x(Ax ∧ ∃xBx).**

La x de Ax está ligada por el universal externo.

La x de Bx está ligada por el existencial interno.

Aunque Bx está dentro del alcance del universal, su x ya está ligada por el existencial. El universal externo no la vuelve a ligar.

En la práctica, **rige el cuantificador correspondiente más interno**.

## 15.4. Renombrar para facilitar la lectura

La fórmula anterior puede escribirse más claramente como:

> **∀x(Ax ∧ ∃yBy).**

Ahora se ve que:

- todos los individuos satisfacen A;
- existe algún individuo que satisface B.

El individuo que satisface B no tiene que ser el mismo que estamos considerando para A.

Renombrar variables ligadas conserva el significado cuando se hace de manera consistente y sin capturar otras apariciones.

No consiste en reemplazar indiscriminadamente todas las letras iguales.

## 15.5. Cuantificación vacua

En:

> **∀xAy**

el cuantificador no liga ninguna aparición de x.

Se trata de una **cuantificación vacua**.

En dominios no vacíos:

> ∀xAy

y:

> ∃xAy

tienen la misma interpretación que Ay.

La condición Ay no depende de x. Recorrer valores de x no cambia nada.

Esto no hace que Ay deje de ser una fórmula abierta: y sigue libre.

## 15.6. Cómo calcular las variables libres

Podemos definir recursivamente el conjunto de variables libres, que abreviaremos como **VL**.

- En una atómica, son las variables que aparecen como argumentos.
- Negar una fórmula no cambia sus variables libres.
- En una conectiva binaria, reunimos las variables libres de sus dos componentes.
- En ∀xϕ o ∃xϕ, quitamos x del conjunto de variables libres de ϕ.

Por ejemplo:

> VL(Axy) = {x, y}.

> VL(∃xAxy) = {y}.

> VL(∃xAxy ∧ Bx) = {x, y}.

> VL(∃x(Axy ∧ Bx)) = {y}.

Esta forma de cálculo ayuda a controlar fórmulas largas.

# 16. Fórmulas abiertas y oraciones

## 16.1. Definición de oración

**Definición 4.** Una **oración** es una fórmula que no tiene variables libres.

También se la llama **fórmula cerrada**.

Una fórmula que contiene variables libres es una **fórmula abierta** o **función proposicional**.

Ejemplos:

| Fórmula | Variables libres | Clasificación |
|---|---|---|
| Aa | Ninguna | Oración |
| Ax | x | Abierta |
| ∀xAx | Ninguna | Oración |
| ∀xAy | y | Abierta |
| Ax ∧ ∃xBx | x | Abierta |
| ∀x(Ax ∧ ∃xBx) | Ninguna | Oración |

## 16.2. Una fórmula abierta puede expresar una propiedad

Con:

> Tx: x es maestro.  
> Fx: x es feliz,

la fórmula:

> **Tx → Fx**

puede leerse:

> Si equis es maestro, entonces equis es feliz.

No hemos determinado el individuo correspondiente a x.

Al sustituir x por una constante j, obtenemos:

> **Tj → Fj.**

Ahora hablamos de un individuo determinado.

Una fórmula abierta con una variable libre puede funcionar como una condición sobre individuos. Una fórmula con varias variables libres puede expresar una condición sobre varios individuos.

## 16.3. Un ejemplo de relación expresada por una fórmula compleja

Con Axy para “x admira a y”:

> **∀z(Axz → Ayz)**

dice:

> Ye admira a todos aquellos a quienes equis admira.

x e y están libres. z está ligada.

Si reemplazamos x por p, que nombra a Pedro, e y por j, que nombra a Juan:

> **∀z(Apz → Ajz).**

Lectura:

> Juan admira a todos aquellos a quienes Pedro admira.

La fórmula abierta inicial expresa una relación entre x e y, aunque no sea una fórmula atómica.

## 16.4. Una precisión sobre las funciones proposicionales

Podemos pensar una fórmula abierta como un esquema que produce oraciones al sustituir sus variables libres por constantes.

En ese sentido, Tx → Fx asigna a cada constante c la oración:

> Tc → Fc.

Pero no debemos confundir los nombres con los objetos nombrados. Un dominio puede contener objetos sin nombre. La semántica mediante asignaciones permitirá evaluar fórmulas abiertas directamente respecto de individuos, sin exigir una constante para cada uno.

# 17. Sustitución

## 17.1. Qué significa la notación

La expresión:

> **[c/x]ϕ**

se lee:

> Sustituir c por x en fi.

Más precisamente:

> Reemplazar todas las apariciones libres de x en ϕ por la constante c.

El orden es:

- antes de la barra: lo que introducimos;
- después de la barra: lo que reemplazamos.

No se reemplazan las apariciones ligadas de x.

## 17.2. Ejemplos completos

| Fórmula original | Resultado de [c/x] |
|---|---|
| Axy | Acy |
| Axx | Acc |
| ∀xAxx | ∀xAxx |
| Ay | Ay |
| Acx | Acc |
| Axx ∧ ∃xBx | Acc ∧ ∃xBx |
| ∀xBy | ∀xBy |
| ∃x∃yAxy → Bx | ∃x∃yAxy → Bc |
| ∀x∀yAyy → Bx | ∀x∀yAyy → Bc |

Veamos los casos más importantes.

En Axx, ambas apariciones están libres. Se reemplazan las dos.

En ∀xAxx, ambas apariciones están ligadas. No cambia nada.

En Axx ∧ ∃xBx, se reemplazan las apariciones del primer conyunto, pero no la de Bx.

En ∃x∃yAxy → Bx, la x de Bx está fuera del alcance del existencial. Por eso se reemplaza.

## 17.3. Práctica LPO 2.2.1.4

Consigna:

> Decidí si la sustitución propuesta reemplaza correctamente todas y solo las apariciones libres de x por c.

### Caso 1

Original:

> ∀xAx.

Propuesta:

> ∀xAc.

**Incorrecta.** La x de Ax está ligada. El resultado correcto es ∀xAx.

### Caso 2

Original:

> ¬∃x(Fx ∧ Gx) → Gx.

Propuesta:

> ¬∃x(Fx ∧ Gx) → Gc.

**Correcta.** Solo la última x está libre.

### Caso 3

Original:

> (Fx ∧ Gx) → Gx.

Propuesta:

> (Fx ∧ Gx) → Gc.

**Incorrecta.** Las tres apariciones están libres. El resultado es:

> **(Fc ∧ Gc) → Gc.**

### Caso 4

Original:

> ∀x∀y(Axy → Ayx) ∧ ¬Fx.

Propuesta:

> ∀x∀y(Axy → Ayx) ∧ ¬Fc.

**Correcta.** La x de Fx está libre y las otras están ligadas.

## 17.4. Sustituir una variable requiere cuidar la captura

También podemos considerar expresiones como [y/x]ϕ o [x/c]ϕ. Sin embargo, al introducir variables aparece un problema adicional.

Partamos de:

> ∃yAxy.

La x está libre.

Si reemplazamos directamente x por y, obtenemos:

> ∃yAyy.

La nueva y queda ligada por el cuantificador. Se ha producido una **captura de variable**.

La fórmula original expresa una condición sobre un individuo todavía no determinado. La nueva afirma que alguien se relaciona consigo mismo. El significado cambió.

Para evitarlo, primero podemos renombrar la variable ligada:

> ∃zAxz.

Después sustituimos x por y:

> ∃zAyz.

La nueva y queda libre.

La regla práctica es:

> Antes de introducir una variable mediante sustitución, verificá que ningún cuantificador vaya a ligarla accidentalmente.

# 18. Práctica completa de análisis sintáctico

Para cada fórmula, identificaremos:

1. El signo principal.
2. El alcance de los cuantificadores.
3. Las variables libres.
4. Si es una oración.

Antes de leer la respuesta, intentá hacer el análisis.

## i. ∃x(Axy ∧ Bx)

Signo principal: ∃x.

Alcance: Axy ∧ Bx.

Variable libre: y.

No es una oración.

## ii. ∃xAxy ∧ Bx

Signo principal: ∧.

Alcance de ∃x: Axy.

Variables libres: x e y.

La x de Bx queda libre. No es una oración.

## iii. ∃x∃yAxy → Bx

Signo principal: →.

Alcances:

- ∃x: ∃yAxy.
- ∃y: Axy.

Variable libre: x, por su aparición en Bx.

No es una oración.

## iv. ∃x(∃yAxy → Bx)

Signo principal: ∃x.

Alcances:

- ∃x: ∃yAxy → Bx.
- ∃y: Axy.

No tiene variables libres.

Es una oración.

## v. ¬∃x∃yAxy → Bx

Signo principal: →.

Los cuantificadores afectan al antecedente negado, pero no a Bx.

Variable libre: x.

No es una oración.

La negación que aparece al comienzo no es el signo principal de toda la fórmula.

## vi. ∀x¬∃yAxy

Signo principal: ∀x.

Alcances:

- ∀x: ¬∃yAxy.
- ∃y: Axy.

No tiene variables libres.

Es una oración.

## vii. ¬Bx → (¬∀y(¬Axy ∨ Bx) → Cy)

Signo principal: el primer →, que conecta ¬Bx con el condicional entre paréntesis.

Alcance de ∀y:

> ¬Axy ∨ Bx.

Variables libres: x e y.

La y de Axy está ligada. La y de Cy está libre porque queda fuera del alcance.

No es una oración.

## viii. ∃x(Axy ∨ By)

Signo principal: ∃x.

Alcance: Axy ∨ By.

Variable libre: y.

No es una oración.

## ix. ∃xAxx ∨ ∃yBy

Signo principal: ∨.

Alcances:

- ∃x: Axx.
- ∃y: By.

No tiene variables libres.

Es una oración.

## x. ∃x(∃yAxy ∨ By)

Signo principal: ∃x.

Alcances:

- ∃x: ∃yAxy ∨ By.
- ∃y: Axy.

Variable libre: y, por su aparición en By.

No es una oración.

## xi. ∀x∀y((Axy ∧ By) → ∃wCxw)

Signo principal: ∀x.

Alcances:

- ∀x: ∀y((Axy ∧ By) → ∃wCxw).
- ∀y: (Axy ∧ By) → ∃wCxw.
- ∃w: Cxw.

No tiene variables libres.

Es una oración.

## xii. ∀x(∀yAyx → By)

Signo principal: ∀x.

Alcances:

- ∀x: ∀yAyx → By.
- ∀y: Ayx.

Variable libre: y, por su aparición en By.

No es una oración.

## xiii. ∀x∀yAyy → Bx

Signo principal: →.

Alcances:

- ∀x: ∀yAyy.
- ∀y: Ayy.

El universal sobre x es vacuo en el antecedente.

La x de Bx está libre.

No es una oración.

# 19. Comprobar que entendiste las distinciones

## 19.1. Práctica LPO 2.2.1.2

### a. Un argumento válido en lógica proposicional puede volverse inválido al reemplazar uniformemente sus atómicas por fórmulas de predicados

**Falso**, si hablamos de una sustitución uniforme que conserva la estructura.

Las conectivas mantienen sus condiciones de verdad.

Un esquema como:

> p; p → q; por lo tanto, q

sigue siendo válido si p y q se reemplazan uniformemente por oraciones de predicados.

Por ejemplo:

> Ha; Ha → Ma; por lo tanto, Ma.

### b. Toda fórmula de predicados es una oración

**Falso.**

Ax es una fórmula, pero no una oración: x está libre.

### c. En ∃xPax ∧ (∀yPy ∧ Ay), el alcance de ∀y es Py ∧ Ay

**Falso.**

El alcance es solamente Py.

La y de Ay está libre.

Para obtener el alcance propuesto habría que escribir:

> ∃xPax ∧ ∀y(Py ∧ Ay).

### d. Para estar ligada por un cuantificador, basta con aparecer bajo su alcance

**Falso.**

Debe corresponder la variable y hay que considerar los cuantificadores internos.

En ∀yAxy, x está dentro del alcance, pero permanece libre.

En ∀x(Ax ∧ ∃xBx), la x de Bx está dentro del alcance del universal, pero está ligada por el existencial interno.

## 19.2. Práctica LPO 2.2.1.3 e

Consigna:

> ¿Cuántas subfórmulas tiene ∀x∃yRxx? ¿Es Rx una subfórmula?

Tiene tres subfórmulas:

1. ∀x∃yRxx.
2. ∃yRxx.
3. Rxx.

Rx no es una subfórmula si R es binario: le falta un argumento.

El cuantificador ∃y es vacuo. La fórmula completa es una oración porque x queda ligada por ∀x.

# 20. Profundidad cuantificacional

## 20.1. Qué mide

La **profundidad cuantificacional** mide la mayor cantidad de cuantificadores anidados en una rama de la construcción de la fórmula.

No es simplemente la cantidad total de cuantificadores.

Por ejemplo:

> **∃x∀yRxy**

tiene profundidad dos.

También:

> **∃x(∀yRxy ∧ ∃zSxz)**

tiene profundidad dos.

La segunda contiene tres cuantificadores en total, pero ninguna rama pasa por los tres.

Desde ∃x, una rama pasa por ∀y y otra por ∃z.

## 20.2. Definición recursiva

Llamemos d(ϕ) a la profundidad cuantificacional de ϕ.

1. Si ϕ es atómica, d(ϕ) = 0.
2. d(¬ϕ) = d(ϕ).
3. Para una conectiva binaria, tomamos el máximo de las profundidades de sus componentes.
4. d(∀xϕ) = 1 + d(ϕ).
5. d(∃xϕ) = 1 + d(ϕ).

Ejemplos:

| Fórmula | Profundidad |
|---|---:|
| Ax | 0 |
| ∀xAx | 1 |
| ∀xAx ∧ ∃yBy | 1 |
| ∀x∃yAxy | 2 |
| ∃x(∀yRxy ∧ ∃zSxz) | 2 |
| ∀x∃y∀zRxyz | 3 |

Esta es la definición precisa solicitada en el **ejercicio de profundidad cuantificacional**.

## 20.3. Diferencia con contar cuantificadores

La práctica **LPO 2.2.1.6 a** pide definir recursivamente la cantidad de cuantificadores.

Si llamamos q(ϕ) a esa cantidad:

- Una atómica tiene cero.
- La negación conserva la cantidad.
- Una conectiva binaria suma las cantidades de sus componentes.
- Cada cuantificador agrega uno.

La diferencia está en la conectiva binaria:

> Para profundidad tomamos el máximo.  
> Para cantidad total sumamos.

# 21. Otras expresiones cuantificadoras

## 21.1. Expresiones universales y existenciales

En muchos contextos podemos tratar como universales:

> todos;  
> cada uno;  
> cualquier individuo.

Y como existenciales:

> alguien;  
> existe;  
> hay;  
> al menos uno;  
> uno o más;  
> ciertos individuos.

“Unos pocos” también puede analizarse inicialmente con un existencial, conservando que hay individuos con la propiedad, aunque esa representación no expresa el matiz de una cantidad pequeña.

Las expresiones “algo”, “nada” y “todo” se analizan de manera semejante, pero hay que prestar atención al dominio.

## 21.2. Todo está expuesto al deterioro

Dominio:

> Las cosas de la Tierra.

Diccionario:

> Vx: x está expuesto al deterioro.

Traducción:

> **∀xVx.**

Si cambiamos el dominio, podemos necesitar una restricción explícita.

## 21.3. Juan le dio algo a Pedro

Supongamos un dominio mixto de personas y cosas:

> Cx: x es una cosa.  
> Dxyz: x dio y a z.  
> j: Juan.  
> p: Pedro.

Traducción:

> **∃x(Cx ∧ Djxp).**

Lectura:

> Existe al menos una cosa que Juan dio a Pedro.

La fórmula:

> ∃xDjxp

también recorrería las personas del dominio. No expresaría por sí sola que lo dado es una cosa.

## 21.4. Todos le dieron algo a Pedro

Con el mismo dominio mixto, agregamos:

> Px: x es una persona.

Traducción:

> **∀y(Py → ∃x(Cx ∧ Dyxp)).**

Lectura:

> Para cada persona ye, existe al menos una cosa equis que ye dio a Pedro.

La fórmula:

> ∀y∃x(Cx ∧ Dyxp)

diría que cada objeto del dominio —incluidas las cosas— dio algo a Pedro.

Por eso restringimos también el universal.

Esta misma traducción sirve para:

> Todas las personas dieron a Pedro una o más cosas.

## 21.5. La regla de las restricciones

Si queremos restringir un universal a los A:

> **∀x(Ax → …).**

Si queremos restringir un existencial a los A:

> **∃x(Ax ∧ …).**

No es una convención arbitraria. Sigue de la diferencia entre:

- afirmar algo de cada individuo que pertenece a una clase;
- encontrar un individuo que pertenece a esa clase y cumple una condición.

## 21.6. Juan no le dio nada a Pedro

Traducción:

> **¬∃x(Cx ∧ Djxp).**

Lectura:

> No existe ninguna cosa que Juan haya dado a Pedro.

La negación afecta a la existencia completa.

# 22. El artículo indefinido

## 22.1. Uso existencial de un y una

> Juan le dio un libro a Pedro.

Agregamos:

> Lx: x es un libro.

Traducción:

> **∃x(Lx ∧ Djxp).**

La fórmula exige al menos un libro. No afirma que haya sido exactamente uno.

Lo mismo sucede con:

> Juan le dio una cosa a Pedro.

Traducción:

> **∃x(Cx ∧ Djxp).**

En el lenguaje cotidiano, “un libro” puede sugerir que se entregó uno solo. Pero esa sugerencia no siempre forma parte de las condiciones de verdad.

Por ejemplo:

> ¿Tenés una lapicera?

normalmente pregunta si tenés al menos una. Tener dos no vuelve negativa la respuesta.

Para afirmar “exactamente uno” necesitaremos herramientas de identidad.

## 22.2. Uso genérico

Comparemos:

> Una ballena es un mamífero.

Aquí “una ballena” no suele introducir la existencia de una ballena particular. Expresa una afirmación general sobre las ballenas.

Dominio:

> Criaturas vivientes.

Diccionario:

> Bx: x es una ballena.  
> Mx: x es un mamífero.

Traducción:

> **∀x(Bx → Mx).**

Lectura:

> Toda ballena es un mamífero.

Por eso no hay una correspondencia automática entre la palabra “un” y el cuantificador existencial.

Hay que distinguir el uso existencial del genérico.

# 23. Límites de la traducción

No todas las expresiones cuantificadoras del lenguaje natural tienen una traducción general adecuada en la lógica de primer orden estándar.

Dos ejemplos son:

> Muchos A son B.

> La mayoría de los A son B.

“Muchos” depende de un criterio contextual de cantidad. “La mayoría” compara cantidades y, sobre dominios arbitrarios, no se expresa en general mediante los cuantificadores ordinarios ∀ y ∃.

Esto no significa que jamás podamos representar una afirmación de mayoría en un caso particular. En un dominio finito de tamaño fijado podemos construir fórmulas que expresen determinadas cantidades. Pero no disponemos de una traducción uniforme general que capture “la mayoría” para cualquier dominio.

No conviene reemplazarla simplemente por “algunos”, porque eso pierde una parte central de lo afirmado.

# 24. Cláusulas relativas y lecturas genéricas

## 24.1. Quien llega tarde debe ser castigado

Dominio: personas.

> Tx: x llega tarde.  
> Cx: x debe ser castigado.

Traducción:

> **∀x(Tx → Cx).**

Lectura:

> Toda persona que llega tarde debe ser castigada.

## 24.2. Quienes sean niños y lleguen tarde deben ser castigados

Agregamos:

> Nx: x es niño.

Traducción:

> **∀x((Nx ∧ Tx) → Cx).**

También podemos escribir:

> **∀x(Nx → (Tx → Cx)).**

La equivalencia utiliza una regla proposicional:

> (ϕ ∧ ψ) → χ

equivale a:

> ϕ → (ψ → χ).

En ambos casos, ser niño y llegar tarde son conjuntamente suficientes para la obligación de castigo.

## 24.3. Alguien que y alguien, que

Comparemos:

> Alguien que llega tarde debe ser castigado.

> Alguien, que llega tarde, debe ser castigado.

La primera puede tener una **lectura genérica**:

> Cualquier persona que llegue tarde debe ser castigada.

En esa lectura:

> **∀x(Tx → Cx).**

La segunda presenta una persona y agrega que llega tarde:

> **∃x(Tx ∧ Cx).**

Lectura:

> Hay alguien que llega tarde y debe ser castigado.

Sin embargo, el contexto sigue siendo decisivo. “Alguien que llega tarde debe ser castigado” también puede tener una lectura existencial en una situación particular. La presencia o ausencia de comas ayuda, pero no sustituye la interpretación.

La práctica correcta es:

> Primero reformulá la oración en palabras inequívocas. Después elegí el cuantificador.

# 25. Pronombres y cuantificación

## 25.1. Todos se admiran a sí mismos

Con un dominio de personas:

> **∀xAxx.**

Lectura:

> Cada persona se admira a sí misma.

Con un dominio mixto y Hx para “x es una persona”:

> **∀x(Hx → Axx).**

Repetimos la variable porque el sujeto y el objeto de la admiración son el mismo individuo.

## 25.2. Juan tiene un gato al cual mima

Dominio: personas y animales.

> Txy: x tiene y.  
> Gx: x es un gato.  
> Mxy: x mima a y.  
> j: Juan.

Traducción:

> **∃x(Tjx ∧ Gx ∧ Mjx).**

Lectura:

> Existe un individuo que es gato, Juan lo tiene y Juan lo mima.

La misma variable x representa al gato en todos los componentes.

No basta con afirmar que Juan tiene algún gato y mima a algún individuo. Hay que conservar que mima al gato mencionado.

## 25.3. Todo hombre que visita Nueva York gusta de ella

Dominio: personas y ciudades.

> Hx: x es una persona.  
> Vxy: x visita y.  
> Gxy: x gusta de y.  
> n: Nueva York.

Traducción:

> **∀x((Hx ∧ Vxn) → Gxn).**

“Ella” se refiere a Nueva York. La constante n permanece en el consecuente.

## 25.4. Quien desee mucho algo lo obtendrá

Dominio: personas y cosas.

> Px: x es una persona.  
> Cx: x es una cosa.  
> Dxy: x desea mucho y.  
> Oxy: x obtendrá y.

Un intento incorrecto sería:

> **∀x((Px ∧ ∃y(Cy ∧ Dxy)) → Oxy).**

¿Por qué falla?

El existencial sobre y aparece dentro del antecedente. Su alcance termina allí.

La y de Oxy está libre. No queda vinculada con la cosa deseada.

### Un segundo intento que tampoco funciona

Podríamos intentar:

> ∀x(Px ∧ ∃y(Cy ∧ (Dxy → Oxy))).

Además de atribuir a todos los objetos la condición de persona, exige solamente que para cada uno exista una cosa respecto de la cual se cumpla el condicional.

Eso puede satisfacerse eligiendo una cosa que la persona no desea. El antecedente sería falso.

Incluso cambiando la conjunción externa por un condicional, el existencial seguiría siendo insuficiente.

### La reformulación correcta

Reescribimos:

> Para toda persona y para toda cosa, si la persona desea mucho esa cosa, entonces la obtendrá.

Traducción:

> **∀x(Px → ∀y(Cy → (Dxy → Oxy))).**

También:

> **∀x∀y((Px ∧ Cy ∧ Dxy) → Oxy).**

Y:

> **∀y(Cy → ∀x(Px → (Dxy → Oxy))).**

Las tres expresan la misma condición.

La palabra “algo” terminó representada mediante una universal porque funciona dentro de una regla general:

> Cualquier cosa que una persona desee mucho será obtenida por ella.

La traducción no puede decidirse palabra por palabra sin considerar la oración completa.

# 26. Traducción modular de oraciones complejas

## 26.1. Todos admiran a alguien que admira a todos

Dominio: personas.

> Axy: x admira a y.

Construimos la traducción por módulos.

**Ye admira a todos:**

> ∀zAyz.

**Equis admira a ye, y ye admira a todos:**

> Axy ∧ ∀zAyz.

**Existe una persona ye a la que equis admira y que admira a todos:**

> ∃y(Axy ∧ ∀zAyz).

**Para cada equis existe una persona así:**

> **∀x∃y(Axy ∧ ∀zAyz).**

La persona admirada puede variar según x. Pero cada testigo y debe satisfacer las dos condiciones:

1. x admira a y;
2. y admira a todos.

## 26.2. Nadie admira a alguien que admira a todos los que admiran a alguien

Esta oración es más compleja. Conviene evitar traducirla de una sola vez.

Primero:

> Zeta admira a alguien.

Traducción:

> ∃wAzw.

Después:

> Ye admira a todos los que admiran a alguien.

Traducción:

> ∀z(∃wAzw → Ayz).

Es un universal restringido. Si z admira a alguien, y debe admirar a z.

Ahora:

> Equis admira a ye, y ye admira a todos los que admiran a alguien.

Traducción:

> Axy ∧ ∀z(∃wAzw → Ayz).

Finalmente negamos que exista una pareja x, y con esa condición:

> **¬∃x∃y(Axy ∧ ∀z(∃wAzw → Ayz)).**

Por conmutatividad de la conjunción, también:

> **¬∃x∃y(∀z(∃wAzw → Ayz) ∧ Axy).**

Esta es la fórmula cuyo árbol analizamos anteriormente.

El condicional dentro de ∀z es indispensable. La expresión “todos los que admiran a alguien” restringe la clase relevante; no afirma que todas las personas admiren a alguien.

# 27. Método práctico para traducir

Podés seguir esta secuencia.

1. **Reformulá la oración.** Aclará pronombres, usos genéricos y ambigüedades.
2. **Fijá el dominio.** Incluí los tipos de individuos necesarios.
3. **Escribí el diccionario.** Indicá aridad y orden de los argumentos.
4. **Identificá la operación principal.** ¿Es una negación, un condicional, una universal, una existencial?
5. **Construí desde las partes pequeñas.** Especialmente en las cláusulas relativas.
6. **Controlá las restricciones.** Universal con condicional; existencial con conjunción.
7. **Revisá el alcance.** Cada pronombre retomado mediante una variable debe quedar bajo el cuantificador correspondiente.
8. **Buscá variables libres.** Una traducción de una afirmación completa normalmente debe ser una oración.
9. **Leé tu fórmula en español.** Comprobá si dice lo que querías.
10. **Probá un caso que distinga tu fórmula de una alternativa.** Por ejemplo, un dominio sin maestros o una cadena de admiraciones sin admirador común.

Este último paso suele descubrir errores que pasan inadvertidos al mirar solamente los símbolos.

# 28. Práctica extensa de traducción

En estas actividades se incluyen las lecturas necesarias para que puedas practicar sin otro material. Los diccionarios son locales: una misma letra puede representar otra propiedad en una actividad diferente.

## i. Todo es dulce o amargo

Dominio: cosas consideradas.

> Dx: x es dulce.  
> Ax: x es amargo.

Traducción:

> **∀x(Dx ∨ Ax).**

Lectura:

> Cada cosa es dulce o amarga.

No exige que todas pertenezcan a la misma categoría.

## ii. O bien todo es dulce, o bien todo es amargo

Con el mismo diccionario:

> **(∀xDx) ∨ (∀xAx).**

Lectura:

> Todas las cosas son dulces, o todas las cosas son amargas.

No equivale a la anterior.

Si una cosa es dulce y otra amarga, la primera fórmula puede ser verdadera y la segunda falsa.

La disyunción ∨ es inclusiva. Si el contexto exigiera exclusión entre las alternativas, habría que expresarla adicionalmente.

## iii. Una ballena es un mamífero

Lectura genérica:

> **∀x(Bx → Mx).**

Bx: ballena. Mx: mamífero.

## iv. Teodoro es una ballena

Con t para Teodoro:

> **Bt.**

No contiene cuantificación.

## v. Ana María tiene una bicicleta nueva

Dominio: personas y objetos.

> Bx: x es una bicicleta.  
> Nx: x es nueva.  
> Txy: x tiene y.  
> a: Ana María.

Traducción:

> **∃x(Bx ∧ Nx ∧ Tax).**

Hay un mismo objeto que es bicicleta, es nuevo y es tenido por Ana María.

## vi. Este hombre es propietario de un automóvil grande

Tomamos h como el individuo señalado por “este hombre”.

> Cx: x es un automóvil.  
> Gx: x es grande.  
> Pxy: x es propietario de y.

Traducción:

> **∃x(Cx ∧ Gx ∧ Phx).**

La identificación del individuo como hombre se toma aquí como parte de la expresión contextual. Si queremos afirmarla explícitamente, podemos agregar Hh.

## vii. Todos aman a alguien

Dominio: personas.

> **∀x∃yAxy.**

Cada persona tiene algún objeto de amor, que puede variar de una persona a otra.

## viii. Alguien es amado por todos

Dominio: personas.

> **∃y∀xAxy.**

Existe una misma persona amada por todos.

## ix. Elsie no recibió nada de parte de Carlos

Dominio: personas y cosas.

> Cx: x es una cosa.  
> Rxyz: x recibió y de parte de z.  
> e: Elsie.  
> c: Carlos.

Traducción:

> **¬∃x(Cx ∧ Rexc).**

No existe ninguna cosa que Elsie haya recibido de Carlos.

## x. Lina recibió un regalo de parte de Juan, pero no recibió algo de parte de Pedro

Dominio: personas y cosas.

> Gx: x es un regalo.  
> Cx: x es una cosa.  
> Rxyz: x recibió y de parte de z.  
> l: Lina; j: Juan; p: Pedro.

En la lectura de “no recibió algo” como “no recibió nada”:

> **∃x(Gx ∧ Rlxj) ∧ ¬∃y(Cy ∧ Rlyp).**

Lectura:

> Recibió al menos un regalo de Juan y no recibió ninguna cosa de Pedro.

La expresión puede ser ambigua. Si quisiera decirse que existe una cosa determinada que no recibió de Pedro, el segundo componente sería:

> ∃y(Cy ∧ ¬Rlyp).

Esta última fórmula es mucho más débil: puede ser verdadera aunque haya recibido muchas otras cosas de Pedro.

## xi. Alguien robó o tomó prestada la bicicleta nueva de María

Dominio: personas y objetos.

> Px: x es una persona.  
> Rxy: x robó y.  
> Txy: x tomó prestado y.  
> b: la nueva bicicleta de María.

Traducción:

> **∃x(Px ∧ (Rxb ∨ Txb)).**

Una misma persona satisface al menos una de las alternativas.

## xvii. Si Juan es dueño de un perro, nunca se lo mostró a nadie

Dominio: personas y animales.

> Dx: x es un perro.  
> Pxy: x es dueño de y.  
> Hy: y es una persona.  
> Mxyz: x mostró alguna vez y a z.  
> j: Juan.

En la lectura general que se aplica a cada perro de Juan:

> **∀x((Dx ∧ Pjx) → ¬∃y(Hy ∧ Mjxy)).**

Lectura:

> Cada perro del que Juan es dueño es un perro que Juan nunca mostró a ninguna persona.

El contenido temporal de “nunca” se incorpora aquí mediante “no mostró alguna vez”. No estamos introduciendo operadores de lógica temporal.

## xviii. Haroldo tiene una esposa hermosa, pero ella le odia

Dominio: personas.

> Exy: y es esposa de x.  
> Bx: x es hermosa.  
> Oxy: x odia a y.  
> h: Haroldo.

Traducción:

> **∃x(Ehx ∧ Bx ∧ Oxh).**

La persona que es esposa y hermosa es la misma que odia a Haroldo.

La fórmula no afirma por sí sola que Haroldo tenga exactamente una esposa.

## xix. Nadie vive en Urk no habiendo nacido allí

Dominio: personas y lugares.

> Px: x es persona.  
> Vxy: x vive en y.  
> Nxy: x nació en y.  
> u: Urk.

Traducción:

> **¬∃x(Px ∧ Vxu ∧ ¬Nxu).**

Equivalente:

> **∀x((Px ∧ Vxu) → Nxu).**

Lectura:

> Toda persona que vive en Urk nació allí.

## xx. Juan le pidió prestado un libro a Pedro, pero no se lo devolvió

Dominio: personas y libros.

> Lx: x es un libro.  
> Pxyz: x pidió prestado y a z.  
> Dxyz: x devolvió y a z.  
> j: Juan; p: Pedro.

Traducción:

> **∃x(Lx ∧ Pjxp ∧ ¬Djxp).**

El libro no devuelto es el mismo libro pedido prestado.

## xxi. Algunas personas son agradables con sus jefes, aunque hayan sido ofendidas por ellos

Dominio: personas.

> Jxy: x es jefe de y.  
> Axy: x es agradable con y.  
> Oxy: x ofendió a y.

Una lectura mínima, respecto de algún jefe, se representa así:

> **∃x∃y(Jyx ∧ Axy ∧ Oyx).**

Lectura:

> Hay una persona y un jefe suyo tales que la persona es agradable con ese jefe, aunque el jefe la ofendió.

Si se exige una lectura respecto de **todos sus jefes**, podemos expresar:

> **∃x(∃yJyx ∧ ∀y(Jyx → (Axy ∧ Oyx))).**

Lectura:

> Existe una persona que tiene al menos un jefe y es agradable con cada uno de sus jefes, habiendo sido ofendida por cada uno.

La primera fórmula no exige esa generalización. La segunda sí. El plural y el contexto deben orientar la lectura.

## xxii. Todo aquel que promete cualquier cosa debe hacerla

Dominio: personas y cosas.

> Px: x es una persona.  
> Cy: y es una cosa o acción prometida.  
> Rxy: x promete y.  
> Hxy: x debe hacer y.

Traducción:

> **∀x∀y((Px ∧ Cy ∧ Rxy) → Hxy).**

Cada promesa queda vinculada con aquello que debe hacerse.

## xxiii. Las personas que viven en Amherst o cerca de Amherst tienen su propio automóvil

Dominio: personas, lugares y automóviles.

> Px: x es una persona.  
> Vxy: x vive en y.  
> Cxy: x vive cerca de y.  
> Ax: x es automóvil.  
> Txy: x es propietario de y.  
> a: Amherst.

Traducción:

> **∀x((Px ∧ (Vxa ∨ Cxa)) → ∃y(Ay ∧ Txy)).**

“Su propio” se representa mediante la relación de propiedad, conservando que el automóvil pertenece a la persona considerada.

## xxiv. Si tú ves a cualquiera, no debes entregarle ninguna carta

Dominio: personas y cartas.

> Px: x es una persona.  
> Cx: x es una carta.  
> Vxy: x ve a y.  
> Exyz: x debe entregar y a z.  
> t: tú.

Traducción:

> **∀x((Px ∧ Vtx) → ¬∃y(Cy ∧ Etyx)).**

Lectura:

> Para cada persona que veas, no existe una carta que debas entregarle.

La prohibición de entrega está aquí incorporada en la interpretación del predicado. Un análisis deóntico más fino podría distinguir “no debés entregar” de “no es obligatorio entregar”.

## xxv. Si Pedro tiene burros, los golpea

Dominio: personas y animales.

> Bx: x es un burro.  
> Txy: x tiene y.  
> Gxy: x golpea a y.  
> p: Pedro.

Traducción:

> **∀x((Bx ∧ Tpx) → Gpx).**

Lectura:

> Pedro golpea a cada burro que tiene.

No escribimos un existencial que termine en el antecedente dejando libre al pronombre del consecuente.

## xxvi. Quien no es dueño de un automóvil es dueño de una motocicleta

Dominio: personas y vehículos.

> Px: x es una persona.  
> Cx: x es automóvil.  
> Mx: x es motocicleta.  
> Txy: x es dueño de y.

Traducción:

> **∀x((Px ∧ ¬∃y(Cy ∧ Txy)) → ∃z(Mz ∧ Txz)).**

Lectura:

> Cada persona que no tiene ningún automóvil tiene al menos una motocicleta.

## xxvii. Si todo aquel que no puede hacer un movimiento ha perdido, entonces yo he perdido

Dominio: personas.

> Mx: x puede hacer un movimiento.  
> Hx: x ha perdido.  
> i: yo.

Traducción:

> **(∀x(¬Mx → Hx)) → Hi.**

La operación principal es un condicional.

Su antecedente es una universal completa.

## xxviii. Alguien pidió prestada una motocicleta y la está usando

Dominio: personas y objetos.

> Px: x es persona.  
> My: y es motocicleta.  
> Bxy: x pidió prestado y.  
> Uxy: x está usando y.

Traducción:

> **∃x∃y(Px ∧ My ∧ Bxy ∧ Uxy).**

La motocicleta usada es la misma que fue pedida prestada.

## xxix. Alguien pidió prestada una motocicleta a alguna persona y no se la devolvió

Dominio: personas y objetos.

> Px: x es persona.  
> My: y es motocicleta.  
> Bxyz: x pidió prestado y a z.  
> Dxyz: x devolvió y a z.

Traducción:

> **∃x∃y∃z(Px ∧ My ∧ Pz ∧ Bxyz ∧ ¬Dxyz).**

Los tres individuos conservan su papel en ambas relaciones.

La fórmula no exige que las dos personas sean distintas. Para eso necesitaríamos expresar desigualdad.

## xxx. Si alguien hace ruido, todos se enojan

Dominio: personas.

> Rx: x hace ruido.  
> Ex: x se enoja.

Traducción:

> **(∃xRx) → ∀yEy.**

Lectura:

> Si existe alguien que hace ruido, entonces todas las personas se enojan.

No dice con quién se enojan.

## xxxi. Todos se enojan con aquel que hace ruido

Dominio: personas.

> Rx: x hace ruido.  
> Eyz: y se enoja con z.

En una lectura general:

> **∀x(Rx → ∀yEyx).**

Lectura:

> Por cada persona que hace ruido, todas las personas se enojan con ella.

Ahora la relación tiene un objeto explícito: quien hace ruido.

Si “aquel” designara una única persona previamente identificada, la lectura sería diferente y se usaría una constante.

# 29. Prácticas adicionales de la LPO

Estas actividades refuerzan las estructuras anteriores.

## 29.1. Práctica LPO 2.2.2.2 a

> Algunos libros famosos son aburridos.

Dominio mixto.

> Lx: libro.  
> Fx: famoso.  
> Ax: aburrido.

Traducción:

> **∃x(Lx ∧ Fx ∧ Ax).**

## 29.2. Práctica LPO 2.2.2.2 b

> Todos los animales cefalópodos son sensibles o valientes.

> Ax: animal.  
> Cx: cefalópodo.  
> Sx: sensible.  
> Vx: valiente.

Traducción:

> **∀x((Ax ∧ Cx) → (Sx ∨ Vx)).**

La disyunción queda dentro del consecuente.

## 29.3. Práctica LPO 2.2.2.2 d

> Algunos mares no son azules sino verdes.

> Mx: mar.  
> Ax: azul.  
> Vx: verde.

Traducción:

> **∃x(Mx ∧ ¬Ax ∧ Vx).**

“Sino” combina aquí una negación y una afirmación.

## 29.4. Práctica LPO 2.2.2.2 e

> Ningún hereje vivirá.

> Hx: hereje.  
> Vx: vivirá.

Traducción:

> **∀x(Hx → ¬Vx).**

Equivalente:

> **¬∃x(Hx ∧ Vx).**

## 29.5. Práctica LPO 2.2.2.3 a

> Hay famosos que no admiran a Gene Kelly.

Dominio: personas.

> Fx: famoso.  
> Axy: x admira a y.  
> g: Gene Kelly.

Traducción:

> **∃x(Fx ∧ ¬Axg).**

## 29.6. Práctica LPO 2.2.2.3 d

> No es cierto que Raúl Portal ame a todos los animales.

Dominio: personas y animales.

> Ax: animal.  
> Lxy: x ama a y.  
> r: Raúl Portal.

Traducción:

> **¬∀x(Ax → Lrx).**

Equivalente:

> **∃x(Ax ∧ ¬Lrx).**

Lectura:

> Existe algún animal que Raúl Portal no ama.

## 29.7. Práctica LPO 2.2.2.5 c, incisos 4 y 5

Comparemos:

> Todos han visitado alguna ciudad.

> Hay una ciudad que todos han visitado.

Dominio: personas y ciudades.

> Px: persona.  
> Cy: ciudad.  
> Vxy: x visitó y.

Primera:

> **∀x(Px → ∃y(Cy ∧ Vxy)).**

Segunda:

> **∃y(Cy ∧ ∀x(Px → Vxy)).**

En la primera puede variar la ciudad visitada. En la segunda existe una ciudad común.

# 30. Cuantificación superficial

Este es un tema más exigente. Conviene estudiarlo después de dominar alcance y ligadura.

## 30.1. Qué significa superficial

Una fórmula es **superficial** cuando ningún cuantificador liga una aparición de su variable atravesando más de un cuantificador intermedio en la estructura.

No se trata simplemente de contar la profundidad total.

Hay que observar **qué cuantificador liga qué aparición**.

Por ejemplo:

> **∃xPx**

es superficial.

También:

> **∃x∀yRxy.**

El cuantificador ∃x llega a su aparición de x atravesando un cuantificador intermedio: ∀y.

En cambio:

> **∃x∀y∃zRxyz**

no es superficial.

Para llegar a la x de Rxyz, el cuantificador ∃x atraviesa dos cuantificadores: ∀y y ∃z.

## 30.2. Caso i

> **∃x(∀yRxy → ∀zSzx).**

Es superficial.

Para llegar a la x de Rxy se atraviesa ∀y.

Para llegar a la x de Szx se atraviesa ∀z.

No hay dos cuantificadores intermedios en una misma ruta.

## 30.3. Caso ii

> **∃x∀y(Rxy → ∀zTzxy).**

No es superficial.

La aparición de x en Tzxy está ligada por ∃x, pero entre ambos aparecen ∀y y ∀z.

Hay una dependencia que involucra simultáneamente x, y y z. Las equivalencias elementales utilizadas aquí no eliminan en general esa dependencia.

## 30.4. Caso iii

> **∃x(∀y∃uRuy → ∀zSzx).**

Es superficial.

Aunque hay una rama con tres cuantificadores, ∃x no liga ninguna aparición dentro de Ruy.

La y de Ruy está ligada por ∀y y atraviesa solamente ∃u.

La x de Szx está ligada por ∃x y atraviesa solamente ∀z.

La cantidad total de niveles no determina por sí sola la superficialidad.

## 30.5. Caso iv

> **∃x∀y∀z(Rxy ∧ Szx).**

Tal como está escrita, no es superficial: las apariciones de x quedan debajo de dos universales.

Pero es equivalente, con dominios no vacíos, a:

> **∃x(∀yRxy ∧ ∀zSzx).**

Esta segunda fórmula sí es superficial.

Lectura:

> Existe un individuo equis que se relaciona mediante R con todos los ye y que recibe la relación S desde todos los zeta.

La separación funciona porque Rxy no depende de z y Szx no depende de y.

Así distinguimos:

- ser superficial por la forma escrita;
- ser equivalente a una fórmula superficial.

# 31. Qué sigue vigente de la lógica proposicional

## 31.1. Las equivalencias pueden aplicarse dentro de fórmulas

### Práctica LP 1.3.1.2 l

Consigna:

> Construí dos fórmulas contingentes equivalentes, una con condicionales y otra con negación y disyunción.

Un ejemplo es:

> **p → q**

y:

> **¬p ∨ q.**

La equivalencia sigue valiendo cuando reemplazamos p y q por fórmulas de predicados.

Por ejemplo:

> Mx → Tx

equivale a:

> ¬Mx ∨ Tx.

Por eso:

> ∀x(Mx → Tx)

equivale a:

> ∀x(¬Mx ∨ Tx).

Las equivalencias proposicionales operan sobre las fórmulas componentes, aunque estas contengan predicados y cuantificadores.

## 31.2. Las reglas proposicionales también siguen funcionando

### Práctica LP 1.4.1 g

Consigna:

> A partir de p, p → q y (p ∧ q) → r, derivá r.

La derivación es:

| Paso | Fórmula | Justificación |
|---|---|---|
| 1 | p | Premisa |
| 2 | p → q | Premisa |
| 3 | (p ∧ q) → r | Premisa |
| 4 | q | Eliminación del condicional, 1 y 2 |
| 5 | p ∧ q | Introducción de la conjunción, 1 y 4 |
| 6 | r | Eliminación del condicional, 3 y 5 |

El mismo patrón funciona si p, q y r se reemplazan uniformemente por oraciones de predicados.

Esto muestra que la lógica de predicados conserva el trabajo proposicional y agrega nuevas estructuras.

## 31.3. Pero no toda expresión del español es veritativofuncional

### Práctica LP 1.1.1 g

Consigna:

> Analizá “Estados Unidos invadió Irak debido a que Irak poseía armas de destrucción masiva”.

La expresión “debido a que” atribuye una relación explicativa o causal.

No basta con conocer los valores de verdad de:

> Estados Unidos invadió Irak.

y:

> Irak poseía armas de destrucción masiva.

para decidir si la segunda circunstancia fue la causa de la primera.

Por eso “debido a que” no es una conectiva veritativofuncional como ∧ o →.

Al formalizar, no debemos convertir automáticamente cualquier relación entre oraciones en un condicional material. Puede ser necesario conservar un contenido como una atómica o introducir un predicado apropiado para el análisis elegido.

# 32. Errores frecuentes y cómo detectarlos

## 32.1. Tratar nadie como un nombre

Incorrecto:

> Tn, con n para “nadie”.

Correcto:

> ¬∃xTx.

“Nadie” niega la existencia de un testigo. No nombra un individuo.

## 32.2. Usar una conjunción para restringir un universal

Incorrecto para “Todos los maestros son tolerantes”:

> ∀x(Mx ∧ Tx).

Correcto:

> ∀x(Mx → Tx).

La primera convierte a todos los individuos en maestros.

## 32.3. Usar un condicional para restringir un existencial

Incorrecto para “Algún maestro es tolerante”:

> ∃x(Mx → Tx).

Correcto:

> ∃x(Mx ∧ Tx).

La primera puede ser verdadera gracias a alguien que no sea maestro.

## 32.4. Separar propiedades que deben coincidir en un individuo

Insuficiente:

> ∃xMx ∧ ∃xTx.

Correcto para “Algún maestro es tolerante”:

> ∃x(Mx ∧ Tx).

Los existenciales separados pueden tener testigos distintos.

## 32.5. Intercambiar universal y existencial

No son equivalentes en general:

> ∀x∃yAxy.

> ∃y∀xAxy.

La primera permite que el testigo dependa de x. La segunda exige uno común.

## 32.6. Dejar libre una variable retomada por un pronombre

Incorrecto para una afirmación completa:

> ∀x(∃yAxy → Bxy).

La y del consecuente está libre.

Hay que revisar qué objeto representa el pronombre y cómo debe permanecer dentro del alcance correspondiente.

## 32.7. Confundir letra y aparición

En:

> Ax ∧ ∃xBx,

x aparece libre y ligada.

No se puede clasificar la letra x de una sola manera para toda la fórmula.

## 32.8. Suponer existencia a partir de una universal restringida

De:

> ∀x(Mx → Tx)

no se sigue:

> ∃xMx.

La clase de los maestros puede estar vacía.

## 32.9. Suponer propiedades de una relación por su letra

De:

> Rab

no se sigue:

> Rba.

De:

> Rab ∧ Rbc

no se sigue:

> Rac.

Para justificar esas inferencias necesitamos simetría o transitividad, respectivamente.

# 33. Autoevaluación final

Intentá responder sin volver al texto. Podés detener la narración después de cada pregunta.

## Pregunta 1

¿Qué diferencia hay entre una constante y una variable de individuo?

**Respuesta:** una constante tiene una denotación fija dentro de una interpretación; una variable puede recibir diferentes valores o quedar ligada por cuantificadores.

## Pregunta 2

¿Por qué el diccionario de una relación debe mostrar el orden de los argumentos?

**Respuesta:** porque cambiar ese orden puede cambiar quién realiza la acción, quién la recibe o qué papel cumple cada individuo.

## Pregunta 3

¿Por qué “Todos los A son B” se traduce con un condicional?

**Respuesta:** porque exige B solamente a los individuos que son A. Los individuos que no son A no constituyen contraejemplos.

## Pregunta 4

¿Por qué “Algunos A son B” se traduce con una conjunción?

**Respuesta:** porque necesitamos un mismo individuo que sea A y B.

## Pregunta 5

¿Qué tendría que ocurrir para que ∀x(Ax → Bx) sea falsa?

**Respuesta:** debe existir un individuo que sea A y no sea B.

## Pregunta 6

¿Una universal restringida implica que existen individuos que cumplen su restricción?

**Respuesta:** no. Puede ser vacuamente verdadera.

## Pregunta 7

¿Qué diferencia hay entre ∀x∃yRxy y ∃y∀xRxy?

**Respuesta:** en la primera, cada x puede tener un testigo y diferente. En la segunda, existe un mismo y que sirve para todos los x.

## Pregunta 8

¿Toda fórmula es una oración?

**Respuesta:** no. Solo son oraciones las fórmulas sin variables libres.

## Pregunta 9

¿Una variable puede aparecer libre y ligada en la misma fórmula?

**Respuesta:** sí, en apariciones distintas.

## Pregunta 10

¿Qué reemplaza [c/x]ϕ?

**Respuesta:** todas y solo las apariciones libres de x en ϕ.

## Pregunta 11

¿La profundidad cuantificacional es la cantidad total de cuantificadores?

**Respuesta:** no. Es la longitud máxima de un anidamiento de cuantificadores en una rama de la fórmula.

## Pregunta 12

¿Por qué “Una ballena es un mamífero” no suele traducirse existencialmente?

**Respuesta:** porque el artículo indefinido tiene un uso genérico. Se afirma algo de todas las ballenas.

## Pregunta 13

¿Qué control final conviene hacer después de traducir?

**Respuesta:** leer la fórmula en español, verificar sus variables libres y probar situaciones que distingan esa fórmula de alternativas parecidas.

---


# Lógica de predicados
## Parte 2 — Conjuntos, modelos y semántica

En la primera parte aprendimos a construir y traducir fórmulas. Ahora estudiaremos **cómo determinar qué significan y cuándo son verdaderas**.

La pregunta central será:

> ¿Qué información necesitamos para evaluar una fórmula de la lógica de predicados?

En lógica proposicional bastaba con asignar valores de verdad a las letras proposicionales. En lógica de predicados necesitamos algo más: saber **de qué individuos hablamos, qué individuos nombran las constantes y a cuáles se aplican los predicados**.

Para precisar esa información utilizaremos conjuntos, modelos y asignaciones.

Esta parte desarrolla las nociones de conjuntos y la semántica hasta la interpretación mediante asignaciones. La validez universal y sus consecuencias generales se estudiarán en la tercera parte.

---

# 1. Por qué aparecen los conjuntos

Consideremos:

> Sócrates es mortal.

Si la representamos como:

> Ms,

para saber si es verdadera necesitamos determinar:

1. Qué individuo designa s.
2. A qué individuos se aplica M.
3. Si el individuo designado por s está entre ellos.

Podemos representar los individuos a los que se aplica M mediante un conjunto.

Por ejemplo:

> El conjunto de los individuos mortales.

Entonces, la oración será verdadera si Sócrates pertenece a ese conjunto.

Con una relación sucede algo parecido.

Para evaluar:

> Aab,

con Axy interpretado como “x admira a y”, necesitamos saber si la pareja formada por los individuos nombrados por a y b está entre las parejas relacionadas por admiración.

Por eso necesitaremos:

- conjuntos de individuos para interpretar propiedades;
- conjuntos de pares ordenados para interpretar relaciones binarias;
- conjuntos de ternas y otras secuencias para interpretar relaciones de mayor aridad.

Los conjuntos nos permiten expresar estas condiciones de manera precisa.

# 2. Conjuntos y pertenencia

## 2.1. Qué es un conjunto

En el nivel que necesitamos, un **conjunto** es una colección de entidades considerada a partir de sus miembros.

Lo decisivo es **qué entidades pertenecen a él**.

Por ejemplo, estas tres descripciones determinan el mismo conjunto:

> Los enteros mayores que tres y menores que seis.

> El conjunto que contiene cuatro y cinco.

> Los números que difieren de cuatro coma cinco en exactamente cero coma cinco.

En los tres casos, los elementos son cuatro y cinco.

Lo escribimos:

> **{4, 5}.**

Las llaves indican que estamos hablando de un conjunto.

## 2.2. El principio de extensionalidad

El **principio de extensionalidad** establece:

> Dos conjuntos son iguales si y solo si tienen exactamente los mismos elementos.

No importa:

- cómo los describimos;
- en qué orden mencionamos sus miembros;
- cómo descubrimos cuáles son sus miembros.

Si contienen los mismos elementos, son el mismo conjunto.

Por eso, las tres descripciones anteriores no producen tres conjuntos diferentes.

## 2.3. Pertenencia y no pertenencia

Si a pertenece al conjunto A, escribimos:

> **a ∈ A.**

Lectura:

> A pertenece a A.

Para evitar la confusión entre las letras al escucharlo, también podemos leer:

> El individuo a es un elemento del conjunto A.

Si a no pertenece:

> **a ∉ A.**

Ejemplos:

> 4 ∈ {4, 5}.

> 6 ∉ {4, 5}.

La pertenencia relaciona **un elemento con un conjunto**.

Más adelante distinguiremos esta relación de la inclusión, que relaciona un conjunto con otro conjunto.

# 3. Conjuntos finitos, unitarios y vacíos

## 3.1. Enumerar los elementos

Un conjunto finito puede representarse enumerando sus elementos entre llaves.

Ejemplos:

> **{0, 1}:** el conjunto de los valores de verdad.

> **{p, q, p → q, ¬(p → q)}:** el conjunto de las subfórmulas de ¬(p → q).

> **{x, y, z}:** el conjunto de variables libres de ∀w((Axw ∧ Byw) → Czw).

En el último ejemplo, w está ligada por el cuantificador. Las variables x, y y z permanecen libres.

Por lo tanto:

> y ∈ {x, y, z}.

Pero:

> w ∉ {x, y, z}.

## 3.2. Conjuntos unitarios

Un conjunto puede tener un único elemento.

Ejemplos:

> {0}.

> {1}.

> {x}.

Estos son **conjuntos unitarios**.

Es importante distinguir un elemento del conjunto que lo contiene.

Por ejemplo:

> **2 ≠ {2}.**

Dos es un número. El conjunto cuyo único miembro es dos es otro objeto.

Asimismo:

> 0 ∈ {0}.

El único individuo que pertenece a {0} es cero.

En general:

> **a ∈ {b} si y solo si a = b.**

## 3.3. El conjunto vacío

Un conjunto también puede no tener ningún elemento.

Se llama **conjunto vacío** y se representa mediante:

> **∅.**

Por definición:

> No existe ningún a tal que a ∈ ∅.

Hay un único conjunto vacío.

¿Por qué?

Por extensionalidad: dos conjuntos sin elementos tienen exactamente los mismos miembros. Por lo tanto, son iguales.

### Vacío no significa unitario

No confundas:

> ∅

con:

> {∅}.

El primero no tiene elementos.

El segundo tiene un elemento: el conjunto vacío.

Esta distinción será útil para comprender conjuntos cuyos elementos son otros conjuntos.

## 3.4. El orden y la repetición no importan

Por extensionalidad:

> **{4, 5} = {5, 4}.**

También:

> **{z, x, y} = {x, y, z}.**

La repetición tampoco agrega elementos:

> **{0, 0} = {0}.**

> **{4, 4, 5} = {4, 5}.**

Un conjunto registra qué objetos pertenecen a él, no cuántas veces escribimos sus nombres.

# 4. Conjuntos infinitos

Podemos representar algunos conjuntos infinitos mediante una enumeración que indique su patrón.

Por ejemplo:

> **{1, 2, 3, 4, …}:** los enteros positivos.

> **{0, 1, 2, 3, …}:** los números naturales.

> **{…, −2, −1, 0, 1, 2, …}:** los números enteros.

> **{0, 2, 4, 6, …}:** los naturales pares.

También podemos considerar conjuntos de fórmulas:

> {p, ¬p, ¬¬p, ¬¬p → ¬¬p, …}.

En este caso, los elementos no son números ni personas, sino expresiones del lenguaje formal.

Usaremos:

- **N** para los naturales, incluyendo cero;
- **E** para los enteros;
- **Q**, cuando esté indicado, para los naturales pares.

La letra Q puede tener otros usos en otras secciones. Lo que determina su significado es la definición local.

Una enumeración con puntos suspensivos debe acompañarse de una descripción clara cuando el patrón pueda resultar ambiguo.

# 5. Subconjuntos e inclusión

## 5.1. Definición

A es un **subconjunto** de B cuando todos los elementos de A también pertenecen a B.

Lo escribiremos:

> **A ⊆ B.**

Lectura:

> A está incluido en B.

El símbolo ⊂ también se usa a veces con ese sentido. Aquí emplearemos ⊆ para indicar inclusión que admite igualdad.

Ejemplos:

> {x, y} ⊆ {x, y, z}.

> {0} ⊆ {0, 1}.

> Q ⊆ N.

> N ⊆ E.

## 5.2. Pertenencia e inclusión son relaciones diferentes

Comparemos:

> 0 ∈ {0, 1}.

con:

> {0} ⊆ {0, 1}.

La primera afirma que cero es un elemento.

La segunda afirma que todos los elementos del conjunto {0} pertenecen a {0, 1}.

No debemos reemplazar ∈ por ⊆ indistintamente.

### Un ejemplo que separa ambas relaciones

Sea:

> A = {0, 1}.

Entonces:

> {0} ⊆ A.

Pero:

> {0} ∉ A,

porque los elementos de A son cero y uno, no el conjunto {0}.

## 5.3. Dos casos límite

Para cualquier conjunto A:

> **A ⊆ A.**

Todo elemento de A pertenece a A.

También:

> **∅ ⊆ A.**

¿Por qué?

La inclusión exige que todo elemento del conjunto vacío pertenezca a A. Como no hay elementos, no existe ningún contraejemplo.

Esta es otra aparición de la **verdad vacua** que estudiamos con las universales restringidas.

## 5.4. Propiedades importantes de la inclusión

### Primera propiedad

Si:

> a ∈ A

y:

> A ⊆ B,

entonces:

> a ∈ B.

Si un individuo pertenece a una clase incluida en otra, pertenece también a la segunda.

### Segunda propiedad

Si:

> A ⊆ B

y:

> B ⊆ C,

entonces:

> A ⊆ C.

La inclusión es transitiva.

### Tercera propiedad

> **a ∈ A si y solo si {a} ⊆ A.**

Que a pertenezca a A equivale a que el conjunto unitario de a esté incluido en A.

### Cuarta propiedad

> **a ∈ A y b ∈ A si y solo si {a, b} ⊆ A.**

### Quinta propiedad

Si:

> A ⊆ B

y:

> B ⊆ A,

entonces:

> **A = B.**

Las dos inclusiones aseguran que los conjuntos tienen exactamente los mismos miembros.

# 6. Definir conjuntos mediante condiciones

## 6.1. Notación por comprensión

En vez de enumerar elementos, podemos indicar una condición que deben satisfacer.

Por ejemplo:

> **{x ∈ N | x > 3 ∧ x < 6}.**

Lectura:

> El conjunto de los naturales equis tales que equis es mayor que tres y menor que seis.

Ese conjunto es:

> {4, 5}.

La forma general es:

> **{x ∈ A | G(x)}.**

Lectura:

> El conjunto de los elementos de A que satisfacen la condición G.

La barra vertical se lee “tal que”.

En esta notación, x es una variable utilizada para definir el conjunto. No estamos introduciendo una nueva constante.

## 6.2. Ejemplos desarrollados

### Naturales

Como incluimos cero:

> **N = {x ∈ E | x ≥ 0}.**

Los enteros positivos serían:

> {x ∈ E | x > 0}.

Es importante mantener consistente la convención sobre cero.

### Naturales pares

> **Q = {x ∈ N | existe y ∈ N tal que x = 2y}.**

Un natural es par cuando es el doble de algún natural.

### Un conjunto unitario

> **{x ∈ {0, 1} | x + x = x} = {0}.**

Comprobación:

- Cero más cero es cero.
- Uno más uno no es uno.

Por eso solo queda cero.

### Cuadrados de naturales

> **{x ∈ N | existe y ∈ N tal que x = y²}.**

Este conjunto es:

> {0, 1, 4, 9, 16, 25, …}.

### Una condición sin soluciones

> **{x ∈ {4, 5} | x + x = x} = ∅.**

Ni cuatro ni cinco satisfacen la condición.

### Una condición satisfecha por todos los candidatos

> **{x ∈ {0, 1} | x × x = x} = {0, 1}.**

Cero al cuadrado es cero. Uno al cuadrado es uno.

### Un conjunto de fórmulas

Sea:

> S = {p, q, p → q, ¬(p → q)}.

Entonces:

> **{ϕ ∈ S | ϕ es una implicación} = {p → q}.**

La negación ¬(p → q) contiene un condicional como subfórmula, pero su signo principal es una negación. No es una implicación.

## 6.3. Escribir directamente los resultados

Los pares también pueden representarse como:

> **{2y | y ∈ N}.**

Los cuadrados:

> **{y² | y ∈ N}.**

En estas expresiones enumeramos implícitamente los resultados de aplicar una operación a los elementos de un conjunto.

Si f es una función de A en B, su conjunto de resultados es:

> **{f(a) | a ∈ A}.**

Si ese conjunto es todo B, la función es **sobreyectiva** o una función de A **sobre** B:

> **{f(a) | a ∈ A} = B.**

Lectura:

> Cada elemento de B aparece como resultado de la función para algún elemento de A.

Esta noción será importante cuando exijamos que cada objeto del dominio tenga un nombre.

# 7. Conjuntos cuyos elementos son conjuntos

Los elementos de un conjunto pueden ser otros conjuntos.

Consideremos:

> **P = {X | X ⊆ {0, 1}}.**

Lectura:

> P es el conjunto de todos los subconjuntos de {0, 1}.

Sus elementos son:

> **P = {∅, {0}, {1}, {0, 1}}.**

Hay cuatro subconjuntos:

1. El vacío.
2. El que contiene solo cero.
3. El que contiene solo uno.
4. El que contiene cero y uno.

Este conjunto se llama **conjunto potencia** de {0, 1}.

Ahora:

> {0} ∈ P.

Pero:

> 0 ∉ P.

Los miembros de P son conjuntos, no los números individuales cero y uno.

La diferencia entre pertenencia e inclusión vuelve a ser decisiva.

# 8. Unión e intersección

## 8.1. Unión

La **unión** de A y B contiene todos los elementos que pertenecen a A, a B o a ambos.

Se escribe:

> **A ∪ B.**

Definición:

> **A ∪ B = {x | x ∈ A ∨ x ∈ B}.**

La disyunción es inclusiva.

Si:

> A = {1, 2}

y:

> B = {2, 3},

entonces:

> **A ∪ B = {1, 2, 3}.**

El dos aparece una sola vez porque los conjuntos no registran repeticiones.

## 8.2. Intersección

La **intersección** contiene los elementos que pertenecen a ambos conjuntos.

Se escribe:

> **A ∩ B.**

Definición:

> **A ∩ B = {x | x ∈ A ∧ x ∈ B}.**

Con los conjuntos anteriores:

> **A ∩ B = {2}.**

## 8.3. Cómo interpretar las regiones

En un diagrama de Venn, la unión incluye las dos regiones completas. La intersección incluye solamente la zona compartida.

Podemos expresar lo mismo mediante esta tabla:

| Situación de un individuo | Pertenece a A ∪ B | Pertenece a A ∩ B |
|---|---|---|
| Está solo en A | Sí | No |
| Está solo en B | Sí | No |
| Está en ambos | Sí | Sí |
| No está en ninguno | No | No |

La conexión con las conectivas es directa:

> Unión corresponde a disyunción de condiciones de pertenencia.

> Intersección corresponde a conjunción de condiciones de pertenencia.

Esto anticipa cómo interpretaremos fórmulas como Ax ∨ Bx y Ax ∧ Bx.

# 9. Por qué no toda condición determina un conjunto

## 9.1. La idea que produce el problema

Hasta ahora usamos condiciones para seleccionar elementos de conjuntos dados.

Podríamos pensar:

> Para cualquier condición G, existe el conjunto de todas las cosas que satisfacen G.

Sin restricciones, esta idea conduce a una contradicción.

## 9.2. El supuesto de un conjunto universal

Supongamos que existe:

> **U = {x | x = x}.**

Como todo objeto es igual a sí mismo, U contendría absolutamente todas las cosas.

Si U contiene todas las cosas, tendría que contenerse a sí mismo:

> U ∈ U.

Ahora podemos preguntar por los objetos que no pertenecen a sí mismos.

Por ejemplo:

> {0} ∉ {0},

porque el único miembro de {0} es cero, no el propio conjunto {0}.

También:

> N ∉ N,

porque N no es uno de los números naturales que enumera.

## 9.3. La paradoja de Russell

Definamos:

> **R = {x | x ∉ x}.**

Lectura:

> R es el conjunto de los objetos que no pertenecen a sí mismos.

Preguntemos:

> ¿R pertenece a R?

### Primera posibilidad

Supongamos:

> R ∈ R.

Para pertenecer a R debe satisfacer la condición que define sus miembros:

> No pertenecer a sí mismo.

Por lo tanto:

> R ∉ R.

Contradicción.

### Segunda posibilidad

Supongamos:

> R ∉ R.

Entonces R satisface precisamente la condición para pertenecer a R.

Por lo tanto:

> R ∈ R.

Otra contradicción.

Obtenemos:

> R ∈ R si y solo si R ∉ R.

El problema surge de admitir sin restricciones un conjunto para cualquier condición.

## 9.4. La solución que necesitamos conocer

La teoría moderna de conjuntos utiliza axiomas que regulan qué conjuntos pueden formarse.

No admite un conjunto que contenga absolutamente todas las entidades o todos los conjuntos.

Podemos seguir definiendo muchos conjuntos mediante condiciones, pero no con una comprensión ilimitada.

Esto no impide que un modelo tenga un dominio amplio o que un diagrama use un “universo” relativo.

La distinción es:

- el dominio de un modelo es un conjunto determinado;
- no es el conjunto de absolutamente todo, sin restricciones.

# 10. Pares ordenados y secuencias

## 10.1. Cuando el orden sí importa

En un conjunto:

> {4, 5} = {5, 4}.

Pero para representar una relación como “ser menor que”, necesitamos distinguir:

> cuatro es menor que cinco;

de:

> cinco es menor que cuatro.

Introducimos entonces el **par ordenado**:

> **⟨4, 5⟩.**

Lectura:

> El par ordenado cuyo primer componente es cuatro y cuyo segundo componente es cinco.

Ahora:

> **⟨4, 5⟩ ≠ ⟨5, 4⟩.**

El orden importa.

## 10.2. Secuencias de mayor longitud

Una secuencia de tres elementos es una **terna ordenada** o **3-tupla**:

> ⟨a, b, c⟩.

Una de n elementos es una **n-tupla ordenada**.

La longitud cuenta las posiciones, incluyendo repeticiones.

Por ejemplo:

> ⟨4, 4, 5⟩

tiene longitud tres.

> ⟨4, 5⟩

tiene longitud dos.

Por lo tanto:

> **⟨4, 4, 5⟩ ≠ ⟨4, 5⟩.**

También:

> **⟨4, 4, 4⟩ ≠ ⟨4, 4⟩.**

En una secuencia, repetir un elemento puede cambiar la secuencia.

## 10.3. Conjuntos y secuencias

| Característica | Conjunto | Secuencia ordenada |
|---|---|---|
| Importa el orden | No | Sí |
| Importa repetir un elemento | No | Sí |
| Registra posiciones | No | Sí |
| Sirve para representar los argumentos de una relación | Mediante conjuntos de tuplas | Sí, conserva su orden |

Una relación binaria se interpretará mediante un **conjunto de pares ordenados**.

El conjunto no tiene orden entre sus miembros. Cada par sí conserva el orden de sus componentes.

# 11. Los conjuntos A², A³ y Aⁿ

## 11.1. Todos los pares posibles

El conjunto de todos los pares ordenados de elementos de A se escribe:

> **A².**

Definición:

> **A² = {⟨a, b⟩ | a ∈ A y b ∈ A}.**

Si:

> A = {1, 2},

entonces:

> **A² = {⟨1,1⟩, ⟨1,2⟩, ⟨2,1⟩, ⟨2,2⟩}.**

No excluimos pares con componentes repetidos.

## 11.2. Ternas y tuplas

A³ contiene todas las ternas ordenadas de elementos de A.

En general:

> **Aⁿ**

contiene todas las n-tuplas ordenadas de elementos de A.

Ejemplos:

> ⟨2, 3⟩ ∈ N².

> ⟨1, 1, 1⟩ ∈ N³.

> ⟨−1, 2, −3, 4⟩ ∈ E⁴.

Para simplificar, identificaremos A¹ con A: tratamos las tuplas de un componente como sus elementos correspondientes.

## 11.3. Una función de dos argumentos

Una función binaria:

> f(a,b)

puede tratarse como una función de un único argumento que es un par:

> f(⟨a,b⟩).

Si ambos argumentos proceden de A, el conjunto de entradas posibles es A².

Esta forma de representar varios argumentos mediante una tupla será la misma que utilizaremos para interpretar predicados de varias posiciones.

# 12. De la sintaxis a la semántica

La **sintaxis** establece cómo se forman las expresiones.

La **semántica** establece cómo se interpretan.

Una fórmula puede estar bien formada y ser falsa.

También puede estar bien formada y resultar verdadera en un modelo y falsa en otro.

Consideremos:

> Aa.

La sintaxis dice que, si A es unario y a es una constante, Aa es una fórmula atómica.

Para determinar su verdad necesitamos:

- un dominio;
- una denotación para a;
- una interpretación para A.

La semántica estudia cómo el valor de verdad de una fórmula depende de esas interpretaciones y de su construcción.

# 13. Recordar las valuaciones proposicionales

## 13.1. Qué hacía una valuación

En lógica proposicional, una valuación V asignaba cero o uno a las letras proposicionales y extendía esa evaluación a las fórmulas complejas.

Usamos:

> **1 para verdadero.**

> **0 para falso.**

Una vez fijados los valores de las atómicas, las conectivas determinan los demás.

## 13.2. Práctica LP 1.3.1.6 a

Datos:

> V(p) = 1.  
> V(q) = 0.  
> V(r) = 1.

Consigna:

> Evaluá p → (q → p) mediante las cláusulas de valuación.

Primero:

> V(q → p) = 1,

porque el antecedente q es falso.

Después:

> V(p → (q → p)) = 1,

porque su antecedente y su consecuente son verdaderos.

El procedimiento recorre la construcción de la fórmula desde sus componentes internos.

## 13.3. Práctica LP 1.3.1.6 b

Consigna:

> Evaluá (p ∨ r) ∧ (q ↔ ¬r).

Primero:

> V(p ∨ r) = 1.

Después:

> V(¬r) = 0.

Como q también vale cero:

> V(q ↔ ¬r) = 1.

Finalmente:

> **V((p ∨ r) ∧ (q ↔ ¬r)) = 1.**

En predicados conservaremos todas estas cláusulas. Lo que cambia es cómo obtenemos los valores de las atómicas y cómo evaluamos los cuantificadores.

# 14. Un primer intento de semántica

## 14.1. Evaluar oraciones mediante nombres

Podemos intentar extender las valuaciones a las oraciones de predicados.

La idea inicial sería:

> “Todos son amigables” es verdadera si cada oración obtenida colocando un nombre en “… es amigable” es verdadera.

Y:

> “Alguien es amigable” es verdadera si al menos una de esas sustituciones produce una oración verdadera.

Esto sugiere interpretar los cuantificadores mediante sustituciones de variables por constantes.

## 14.2. Definición 5 — Valuación preliminar

Una valuación V asigna a las oraciones valores en {0,1} y satisface:

1. **V(¬ϕ) = 1** si y solo si V(ϕ) = 0.
2. **V(ϕ ∧ ψ) = 1** si y solo si ambas valen uno.
3. **V(ϕ ∨ ψ) = 1** si y solo si al menos una vale uno.
4. **V(ϕ → ψ) = 1** si y solo si el antecedente vale cero o el consecuente vale uno.
5. **V(ϕ ↔ ψ) = 1** si y solo si ambas tienen el mismo valor.
6. **V(∀xϕ) = 1** si y solo si V([c/x]ϕ) = 1 para toda constante c del lenguaje.
7. **V(∃xϕ) = 1** si y solo si V([c/x]ϕ) = 1 para alguna constante c del lenguaje.

Recordemos:

> [c/x]ϕ reemplaza todas las apariciones libres de x por c.

Cuando ∀xϕ o ∃xϕ es una oración, las instancias correspondientes también son oraciones.

Esta definición es preliminar. Todavía debemos fundamentar los valores de las atómicas y resolver un problema importante: **los objetos sin nombre**.

# 15. El dominio y las funciones de interpretación

## 15.1. El dominio cambia lo que evaluamos

“Todos son amigables” puede ser verdadera si el dominio es cierto grupo de habitantes de Hawái y falsa si incluimos a todas las personas.

Por eso no basta con conocer la forma de la oración.

Debemos fijar:

> **D: el dominio del modelo.**

D será un conjunto no vacío.

## 15.2. Interpretar una constante

Una función de interpretación I asigna a cada constante un individuo de D.

Si:

> **I(c) = d,**

decimos que d es:

- la interpretación de c;
- la referencia de c;
- la denotación de c.

También podemos decir que c es un nombre de d.

Ejemplo:

> I(s) = Sócrates.

La constante s no es Sócrates: es un símbolo que lo designa en esa interpretación.

## 15.3. La interpretación no está fijada por la letra

En otro modelo, s podría designar a Platón.

Eso no es un error del lenguaje formal.

Las constantes no tienen una referencia universal e invariable para todos los modelos. Cada modelo fija la suya.

Dentro de un modelo, la referencia permanece fija al evaluar las fórmulas.

## 15.4. Dos nombres pueden designar lo mismo

Puede suceder:

> I(a) = I(b).

Dos constantes diferentes pueden designar el mismo individuo.

Por ejemplo:

> a: una denominación de una persona.  
> b: otra denominación de esa misma persona.

La semántica no exige que las constantes diferentes designen objetos distintos.

Si a y b designan el mismo individuo, un predicado unario no puede aplicarse a uno y dejar de aplicarse al otro dentro del mismo modelo.

La verdad depende del objeto designado, no de la forma gráfica de su nombre.

# 16. El problema de los objetos sin nombre

## 16.1. Los copos de nieve

Imaginemos un dominio formado por copos de nieve.

Podemos afirmar:

> Algunos son blancos.

Supongamos que efectivamente hay copos blancos, pero que no hemos dado nombres individuales a los copos.

La oración existencial debería ser verdadera.

Sin embargo, si evaluamos únicamente sustituciones por constantes, no tenemos un nombre con el cual producir una instancia verdadera.

La existencia de un objeto no depende de que dispongamos de un nombre para él.

## 16.2. Dos caminos

Podemos resolverlo de dos maneras.

### Enfoque A — Asegurar nombres para todos

Conservamos la interpretación por sustitución, pero exigimos que cada objeto del dominio tenga al menos un nombre.

Si faltan nombres, ampliamos el lenguaje.

### Enfoque B — Evaluar directamente sobre objetos

Conservamos el dominio aunque algunos objetos no tengan nombre y utilizamos asignaciones de valores a variables.

Este segundo enfoque es más general.

La verdad de una oración no debería depender de la contingencia de que todos los objetos tengan nombre.

# 17. La condición necesaria para la sustitución

## 17.1. Sobreyectividad sobre el dominio

Para que el enfoque A funcione, la interpretación de las constantes debe cubrir todo D.

Formalmente:

> **Para cada d ∈ D, existe una constante c tal que I(c) = d.**

Esto significa que la función de las constantes al dominio es **sobreyectiva**.

No exige que cada objeto tenga exactamente un nombre.

Un objeto puede tener muchos.

Lo que exige es:

> Ningún objeto del dominio queda sin nombre.

## 17.2. Por qué cubrir el dominio es suficiente

Si cada objeto tiene un nombre, recorrer todas las constantes permite considerar todos los objetos.

Puede que consideremos varias veces el mismo objeto porque tenga varios nombres. Eso no altera la verdad de una universal o una existencial.

Lo importante es no omitir objetos.

Si la interpretación no cubre D, evaluar solo los nombres equivale a evaluar una parte del dominio.

# 18. Interpretar directamente los predicados

## 18.1. De las oraciones a sus componentes

Hasta ahora podríamos decir qué oraciones Aa son verdaderas sin asignar directamente un valor semántico a A.

Ese tratamiento explica A a través de las oraciones en las que aparece.

Podemos llamarlo un tratamiento **sincategoremático** en este sentido: el significado se proporciona a través de las combinaciones.

Buscamos ahora una interpretación **categoremática** o directa del símbolo A.

Queremos asignarle algo a A de lo cual se obtenga la verdad de Aa.

## 18.2. Predicados unarios como conjuntos

Interpretamos A mediante el conjunto de individuos a los que se aplica.

Lo escribimos:

> **I(A).**

Si A significa “ser amigable”, I(A) es el conjunto de los individuos amigables del dominio.

Entonces:

> **Aa es verdadera si y solo si I(a) ∈ I(A).**

Ejemplo:

> D = {Ana, Bruno, Carla}.  
> I(a) = Ana.  
> I(A) = {Ana, Carla}.

Aa es verdadera porque Ana pertenece a I(A).

Si b designa a Bruno, Ab es falsa.

## 18.3. La extensión de un predicado

El conjunto I(A) es la **extensión** del predicado en ese modelo.

La semántica que estamos construyendo es **extensional**.

Para evaluar una atribución de propiedad, considera a qué individuos se aplica el predicado.

No necesita representar:

- cómo descubrimos que se aplica;
- por qué esos individuos tienen la propiedad;
- cómo podría cambiar la propiedad en otra situación.

Por ejemplo, si en un dominio los individuos amigables fueran exactamente los mismos que los calvos, ambas propiedades tendrían la misma extensión en ese modelo.

Eso no significa que “amigable” y “calvo” sean sinónimos en español. Significa que esta semántica les asignaría el mismo conjunto de individuos en ese modelo.

Los sistemas intensionales incorporan distinciones adicionales. Aquí trabajamos con extensiones.

# 19. Interpretar relaciones

## 19.1. Predicados binarios

Una letra binaria B se interpreta mediante un conjunto de pares ordenados:

> **I(B) ⊆ D².**

La oración:

> Bab

es verdadera si:

> **⟨I(a), I(b)⟩ ∈ I(B).**

Ejemplo:

> D = {Ana, Bruno, Carla}.  
> I(a) = Ana.  
> I(b) = Bruno.  
> I(B) = {⟨Ana, Bruno⟩, ⟨Carla, Ana⟩}.

Entonces:

> Bab es verdadera.

Pero:

> Bba es falsa.

El par ⟨Bruno, Ana⟩ no está en I(B).

## 19.2. El conjunto de pares es la relación

En este tratamiento extensional, una relación queda determinada por las parejas para las cuales se cumple.

Dos relaciones con exactamente los mismos pares ordenados son la misma relación extensional.

Esto no convierte el orden en irrelevante.

El conjunto de pares no tiene orden entre sus miembros, pero cada miembro conserva el orden de sus componentes.

## 19.3. Predicados de mayor aridad

Para un predicado ternario C:

> **I(C) ⊆ D³.**

Para un predicado de aridad n:

> **I(C) ⊆ Dⁿ.**

Una atómica es verdadera cuando la tupla de individuos correspondiente pertenece a la extensión del predicado.

Así obtenemos una regla uniforme para cualquier aridad.

# 20. Qué es un modelo

## 20.1. Definición 6 — Modelo

Un **modelo M** para un lenguaje L consiste en:

1. Un dominio no vacío D.
2. Una función de interpretación I.

Lo representamos:

> **M = ⟨D, I⟩.**

I debe satisfacer:

- Para cada constante c, **I(c) ∈ D**.
- Para cada predicado A de aridad n, **I(A) ⊆ Dⁿ**.

Un modelo asigna interpretaciones a todos los símbolos no lógicos del lenguaje correspondiente.

La definición general de modelo **no exige** que cada objeto tenga nombre. Esa es una condición adicional del enfoque por sustitución.

## 20.2. Qué datos no debemos confundir

| Expresión | Qué representa |
|---|---|
| D | El conjunto de individuos |
| I(c) | El individuo nombrado por una constante |
| I(A) | La extensión de un predicado |
| V_M(ϕ) | El valor de verdad de una oración en M |

Un individuo no es un valor de verdad.

Una extensión de predicado tampoco es un valor de verdad.

El valor de verdad se obtiene a partir de esas interpretaciones.

## 20.3. Un modelo no es necesariamente una descripción del mundo real

Puede representar:

- personas y relaciones de amor;
- números y relaciones de orden;
- puntos y flechas;
- cualquier estructura que satisfaga los requisitos formales.

La semántica explica **qué se seguiría de una interpretación dada**.

No establece por sí sola si Juan ama realmente a María o si una persona real es amigable.

Esas serían cuestiones sobre los hechos usados para construir la interpretación.

# 21. Verdad por sustitución

## 21.1. Definición 7 — Valuación basada en un modelo

Supongamos que M = ⟨D,I⟩ y que cada objeto de D tiene nombre.

La valuación V_M se define recursivamente.

### Fórmulas atómicas

> **V_M(Aa₁…aₙ) = 1**

si y solo si:

> **⟨I(a₁), …, I(aₙ)⟩ ∈ I(A).**

Para una letra unaria, usamos directamente la pertenencia del individuo a su extensión.

### Negación

> **V_M(¬ϕ) = 1** si y solo si V_M(ϕ) = 0.

### Conjunción

> **V_M(ϕ ∧ ψ) = 1** si y solo si ambas fórmulas valen uno.

### Disyunción

> **V_M(ϕ ∨ ψ) = 1** si y solo si al menos una vale uno.

### Condicional

> **V_M(ϕ → ψ) = 1** si y solo si el antecedente vale cero o el consecuente vale uno.

### Bicondicional

> **V_M(ϕ ↔ ψ) = 1** si y solo si ambas tienen el mismo valor.

### Universal

> **V_M(∀xϕ) = 1**

si y solo si:

> V_M([c/x]ϕ) = 1 para toda constante c.

### Existencial

> **V_M(∃xϕ) = 1**

si y solo si:

> V_M([c/x]ϕ) = 1 para alguna constante c.

En todos los casos, si no se cumple la condición para valer uno, la fórmula vale cero.

## 21.2. Cómo justificar una respuesta

No alcanza con decir:

> “Se ve que es verdadera”.

Una justificación semántica identifica:

1. Los individuos correspondientes.
2. La pertenencia o no pertenencia a las extensiones.
3. La cláusula aplicada a cada operación.

Para una existencial verdadera, damos un testigo.

Para una universal falsa, damos un contraejemplo.

Para una universal verdadera, verificamos todos los individuos o damos un argumento que cubra a un individuo arbitrario.

Para una existencial falsa, justificamos que ningún individuo sirve.

# 22. Ejemplo completo de amor recíproco

## 22.1. El modelo

Dominio:

> H: un conjunto de hawaianos.

Predicado:

> Axy: x ama a y.

Interpretación:

> **I(A) = {⟨d,e⟩ ∈ H² | d ama a e}.**

Para aplicar el enfoque por sustitución, damos al menos un nombre a cada individuo del dominio.

Supongamos:

> I(a₂₆) = María.  
> I(a₂₇) = Juan.

Y:

> Juan ama a María.  
> María ama a Juan.

## 22.2. La fórmula

Queremos evaluar:

> **∃x∃y(Axy ∧ Ayx).**

Lectura:

> Existen individuos que se aman recíprocamente.

La fórmula no exige todavía que sean distintos. Si alguien se amara a sí mismo, también podría proporcionar un testigo para ambos lugares.

## 22.3. Evaluación por sustitución

Como:

> ⟨María, Juan⟩ ∈ I(A),

tenemos:

> V_M(Aa₂₆a₂₇) = 1.

Y como:

> ⟨Juan, María⟩ ∈ I(A),

tenemos:

> V_M(Aa₂₇a₂₆) = 1.

Por conjunción:

> **V_M(Aa₂₆a₂₇ ∧ Aa₂₇a₂₆) = 1.**

Por el existencial sobre y, a₂₇ sirve como testigo:

> V_M(∃y(Aa₂₆y ∧ Aya₂₆)) = 1.

Por el existencial sobre x, a₂₆ sirve como testigo:

> **V_M(∃x∃y(Axy ∧ Ayx)) = 1.**

## 22.4. Qué importa y qué no

No importa que María sea nombrada mediante a₂₆ o mediante otra constante.

Lo decisivo es la relación entre los individuos.

Para una oración sin constantes, cambiar qué nombre corresponde a cada objeto no modifica su verdad, siempre que mantengamos el dominio, las extensiones y la cobertura de todos los objetos.

# 23. Ejemplo completo de puntos y flechas

## 23.1. El modelo

Dominio:

> **D = {P₁, P₂, P₃}.**

Constantes:

> I(a₁) = P₁.  
> I(a₂) = P₂.  
> I(a₃) = P₃.

Predicado:

> Fxy: hay una flecha de x hacia y.

Extensión:

> **I(F) = {⟨P₁,P₁⟩, ⟨P₁,P₂⟩, ⟨P₂,P₃⟩, ⟨P₃,P₁⟩}.**

El gráfico correspondiente es:

![Relación sobre P₁, P₂ y P₃: P₁ apunta a P₁ y P₂; P₂ a P₃; P₃ a P₁](.assets/lpo_resumen_caps_3_4/lpo_diagrama_ciclo.svg)

<details>
<summary>Código fuente Mermaid</summary>
<pre><code>flowchart TD
    P1["P₁"] --&gt; P1
    P1 --&gt; P2["P₂"]
    P2 --&gt; P3["P₃"]
    P3 --&gt; P1</code></pre>
</details>

Para escucharlo sin mirar el gráfico:

> P uno se flecha a sí mismo y flecha a P dos. P dos flecha a P tres. P tres flecha a P uno. No hay otras flechas.

## 23.2. Una matriz de la relación

Las filas indican el origen y las columnas el destino:

| F | P₁ | P₂ | P₃ |
|---|---:|---:|---:|
| P₁ | 1 | 1 | 0 |
| P₂ | 0 | 0 | 1 |
| P₃ | 1 | 0 | 0 |

Esta tabla no es una tabla de verdad proposicional. Representa la extensión de una relación dentro de un modelo.

Por ejemplo:

> V_M(Fa₁a₂) = 1.

Pero:

> V_M(Fa₂a₁) = 0.

## 23.3. Todos flechan a alguno

Fórmula:

> **∀x∃yFxy.**

Para cada origen, buscamos algún destino.

- Para P₁ podemos elegir P₂.
- Para P₂ elegimos P₃.
- Para P₃ elegimos P₁.

Cada individuo tiene un testigo.

Por lo tanto:

> **V_M(∀x∃yFxy) = 1.**

## 23.4. Todos son flechados por alguno

Fórmula:

> **∀x∃yFyx.**

Ahora buscamos, para cada destino x, un origen y.

- P₁ es flechado por P₁ y también por P₃.
- P₂ es flechado por P₁.
- P₃ es flechado por P₂.

Por lo tanto:

> **V_M(∀x∃yFyx) = 1.**

El cambio de Fxy a Fyx invierte el papel de la variable cuantificada exteriormente.

## 23.5. Alguien flecha a todos

Fórmula:

> **∃x∀yFxy.**

Buscamos una fila que contenga solo unos.

- P₁ no flecha a P₃.
- P₂ no se flecha a sí mismo.
- P₃ no se flecha a sí mismo.

Ningún candidato sirve.

Por lo tanto:

> **V_M(∃x∀yFxy) = 0.**

Este modelo vuelve a mostrar que:

> Todos tienen algún destino

no implica:

> Existe un origen que alcanza todos los destinos.

# 24. Ejemplo completo con números naturales

## 24.1. El modelo

Dominio:

> **N = {0,1,2,3,…}.**

Constantes:

> I(aᵢ) = i.

Predicado unario:

> Qx: x es par.

Interpretación:

> **I(Q) = {0,2,4,6,…}.**

Predicado binario:

> Lxy: x es menor que y.

Interpretación:

> **I(L) = {⟨m,n⟩ ∈ N² | m < n}.**

Ejemplos:

> Qa₂ es verdadera: dos es par.

> La₄a₅ es verdadera: cuatro es menor que cinco.

## 24.2. Un número impar mayor que cada natural

Evaluemos:

> **∀x∃y(Lxy ∧ ¬Qy).**

Lectura:

> Para cada natural existe un natural mayor que él y que es impar.

No podemos revisar infinitos números uno por uno. Necesitamos un argumento general.

Tomemos un natural cualquiera m.

### Si m es par

Elegimos:

> n = m + 1.

Entonces:

- n es impar;
- m < n.

Por lo tanto, n satisface:

> Lxy ∧ ¬Qy.

### Si m es impar

Elegimos:

> n = m + 2.

Entonces:

- n sigue siendo impar;
- m < n.

También satisface la condición.

Como todo natural es par o impar, hemos cubierto todos los casos.

Por lo tanto:

> **V_M(∀x∃y(Lxy ∧ ¬Qy)) = 1.**

El testigo depende del número elegido, pero tenemos un procedimiento que produce uno para cualquiera.

# 25. Práctica de círculos y flechas

## 25.1. Datos completos del modelo

Dominio:

> **D = {P₁,P₂,P₃}.**

Constantes:

> I(a₁) = P₁.  
> I(a₂) = P₂.  
> I(a₃) = P₃.

Predicados:

> Cx: x tiene un círculo alrededor.  
> Fxy: x flecha a y.

Interpretaciones:

> **I(C) = {P₁,P₂}.**

> **I(F) = {⟨P₁,P₂⟩, ⟨P₁,P₃⟩, ⟨P₃,P₂⟩, ⟨P₃,P₃⟩}.**

Descripción:

> P uno y P dos tienen círculo. P tres no tiene círculo. P uno flecha a P dos y a P tres. P tres flecha a P dos y a sí mismo. P dos no tiene flechas salientes.

El gráfico de las flechas es:

![Relación sobre P₁, P₂ y P₃: P₁ apunta a P₂ y P₃; P₃ apunta a P₂ y a sí mismo](.assets/lpo_resumen_caps_3_4/lpo_diagrama_relaciones.svg)

<details>
<summary>Código fuente Mermaid</summary>
<pre><code>flowchart TD
    P1["P₁"] --&gt; P2["P₂"]
    P1 --&gt; P3["P₃"]
    P3 --&gt; P2
    P3 --&gt; P3</code></pre>
</details>

## 25.2. Consigna general

Para cada fórmula:

1. Explicá qué afirma.
2. Determiná su valor de verdad.
3. Justificá con testigos o contraejemplos.

Conviene detener la narración después de cada fórmula.

## i. ∃x∃y∃z(Fxy ∧ Cy ∧ Fxz ∧ ¬Cz)

Lectura:

> Existe un punto que flecha a un punto con círculo y a un punto sin círculo.

Es **verdadera**.

Elegimos:

> x = P₁.  
> y = P₂.  
> z = P₃.

P₁ flecha a ambos. P₂ tiene círculo y P₃ no.

## ii. ∀xFxx

Lectura:

> Todos los puntos se flechan a sí mismos.

Es **falsa**.

P₁ no se flecha a sí mismo.

También P₂ proporciona un contraejemplo.

## iii. ∀x(Fxx ↔ ¬Cx)

Lectura:

> Cada punto se flecha a sí mismo si y solo si no tiene círculo.

Es **verdadera**.

- P₁ tiene círculo y no tiene bucle: ambos lados del bicondicional son falsos.
- P₂ tiene círculo y no tiene bucle: ambos son falsos.
- P₃ no tiene círculo y tiene bucle: ambos son verdaderos.

Cada bicondicional es verdadero.

## iv. ∃x∃y(Fxy ∧ ¬Cx ∧ ¬Cy)

Lectura:

> Existe una flecha cuyo origen y destino carecen de círculo.

Es **verdadera**.

Elegimos:

> x = P₃.  
> y = P₃.

El bucle de P₃ sirve como testigo.

La fórmula no exige individuos distintos.

## v. ∀x(Fxx → ∃y(Fxy ∧ Cy))

Lectura:

> Cada punto que se flecha a sí mismo flecha también a algún punto con círculo.

Es **verdadera**.

El único punto con bucle es P₃, y flecha a P₂, que tiene círculo.

Para P₁ y P₂, el antecedente es falso. Sus condicionales son verdaderos.

## vi. ∀x(Cx → ∃yFxy)

Lectura:

> Todo punto con círculo flecha a alguno.

Es **falsa**.

P₂ tiene círculo y no flecha a ningún punto.

## vii. ∃x∃y(Fxy ∧ ¬Fyx ∧ ∃z(Fxz ∧ Fzy))

Lectura:

> Hay una flecha de x a y sin flecha inversa, y además existe un recorrido de x a y pasando por algún z.

Es **verdadera**.

Elegimos:

> x = P₁.  
> y = P₂.  
> z = P₃.

Se cumplen:

- P₁ flecha a P₂.
- P₂ no flecha a P₁.
- P₁ flecha a P₃.
- P₃ flecha a P₂.

Los resultados son:

> Verdadera, falsa, verdadera, verdadera, verdadera, falsa, verdadera.

# 26. Por qué necesitamos asignaciones

## 26.1. Volver al problema de los nombres

El enfoque por sustitución funciona si cada objeto del dominio tiene nombre.

Pero queremos interpretar modelos donde algunos objetos carezcan de nombre.

Necesitamos evaluar una condición como:

> Px

para un individuo determinado sin introducir necesariamente una nueva constante.

## 26.2. Una segunda razón: composicionalidad

La fórmula:

> ∃xPx

se construye colocando ∃x delante de:

> Px.

Su componente inmediato es Px, no las oraciones Pa, Pb, Pc que obtenemos mediante sustitución.

Si queremos tomar estrictamente el principio de composicionalidad, debemos poder interpretar **la fórmula abierta que aparece realmente como componente**.

Las asignaciones permiten hacerlo.

## 26.3. Una fórmula abierta no cambia su sintaxis

Si damos un valor a x y evaluamos Px, la expresión sigue siendo sintácticamente una fórmula abierta.

Lo que cambia es que ahora tiene un valor de verdad **respecto de una asignación**.

Asignar un individuo a una variable no equivale a reemplazar gráficamente esa variable por una constante.

# 27. Qué es una asignación

## 27.1. Definición

Una **asignación g** es una función que asigna un individuo del dominio a cada variable del lenguaje.

Por ejemplo:

> g(x) = Ana.  
> g(y) = Bruno.  
> g(z) = Carla.

Para una variable, la asignación proporciona una denotación temporal.

No modifica la interpretación de las constantes ni las extensiones de los predicados.

## 27.2. Por qué se asignan valores a todas las variables

Una fórmula concreta tiene una cantidad finita de variables libres.

Podríamos asignar valores únicamente a ellas, pero sería complicado definir una asignación diferente para cada fórmula.

Por simplicidad, g asigna valores a todas las variables del lenguaje.

Los valores irrelevantes no afectan a la fórmula evaluada.

Por ejemplo, el valor de Ax no depende de g(y) si y no aparece en ella.

## 27.3. No tiene que cubrir el dominio

Una asignación no tiene que ser sobreyectiva.

Puede asignar el mismo individuo a muchas variables, incluso a todas.

Cuando evaluamos cuantificadores, consideraremos modificaciones de esa asignación que permiten recorrer los distintos individuos del dominio.

# 28. Modelo, interpretación, asignación y valuación

Estas nociones cumplen funciones diferentes.

| Noción | Función |
|---|---|
| Modelo M | Fija el dominio y las interpretaciones |
| Interpretación I | Da denotación a constantes y extensión a predicados |
| Asignación g | Da valores a variables |
| Valuación V_M,g | Da valores de verdad a fórmulas usando M y g |

La expresión:

> **V_M,g(ϕ)**

se leerá:

> El valor de la fórmula fi en el modelo eme bajo la asignación ge.

Una fórmula abierta puede cambiar de valor al cambiar g.

Una oración no depende de la asignación inicial. Más adelante justificaremos por qué.

# 29. La interpretación de los términos

## 29.1. Definición 8 — Valor de un término

Por ahora, los términos son constantes o variables.

Representamos su denotación mediante:

> **|t|_M,g.**

Lectura:

> El valor del término te en el modelo eme bajo la asignación ge.

Se define así:

- Si t es una constante, **|t|_M,g = I(t)**.
- Si t es una variable, **|t|_M,g = g(t)**.

## 29.2. Ejemplo

Supongamos:

> I(a) = Ana.  
> g(x) = Bruno.

Entonces:

> |a|_M,g = Ana.

> |x|_M,g = Bruno.

Si cambiamos g(x), cambia la denotación de x.

Pero no cambia la denotación de a.

## 29.3. Atómicas con términos mezclados

Consideremos:

> Rax.

La constante a se interpreta mediante I.

La variable x se interpreta mediante g.

Por lo tanto:

> **V_M,g(Rax) = 1**

si y solo si:

> **⟨I(a), g(x)⟩ ∈ I(R).**

La notación de valor de término permite expresar la misma regla sin separar constantemente los casos de constantes y variables.

# 30. Evaluar fórmulas abiertas

Supongamos:

> D = {Ana, Bruno}.  
> I(P) = {Ana}.

Si:

> g(x) = Ana,

entonces:

> **V_M,g(Px) = 1.**

Si otra asignación h cumple:

> h(x) = Bruno,

entonces:

> **V_M,h(Px) = 0.**

La fórmula es la misma. El modelo es el mismo.

Lo que cambia es el individuo asignado a su variable libre.

Por eso no debemos preguntar simplemente:

> ¿Px es verdadera?

sin aclarar respecto de qué asignación, salvo que estemos preguntando por todas las asignaciones.

# 31. Modificar una asignación

## 31.1. La notación g[x/d]

Escribimos:

> **g[x/d]**

para la asignación que:

- asigna d a x;
- conserva los valores de g para todas las otras variables.

Lectura:

> Ge con equis asignado a de.

Ejemplo:

> g(x) = Ana.  
> g(y) = Bruno.

Si d es Carla, entonces:

> g[x/Carla](x) = Carla.

Pero:

> g[x/Carla](y) = Bruno.

Si g ya asignaba Carla a x, la modificación produce la misma asignación.

## 31.2. No confundir dos operaciones

| Notación | Qué cambia |
|---|---|
| [c/x]ϕ | Los símbolos de una fórmula: sustituye x libre por la constante c |
| g[x/d] | La asignación: da a x el individuo d |

La primera es una operación **sintáctica**.

La segunda es una operación **semántica**.

c es una constante del lenguaje.

d es un objeto del dominio y puede no tener nombre.

Además, el orden de la notación es diferente. Conviene leer cada operación en palabras antes de usarla.

# 32. Cómo evalúa un existencial una asignación

## 32.1. El problema de conservar la asignación sin modificarla

Consideremos:

> ∃yAxy.

Bajo una asignación g, esta fórmula dice:

> El individuo g(x) ama a alguien.

No basta con evaluar Axy bajo la asignación original.

Puede ocurrir que:

- g(x) sea Juan;
- g(y) sea Pedro;
- Juan no ame a Pedro;
- Juan sí ame a María.

Entonces:

> Axy es falsa bajo g,

pero:

> ∃yAxy es verdadera bajo g.

El existencial debe permitir que y tome el valor María.

## 32.2. Qué puede cambiar y qué debe conservarse

Al evaluar ∃yAxy:

- podemos cambiar el valor de y;
- debemos conservar el valor de x.

Si cambiáramos también x, ya no estaríamos preguntando si el individuo inicialmente considerado ama a alguien.

## 32.3. La cláusula existencial

> **V_M,g(∃yϕ) = 1**

si y solo si:

> Existe un d ∈ D tal que V_M,g[y/d](ϕ) = 1.

Lectura:

> La existencial es verdadera si podemos asignar a ye algún individuo del dominio, conservando los demás valores, y hacer verdadera la fórmula interna.

## 32.4. Por qué funciona

Si una asignación modificada hace verdadera Axy, el par:

> ⟨g(x), d⟩

pertenece a I(A).

Entonces el individuo g(x) ama a d.

En la otra dirección, si g(x) ama a algún d, asignar d a y produce una asignación bajo la cual Axy es verdadera.

Las dos condiciones coinciden exactamente.

# 33. Cómo evalúa un universal una asignación

La fórmula:

> ∀xϕ

es verdadera bajo g si ϕ resulta verdadera al asignar a x **cada individuo del dominio**, manteniendo los demás valores.

Formalmente:

> **V_M,g(∀xϕ) = 1**

si y solo si:

> Para todo d ∈ D, V_M,g[x/d](ϕ) = 1.

Un solo valor de d que haga falsa la fórmula interna basta para refutar la universal.

Los cuantificadores cambian valores de variables. **No cambian el dominio ni la extensión de los predicados.**

Cuando recorremos distintos valores de x, seguimos evaluando dentro del mismo modelo.

# 34. Definición completa de verdad mediante asignaciones

## Definición 9 — Verdad de Tarski

Sea:

> M = ⟨D,I⟩,

y sea g una asignación en D.

La valuación V_M,g se define recursivamente mediante estas ocho cláusulas.

## 34.1. Fórmulas atómicas

> **V_M,g(At₁…tₙ) = 1**

si y solo si:

> **⟨|t₁|_M,g, …, |tₙ|_M,g⟩ ∈ I(A).**

Leemos los términos, obtenemos sus denotaciones y comprobamos si la tupla pertenece a la extensión.

## 34.2. Negación

> **V_M,g(¬ϕ) = 1**

si y solo si:

> V_M,g(ϕ) = 0.

## 34.3. Conjunción

> **V_M,g(ϕ ∧ ψ) = 1**

si y solo si:

> V_M,g(ϕ) = 1 y V_M,g(ψ) = 1.

## 34.4. Disyunción

> **V_M,g(ϕ ∨ ψ) = 1**

si y solo si:

> Al menos una de las dos fórmulas vale uno.

## 34.5. Condicional

> **V_M,g(ϕ → ψ) = 1**

si y solo si:

> El antecedente vale cero o el consecuente vale uno.

## 34.6. Bicondicional

> **V_M,g(ϕ ↔ ψ) = 1**

si y solo si:

> Ambas fórmulas tienen el mismo valor.

## 34.7. Universal

> **V_M,g(∀xϕ) = 1**

si y solo si:

> Para todo d ∈ D, V_M,g[x/d](ϕ) = 1.

## 34.8. Existencial

> **V_M,g(∃xϕ) = 1**

si y solo si:

> Existe algún d ∈ D tal que V_M,g[x/d](ϕ) = 1.

Esta definición interpreta todas las fórmulas, abiertas o cerradas.

No exige que cada objeto tenga nombre.

# 35. Por qué solo importan las variables libres

## 35.1. El principio de dependencia

El valor de una fórmula depende de los valores que g asigna a sus **variables libres**.

Si dos asignaciones coinciden en todas las variables libres de ϕ, dan a ϕ el mismo valor de verdad en el mismo modelo.

Pueden diferir en otras variables sin afectar el resultado.

## 35.2. Ejemplo

En:

> ∃yAxy,

la única variable libre es x.

Cambiar el valor inicial de y no modifica la verdad de la fórmula completa: el existencial considera todos los valores posibles para y.

Cambiar x sí puede modificarla.

Puede que Juan ame a alguien y Pedro no.

## 35.3. Cómo entender la justificación

La idea puede seguirse por la construcción de las fórmulas.

- En una atómica, solo importan los valores de las variables que aparecen en sus argumentos.
- Las conectivas calculan su valor a partir de sus componentes.
- En una cuantificación sobre x, el valor inicial de x es reemplazado por los valores que recorre el cuantificador.
- Las demás variables libres conservan su valor.

Por eso el resultado de una cuantificación puede depender de otras variables libres, pero no del valor inicial de la variable que cuantifica.

# 36. Por qué las oraciones no dependen de g

Una oración no tiene variables libres.

Por lo tanto, no hay valores de g de los cuales dependa su verdad.

Si una oración es verdadera bajo una asignación, es verdadera bajo todas las asignaciones del mismo modelo.

Por eso podemos escribir:

> **V_M(ϕ)**

en vez de:

> V_M,g(ϕ),

cuando ϕ es una oración.

Ejemplo:

> ∀xPx

no depende del valor inicial de x, porque el universal recorre todos sus valores posibles.

En cambio:

> Px

sí puede depender de él.

Esta distinción es la razón semántica de la diferencia entre fórmulas abiertas y oraciones.

# 37. Cuantificación vacua y variables reutilizadas

## 37.1. Cuantificación vacua

Consideremos:

> ∀xPy.

Cambiar x no afecta Py.

Como el dominio es no vacío:

> **V_M,g(∀xPy) = V_M,g(Py).**

También:

> **V_M,g(∃xPy) = V_M,g(Py).**

La variable y sigue libre y su valor sí puede importar.

## 37.2. Reutilizar una variable ligada

Consideremos:

> **∀x(Ax ∧ ∃xBx).**

El universal asigna a x un individuo d para evaluar su alcance.

En el primer conyunto, Ax se evalúa con x = d.

En el segundo, el existencial cambia localmente x y busca algún e que satisfaga B.

No exige que B se aplique a d.

Por eso la fórmula equivale a:

> **∀x(Ax ∧ ∃yBy).**

Ejemplo:

> D = {1,2}.  
> I(A) = {1,2}.  
> I(B) = {1}.

La fórmula es verdadera:

- Todos satisfacen A.
- Existe un individuo que satisface B.

No exige que todos satisfagan B.

Las modificaciones de asignación se aplican dentro del alcance correspondiente. No “escapan” y cambian otras partes de la fórmula.

# 38. Rehacer el ejemplo de amor mediante asignaciones

## 38.1. Un lenguaje sin constantes

Dominio:

> H: un conjunto de personas.

Predicado:

> Axy: x ama a y.

Supongamos que Juan y María pertenecen al dominio y se aman mutuamente.

No necesitamos constantes que los nombren en el lenguaje formal.

## 38.2. Evaluación

Queremos evaluar:

> **∃x∃y(Axy ∧ Ayx).**

Tomemos una asignación inicial g cualquiera.

Primero elegimos:

> x = Juan.

Después:

> y = María.

La asignación resultante es:

> **g[x/Juan][y/María].**

Bajo ella:

> Axy es verdadera.

Y:

> Ayx es verdadera.

Por conjunción:

> Axy ∧ Ayx es verdadera.

María sirve como testigo para el existencial interior.

Juan sirve como testigo para el existencial exterior.

Por lo tanto:

> **V_M(∃x∃y(Axy ∧ Ayx)) = 1.**

La asignación inicial no importa porque la fórmula es una oración.

# 39. Rehacer el ejemplo de flechas mediante asignaciones

Retomemos:

> D = {P₁,P₂,P₃}.

> I(F) = {⟨P₁,P₁⟩, ⟨P₁,P₂⟩, ⟨P₂,P₃⟩, ⟨P₃,P₁⟩}.

Ahora podemos prescindir de las constantes.

## 39.1. ∀x∃yFxy

Tomamos una asignación inicial g.

Para cada valor d de x elegimos un valor e de y:

| Valor asignado a x | Testigo para y | Par presente |
|---|---|---|
| P₁ | P₂ | ⟨P₁,P₂⟩ |
| P₂ | P₃ | ⟨P₂,P₃⟩ |
| P₃ | P₁ | ⟨P₃,P₁⟩ |

En cada caso:

> V_M,g[x/d][y/e](Fxy) = 1.

Por el existencial, para cada d:

> V_M,g[x/d](∃yFxy) = 1.

Por el universal:

> **V_M,g(∀x∃yFxy) = 1.**

## 39.2. ∀x∃yFyx

Ahora elegimos un origen para cada destino:

| Valor asignado a x | Testigo para y | Par presente |
|---|---|---|
| P₁ | P₁ | ⟨P₁,P₁⟩ |
| P₂ | P₁ | ⟨P₁,P₂⟩ |
| P₃ | P₂ | ⟨P₂,P₃⟩ |

Por lo tanto:

> **V_M,g(∀x∃yFyx) = 1.**

## 39.3. ∃x∀yFxy

Para cada candidato d de x encontramos un contraejemplo e:

| Candidato para x | Contraejemplo para y | Par ausente |
|---|---|---|
| P₁ | P₃ | ⟨P₁,P₃⟩ |
| P₂ | P₂ | ⟨P₂,P₂⟩ |
| P₃ | P₃ | ⟨P₃,P₃⟩ |

Cada candidato falla.

Por lo tanto:

> **V_M,g(∃x∀yFxy) = 0.**

El resultado coincide con el método por sustitución, pero no hemos utilizado nombres.

# 40. Rehacer el ejemplo numérico mediante asignaciones

Modelo:

> D = N.  
> I(Q) = {0,2,4,…}.  
> I(L) = {⟨m,n⟩ | m < n}.

Fórmula:

> **∀x∃y(Lxy ∧ ¬Qy).**

Tomemos una asignación inicial g.

Para cada natural m, evaluamos el alcance bajo:

> g[x/m].

Si m es par, elegimos n = m + 1.

Si m es impar, elegimos n = m + 2.

En ambos casos:

> ⟨m,n⟩ ∈ I(L).

Y:

> n ∉ I(Q).

Por lo tanto:

> **V_M,g[x/m][y/n](Lxy ∧ ¬Qy) = 1.**

Esto proporciona un testigo para cada valor de x.

Concluimos:

> **V_M(∀x∃y(Lxy ∧ ¬Qy)) = 1.**

El razonamiento sobre los números es el mismo. Lo que cambió es la herramienta semántica: asignamos objetos a variables en lugar de sustituir variables por nombres.

# 41. Cuándo coinciden los dos enfoques

Si todos los objetos del dominio tienen nombre, la interpretación por sustitución y la interpretación mediante asignaciones dan el mismo valor a cada oración.

La relación entre ambas puede expresarse así:

> Evaluar [c/x]ϕ equivale a evaluar ϕ asignando a x el individuo I(c).

Formalmente:

> **V_M,g([c/x]ϕ) = V_M,g[x/I(c)](ϕ).**

La constante c se sustituye sintácticamente en el primer caso.

Su denotación se asigna semánticamente a x en el segundo.

Si hay objetos sin nombre, puede no existir una constante que permita realizar la sustitución correspondiente.

Las asignaciones no tienen esa limitación.

# 42. Práctica de los dos enfoques sobre el mismo modelo

Retomemos el modelo de círculos:

> I(C) = {P₁,P₂}.

> I(F) = {⟨P₁,P₂⟩, ⟨P₁,P₃⟩, ⟨P₃,P₂⟩, ⟨P₃,P₃⟩}.

La práctica consiste en justificar nuevamente los incisos i, iii y v mediante la definición de verdad con asignaciones.

## 42.1. Inciso i

> **∃x∃y∃z(Fxy ∧ Cy ∧ Fxz ∧ ¬Cz).**

Partimos de g y tomamos:

> h = g[x/P₁][y/P₂][z/P₃].

Bajo h, los cuatro componentes son verdaderos:

- ⟨P₁,P₂⟩ pertenece a I(F).
- P₂ pertenece a I(C).
- ⟨P₁,P₃⟩ pertenece a I(F).
- P₃ no pertenece a I(C).

La conjunción es verdadera.

Los tres valores elegidos proporcionan los testigos de los existenciales.

## 42.2. Inciso iii

> **∀x(Fxx ↔ ¬Cx).**

Para cada d ∈ D, evaluamos bajo g[x/d].

- Si d = P₁, ambos lados valen cero.
- Si d = P₂, ambos lados valen cero.
- Si d = P₃, ambos lados valen uno.

Todos los bicondicionales valen uno.

Por la cláusula universal, la oración es verdadera.

## 42.3. Inciso v

> **∀x(Fxx → ∃y(Fxy ∧ Cy)).**

Para d = P₁ y d = P₂, el antecedente vale cero.

Para d = P₃, el antecedente vale uno y elegimos:

> y = P₂.

Bajo g[x/P₃][y/P₂], Fxy y Cy son verdaderas.

El existencial es verdadero y el condicional también.

Como todos los casos valen uno, la universal es verdadera.

# 43. Práctica LPO 2.3.1.1 a

## 43.1. Datos

Dominio:

> D = {Sócrates, Platón, Aristóteles}.

Constantes:

> I(s) = Sócrates.  
> I(p) = Platón.  
> I(a) = Aristóteles.

Relación:

> I(R) = {⟨Sócrates,Platón⟩, ⟨Platón,Aristóteles⟩, ⟨Sócrates,Aristóteles⟩, ⟨Aristóteles,Aristóteles⟩}.

No necesitamos darle a R un significado histórico. La extensión es todo lo necesario.

## 43.2. Evaluaciones

### 1. ∀xRxa

**Verdadera.**

Todos los individuos se relacionan con Aristóteles.

### 2. ∃xRax

**Verdadera.**

Aristóteles se relaciona consigo mismo.

### 3. ¬∀xRxp

**Verdadera.**

No todos se relacionan con Platón. Platón, por ejemplo, no se relaciona consigo mismo.

### 4. ∃x∀yRyx

**Verdadera.**

Aristóteles es un destino común para todos.

### 5. ∃x∃y(Rxy ∧ ¬Ryx)

**Verdadera.**

Sócrates se relaciona con Platón, pero Platón no se relaciona con Sócrates.

### 6. ∀x(Rxa → ¬Rxs)

**Verdadera.**

Todos se relacionan con Aristóteles y ninguno se relaciona con Sócrates.

### 7. ∀x(Rxx ∨ Rxp)

**Falsa.**

Platón no se relaciona consigo mismo ni con Platón. Para x = Platón, ambos disyuntos son falsos.

# 44. Práctica LPO 2.3.1.1 b

## 44.1. Datos

> D = {1,2,3}.

> I(a₁) = 1; I(a₂) = 2; I(a₃) = 3.

> I(P) = {1,3}.

> I(R) = {⟨1,2⟩, ⟨2,3⟩, ⟨3,3⟩, ⟨1,3⟩}.

## 44.2. Evaluaciones

### 1. Ra₂a₃ ↔ Pa₂

**Falsa.**

Ra₂a₃ es verdadera. Pa₂ es falsa. El bicondicional une valores diferentes.

### 2. ¬Pa₂ → (Ra₁a₁ ∨ Ra₁a₂)

**Verdadera.**

El antecedente es verdadero. El consecuente también, porque ⟨1,2⟩ pertenece a I(R).

### 3. ∃x¬Ra₁x

**Verdadera.**

Uno no se relaciona consigo mismo. Elegimos x = 1.

### 4. ∀z¬Rzz

**Falsa.**

Tres se relaciona consigo mismo.

### 5. ∃x∀yRyx

**Verdadera.**

Todos se relacionan con tres.

### 6. ∀x∀y∀z((Rxy ∧ Ryz) → Rxz)

**Verdadera.**

Las cadenas de dos relaciones que aparecen en el modelo tienen la conexión requerida.

Por ejemplo, uno se relaciona con dos y dos con tres; también uno se relaciona con tres.

Las cadenas que utilizan el bucle de tres tampoco producen un contraejemplo.

### 7. ∀x(¬Px ↔ Rxa₃)

**Falsa.**

Para x = 1, ¬Px es falsa y Rxa₃ es verdadera.

### 8. ∃x∃y∃z(Px ∧ Py ∧ Pz)

**Verdadera.**

Podemos asignar uno a las tres variables.

**Tres existenciales no implican tres individuos distintos.**

# 45. Práctica LPO 2.3.1.1 c

## 45.1. Datos

Dominio:

> {Frege, Husserl, Russell, Wittgenstein}.

Constantes:

> f: Frege; h: Husserl; r: Russell; t: Wittgenstein.

Extensiones:

> I(P) = {Russell, Wittgenstein}.

> I(Q) = {Husserl}.

> I(R) = {⟨Frege,Husserl⟩, ⟨Frege,Russell⟩, ⟨Frege,Wittgenstein⟩, ⟨Russell,Wittgenstein⟩, ⟨Wittgenstein,Wittgenstein⟩}.

## 45.2. Evaluaciones

### 1. ∃x(Qx ∧ Rxr)

**Falsa.**

El único individuo que satisface Q es Husserl, y no se relaciona con Russell.

### 2. ∀xRxt

**Falsa.**

Husserl no se relaciona con Wittgenstein.

### 3. ∀x(Px → Rxt)

**Verdadera.**

Russell y Wittgenstein, los individuos que satisfacen P, se relacionan con Wittgenstein.

### 4. ∀x(Px ∨ Qx)

**Falsa.**

Frege no satisface P ni Q.

### 5. ∃x(Px ∧ Rxx)

**Verdadera.**

Wittgenstein satisface P y se relaciona consigo mismo.

### 6. ∃x(Rxt ∧ ¬Qx)

**Verdadera.**

Frege sirve como testigo. Se relaciona con Wittgenstein y no satisface Q.

### 7. ∀x(Px → ∃yRxy)

**Verdadera.**

Russell y Wittgenstein tienen al menos un destino en R.

### 8. ∀x(Qx → ∀y¬Rxy)

**Verdadera.**

El único individuo que satisface Q es Husserl, que no tiene relaciones salientes.

Para los demás, el antecedente Qx es falso.

# 46. Práctica sobre varios existenciales

## Práctica LPO 2.3.1.2 b

Datos:

> D = {1,2}.

> I(a₁) = 1.  
> I(a₂) = 2.

> I(P) = {1}.

Consigna:

> Evaluá ∃x∃y(Px ∧ Py).

Es **verdadera**.

Elegimos:

> x = 1.  
> y = 1.

Ambos componentes son verdaderos.

La fórmula exige valores para dos variables, pero no exige que esos valores sean diferentes.

Para expresar que hay dos individuos distintos con la propiedad P, necesitaríamos agregar:

> x ≠ y.

Eso se desarrollará con identidad.

# 47. Práctica sobre un dominio infinito

## Práctica LPO 2.3.1.2 e

Datos:

> D = N.

> I(aᵢ) = i.

> I(P) = el conjunto de los números primos.

> I(R) = {⟨x,y⟩ | x > y}.

Rxy significa que x es mayor que y.

## 47.1. ∃x(Px ∧ Rxa₇)

Lectura:

> Existe un número primo mayor que siete.

Es **verdadera**.

Once proporciona un testigo.

## 47.2. ∀x∃yRyx

Lectura:

> Para cada natural existe uno mayor.

Es **verdadera**.

Para cualquier m, podemos elegir m + 1.

No es necesario que el número mayor sea primo.

## 47.3. ∃x∀yRxy

Lectura:

> Existe un natural mayor que todos los naturales.

Es **falsa**.

Para cualquier candidato m, el número m + 1 es mayor que él.

Además, la universal incluye el caso y = x, y ningún número es estrictamente mayor que sí mismo.

## 47.4. ∀x∃y(Ryx ∧ Py ∧ Pa₄)

Es **falsa**.

El componente Pa₄ afirma:

> Cuatro es primo.

Eso es falso.

Por lo tanto, la conjunción interna es falsa para cualquier elección de x e y.

El hecho de que pueda haber números primos mayores que x no salva una conjunción que contiene un componente falso.

# 48. El ejercicio decisivo sobre objetos sin nombre

## Práctica LPO 2.3.1.6

Dominio:

> **D = {Frege, Russell, Tarski, Gödel, Quine}.**

Nombres considerados:

> I(a₁) = Frege.  
> I(a₂) = Russell.  
> I(a₃) = Tarski.  
> I(a₄) = Gödel.

El supuesto crucial es que ningún nombre disponible designa a Quine.

Predicado:

> **I(P) = {Frege, Russell, Tarski, Gödel}.**

Fórmula:

> **∀xPx ↔ (Pa₁ ∧ Pa₂ ∧ Pa₃ ∧ Pa₄).**

## 48.1. El lado derecho

Las cuatro constantes designan individuos que pertenecen a I(P).

Por lo tanto:

> Pa₁ ∧ Pa₂ ∧ Pa₃ ∧ Pa₄

es verdadera.

## 48.2. El lado izquierdo

∀xPx afirma que todos los individuos del dominio satisfacen P.

Pero Quine no pertenece a I(P).

Por lo tanto:

> ∀xPx

es falsa.

## 48.3. El bicondicional

El bicondicional tiene:

- lado izquierdo falso;
- lado derecho verdadero.

Por lo tanto, la fórmula completa es **falsa**.

## 48.4. Qué ocurriría con una aplicación mecánica de sustituciones

Si revisáramos solo las constantes disponibles, encontraríamos que todas sus instancias de P son verdaderas.

Podríamos concluir incorrectamente que ∀xPx es verdadera y que el bicondicional también lo es.

El error es omitir a Quine.

**No es que los dos métodos correctos se contradigan.** El enfoque por sustitución requiere que todos los objetos tengan nombre, y aquí esa condición no se cumple.

El enfoque mediante asignaciones detecta el contraejemplo directamente:

> g[x/Quine].

Bajo esa asignación:

> V_M,g[x/Quine](Px) = 0.

Este ejercicio muestra exactamente por qué necesitamos la semántica más general.

# 49. Ampliar un modelo puede cambiar una universal

## Práctica LPO 2.3.1.5

Modelo inicial:

> D = {1,2}.

> I(P) = {1}.

Son verdaderas:

> ∃xPx.

y:

> ¬∀xPx.

La primera tiene como testigo uno.

La segunda tiene como contraejemplo dos.

Ahora permitimos un modelo ampliado en el que:

> D ⊆ D′.

y:

> I(P) ⊆ I′(P).

Es decir, podemos agregar objetos y agregar miembros a la extensión de P.

## 49.1. ¿Puede volverse falsa ∃xPx?

No, bajo estas condiciones.

Uno sigue perteneciendo a la extensión ampliada de P.

El testigo original se conserva.

## 49.2. ¿Puede volverse falsa ¬∀xPx?

Sí.

Por ejemplo, conservamos:

> D′ = {1,2},

y ampliamos:

> I′(P) = {1,2}.

Ahora todos satisfacen P.

Por lo tanto:

> ∀xPx

es verdadera y:

> ¬∀xPx

es falsa.

Conservar testigos positivos no equivale a conservar contraejemplos negativos.

# 50. Qué diferencia hay entre una tabla proposicional y un modelo

En lógica proposicional, una tabla de verdad recorre combinaciones de valores para las atómicas.

En un modelo de predicados, la interpretación determina los valores de las atómicas según los objetos y las extensiones.

No podemos asignar valores arbitrarios a todas las oraciones atómicas sin respetar el modelo.

Por ejemplo, si:

> I(a) = I(b),

entonces:

> Pa

y:

> Pb

tienen el mismo valor.

Si P y Q tienen la misma extensión:

> Pa

y:

> Qa

también tienen el mismo valor.

La estructura del modelo introduce conexiones que una asignación independiente de valores a las atómicas no representa.

Las tablas proposicionales siguen sirviendo para las conectivas, pero no reemplazan la semántica de individuos y predicados.

# 51. Una conexión con la metateoría proposicional

## Práctica LP 1.3.2.3 l y m

Las afirmaciones son:

> Existe una valuación que hace verdaderas todas las letras proposicionales.

> Existe una valuación que hace verdaderas todas las fórmulas.

La primera es **verdadera**: podemos asignar uno a cada letra proposicional.

La segunda es **falsa**: si p es verdadera, ¬p es falsa. No pueden ser verdaderas todas las fórmulas.

En predicados sucede algo parecido.

Podemos elegir extensiones completas:

> I(A) = D para cada predicado unario A.

> I(R) = D² para cada predicado binario R.

Así, todas las atómicas correspondientes son verdaderas.

Pero sus negaciones son falsas.

Además:

> ∃x(Px ∧ ¬Px)

es falsa en cualquier modelo: ningún individuo puede satisfacer simultáneamente P y su negación bajo la semántica clásica.

La construcción de un modelo no permite ignorar las reglas de las conectivas.

# 52. Un procedimiento para evaluar fórmulas

Cuando tengas que resolver una práctica de verdad en un modelo, seguí este recorrido.

## 52.1. Identificá los datos

Escribí por separado:

- el dominio;
- las denotaciones de constantes;
- las extensiones de predicados;
- la asignación, si hay variables libres.

## 52.2. Traducí la fórmula a palabras

No empieces buscando pares sin saber qué exige la fórmula.

Distinguí:

> Cada origen tiene algún destino.

de:

> Existe un origen común para todos los destinos.

## 52.3. Identificá la operación principal

Si es una conjunción, ambas partes deben ser verdaderas.

Si es una universal, hay que recorrer todos los individuos.

Si es una existencial, buscamos un testigo completo.

Si es una negación, primero comprendemos qué afirma la fórmula negada.

## 52.4. Conservá los valores que deben mantenerse

En ∃yAxy, buscá valores para y sin cambiar el individuo asignado a x.

En ∀x∃yAxy, el testigo para y puede cambiar cuando cambia x.

En ∃y∀xAxy, elegís y una vez y lo conservás mientras recorrés x.

## 52.5. Justificá con el tipo de evidencia adecuado

| Resultado buscado | Evidencia necesaria |
|---|---|
| Existencial verdadera | Un testigo |
| Existencial falsa | Todos los candidatos fallan |
| Universal verdadera | Todos los individuos cumplen |
| Universal falsa | Un contraejemplo |

En dominios infinitos, “todos cumplen” necesita un argumento general, no una lista de ejemplos.

## 52.6. Revisá condiciones ocultas

Preguntate:

- ¿Estoy suponiendo que dos variables deben ser distintas?
- ¿Estoy ignorando los bucles?
- ¿Estoy mirando los pares en el orden correcto?
- ¿Estoy aplicando sustitución a un dominio con objetos sin nombre?
- ¿Estoy suponiendo que una universal restringida afirma existencia?

Estas preguntas detectan buena parte de los errores habituales.

# 53. Autoevaluación final

Detené la narración después de cada pregunta e intentá responder con tus propias palabras.

## Pregunta 1

¿Qué determina la identidad de un conjunto?

**Respuesta:** sus elementos. Dos conjuntos con exactamente los mismos miembros son iguales.

## Pregunta 2

¿Qué diferencia hay entre a ∈ A y {a} ⊆ A?

**Respuesta:** la primera expresa pertenencia de un individuo; la segunda, inclusión de un conjunto unitario. Son equivalentes en este caso, pero las relaciones ∈ y ⊆ son diferentes.

## Pregunta 3

¿Por qué ∅ ⊆ A para cualquier A?

**Respuesta:** porque no existe ningún elemento del vacío que viole la condición de pertenecer a A.

## Pregunta 4

¿Por qué necesitamos pares ordenados?

**Respuesta:** porque los argumentos de una relación pueden cumplir papeles diferentes y cambiar su orden puede cambiar lo afirmado.

## Pregunta 5

¿Qué es un modelo?

**Respuesta:** un dominio no vacío junto con una interpretación de las constantes y los predicados del lenguaje.

## Pregunta 6

¿Cómo se interpreta un predicado unario?

**Respuesta:** mediante un subconjunto del dominio: los individuos a los que se aplica.

## Pregunta 7

¿Cómo se interpreta un predicado binario?

**Respuesta:** mediante un conjunto de pares ordenados de individuos del dominio.

## Pregunta 8

¿Qué condición necesita la interpretación por sustitución?

**Respuesta:** que cada objeto del dominio tenga al menos un nombre.

## Pregunta 9

¿Qué aporta una asignación?

**Respuesta:** valores para las variables, tomados directamente del dominio.

## Pregunta 10

¿Qué cambia g[x/d]?

**Respuesta:** solamente el valor asignado a x. Conserva los valores de todas las otras variables.

## Pregunta 11

¿Qué diferencia hay entre [c/x]ϕ y g[x/d]?

**Respuesta:** la primera modifica una expresión mediante sustitución de símbolos; la segunda modifica la asignación de un objeto a una variable.

## Pregunta 12

¿De qué valores de g depende una fórmula?

**Respuesta:** de los valores asignados a sus variables libres.

## Pregunta 13

¿Por qué una oración no depende de la asignación inicial?

**Respuesta:** porque no tiene variables libres. Sus cuantificadores determinan los valores relevantes.

## Pregunta 14

¿Qué necesitás para refutar ∀x∃yRxy?

**Respuesta:** un individuo x que no tenga ningún y relacionado en el sentido requerido.

## Pregunta 15

¿Qué necesitás para refutar ∃x∀yRxy?

**Respuesta:** mostrar que cada candidato x tiene al menos un y con el cual la relación no se cumple.

## Pregunta 16

¿Cuándo coinciden sustitución y asignaciones?

**Respuesta:** cuando todos los objetos del dominio tienen nombre y ambos métodos se aplican correctamente.

---

La herramienta que queda establecida es esta: **una fórmula se evalúa mediante su construcción, dentro de un modelo y, cuando tiene variables libres, respecto de una asignación**. En la tercera parte utilizaremos esta definición para estudiar qué fórmulas son verdaderas en todos los modelos, cuándo un argumento es válido y cómo se amplía el lenguaje con identidad y funciones.


# Lógica de predicados — Parte III
## Validez, equivalencias, identidad, relaciones y funciones

Hasta aquí aprendimos a construir fórmulas y a interpretarlas en modelos. Ahora vamos a usar esas herramientas para responder preguntas más generales.

¿Cómo demostramos que una fórmula es verdadera en cualquier modelo? ¿Cuándo podemos transformar una fórmula sin cambiar su significado? ¿Cómo expresamos que alguien ama solamente a una persona, que existen exactamente dos objetos o que una relación es transitiva? ¿Qué cambia cuando incorporamos símbolos de función?

Esta última parte desarrolla esas cuestiones e integra ejercicios con sus soluciones. Las fórmulas importantes van acompañadas de una lectura en palabras. Cuando aparezca una pausa de práctica, intentá resolver el problema antes de continuar: la explicación posterior está pensada para que puedas comprobar tu razonamiento.

---

## 1. Recordatorio: qué estamos evaluando cuando evaluamos una fórmula

Un modelo tiene un dominio no vacío y una interpretación de los símbolos no lógicos:

$$
M=\langle D,I\rangle.
$$

El dominio $D$ contiene los objetos sobre los que hablamos. La interpretación $I$ determina qué objetos designan las constantes y qué propiedades o relaciones expresan las letras de predicado.

Una asignación $g$ indica qué objeto corresponde a cada variable.

Escribimos:

$$
V_{M,g}(\varphi)=1
$$

para decir que la fórmula $\varphi$ es verdadera en el modelo $M$ bajo la asignación $g$.

Si $\varphi$ es una oración, es decir, si no tiene variables libres, su verdad no depende de la asignación. En ese caso podemos escribir simplemente:

$$
V_M(\varphi)=1.
$$

Los cuantificadores modifican temporalmente la asignación de una variable:

$$
V_{M,g}(\forall x\varphi)=1
$$

si $\varphi$ resulta verdadera al asignarle a $x$ **cada objeto del dominio**.

Por su parte:

$$
V_{M,g}(\exists x\varphi)=1
$$

si $\varphi$ resulta verdadera al asignarle a $x$ **al menos un objeto del dominio**.

Estas dos cláusulas van a sostener todas las demostraciones de esta parte.

---

## 2. Verdad en un modelo, validez y contradicción

### 2.1. Una fórmula verdadera puede depender de cómo sea el mundo del modelo

Consideremos:

$$
\forall xAx.
$$

Se lee: «Todos los objetos tienen la propiedad A».

Esta oración es verdadera en un modelo donde:

$$
I(A)=D.
$$

Pero es falsa en un modelo donde algún objeto no pertenece a $I(A)$.

Por tanto, puede ser verdadera sin ser una verdad lógica.

La distinción es fundamental:

> La verdad en un modelo depende de una interpretación particular. La validez exige verdad en todos los modelos.

### 2.2. Validez universal

Una fórmula $\varphi$ es **universalmente válida** si es verdadera en todo modelo y bajo toda asignación:

$$
\models\varphi
$$

si y solo si:

$$
V_{M,g}(\varphi)=1
$$

para todo modelo $M$ y toda asignación $g$.

Se lee: «La fórmula phi es válida».

Cuando $\varphi$ es una oración, podemos omitir la referencia a las asignaciones.

Un ejemplo es:

$$
\forall x(Ax\lor\neg Ax).
$$

Se lee: «Para todo objeto, ese objeto tiene A o no tiene A».

Sea cual sea el dominio y sea cual sea la interpretación de A, cada objeto pertenece o no pertenece a su extensión. Por eso la oración es válida.

Otro ejemplo:

$$
\forall x(Ax\land Bx)\to\forall xAx.
$$

Se lee: «Si todos tienen A y B, entonces todos tienen A».

No necesitamos saber qué significan A y B. La verdad del antecedente garantiza la verdad del consecuente.

Un tercer ejemplo:

$$
\bigl(\forall x(Ax\lor Bx)\land\exists x\neg Ax\bigr)
\to
\exists xBx.
$$

Se lee:

«Si todos tienen A o B, y alguien no tiene A, entonces alguien tiene B».

¿Por qué es válida? Porque el objeto que no tiene A debe tener B: el primer componente del antecedente obliga a que ese mismo objeto tenga al menos una de las dos propiedades.

### 2.3. Contradicción

Una fórmula es una **contradicción** si es falsa en todo modelo y bajo toda asignación.

Por ejemplo:

$$
\forall x(Ax\land\neg Ax).
$$

Se lee: «Todo objeto tiene A y no tiene A».

Como el dominio es no vacío, existe algún objeto al que habría que atribuirle simultáneamente A y no A. Eso es imposible.

Otro ejemplo:

$$
\forall xAx\land\exists y\neg Ay.
$$

Se lee: «Todos tienen A y alguien no tiene A».

El segundo componente proporciona un contraejemplo al primero. Por tanto, la conjunción nunca puede ser verdadera.

La no vacuidad del dominio importa. Si admitiéramos dominios vacíos, la primera fórmula sería verdadera por vacuidad. En esta exposición seguimos trabajando con dominios no vacíos.

### 2.4. Una contradicción que reproduce una estructura paradójica

Consideremos:

$$
\exists x\forall y(Ryx\leftrightarrow\neg Ryy).
$$

Se lee:

«Existe un objeto x tal que, para todo objeto y, y se relaciona con x si y solo si y no se relaciona consigo mismo».

Supongamos que existe ese objeto, al que llamaremos $d$.

La condición universal debe cumplirse también cuando $y$ es precisamente $d$. Entonces exige:

$$
Rdd\leftrightarrow\neg Rdd.
$$

Pero una proposición no puede tener el mismo valor de verdad que su negación.

Por tanto, la fórmula no tiene modelos.

El procedimiento es muy útil: cuando una condición universal caracteriza un supuesto objeto, preguntate qué ocurre al aplicarle esa condición **al propio objeto caracterizado**.

### 2.5. Satisfacibilidad y contingencia

Una fórmula es **satisfacible** si es verdadera en algún modelo bajo alguna asignación.

Una fórmula es **contingente** si puede ser verdadera en unas interpretaciones y falsa en otras.

Por ejemplo:

$$
\exists xAx
$$

es contingente. Es verdadera si $I(A)$ contiene algún objeto y falsa si $I(A)$ es vacío.

Las relaciones entre estas nociones son:

- $\varphi$ es válida si y solo si $\neg\varphi$ es una contradicción.
- $\varphi$ es una contradicción si y solo si $\neg\varphi$ es válida.
- $\varphi$ no es válida si existe un modelo y una asignación que la hacen falsa.
- $\varphi$ no es una contradicción si existe un modelo y una asignación que la hacen verdadera.

Para refutar una supuesta validez basta un contraejemplo. Para demostrarla, un conjunto de ejemplos favorables nunca alcanza.

---

## 3. La conexión con las tautologías proposicionales

En lógica proposicional hablamos de tautologías. En lógica de predicados solemos hablar de fórmulas universalmente válidas.

Las tautologías proposicionales siguen siendo útiles: si reemplazamos sus letras proposicionales por fórmulas de predicados, obtenemos fórmulas válidas.

Por ejemplo, de:

$$
(p\land q)\to p
$$

obtenemos:

$$
(Ac\land Bc)\to Ac,
$$

y también:

$$
\bigl(\forall xAx\land\exists yBy\bigr)\to\forall xAx.
$$

En ambos casos la validez depende de la estructura de las conectivas.

Sin embargo, algunas fórmulas de predicados son válidas por razones que involucran los cuantificadores:

$$
\forall xAx\to\exists xAx.
$$

Si tratáramos sus dos componentes como proposiciones completamente independientes, quedaríamos con $p\to q$, que no es una tautología. Pero los componentes originales no son independientes: en un dominio no vacío, que todos tengan A garantiza que alguien tenga A.

### Práctica proposicional — ejercicio 1.3.1.1

Recordemos cuatro casos.

**a)**

$$
p\land\neg p
$$

es una contradicción.

**d)**

$$
\neg\bigl(p\to(q\to p)\bigr)
$$

también es una contradicción.

Para comprobarlo, observá que $p\to(q\to p)$ siempre es verdadero. Si $p$ es falso, el condicional exterior es verdadero. Si $p$ es verdadero, $q\to p$ es verdadero porque tiene consecuente verdadero.

**h)**

$$
(p\to q)\lor(q\to r)
$$

es una tautología.

Para que la disyunción fuera falsa, ambos condicionales deberían ser falsos. El primero exigiría $p$ verdadero y $q$ falso; el segundo exigiría $q$ verdadero y $r$ falso. Las dos exigencias sobre $q$ son incompatibles.

**j)**

$$
\neg\neg r\lor((q\land p)\to p)
$$

es una tautología, porque su segundo disyunto siempre es verdadero.

Estas formas pueden recibir fórmulas cuantificadas en lugar de $p$, $q$ y $r$. Su comportamiento proposicional se conserva.

---

## 4. Equivalencia lógica

Dos fórmulas son **lógicamente equivalentes** si tienen el mismo valor de verdad en todo modelo y bajo toda asignación.

Escribiremos:

$$
\varphi\equiv\psi.
$$

Eso significa:

$$
V_{M,g}(\varphi)=V_{M,g}(\psi)
$$

para todo $M$ y toda $g$.

Por ejemplo:

$$
\forall xAx\equiv\forall yAy.
$$

Las dos dicen que todos los objetos tienen A. La diferencia entre los nombres de las variables ligadas no modifica su significado.

También se cumple:

$$
\varphi\equiv\psi
\quad\text{si y solo si}\quad
\models(\varphi\leftrightarrow\psi).
$$

No confundas el signo de equivalencia con el bicondicional.

El bicondicional es una fórmula del lenguaje. La equivalencia es una afirmación sobre dos fórmulas. Decir que son equivalentes equivale a afirmar que su bicondicional es válido.

### 4.1. Equivalencia no significa que ambas fórmulas sean válidas

Consideremos:

$$
p\to q
$$

y:

$$
\neg p\lor q.
$$

Son equivalentes, pero ambas son contingentes.

Si $p$ es verdadero y $q$ falso, ambas son falsas. En otras valuaciones son verdaderas.

**Ejercicio 1.3.1.2, apartados k y l.** Estas dos fórmulas proporcionan:

- Dos contingencias equivalentes.
- Una fórmula que utiliza solamente el condicional y otra que utiliza solamente negación y disyunción.

**Ejercicio 1.3.2.2, apartado a.** La afirmación:

«Si el bicondicional entre dos fórmulas es válido, entonces ambas son válidas»

es falsa.

Un contraejemplo todavía más sencillo consiste en tomar:

$$
\varphi=p,\qquad\psi=p.
$$

El bicondicional $p\leftrightarrow p$ es válido, pero $p$ no lo es.

### 4.2. Implicación válida y equivalencia

Si:

$$
\models(\varphi\leftrightarrow\psi),
$$

entonces:

$$
\models(\varphi\to\psi)
$$

y:

$$
\models(\psi\to\varphi).
$$

La equivalencia exige las dos direcciones.

Una sola dirección puede ser válida sin que haya equivalencia:

$$
\models(\forall xAx\to\exists xAx).
$$

Pero:

$$
\exists xAx\to\forall xAx
$$

no es válida.

En un dominio con dos objetos, uno puede tener A y el otro no.

---

## 5. Cambiar variables ligadas: cómo hacerlo sin cambiar el significado

La variable ligada funciona como un lugar temporal para recorrer objetos. Su nombre puede cambiarse, pero el cambio debe respetar las conexiones entre cuantificadores y ocurrencias.

### 5.1. Un cambio seguro

Podemos transformar:

$$
\forall x(Ax\to Bx)
$$

en:

$$
\forall z(Az\to Bz).
$$

Si $z$ no aparece en la fórmula original, el cambio es seguro.

Las dos fórmulas dicen:

«Todo objeto que tiene A tiene B».

### 5.2. Primer peligro: capturar una variable libre

Consideremos:

$$
\exists xAxy.
$$

La variable $y$ está libre. La fórmula dice que alguien mantiene A con el objeto asignado a $y$.

Si reemplazamos descuidadamente $x$ por $y$, obtenemos:

$$
\exists yAyy.
$$

Ahora la variable que estaba libre quedó ligada. La nueva fórmula dice que alguien mantiene A consigo mismo.

Las dos fórmulas no son equivalentes.

Para comprobarlo, tomemos:

$$
D=\{a,b\},
$$

con:

$$
I(A)=\{(a,b)\},
$$

y una asignación que le da a $y$ el objeto $b$.

Entonces:

$$
\exists xAxy
$$

es verdadera: $a$ se relaciona con $b$.

Pero:

$$
\exists yAyy
$$

es falsa: no hay ninguna pareja de la forma $(d,d)$ en la relación.

### 5.3. Segundo peligro: un cuantificador interno captura la variable nueva

Consideremos:

$$
\forall x\exists yAxy.
$$

Si intentamos cambiar la variable del cuantificador exterior de $x$ a $y$, obtenemos:

$$
\forall y\exists yAyy.
$$

La ocurrencia introducida quedó bajo el alcance del cuantificador existencial interno.

Además, el cuantificador universal exterior ya no liga ninguna ocurrencia. En un dominio no vacío, la fórmula resultante equivale a:

$$
\exists yAyy.
$$

La primera fórmula afirma que cada objeto se relaciona con algún objeto. La segunda afirma que algún objeto se relaciona consigo mismo.

Un modelo con:

$$
I(A)=\{(a,b),(b,a)\}
$$

hace verdadera la primera y falsa la segunda.

En una lectura familiar, todos pueden tener una madre sin que nadie sea madre de sí mismo.

### 5.4. Definición: una variable libre para sustituir a otra

Decimos que **$y$ está libre para sustituir a $x$ en $\varphi$** cuando ninguna ocurrencia libre de $x$ en $\varphi$ está dentro del alcance de un cuantificador que liga $y$.

La condición impide que las nuevas ocurrencias de $y$ queden capturadas.

Para cambiar:

$$
\forall x\varphi
$$

por:

$$
\forall y([y/x]\varphi),
$$

debemos exigir:

1. Que $y$ no aparezca libre en $\varphi$.
2. Que $y$ esté libre para sustituir a $x$ en $\varphi$.

Bajo esas condiciones:

$$
\forall x\varphi
\equiv
\forall y([y/x]\varphi).
$$

También:

$$
\exists x\varphi
\equiv
\exists y([y/x]\varphi).
$$

La notación $[y/x]\varphi$ significa que reemplazamos las ocurrencias libres de $x$ por $y$.

Una estrategia práctica evita casi todos los problemas:

> Elegí una variable que no aparezca en la fórmula y reemplazá únicamente las ocurrencias que liga el cuantificador cuyo nombre estás cambiando.

### 5.5. Sustitución por términos

Más generalmente, un término $t$ está libre para sustituir a $x$ en $\varphi$ si ninguna variable de $t$ queda capturada al introducirlo en las posiciones libres de $x$.

Por ejemplo, en:

$$
\exists yRxy
$$

no podemos sustituir libremente $x$ por $y$. El resultado:

$$
\exists yRyy
$$

cambia el papel de la variable introducida.

Una constante no contiene variables. Por eso su introducción no produce este tipo de captura.

---

## 6. Sustituir subfórmulas equivalentes

Si dos fórmulas son equivalentes, podemos reemplazar una por la otra dentro de una fórmula mayor sin alterar su valor de verdad, manteniendo intacto el resto de su estructura.

Por ejemplo:

$$
\neg\exists xAx
\equiv
\forall x\neg Ax.
$$

Entonces:

$$
(\neg\exists xAx)\lor Bb
$$

equivale a:

$$
(\forall x\neg Ax)\lor Bb.
$$

Este principio permite transformar fórmulas por etapas.

Hay que distinguirlo del cambio de nombre de variables. Reemplazar una subfórmula por otra equivalente y modificar letras sin controlar sus ligaduras son operaciones diferentes.

---

## 7. Negar cuantificadores

Las siguientes equivalencias son fundamentales:

$$
\forall x\neg\varphi
\equiv
\neg\exists x\varphi,
$$

$$
\forall x\varphi
\equiv
\neg\exists x\neg\varphi,
$$

$$
\neg\forall x\varphi
\equiv
\exists x\neg\varphi,
$$

$$
\neg\forall x\neg\varphi
\equiv
\exists x\varphi.
$$

Podemos leerlas así:

| Fórmula | Lectura |
|---|---|
| $\forall x\neg\varphi$ | Ningún objeto satisface phi. |
| $\neg\exists x\varphi$ | No existe un objeto que satisfaga phi. |
| $\forall x\varphi$ | Todos satisfacen phi. |
| $\neg\exists x\neg\varphi$ | No existe un contraejemplo a phi. |
| $\neg\forall x\varphi$ | No todos satisfacen phi. |
| $\exists x\neg\varphi$ | Existe un contraejemplo a phi. |

### 7.1. Por qué son equivalentes

Demostremos:

$$
\forall x\neg\varphi
\equiv
\neg\exists x\varphi.
$$

La fórmula de la izquierda es verdadera si, para cada objeto $d$:

$$
V_{M,g[x/d]}(\varphi)=0.
$$

Eso significa que no existe ningún objeto $d$ para el que:

$$
V_{M,g[x/d]}(\varphi)=1.
$$

Por la cláusula del existencial, esto equivale a decir que:

$$
V_{M,g}(\exists x\varphi)=0.
$$

Y, por la cláusula de negación, equivale a:

$$
V_{M,g}(\neg\exists x\varphi)=1.
$$

Las otras equivalencias se obtienen mediante este resultado y la doble negación.

### 7.2. Negar una cadena de cuantificadores

Consideremos:

$$
\neg\forall x\exists yRxy.
$$

Negamos primero el universal:

$$
\exists x\neg\exists yRxy.
$$

Luego negamos el existencial:

$$
\exists x\forall y\neg Rxy.
$$

Por tanto:

$$
\neg\forall x\exists yRxy
\equiv
\exists x\forall y\neg Rxy.
$$

La lectura también muestra el resultado:

«No todos se relacionan con alguien»

equivale a:

«Existe alguien que no se relaciona con nadie».

Otra transformación:

$$
\neg\exists x\forall yRxy
\equiv
\forall x\exists y\neg Rxy.
$$

Se lee:

«No hay alguien que se relacione con todos»

equivale a:

«Para cada individuo hay alguien con quien no se relaciona».

### Pausa de práctica

Negá:

$$
\forall x\bigl(Ax\to\exists y(By\land Rxy)\bigr).
$$

Primero:

$$
\exists x\neg\bigl(Ax\to\exists y(By\land Rxy)\bigr).
$$

Usamos:

$$
\neg(P\to Q)\equiv P\land\neg Q.
$$

Obtenemos:

$$
\exists x\bigl(Ax\land\neg\exists y(By\land Rxy)\bigr).
$$

Finalmente:

$$
\exists x\bigl(Ax\land\forall y\neg(By\land Rxy)\bigr).
$$

También podemos escribir:

$$
\exists x\bigl(Ax\land\forall y(By\to\neg Rxy)\bigr).
$$

La negación afirma que existe un A que no se relaciona con ningún B.

---

## 8. Distribuir cuantificadores sobre conectivas

### 8.1. El universal distribuye sobre la conjunción

Se cumple:

$$
\forall x(\varphi\land\psi)
\equiv
(\forall x\varphi)\land(\forall x\psi).
$$

Por ejemplo:

$$
\forall x(Ax\land Bx)
\equiv
\forall xAx\land\forall xBx.
$$

La izquierda dice que cada objeto tiene ambas propiedades.

La derecha dice que todos tienen la primera y todos tienen la segunda.

Son dos maneras de imponer las mismas condiciones sobre cada objeto del dominio.

### 8.2. El existencial distribuye sobre la disyunción

Se cumple:

$$
\exists x(\varphi\lor\psi)
\equiv
(\exists x\varphi)\lor(\exists x\psi).
$$

La izquierda exige un objeto que satisfaga al menos una de las fórmulas. Eso garantiza que alguna de las dos tenga un testigo.

En sentido inverso, un testigo de cualquiera de ellas es también un testigo de su disyunción.

También podemos obtener esta equivalencia mediante las leyes de negación:

$$
\begin{aligned}
\exists x(\varphi\lor\psi)
&\equiv \neg\forall x\neg(\varphi\lor\psi)\\
&\equiv \neg\forall x(\neg\varphi\land\neg\psi)\\
&\equiv \neg(\forall x\neg\varphi\land\forall x\neg\psi)\\
&\equiv \neg\forall x\neg\varphi\lor\neg\forall x\neg\psi\\
&\equiv \exists x\varphi\lor\exists x\psi.
\end{aligned}
$$

Esta derivación combina leyes proposicionales con leyes de cuantificación.

### 8.3. El universal no distribuye generalmente sobre la disyunción

En general:

$$
\forall x(\varphi\lor\psi)
\not\equiv
(\forall x\varphi)\lor(\forall x\psi).
$$

Tomemos:

$$
D=\{a,b\},
$$

con:

$$
I(A)=\{a\},
\qquad
I(B)=\{b\}.
$$

Entonces:

$$
\forall x(Ax\lor Bx)
$$

es verdadera: cada objeto tiene al menos una de las propiedades.

Pero:

$$
\forall xAx\lor\forall xBx
$$

es falsa: no todos tienen A y no todos tienen B.

La diferencia es que cada objeto puede satisfacer un disyunto diferente.

Una clasificación que reparte a las personas entre dos categorías puede cubrir a todos sin que todos pertenezcan a una única categoría.

### 8.4. El existencial no distribuye generalmente sobre la conjunción

En general:

$$
\exists x(\varphi\land\psi)
\not\equiv
(\exists x\varphi)\land(\exists x\psi).
$$

En el mismo modelo:

$$
\exists xAx\land\exists xBx
$$

es verdadera.

Pero:

$$
\exists x(Ax\land Bx)
$$

es falsa.

Hay un testigo de A y un testigo de B, pero ningún objeto tiene ambas propiedades.

> Dos existenciales separados pueden tener testigos diferentes. Un existencial sobre una conjunción exige un mismo testigo para los dos componentes.

La implicación que sí es válida es:

$$
\models
\bigl(\exists x(\varphi\land\psi)
\to
(\exists x\varphi\land\exists x\psi)\bigr).
$$

---

## 9. Sacar del alcance una fórmula que no depende de la variable

Una fórmula puede estar dentro del alcance de un cuantificador sin depender de la variable cuantificada.

Supongamos que $x$ no aparece libre en $\varphi$.

Al modificar la asignación de $x$, el valor de $\varphi$ permanece igual. Esta independencia permite varias transformaciones.

### 9.1. Disyunción y universal

Si $x$ no aparece libre en $\varphi$:

$$
\forall x(\varphi\lor\psi)
\equiv
\varphi\lor\forall x\psi.
$$

Si $x$ no aparece libre en $\psi$:

$$
\forall x(\varphi\lor\psi)
\equiv
\forall x\varphi\lor\psi.
$$

Por ejemplo:

$$
\forall x(C\lor Ax)
\equiv
C\lor\forall xAx,
$$

si $C$ es una oración independiente de $x$.

Si $C$ es verdadera, ambas fórmulas son verdaderas. Si es falsa, ambas exigen que todos tengan A.

### 9.2. Conjunción y existencial

Si $x$ no aparece libre en $\psi$:

$$
\exists x(\varphi\land\psi)
\equiv
\exists x\varphi\land\psi.
$$

Si $x$ no aparece libre en $\varphi$:

$$
\exists x(\varphi\land\psi)
\equiv
\varphi\land\exists x\psi.
$$

Por ejemplo:

$$
\exists x(Ax\land C)
\equiv
\exists xAx\land C.
$$

La existencia de un A y la verdad de C son condiciones separadas porque C no cambia al variar el testigo.

### 9.3. Una condición independiente en el antecedente

Si $x$ no aparece libre en $\varphi$:

$$
\forall x(\varphi\to\psi)
\equiv
\varphi\to\forall x\psi.
$$

Ejemplo:

«Para cada persona, si el clima es agradable, esa persona está de buen humor»

equivale a:

«Si el clima es agradable, todos están de buen humor».

Podemos comprobarlo transformando el condicional en disyunción:

$$
\begin{aligned}
\forall x(\varphi\to\psi)
&\equiv \forall x(\neg\varphi\lor\psi)\\
&\equiv \neg\varphi\lor\forall x\psi\\
&\equiv \varphi\to\forall x\psi.
\end{aligned}
$$

### 9.4. Una consecuencia independiente en el consecuente

Si $x$ no aparece libre en $\psi$:

$$
\forall x(\varphi\to\psi)
\equiv
(\exists x\varphi)\to\psi.
$$

Ejemplo:

«Para cada persona, si introduce una moneda en la ranura, sale un paquete de goma de mascar»

equivale a:

«Si alguien introduce una moneda en la ranura, sale un paquete de goma de mascar».

La transformación es:

$$
\begin{aligned}
\forall x(\varphi\to\psi)
&\equiv \forall x(\neg\varphi\lor\psi)\\
&\equiv \forall x\neg\varphi\lor\psi\\
&\equiv \neg\exists x\varphi\lor\psi\\
&\equiv (\exists x\varphi)\to\psi.
\end{aligned}
$$

Observá que aparece un existencial en el antecedente. No obtenemos:

$$
(\forall x\varphi)\to\psi.
$$

### 9.5. Dos existenciales independientes

Se cumple:

$$
\exists x\exists y(Ax\land By)
\equiv
\exists xAx\land\exists yBy.
$$

La primera exige un testigo de A y uno de B. La segunda hace lo mismo.

Esto no asegura que sean objetos diferentes. El mismo objeto podría satisfacer ambas propiedades.

### 9.6. Cuantificadores vacuos

Si $x$ no aparece libre en $\varphi$, y el dominio es no vacío:

$$
\forall x\varphi\equiv\varphi,
$$

y:

$$
\exists x\varphi\equiv\varphi.
$$

Recorrer o elegir valores para una variable que no influye en la fórmula no cambia su verdad.

---

## 10. Cambiar el orden de los cuantificadores

### 10.1. Dos universales pueden intercambiarse

Se cumple:

$$
\forall x\forall y\varphi
\equiv
\forall y\forall x\varphi.
$$

En ambos casos exigimos que $\varphi$ sea verdadera para todas las combinaciones de objetos asignados a $x$ y a $y$.

Recorrer primero las filas y después las columnas de una tabla no cambia la exigencia de revisar todas sus casillas.

### 10.2. Dos existenciales pueden intercambiarse

También:

$$
\exists x\exists y\varphi
\equiv
\exists y\exists x\varphi.
$$

Las dos fórmulas exigen alguna combinación de objetos que haga verdadera a $\varphi$.

### 10.3. Una equivalencia que no exige simetría de la relación

Se cumple:

$$
\exists x\exists yAxy
\equiv
\exists x\exists yAyx.
$$

Esto no significa que A sea una relación simétrica.

La primera dice que existe alguna pareja relacionada. La segunda también dice que existe alguna pareja relacionada, pero los nombres de las variables que recorren sus posiciones están intercambiados.

Si $Aab$ es verdadera, la segunda fórmula puede elegir $x=b$ e $y=a$.

En cambio, las fórmulas abiertas:

$$
Axy
$$

y:

$$
Ayx
$$

no son generalmente equivalentes bajo una misma asignación.

### 10.4. Un universal y un existencial no pueden intercambiarse libremente

La diferencia principal es la dependencia del testigo.

$$
\forall x\exists yRxy
$$

permite elegir un $y$ diferente para cada $x$.

En cambio:

$$
\exists y\forall xRxy
$$

exige un único $y$ que funcione para todos los $x$.

El segundo requisito implica el primero:

$$
\models
\bigl(\exists y\forall xRxy\to\forall x\exists yRxy\bigr).
$$

El inverso no es válido.

En el modelo:

$$
D=\{a,b\},
\qquad
I(R)=\{(a,a),(b,b)\},
$$

cada objeto se relaciona con alguien: consigo mismo.

Pero no existe un objeto que reciba la relación desde todos.

### 10.5. Otra implicación válida y una fórmula que debemos rechazar

Se cumple:

$$
\models
\bigl(\exists x\forall y\varphi\to\forall y\exists x\varphi\bigr).
$$

Si existe un mismo $x$ que funciona para todos los $y$, entonces para cada $y$ podemos usar ese $x$.

Pero la fórmula:

$$
\exists x\forall y\varphi\to\exists y\forall x\varphi
$$

no es válida en general.

Tomemos:

$$
D=\{a,b\},
\qquad
I(R)=\{(a,a),(a,b)\}.
$$

Existe un objeto que se relaciona con todos: $a$.

Sin embargo, ningún objeto recibe la relación desde todos, porque $b$ no se relaciona con nadie.

Por tanto:

$$
\exists x\forall yRxy
$$

es verdadera y:

$$
\exists y\forall xRxy
$$

es falsa.

---

## 11. Ejercicio 10: todas las combinaciones de dos cuantificadores

Si partimos de $Rxy$ y usamos un cuantificador para $x$ y otro para $y$, obtenemos ocho prefijos. Dos pares son equivalentes por intercambio de cuantificadores del mismo tipo. Quedan seis significados distintos.

Los identificaremos así:

| Nombre | Fórmula | Lectura |
|---|---|---|
| U | $\forall x\forall yRxy$ | Todos se relacionan con todos. |
| F | $\exists x\forall yRxy$ | Hay un objeto que se relaciona con todos. |
| C | $\exists y\forall xRxy$ | Hay un objeto con el que todos se relacionan. |
| O | $\forall x\exists yRxy$ | Cada objeto se relaciona con alguien. |
| I | $\forall y\exists xRxy$ | Cada objeto recibe la relación desde alguien. |
| E | $\exists x\exists yRxy$ | Existe alguna pareja relacionada. |

La fórmula U incluye los casos en que ambos lugares reciben el mismo objeto.

Las dos cadenas principales de implicaciones son:

$$
U\;\Rightarrow\;F\;\Rightarrow\;I\;\Rightarrow\;E,
$$

y:

$$
U\;\Rightarrow\;C\;\Rightarrow\;O\;\Rightarrow\;E.
$$

¿Por qué F implica I? Porque un objeto que se relaciona con todos proporciona una relación entrante para cada objeto.

¿Por qué C implica O? Porque un objeto con el que todos se relacionan proporciona una relación saliente para cada objeto.

La siguiente tabla reúne todas las implicaciones válidas entre las seis formas. Leé cada fila como antecedente y cada columna como consecuente.

| Implica a… | U | F | C | O | I | E |
|---|---:|---:|---:|---:|---:|---:|
| U | Sí | Sí | Sí | Sí | Sí | Sí |
| F | No | Sí | No | No | Sí | Sí |
| C | No | No | Sí | Sí | No | Sí |
| O | No | No | No | Sí | No | Sí |
| I | No | No | No | No | Sí | Sí |
| E | No | No | No | No | No | Sí |

Podemos comprobar todas las respuestas negativas con modelos de dos objetos:

| Relación sobre $\{a,b\}$ | Formas verdaderas |
|---|---|
| $\{(a,a),(a,b),(b,a),(b,b)\}$ | U, F, C, O, I, E |
| $\{(a,a),(a,b)\}$ | F, I, E |
| $\{(a,a),(b,a)\}$ | C, O, E |
| $\{(a,a),(b,b)\}$ | O, I, E |
| $\{(a,b)\}$ | E |

Por ejemplo, la segunda fila refuta que F implique O: alguien puede relacionarse con todos mientras otro objeto no se relaciona con nadie.

La tercera refuta que O implique I: todos pueden relacionarse con alguien mientras un objeto no recibe ninguna relación.

La cuarta refuta que disponer de testigos individuales garantice un testigo común.

---

## 12. Diez esquemas válidos y cómo entenderlos

En los esquemas siguientes, los términos utilizados en sustituciones deben estar libres para sustituir a la variable correspondiente.

### 12.1. De todos a alguno

$$
\models
\bigl(\forall x\varphi\to\exists x\varphi\bigr).
$$

Si todos los objetos satisfacen $\varphi$ y existe al menos un objeto, alguno la satisface.

Esta validez depende de la no vacuidad del dominio.

### 12.2. Instanciación universal

$$
\models
\bigl(\forall x\varphi\to[t/x]\varphi\bigr).
$$

Si $\varphi$ se cumple para todos los objetos, se cumple para el objeto denotado por el término $t$.

Por ejemplo:

$$
\forall xAx\to Aa.
$$

### 12.3. Introducción existencial

$$
\models
\bigl([t/x]\varphi\to\exists x\varphi\bigr).
$$

Si el objeto denotado por $t$ satisface $\varphi$, existe algún objeto que la satisface.

Por ejemplo:

$$
Aa\to\exists xAx.
$$

### 12.4. Reunir dos universales

$$
\models
\bigl(
(\forall x\varphi\land\forall x\psi)
\to
\forall x(\varphi\land\psi)
\bigr).
$$

Si cada objeto satisface ambas exigencias por separado, cada objeto satisface su conjunción.

### 12.5. Separar una conjunción existencial

$$
\models
\bigl(
\exists x(\varphi\land\psi)
\to
(\exists x\varphi\land\exists x\psi)
\bigr).
$$

El mismo testigo permite justificar ambos existenciales.

El inverso, como vimos, puede fallar.

### 12.6. Pasar de un testigo común a testigos individuales

$$
\models
\bigl(
\exists x\forall y\varphi
\to
\forall y\exists x\varphi
\bigr).
$$

Un único testigo que funciona para todos puede usarse en cada caso particular.

### 12.7. De la relación consigo mismo a una relación con alguien

$$
\models
\bigl(
\forall xAxx
\to
\forall x\exists yAxy
\bigr).
$$

Para cada $x$, elegimos como $y$ al propio objeto asignado a $x$.

### 12.8. Relacionarse con todos incluye relacionarse consigo mismo

$$
\models
\bigl(
\exists x\forall yAxy
\to
\exists xAxx
\bigr).
$$

El objeto que se relaciona con todos también se relaciona consigo mismo.

### 12.9. Aplicar una condición a todos

$$
\models
\bigl(
\forall x(\varphi\to\psi)
\to
(\forall x\varphi\to\forall x\psi)
\bigr).
$$

Si cada objeto que satisface $\varphi$ satisface $\psi$, y todos satisfacen $\varphi$, entonces todos satisfacen $\psi$.

### 12.10. Aplicar una condición a un testigo

$$
\models
\bigl(
\forall x(\varphi\to\psi)
\to
(\exists x\varphi\to\exists x\psi)
\bigr).
$$

El testigo de $\varphi$ se convierte en un testigo de $\psi$.

Por ejemplo:

«Todos los estudiantes son lectores» y «existe un estudiante» garantizan que «existe un lector».

---

## 13. Ejercicio 9: demostrar validez mediante los dos enfoques semánticos

Vamos a demostrar cuatro de los esquemas anteriores.

### 13.1. Enfoque A: de todos a alguno

Debemos probar:

$$
\forall x\varphi\to\exists x\varphi.
$$

Suponemos que todos los objetos del dominio tienen nombre.

Tomemos un modelo cualquiera donde el antecedente sea verdadero.

Como el dominio es no vacío, existe algún objeto. Sea $c$ un nombre de ese objeto.

La verdad de $\forall x\varphi$ garantiza la verdad de:

$$
[c/x]\varphi.
$$

Por tanto, existe una instancia nominal verdadera de $\varphi$. Según la cláusula existencial del enfoque A:

$$
\exists x\varphi
$$

es verdadera.

Si el antecedente fuera falso, el condicional también sería verdadero. Por tanto, la fórmula es válida.

### 13.2. Enfoque A: separar una conjunción existencial

Debemos probar:

$$
\exists x(\varphi\land\psi)
\to
(\exists x\varphi\land\exists x\psi).
$$

Si el antecedente es verdadero, existe un nombre $c$ cuya instancia satisface:

$$
[c/x](\varphi\land\psi).
$$

Eso significa que son verdaderas:

$$
[c/x]\varphi
$$

y:

$$
[c/x]\psi.
$$

La primera justifica $\exists x\varphi$ y la segunda justifica $\exists x\psi$.

En consecuencia, el consecuente es verdadero.

### 13.3. Enfoque B: instanciación universal

Debemos probar:

$$
\forall x\varphi\to[t/x]\varphi.
$$

Tomemos un modelo $M$ y una asignación $g$ cualesquiera.

Supongamos:

$$
V_{M,g}(\forall x\varphi)=1.
$$

Entonces $\varphi$ es verdadera cuando le asignamos a $x$ cualquier objeto del dominio. En particular, lo es cuando le asignamos el objeto denotado por $t$:

$$
|t|_{M,g}.
$$

Por tanto:

$$
V_{M,g[x/|t|_{M,g}]}(\varphi)=1.
$$

La condición de sustitución admisible permite utilizar el principio semántico:

$$
V_{M,g}([t/x]\varphi)
=
V_{M,g[x/|t|_{M,g}]}(\varphi).
$$

Así obtenemos:

$$
V_{M,g}([t/x]\varphi)=1.
$$

La condición sobre la sustitución es indispensable. Sin ella, el reemplazo podría capturar variables y dejar de representar la asignación que queríamos realizar.

### 13.4. Enfoque B: cada objeto se relaciona con alguien

Debemos probar:

$$
\forall xAxx\to\forall x\exists yAxy.
$$

Supongamos que:

$$
\forall xAxx
$$

es verdadera.

Tomemos un objeto cualquiera $d$ como valor de $x$. Sabemos que:

$$
(d,d)\in I(A).
$$

Para justificar:

$$
\exists yAxy,
$$

elegimos $d$ también como valor de $y$.

Entonces $Axy$ es verdadera.

Como este procedimiento funciona para cualquier $d$, se cumple:

$$
\forall x\exists yAxy.
$$

---

## 14. Consecuencia lógica y reglas que preservan validez

Escribimos:

$$
\Gamma\models\psi
$$

para decir que, en todo modelo y bajo toda asignación donde todas las fórmulas de $\Gamma$ sean verdaderas, $\psi$ también es verdadera.

En particular:

$$
\varphi\models\psi
$$

si y solo si:

$$
\models(\varphi\to\psi).
$$

Esta es la conexión que se practica en el **ejercicio proposicional 1.3.2.1, apartado k**.

No significa que $\varphi$ sea válida. Significa que no puede ser verdadera mientras $\psi$ sea falsa.

### 14.1. Modus ponens para fórmulas válidas

La regla dice:

Si:

$$
\models\varphi
$$

y:

$$
\models(\varphi\to\psi),
$$

entonces:

$$
\models\psi.
$$

Demostración: si $\psi$ fuera falsa en algún modelo bajo alguna asignación, allí $\varphi$ seguiría siendo verdadera por su validez. En ese caso $\varphi\to\psi$ sería falsa, contradiciendo su validez.

### 14.2. Otras reglas

También se cumplen:

| Datos | Resultado |
|---|---|
| $\models\varphi$ y $\models\psi$ | $\models(\varphi\land\psi)$ |
| $\models(\varphi\land\psi)$ | $\models\varphi$ y $\models\psi$ |
| $\models\varphi$ | $\models(\varphi\lor\psi)$ |
| $\models(\varphi\to\psi)$ | $\models(\neg\psi\to\neg\varphi)$ |
| $\models\varphi$ | $\models\neg\neg\varphi$ |

Cada regla puede justificarse directamente mediante las cláusulas semánticas.

También podemos obtenerlas usando modus ponens y formas proposicionalmente válidas.

Por ejemplo:

$$
\models
\bigl(
(\varphi\to\psi)
\to
(\neg\psi\to\neg\varphi)
\bigr).
$$

Si además sabemos que $\varphi\to\psi$ es válida, modus ponens garantiza la validez de su contraposición.

### Práctica proposicional — ejercicio 1.3.1.3, apartados a, b y c

**a)**

$$
p\to q,\ p\models q.
$$

Es válido: corresponde a modus ponens.

**b)**

$$
p\to q,\ q\models p.
$$

Es inválido.

La valuación:

$$
V(p)=0,\qquad V(q)=1
$$

hace verdaderas ambas premisas y falsa la conclusión.

Que el consecuente sea verdadero no garantiza que el antecedente lo sea.

**c)**

$$
p\to q,\ \neg q\models\neg p.
$$

Es válido.

Si $p$ fuera verdadero, el condicional y $p$ obligarían a que $q$ fuera verdadero, contradiciendo $\neg q$.

### Práctica proposicional — ejercicio 1.3.2.1, apartado c

Demostrar:

$$
\models\varphi\text{ y }\models\psi
\quad\text{si y solo si}\quad
\models(\varphi\land\psi).
$$

En una dirección, ambas fórmulas son verdaderas en todas las valuaciones, de modo que su conjunción también lo es.

En la otra, una conjunción verdadera tiene ambos componentes verdaderos. Si lo es en todas las valuaciones, cada componente también lo es.

El razonamiento sigue funcionando con modelos y asignaciones.

### Práctica proposicional — ejercicio 1.3.2.3, apartado h

Si:

$$
\Gamma\models\varphi
$$

y:

$$
\varphi\models\psi,
$$

entonces:

$$
\Gamma\models\psi.
$$

Tomemos una interpretación donde todas las fórmulas de $\Gamma$ sean verdaderas. La primera consecuencia garantiza $\varphi$. La segunda garantiza $\psi$.

Esta propiedad permite encadenar razonamientos.

---

## 15. Generalizar una constante arbitraria

Hay una regla que conecta una constante con un cuantificador universal.

Supongamos que $c$ es una constante y que $x$ es una variable que no aparece libre en $\varphi$. Exigimos, además, que las ocurrencias de $c$ que vamos a reemplazar no estén bajo cuantificadores que liguen $x$.

Entonces:

$$
\models\varphi
\quad\text{si y solo si}\quad
\models\forall x([x/c]\varphi).
$$

Elegir una variable $x$ completamente nueva asegura las condiciones.

### 15.1. La intuición

Si una fórmula con $c$ es válida, su verdad no depende de qué objeto designa $c$: debe ser verdadera para cualquier interpretación de esa constante.

Podemos hacer explícita esa arbitrariedad reemplazando $c$ por una variable y cuantificándola universalmente.

Por ejemplo:

$$
\models((Ac\land Bc)\to Ac).
$$

Por tanto:

$$
\models\forall x((Ax\land Bx)\to Ax).
$$

### 15.2. Por qué funciona

Para justificar la dirección de izquierda a derecha, tomemos un modelo cualquiera y un objeto cualquiera $d$ de su dominio.

Construimos otro modelo idéntico, salvo que la constante $c$ designa $d$.

Como $\varphi$ es válida, también es verdadera bajo esa interpretación de $c$.

Por la sustitución segura, eso corresponde a la verdad de $[x/c]\varphi$ cuando $x$ recibe $d$.

Como $d$ era arbitrario, obtenemos la cuantificación universal.

Para la dirección inversa, instanciamos el universal con $c$:

$$
\forall x([x/c]\varphi)\to[c/x]([x/c]\varphi).
$$

Bajo las condiciones indicadas, la fórmula de la derecha es $\varphi$.

### 15.3. Una condición que no debe omitirse

Si $x$ ya aparece libre en $\varphi$, el reemplazo puede mezclar dos papeles diferentes.

Por ejemplo, tomemos:

$$
\varphi=Ac\to Ax.
$$

Esta fórmula no es válida: $c$ puede designar un A y $x$ recibir un objeto que no tenga A.

Pero reemplazar $c$ por $x$ y cuantificar produce:

$$
\forall x(Ax\to Ax),
$$

que sí es válida.

Por eso no podemos usar cualquier variable sin controlar sus apariciones.

Tampoco podemos inferir un universal de una verdad meramente particular. Que $Ac$ sea verdadera en un modelo no implica que $\forall xAx$ sea verdadera allí.

### 15.4. Una aplicación completa

Partimos de:

$$
\models((Ac\land Bc)\to Ac).
$$

Generalizamos:

$$
\models\forall x((Ax\land Bx)\to Ax).
$$

Usamos el esquema:

$$
\models
\bigl(
\forall x((Ax\land Bx)\to Ax)
\to
(\forall x(Ax\land Bx)\to\forall xAx)
\bigr).
$$

Por modus ponens:

$$
\models
\bigl(
\forall x(Ax\land Bx)\to\forall xAx
\bigr).
$$

Así obtenemos una validez cuantificacional combinando una tautología, una generalización segura y una regla que preserva validez.

---

## 16. Identidad: expresar que dos términos designan el mismo objeto

Introducimos el símbolo:

$$
=.
$$

Su interpretación queda fijada en todos los modelos. Expresa identidad entre objetos.

Decir:

$$
a=b
$$

significa que $a$ y $b$ designan **el mismo objeto**.

No significa que designen dos objetos muy parecidos. Dos gemelos pueden parecerse mucho y seguir siendo dos personas distintas.

La interpretación de identidad es:

$$
I(=)=\{(d,d):d\in D\}.
$$

Es decir, contiene exactamente las parejas cuyos componentes son el mismo objeto.

Para cualesquiera términos $s$ y $t$:

$$
V_{M,g}(s=t)=1
$$

si y solo si:

$$
|s|_{M,g}=|t|_{M,g}.
$$

En esta expresión, el signo de la fórmula $s=t$ pertenece al lenguaje que estamos estudiando. La igualdad entre las denotaciones pertenece a nuestro lenguaje explicativo.

### 16.1. Nombres diferentes pueden designar el mismo objeto

No existe una regla general que obligue a constantes diferentes a designar objetos diferentes.

Podemos tener:

$$
a\ne b
$$

como símbolos distintos y, sin embargo:

$$
I(a)=I(b).
$$

Por eso necesitamos la fórmula $a=b$ para afirmar identidad de sus referentes y la fórmula $a\ne b$ para negarla.

Usamos:

$$
s\ne t
$$

como abreviatura de:

$$
\neg(s=t).
$$

Enunciados como «La estrella de la mañana es la estrella de la tarde» tienen la forma $a=b$ si cada descripción se representa mediante una constante.

También una afirmación como «Shakespeare y Bacon son una misma persona» puede formalizarse de esa manera. La formalización expresa la afirmación; su verdad depende de qué objetos designen las constantes.

---

## 17. «Otro», «solo» y «todos excepto»

Supongamos que el dominio contiene únicamente personas.

Usamos:

- $Axy$: x ama a y.
- $j$: Juan.
- $m$: María.

### 17.1. Juan ama a María, pero María ama a otro

$$
Ajm\land\exists x(Amx\land x\ne j).
$$

El segundo componente exige alguien distinto de Juan. No afirma que María deje de amar a Juan.

### 17.2. Juan no ama a María, sino a otra persona

$$
\neg Ajm\land\exists x(Ajx\land x\ne m).
$$

Aquí sí se niega explícitamente el amor hacia María.

### 17.3. Juan ama solamente a María

Una lectura que afirma tanto el amor por María como la exclusión de cualquier otra persona es:

$$
\forall x(Ajx\leftrightarrow x=m).
$$

El bicondicional expresa las dos condiciones:

- Si Juan ama a alguien, esa persona es María.
- Si alguien es María, Juan la ama.

En cambio:

$$
\forall x(Ajx\to x=m)
$$

expresa solamente la restricción. También sería verdadera si Juan no amara a nadie.

Por tanto:

$$
\forall x(Ajx\leftrightarrow x=m)
$$

equivale a:

$$
Ajm\land\forall x(Ajx\to x=m).
$$

### 17.4. Solamente Juan ama a María

$$
\forall x(Axm\leftrightarrow x=j).
$$

Ahora restringimos la primera posición de la relación.

Juan ama a María y ninguna otra persona la ama.

Compará cuidadosamente:

$$
\forall x(Ajx\leftrightarrow x=m)
$$

con:

$$
\forall x(Axm\leftrightarrow x=j).
$$

La primera restringe a quién ama Juan. La segunda restringe quién ama a María.

### 17.5. Juan ama a todos excepto a María

$$
\forall x(Ajx\leftrightarrow x\ne m).
$$

Afirma que ama a cada persona diferente de María y que no ama a María.

Como Juan pertenece al dominio y es diferente de María, también exige que Juan se ame a sí mismo.

Si el enunciado pretendiera excluir además el amor propio, habría que agregar esa exclusión.

### 17.6. Todos excepto Juan aman a María

$$
\forall x(Axm\leftrightarrow x\ne j).
$$

Afirma que Juan no ama a María y que todas las demás personas sí la aman.

### 17.7. Si el dominio contiene personas y cosas

Debemos restringir los cuantificadores.

Si $Hx$ significa «x es una persona», la fórmula:

$$
\forall x(Ajx\leftrightarrow x=m)
$$

se transforma en:

$$
\forall x\bigl(Hx\to(Ajx\leftrightarrow x=m)\bigr).
$$

En los existenciales, la restricción se introduce mediante una conjunción:

$$
\exists x(Hx\land Amx\land x\ne j).
$$

### 17.8. Dos patrones generales

«Entre los A, solamente a mantiene R con b»:

$$
\forall x\bigl(Ax\to(Rxb\leftrightarrow x=a)\bigr).
$$

Si además queremos afirmar que $a$ pertenece a la clase A, agregamos $Aa$.

«Todos los A, excepto a, mantienen R con b»:

$$
\forall x\bigl(Ax\to(Rxb\leftrightarrow x\ne a)\bigr).
$$

Para que $a$ sea efectivamente un miembro exceptuado de la clase, su pertenencia a A debe estar asumida o afirmada.

---

## 18. Una exclusividad dentro de otra

Consideremos:

«Solamente Juan ama exclusivamente a María».

Primero, la propiedad «x ama exclusivamente a María» se expresa mediante:

$$
\forall y(Axy\leftrightarrow y=m).
$$

Después afirmamos que Juan es exactamente quien tiene esa propiedad:

$$
\forall x\Bigl(
\forall y(Axy\leftrightarrow y=m)
\leftrightarrow
x=j
\Bigr).
$$

Esta fórmula no dice que nadie más ame a María.

Otra persona puede amar a María y también a alguien más. Esa persona no ama exclusivamente a María y, por tanto, no viola la fórmula.

Lo exclusivo de Juan es tener a María como única persona amada.

Esta diferencia muestra por qué conviene identificar primero la propiedad completa sobre la que recae «solo».

---

## 19. Expresar cantidades con cuantificadores e identidad

Los numerales pueden analizarse mediante existencia, diferencia e identidad. Este análisis de las expresiones numéricas está asociado a Frege.

Vamos a distinguir tres exigencias:

1. Que haya **al menos** cierta cantidad.
2. Que haya **a lo sumo** cierta cantidad.
3. Que haya **exactamente** cierta cantidad.

### 19.1. Al menos uno

$$
\exists xAx.
$$

### 19.2. Al menos dos

$$
\exists x\exists y(x\ne y\land Ax\land Ay).
$$

La desigualdad es esencial.

Sin ella:

$$
\exists x\exists y(Ax\land Ay)
$$

puede ser verdadera con un solo A: ambos cuantificadores pueden elegir el mismo objeto.

Variables diferentes no garantizan objetos diferentes.

### 19.3. Al menos tres

$$
\exists x\exists y\exists z
\bigl(
x\ne y\land x\ne z\land y\ne z
\land Ax\land Ay\land Az
\bigr).
$$

Necesitamos diferencias entre todos los pares.

Si omitimos $y\ne z$, los dos últimos testigos podrían coincidir.

### 19.4. A lo sumo uno

$$
\forall x\forall y\bigl((Ax\land Ay)\to x=y\bigr).
$$

Se lee:

«Cualesquiera dos objetos que tengan A son el mismo objeto».

La fórmula permite que no haya ninguno.

### 19.5. A lo sumo dos

$$
\forall x\forall y\forall z
\bigl(
(Ax\land Ay\land Az)
\to
(x=y\lor x=z\lor y=z)
\bigr).
$$

Se lee:

«Si elegimos tres objetos con A, al menos dos de ellos coinciden».

La fórmula permite cero, uno o dos A.

### 19.6. A lo sumo tres

$$
\begin{aligned}
\forall x\forall y\forall z\forall w
\bigl(
&(Ax\land Ay\land Az\land Aw)\\
&\to
(x=y\lor x=z\lor x=w\lor y=z\lor y=w\lor z=w)
\bigr).
\end{aligned}
$$

Cualquier elección de cuatro objetos con A debe contener una repetición.

### 19.7. Exactamente uno

Podemos combinar existencia y unicidad:

$$
\exists xAx
\land
\forall x\forall y((Ax\land Ay)\to x=y).
$$

Una versión más compacta es:

$$
\exists x\forall y(Ay\leftrightarrow y=x).
$$

Se lee:

«Existe un objeto x tal que los objetos con A son exactamente los idénticos a x».

Al tomar $y=x$, el bicondicional garantiza que $x$ tiene A. Por tanto, esta fórmula incluye existencia.

### 19.8. Exactamente dos

$$
\exists x\exists y
\bigl(
x\ne y
\land
\forall z(Az\leftrightarrow(z=x\lor z=y))
\bigr).
$$

La fórmula exige:

- Dos objetos distintos.
- Que ambos tengan A.
- Que ningún otro tenga A.

### 19.9. Exactamente tres

$$
\begin{aligned}
\exists x\exists y\exists z
\bigl(
&x\ne y\land x\ne z\land y\ne z\\
&\land
\forall w(Aw\leftrightarrow(w=x\lor w=y\lor w=z))
\bigr).
\end{aligned}
$$

### 19.10. El patrón general

Para expresar «al menos n A», elegimos n testigos y exigimos que sean diferentes dos a dos.

Para expresar «a lo sumo n A», exigimos que toda selección de n más uno objetos con A contenga una repetición.

Para expresar «exactamente n A», combinamos ambas condiciones o enumeramos n testigos diferentes y afirmamos que constituyen toda la extensión de A.

«Exactamente cero A» se expresa mediante:

$$
\neg\exists xAx.
$$

### Pausa de práctica

¿Por qué esta fórmula no expresa exactamente un A?

$$
\exists x\forall y(Ay\to y=x).
$$

Porque nunca afirma que exista un A.

Si la extensión de A es vacía, todos los condicionales son verdaderos. Como el dominio es no vacío, podemos elegir cualquier objeto para $x$.

La fórmula expresa que hay a lo sumo un A.

---

## 20. El cuantificador de existencia única

Usamos la abreviatura:

$$
\exists!x\varphi
$$

para decir:

«Existe exactamente un x que satisface phi».

Una expansión habitual es:

$$
\exists x\Bigl(
\varphi
\land
\forall y([y/x]\varphi\to y=x)
\Bigr).
$$

Otra expansión equivalente es:

$$
\exists x\forall y([y/x]\varphi\leftrightarrow y=x).
$$

Elegimos $y$ sin apariciones libres previas en $\varphi$ y de manera que la sustitución no capture variables.

El signo $\exists!$ es una abreviatura: no necesitamos incorporarlo como un nuevo símbolo lógico primitivo.

### 20.1. Hay solamente una reina

Si $Rx$ significa «x es una reina»:

$$
\exists!xRx.
$$

Desarrollado:

$$
\exists x\forall y(Ry\leftrightarrow y=x).
$$

### 20.2. Hay solamente una reina, y es la jefa de Estado

Si $j$ designa a la jefa de Estado:

$$
\exists x\bigl(
\forall y(Ry\leftrightarrow y=x)
\land x=j
\bigr).
$$

La fórmula afirma que hay una sola reina en total y que esa reina es $j$.

No equivale a:

$$
\exists!x(Rx\land x=j).
$$

Esta última solo exige que exactamente un objeto sea una reina idéntica a $j$. Como únicamente $j$ puede ser idéntico a $j$, la fórmula equivale a afirmar $Rj$.

Puede haber otras reinas.

El alcance de la unicidad cambia lo que estamos contando.

### 20.3. Exactamente dos niños están sentados sobre una cerca

Usamos:

- $Cx$: x es una cerca.
- $Nx$: x es un niño.
- $Sxy$: x está sentado sobre y.

Una formalización es:

$$
\exists f\Bigl(
Cf
\land
\exists u\exists v\bigl(
u\ne v
\land
\forall z((Nz\land Szf)\leftrightarrow(z=u\lor z=v))
\bigr)
\Bigr).
$$

La fórmula exige una cerca sobre la que estén sentados exactamente dos niños.

Puede haber otras personas sobre esa cerca. Lo que se cuenta es la propiedad completa «ser niño y estar sentado sobre esa cerca».

Si quisiéramos decir solamente que hay al menos dos niños sentados allí, usaríamos:

$$
\exists f\exists u\exists v
(Cf\land Nu\land Nv\land u\ne v\land Suf\land Svf).
$$

### 20.4. Si dos personas se pelean por una cosa, otra la obtiene

Usamos:

- $Px$: x es una persona.
- $Cx$: x es una cosa.
- $Lxyz$: x pelea con y por z.
- $Oxy$: x obtiene y.

Entonces:

$$
\begin{aligned}
\forall x\forall y\forall z
\bigl(
&(Px\land Py\land x\ne y\land Cz\land Lxyz)\\
&\to
\exists w(Pw\land w\ne x\land w\ne y\land Owz)
\bigr).
\end{aligned}
$$

La palabra «otra» exige que la persona que obtiene la cosa sea diferente de las dos involucradas.

La fórmula no exige que exista una pelea. Establece una condición para cualquier pelea que ocurra.

### Práctica proposicional — ejercicio 1.3.1.5, apartado e

Construir una fórmula verdadera exactamente cuando dos de $p$, $q$ y $r$ son verdaderas:

$$
(p\land q\land\neg r)
\lor
(p\land\neg q\land r)
\lor
(\neg p\land q\land r).
$$

Cada disyunto describe una de las tres maneras de tener exactamente dos letras verdaderas.

En este ejercicio contamos valores verdaderos de proposiciones. En las fórmulas anteriores contamos objetos que satisfacen una propiedad. En ambos casos debemos asegurar la cantidad exigida y excluir los casos adicionales.

---

## 21. Ejercicio 11: traducciones con identidad y exclusividad

En este ejercicio tomamos como dominio a las personas.

Usaremos los siguientes símbolos:

| Símbolo | Significado |
|---|---|
| $Hx$ | x es un hombre. |
| $Ixy$ | x es más inteligente que y. |
| $Qx$ | x es una reina. |
| $Txy$ | x realiza un intercambio con y. |
| $Dx$ | x sale perjudicado. |
| $Gxy$ | x es progenitor de y. |
| $Lxy$ | A x le gusta y. |
| $Axy$ | x ama a y. |
| $Cxy$ | x comprende a y. |
| $Uxy$ | x ayuda a y. |
| $Bx$ | x es altruista. |
| $Fx$ | x es feliz. |

Las constantes son:

- $p$: el primer ministro.
- $b$: Beatriz.
- $m$: María.
- $c$: Carlos.
- $e$: Elsa.
- $i$: quien dice «yo».

### a. Ningún hombre es más inteligente que sí mismo

$$
\forall x(Hx\to\neg Ixx).
$$

También:

$$
\neg\exists x(Hx\land Ixx).
$$

### b. Para cada hombre hay otro más inteligente

$$
\forall x\bigl(
Hx\to\exists y(Hy\land y\ne x\land Iyx)
\bigr).
$$

El orden es $Iyx$: el segundo individuo es más inteligente que el primero.

### c. Hay un hombre más inteligente que todos excepto él mismo

$$
\exists x\bigl(
Hx\land\forall y(Ixy\leftrightarrow y\ne x)
\bigr).
$$

El universal recorre todas las personas. La fórmula afirma la relación con cada persona diferente de $x$ y la niega respecto del propio $x$.

Si «todos» se restringiera a todos los hombres, usaríamos:

$$
\exists x\bigl(
Hx\land\forall y(Hy\to(Ixy\leftrightarrow y\ne x))
\bigr).
$$

### d. Hay alguien más inteligente que todos excepto él mismo, y es el primer ministro

$$
\exists x\bigl(
x=p\land\forall y(Ixy\leftrightarrow y\ne x)
\bigr).
$$

Podemos expresar lo mismo directamente con $p$:

$$
\forall y(Ipy\leftrightarrow y\ne p).
$$

### e. Hay al menos dos reinas

$$
\exists x\exists y(x\ne y\land Qx\land Qy).
$$

### f. Hay a lo sumo dos reinas

$$
\forall x\forall y\forall z
\bigl(
(Qx\land Qy\land Qz)
\to
(x=y\lor x=z\lor y=z)
\bigr).
$$

### g. No hay reinas excepto Beatriz

La condición de exclusión es:

$$
\forall x(Qx\to x=b).
$$

Esto permite que no haya reinas.

Si también afirmamos que Beatriz es reina:

$$
Qb\land\forall x(Qx\to x=b).
$$

Equivalentemente:

$$
\forall x(Qx\leftrightarrow x=b).
$$

La diferencia entre excluir otras reinas y afirmar una única reina debe quedar explícita.

### h. Si dos personas realizan un intercambio, una de las dos sale perjudicada

$$
\forall x\forall y
\bigl(
(x\ne y\land Txy)\to(Dx\lor Dy)
\bigr).
$$

La disyunción permite que ambas salgan perjudicadas.

Si «una» significa exactamente una, sustituimos el consecuente por:

$$
(Dx\lor Dy)\land\neg(Dx\land Dy).
$$

### i. Toda persona tiene dos progenitores

Si entendemos exactamente dos:

$$
\forall x\exists y\exists z
\bigl(
y\ne z
\land
\forall w(Gwx\leftrightarrow(w=y\lor w=z))
\bigr).
$$

Para cada persona $x$, los progenitores son exactamente los dos testigos elegidos.

Si solo queremos al menos dos:

$$
\forall x\exists y\exists z
(y\ne z\land Gyx\land Gzx).
$$

### j. A María le gustan solamente los hombres

$$
\forall x(Lmx\to Hx).
$$

Afirma que toda persona que le gusta a María es un hombre.

No afirma que le gusten todos los hombres ni que le guste alguno.

### k. Carlos no ama a nadie excepto a Elsa y Beatriz

$$
\forall x(Acx\to(x=e\lor x=b)).
$$

Excluye cualquier otra persona.

Para afirmar además que ama a las dos:

$$
Ace\land Acb\land
\forall x(Acx\to(x=e\lor x=b)).
$$

### l. Carlos no ama a nadie excepto a quienes ama Beatriz

$$
\forall x(Acx\to Abx).
$$

Todas las personas amadas por Carlos pertenecen al conjunto de personas amadas por Beatriz.

No exige que Carlos ame a todas las personas que ama Beatriz.

### m. Nadie comprende a alguien que no ama a nadie excepto a María

La lectura de mera restricción se expresa así:

$$
\forall x\forall y
\Bigl(
\forall z(Ayz\to z=m)
\to
\neg Cxy
\Bigr).
$$

La condición sobre $y$ permite que $y$ no ame a nadie.

Si queremos exigir que $y$ ame a María y solamente a María:

$$
\forall x\forall y
\Bigl(
\forall z(Ayz\leftrightarrow z=m)
\to
\neg Cxy
\Bigr).
$$

### n. Ayudo solamente a quienes se ayudan a sí mismos

$$
\forall x(Uix\to Uxx).
$$

No exige que yo ayude a todas las personas que se ayudan a sí mismas.

### o. Todos aman exactamente a una persona

$$
\forall x\exists y\forall z(Axz\leftrightarrow z=y).
$$

Para cada persona existe una única persona amada.

Puede ser ella misma. Además, personas diferentes pueden amar a la misma persona.

### p. Todos aman exactamente a otra persona

$$
\forall x\exists y
\bigl(
y\ne x
\land
\forall z(Axz\leftrightarrow z=y)
\bigr).
$$

Ahora el único destinatario del amor debe ser diferente del individuo que ama.

### q. Cada uno ama a una persona distinta

Este enunciado admite dos lecturas.

Si «distinta» significa distinta de quien ama, tenemos la fórmula del apartado p.

Si significa que personas diferentes tienen destinatarios diferentes:

$$
\forall x\exists!yAxy
\land
\forall x\forall z\forall y
\bigl(
(Axy\land Azy)\to x=z
\bigr).
$$

El primer componente garantiza un destinatario único para cada persona. El segundo impide que dos personas diferentes compartan destinatario.

Si exigimos además que nadie se ame a sí mismo, agregamos:

$$
\forall x\neg Axx.
$$

### r. Todos se aman solamente a sí mismos

$$
\forall x\forall y(Axy\leftrightarrow x=y).
$$

Cada persona se ama a sí misma y no ama a ninguna otra.

### s. Quienes aman a todos excepto a sí mismos son altruistas

$$
\forall x
\Bigl(
\forall y(Axy\leftrightarrow y\ne x)
\to Bx
\Bigr).
$$

El condicional no exige que todos los altruistas tengan esa propiedad. Para expresar una definición en ambas direcciones necesitaríamos un bicondicional.

### t. Los altruistas se aman mutuamente

Para pares de personas distintas:

$$
\forall x\forall y
\bigl(
(Bx\land By\land x\ne y)
\to
(Axy\land Ayx)
\bigr).
$$

Si incluimos también el caso en que $x=y$, quitamos $x\ne y$. Esa versión exige además que cada altruista se ame a sí mismo.

### u. Las personas que se aman mutuamente son felices

Para dos personas distintas:

$$
\forall x\forall y
\bigl(
(x\ne y\land Axy\land Ayx)
\to
(Fx\land Fy)
\bigr).
$$

Si también queremos cubrir el amor propio, quitamos la desigualdad.

En los dos últimos apartados, la inclusión o exclusión de $x=y$ modifica el contenido de la afirmación. Conviene decidirlo antes de formalizar.

---

## 22. Propiedades de las relaciones binarias

Las letras de predicado binarias pueden interpretarse mediante cualquier relación sobre el dominio. Algunas relaciones tienen propiedades especiales que podemos expresar mediante fórmulas.

Que una relación particular sea transitiva o simétrica no vuelve lógicamente válida la fórmula que expresa esa propiedad para cualquier interpretación de R.

Por ejemplo, «ser más alto que» puede ser transitiva bajo una interpretación habitual de altura. Pero la letra R también podría representar una relación que no lo fuera.

### 22.1. Reflexividad

Una relación es **reflexiva** si cada objeto se relaciona consigo mismo:

$$
\forall xRxx.
$$

En un dibujo de flechas, cada punto tiene un lazo hacia sí mismo.

Ejemplos:

- Identidad.
- Tener la misma altura.
- Ser mayor o igual que, entre números.

### 22.2. Irreflexividad

Una relación es **irreflexiva** si ningún objeto se relaciona consigo mismo:

$$
\forall x\neg Rxx.
$$

En un dibujo, no hay lazos.

Ejemplos:

- Ser estrictamente mayor que.
- Ser estrictamente más alto que.

No ser reflexiva no equivale a ser irreflexiva.

Una relación puede tener un lazo en un objeto y no tenerlo en otro. En ese caso no es reflexiva ni irreflexiva.

### 22.3. Simetría

Una relación es **simétrica** si cada relación en una dirección implica la relación en sentido inverso:

$$
\forall x\forall y(Rxy\to Ryx).
$$

Si hay una flecha de $a$ a $b$, debe haber una de $b$ a $a$.

Ejemplos:

- Identidad.
- Tener la misma altura.
- Ser diferente de.

### 22.4. Asimetría

Una relación es **asimétrica** si una relación en una dirección excluye la relación inversa:

$$
\forall x\forall y(Rxy\to\neg Ryx).
$$

Si hay una flecha de $a$ a $b$, no puede haber una de $b$ a $a$.

Ejemplos:

- Ser estrictamente mayor que.
- Ser ancestro de, en el sentido genealógico estricto.

La asimetría implica irreflexividad.

Si hubiera un lazo $Raa$, la condición asimétrica exigiría también $\neg Raa$.

### 22.5. Antisimetría

Una relación es **antisimétrica** si dos objetos relacionados en ambas direcciones deben ser el mismo:

$$
\forall x\forall y
\bigl(
(Rxy\land Ryx)\to x=y
\bigr).
$$

Equivalentemente:

$$
\forall x\forall y
\bigl(
x\ne y\to(Rxy\to\neg Ryx)
\bigr).
$$

La antisimetría prohíbe flechas en ambos sentidos **entre objetos diferentes**. Permite lazos.

Ejemplo:

$$
\geq
$$

entre números.

Si $a\geq b$ y $b\geq a$, entonces $a=b$.

En cambio, «tener al menos la misma altura» entre personas no es antisimétrica: dos personas diferentes pueden tener la misma altura.

### 22.6. Transitividad

Una relación es **transitiva** si dos pasos consecutivos garantizan la relación directa entre sus extremos:

$$
\forall x\forall y\forall z
\bigl(
(Rxy\land Ryz)\to Rxz
\bigr).
$$

Ejemplos:

- Identidad.
- Ser mayor que.
- Tener la misma altura.
- Ser ancestro de.

En un dibujo, una flecha de $a$ a $b$ y otra de $b$ a $c$ obligan a que exista una flecha de $a$ a $c$.

### 22.7. Conexidad

Una relación es **conexa** si cualesquiera dos objetos diferentes están relacionados en al menos una dirección:

$$
\forall x\forall y(Rxy\lor x=y\lor Ryx).
$$

Equivalentemente:

$$
\forall x\forall y
\bigl(
x\ne y\to(Rxy\lor Ryx)
\bigr).
$$

Ejemplos:

- Ser mayor que, entre números.
- Ser mayor o igual que, entre números.

«Ser más alto que» entre personas no es conexa: dos personas diferentes pueden tener la misma altura.

La cláusula $x=y$ hace que la conexidad no exija lazos.

---

## 23. Diferencias que conviene practicar

### 23.1. Asimétrica no significa simplemente no simétrica

Una relación puede no ser simétrica y tampoco ser asimétrica.

Por ejemplo, «ser hermano varón de» sobre todas las personas puede contener:

- Una relación en ambos sentidos entre dos hermanos varones.
- Una relación en un solo sentido entre un hermano varón y su hermana.

El primer caso impide la asimetría. El segundo impide la simetría.

También hay relaciones que son simultáneamente simétricas y asimétricas: la relación vacía cumple ambas condiciones porque los antecedentes de sus condicionales siempre son falsos.

### 23.2. Asimetría y antisimetría

Toda relación asimétrica es antisimétrica e irreflexiva.

Además:

$$
\text{antisimetría}+\text{irreflexividad}
\quad\Longrightarrow\quad
\text{asimetría}.
$$

La razón es que la antisimetría prohíbe las relaciones recíprocas entre objetos diferentes, y la irreflexividad prohíbe los lazos.

### 23.3. Las propiedades dependen del dominio

«Ser hermana de» sobre todas las personas no es simétrica: una mujer puede ser hermana de un hombre, sin que él sea hermana de ella.

Si restringimos el dominio a mujeres, la relación sí es simétrica.

De igual manera, «ser menor que» es conexa entre números naturales, pero «tener menor altura que» no es conexa entre personas.

### 23.4. Comparaciones estrictas y no estrictas

Entre números:

- $>$ es irreflexiva, asimétrica, antisimétrica, transitiva y conexa.
- $\geq$ es reflexiva, antisimétrica, transitiva y conexa.

En un dominio con al menos dos números, $\geq$ no es simétrica ni asimétrica.

Entre personas, «tener al menos la misma altura» es reflexiva y transitiva, pero no antisimétrica porque personas diferentes pueden empatar en altura.

No debemos trasladar automáticamente las propiedades de una comparación numérica a una comparación entre individuos que poseen ese valor.

---

## 24. Ejercicio 17: clasificar nueve relaciones

Para interpretar «más pequeño» entre personas usaremos menor altura. Para «al norte de» usaremos mayor latitud. Para «ancestro» usaremos un sentido estricto, que excluye ser ancestro de uno mismo.

| Relación | Reflexiva | Irreflexiva | Simétrica | Asimétrica | Antisimétrica | Transitiva | Conexa |
|---|---|---|---|---|---|---|---|
| Abuelo de, entre personas | No | Sí | No | Sí | Sí | No | No |
| Ancestro de, entre personas | No | Sí | No | Sí | Sí | Sí | No |
| Menor altura que, entre personas | No | Sí | No | Sí | Sí | Sí | No |
| Misma altura que, entre personas | Sí | No | Sí | No | No | Sí | No |
| Exactamente un año menor que | No | Sí | No | Sí | Sí | No | No |
| Al norte de, por latitud | No | Sí | No | Sí | Sí | Sí | No |
| Menor que, entre naturales | No | Sí | No | Sí | Sí | Sí | Sí |
| Divisible por, entre naturales | Sí | No | No | No | Sí | Sí | No |
| Diferente de, entre naturales | No | Sí | Sí | No | No | No | Sí |

Veamos los casos que requieren más atención.

### 24.1. Abuelo de no es transitiva

Si A es abuelo de B y B es abuelo de C, A ocupa respecto de C una posición genealógica más lejana. No tiene por qué ser abuelo de C.

### 24.2. Ancestro de sí es transitiva

Si A es ancestro de B y B es ancestro de C, A es ancestro de C.

La relación «abuelo de» especifica una distancia generacional. «Ancestro de» permite cualquier distancia ancestral positiva.

### 24.3. Exactamente un año menor no es transitiva

Si A es exactamente un año menor que B y B exactamente un año menor que C, A es exactamente dos años menor que C.

### 24.4. Al norte de no es conexa

Dos lugares diferentes pueden tener la misma latitud.

En ese caso ninguno está estrictamente al norte del otro.

### 24.5. Divisible por

Para incluir el cero sin usar una operación de división indefinida, definimos:

$$
Rxy
\quad\text{si y solo si}\quad
x=ky
$$

para algún natural $k$.

Es decir, $y$ divide a $x$.

Con esta definición:

- Cada natural es divisible por sí mismo.
- La relación es transitiva.
- Si dos naturales son divisibles uno por el otro, son iguales.
- No es conexa: por ejemplo, ni 2 es divisible por 3 ni 3 por 2.

Si se adopta una definición que exige divisor diferente de cero, la relación sobre un dominio que incluye cero deja de ser reflexiva. Por eso debemos fijar la interpretación antes de clasificarla.

### 24.6. Diferente de no es transitiva

Podemos tener:

$$
a\ne b
$$

y:

$$
b\ne a,
$$

sin que:

$$
a\ne a.
$$

No es antisimétrica porque objetos diferentes están relacionados en ambos sentidos.

Sí es conexa: cualquier par de objetos diferentes satisface la relación.

---

## 25. Ejercicio 18: complemento y conversa de una relación

### 25.1. Complemento

El complemento de R contiene las parejas que R no contiene:

$$
\overline R=D^2\setminus R.
$$

Formalmente:

$$
\overline Rxy
\quad\text{si y solo si}\quad
\neg Rxy.
$$

El complemento depende del dominio: tomamos todas las parejas de objetos de ese dominio y quitamos las que pertenecen a R.

### 25.2. Conversa

La conversa invierte el orden de cada pareja:

$$
R^{-1}=\{(a,b):(b,a)\in R\}.
$$

Formalmente:

$$
R^{-1}xy
\quad\text{si y solo si}\quad
Ryx.
$$

### 25.3. Qué propiedades se preservan

| Propiedad | Complemento | Conversa |
|---|---|---|
| Reflexividad | No | Sí |
| Simetría | Sí | Sí |
| Transitividad | No | Sí |

**Reflexividad y complemento.** Si R contiene todos los lazos, su complemento no contiene ninguno. Una relación reflexiva se convierte en irreflexiva.

**Reflexividad y conversa.** Invertir $(a,a)$ deja la misma pareja. Todos los lazos se conservan.

**Simetría y complemento.** Si $(a,b)$ pertenece a R exactamente cuando pertenece $(b,a)$, también quedan fuera de R conjuntamente. El complemento es simétrico.

**Simetría y conversa.** Una relación simétrica coincide con su conversa.

**Transitividad y complemento.** Tomemos la identidad sobre $\{a,b\}$. Es transitiva. Su complemento es:

$$
\{(a,b),(b,a)\}.
$$

Este complemento no es transitivo: contiene los dos pasos de $a$ a $b$ y de $b$ a $a$, pero no el lazo $(a,a)$.

**Transitividad y conversa.** Si $aR^{-1}b$ y $bR^{-1}c$, entonces $bRa$ y $cRb$. La transitividad de R garantiza $cRa$, es decir, $aR^{-1}c$.

---

## 26. Funciones representadas como relaciones

Una función asigna a cada entrada exactamente una salida.

Si una función $r$ lleva objetos de $D$ a objetos de $D$, podemos representar su comportamiento mediante una relación binaria R:

$$
Rxy
$$

significa:

«La salida de la función para x es y».

La condición necesaria es:

$$
\forall x\exists!yRxy.
$$

Se lee:

«Para cada x existe exactamente un y relacionado con x».

La condición reúne dos exigencias:

**Existencia de salida:**

$$
\forall x\exists yRxy.
$$

**Unicidad de salida:**

$$
\forall x\forall y\forall z
\bigl(
(Rxy\land Rxz)\to y=z
\bigr).
$$

Si ambas se cumplen, la relación determina una función total.

### 26.1. Unicidad de salida no significa unicidad de entrada

Podemos tener una función donde dos entradas diferentes producen la misma salida.

Por ejemplo:

$$
r(a)=a,\qquad r(b)=a.
$$

Es una función: cada entrada tiene una única salida.

No es inyectiva, porque las dos entradas comparten salida.

La inyectividad exige:

$$
\forall x\forall y\forall z
\bigl(
(Rxz\land Ryz)\to x=y
\bigr).
$$

Compará las dos fórmulas:

- $(Rxy\land Rxz)\to y=z$ controla dos salidas de una misma entrada.
- $(Rxz\land Ryz)\to x=y$ controla dos entradas de una misma salida.

### 26.2. Funciones de varias entradas

Una función de dos entradas puede representarse mediante una relación de tres lugares.

En general, una función de n entradas se representa mediante una relación de n más uno lugares: los primeros n lugares representan las entradas y el último la salida.

---

## 27. Representar la suma mediante un predicado

Tomemos como dominio los números naturales.

Usamos:

$$
Pxyz
$$

para decir:

$$
x+y=z.
$$

Entonces:

$$
(2,2,4)\in I(P),
$$

pero:

$$
(2,2,5)\notin I(P).
$$

### 27.1. Conmutatividad

La suma es conmutativa si:

$$
\forall x\forall y\forall z(Pxyz\to Pyxz).
$$

Se lee:

«Si la suma de x e y da z, la suma de y y x también da z».

### 27.2. Asociatividad

Para representar:

$$
(x+y)+z=x+(y+z),
$$

debemos introducir nombres variables para los resultados intermedios:

$$
\begin{aligned}
\forall x\forall y\forall z\forall w_1\forall w_2\forall w_3
\bigl(
&(Pxyw_1\land Pw_1zw_2\land Pyzw_3)\\
&\to Pxw_3w_2
\bigr).
\end{aligned}
$$

Leamos cada componente:

| Componente | Función que cumple |
|---|---|
| $Pxyw_1$ | $w_1$ es el resultado de $x+y$. |
| $Pw_1zw_2$ | $w_2$ es el resultado de $(x+y)+z$. |
| $Pyzw_3$ | $w_3$ es el resultado de $y+z$. |
| $Pxw_3w_2$ | $x+(y+z)$ da también $w_2$. |

La fórmula expresa correctamente la asociatividad cuando P representa la suma. Sin embargo, la cantidad de variables intermedias hace difícil su lectura.

Los símbolos de función permiten expresarla de manera más directa.

---

## 28. Símbolos de función: formar términos nuevos

Un símbolo de función recibe términos y forma otro término.

Por ejemplo, si $f$ es unario:

$$
f(x)
$$

es un término.

Si $p$ es binario:

$$
p(x,y)
$$

es un término.

La diferencia con un predicado es decisiva:

- Un término designa un objeto.
- Una fórmula afirma algo que puede ser verdadero o falso.

Por ejemplo:

$$
f(x)
$$

designa un objeto.

En cambio:

$$
Af(x)
$$

afirma que ese objeto tiene A. Con paréntesis:

$$
A(f(x)).
$$

### 28.1. Una definición inductiva de término

Los términos se construyen mediante estas cláusulas:

1. Toda variable y toda constante de individuo es un término.
2. Si $f$ es un símbolo de función de aridad n y $t_1,\ldots,t_n$ son términos, entonces $f(t_1,\ldots,t_n)$ es un término.
3. Solo son términos las expresiones obtenidas mediante un número finito de aplicaciones de las cláusulas anteriores.

Por tanto, podemos construir:

$$
x,
$$

$$
f(x),
$$

$$
f(f(x)),
$$

$$
p(f(x),a),
$$

$$
p(p(x,y),f(a)).
$$

La aridad debe respetarse en cada aplicación.

Si $f$ es unario, $f(x,y)$ no es un término bien formado.

Si $p$ es binario, $p(x)$ tampoco lo es.

### 28.2. Términos compuestos dentro de fórmulas atómicas

Ahora un predicado puede recibir términos compuestos:

$$
A(f(x)),
$$

$$
R(p(x,y),a),
$$

$$
f(x)=p(a,b).
$$

La construcción general de fórmulas mediante conectivas y cuantificadores permanece igual. Se amplía el conjunto de expresiones que pueden ocupar los lugares destinados a términos.

---

## 29. La suma con un símbolo de función

Si el símbolo binario $p$ representa la suma, podemos escribir la conmutatividad así:

$$
\forall x\forall y\bigl(p(x,y)=p(y,x)\bigr).
$$

La asociatividad queda:

$$
\forall x\forall y\forall z
\bigl(
p(p(x,y),z)=p(x,p(y,z))
\bigr).
$$

Ahora los resultados intermedios aparecen directamente como términos compuestos.

En la segunda fórmula:

- $p(x,y)$ designa la suma de x e y.
- $p(p(x,y),z)$ designa la suma de ese resultado y z.
- $p(y,z)$ designa la suma de y y z.
- $p(x,p(y,z))$ designa la suma de x y ese resultado.

Estas fórmulas son verdaderas en el modelo donde $p$ se interpreta como suma. No son válidas para cualquier interpretación posible de un símbolo binario $p$.

La aridad del símbolo no le impone conmutatividad ni asociatividad.

---

## 30. Interpretar términos compuestos

Un símbolo de función de aridad n se interpreta mediante una función total:

$$
I(f):D^n\to D.
$$

«Total» significa que cada combinación de n entradas tiene una salida en D.

No significa que todos los objetos de D deban aparecer como salidas.

Por ejemplo, una función que asigna siempre el mismo objeto es total, aunque otros objetos del dominio no sean resultado de ninguna entrada.

El valor de un término compuesto se define recursivamente:

$$
|f(t_1,\ldots,t_n)|_{M,g}
=
I(f)\bigl(
|t_1|_{M,g},\ldots,|t_n|_{M,g}
\bigr).
$$

Para evaluar el término completo:

1. Evaluamos sus términos componentes.
2. Aplicamos la función interpretada a los objetos obtenidos.

### 30.1. Un ejemplo completo

Tomemos:

$$
D=\mathbb N.
$$

Supongamos:

- $I(a)=2$.
- $g(x)=3$.
- $I(f)(n)=n+1$.
- $I(p)(n,m)=n+m$.

Evaluemos:

$$
p(f(x),a).
$$

Primero:

$$
|x|_{M,g}=3.
$$

Luego:

$$
|f(x)|_{M,g}=4.
$$

También:

$$
|a|_{M,g}=2.
$$

Finalmente:

$$
|p(f(x),a)|_{M,g}=6.
$$

Si Q representa «ser par», entonces:

$$
Q(p(f(x),a))
$$

es verdadera bajo esta asignación.

Si cambiamos la asignación a $g(x)=4$, el término denota 7 y la fórmula se vuelve falsa.

### 30.2. Términos sin variables

Un término como:

$$
f(f(a))
$$

no contiene variables. Su denotación depende del modelo, pero no de la asignación.

Podemos escribir:

$$
|f(f(a))|_M.
$$

### 30.3. Las funciones deben estar definidas para todas las entradas del dominio

La suma es una función total de naturales en naturales.

La resta habitual no siempre produce un natural. Por eso no podemos interpretarla sin más como una función binaria:

$$
\mathbb N^2\to\mathbb N.
$$

Podemos ampliar el dominio a los enteros, definir otra operación total o representar una operación parcial mediante una relación.

La elección del dominio forma parte de la interpretación.

---

## 31. Ejercicio 2.2.1.5: términos, fórmulas y expresiones mal formadas

Supongamos que $f$ es un símbolo de función unario.

### a. $f(x)$

Es un término.

No es una fórmula: designa un objeto y no afirma nada sobre él.

### b. $f(x)\land f(a)$

No es un término ni una fórmula.

La conjunción debe conectar fórmulas. Aquí se intentan conectar términos.

### c. $\exists xf(x)$

No es un término ni una fórmula.

El cuantificador debe aplicarse a una fórmula. $f(x)$ es un término.

### d. $f(f(f(a)))$

Es un término.

Cada aplicación de $f$ recibe un término y produce otro.

### e. $\exists x(Af(x)\to Af(a))$

Es una fórmula si A es un predicado unario.

Con paréntesis más explícitos:

$$
\exists x\bigl(A(f(x))\to A(f(a))\bigr).
$$

Es cerrada: la única variable que aparece es $x$ y está ligada.

### f. $\forall xAaf(y)$

Es una fórmula si A es un predicado binario.

Su escritura explícita es:

$$
\forall xA(a,f(y)).
$$

Es abierta porque $y$ aparece libre.

El cuantificador $\forall x$ es vacuo: no liga ninguna ocurrencia de $x$.

En un dominio no vacío equivale a:

$$
A(a,f(y)).
$$

La aridad de A debe estar fijada en el lenguaje que usemos. La interpretación unaria del apartado e y la binaria del apartado f corresponden a elecciones distintas para ese símbolo; no pueden atribuirse simultáneamente a una misma letra de predicado de aridad fija.

---

## 32. Ejercicio 12a: interpretar una relación de dependencia

Vamos a describir el modelo completamente mediante texto.

Los objetos del dominio son las siguientes secciones:

$$
\begin{aligned}
D&=\lbrace 1.2,1.3,1.4,1.5,2.1,2.2,2.3,\\
&\quad 3.1,3.2,3.3,3.4,4.1,4.2,4.3,\\
&\quad 5.1,5.2,5.3,5.4,5.5\rbrace.
\end{aligned}
$$

Interpretamos:

$$
Rxy
$$

como:

«La sección y depende de la sección x».

Las dependencias inmediatas son:

| Sección de partida | Secciones que dependen inmediatamente de ella |
|---|---|
| 1.3 | 1.4 |
| 1.4 | 2.1 y 1.5 |
| 2.1 | 2.2 y 3.1 |
| 2.2 | 2.3 y 3.3 |
| 3.1 | 3.2, 4.1 y 5.1 |
| 2.3 | 3.4 |
| 3.2 | 3.4 |
| 3.3 | 3.4 |
| 4.1 | 4.2 y 4.3 |
| 5.1 | 5.2, 5.3, 5.4 y 5.5 |

La sección 1.2 está aislada.

R incluye también las dependencias indirectas. Por ejemplo, 4.1 depende de 3.1, pero también de 2.1, 1.4 y 1.3.

No contamos a una sección como dependiente de sí misma.

Las etiquetas identifican objetos del modelo. Para evaluar las fórmulas usamos asignaciones a esos objetos; no necesitamos que las etiquetas sean constantes del lenguaje formal.

### i. Alguna sección depende de sí misma

$$
\exists xRxx.
$$

**Falsa.** La relación no contiene lazos ni ciclos de dependencia.

### ii. Dos secciones diferentes dependen una de la otra

$$
\exists x\exists y(x\ne y\land Rxy\land Ryx).
$$

**Falsa.** No hay dependencias circulares.

### iii. Hay una sección completamente aislada

$$
\exists x(\neg\exists yRyx\land\neg\exists yRxy).
$$

**Verdadera.** El testigo es 1.2.

No depende de ninguna otra sección y ninguna depende de ella.

### iv. Hay exactamente dos secciones de las que no depende ninguna otra

$$
\exists x\exists y
\bigl(
x\ne y
\land
\forall z(\neg\exists wRzw\leftrightarrow(z=x\lor z=y))
\bigr).
$$

**Falsa.**

Las secciones sin dependientes son nueve:

$$
1.2,\ 1.5,\ 3.4,\ 4.2,\ 4.3,\ 5.2,\ 5.3,\ 5.4,\ 5.5.
$$

La sección aislada también cumple la condición de no tener dependientes.

### v. Hay una sección con exactamente dos dependientes

$$
\exists x\exists y\exists z
\bigl(
y\ne z
\land
\forall w(Rxw\leftrightarrow(w=y\lor w=z))
\bigr).
$$

**Verdadera.**

De 4.1 dependen exactamente 4.2 y 4.3.

Recordá que contamos todas las dependencias, incluidas las indirectas.

### vi. Dos secciones diferentes tienen los mismos dependientes y tienen alguno

$$
\exists x\exists y
\bigl(
x\ne y
\land
\exists zRxz
\land
\exists zRyz
\land
\forall z(Rxz\leftrightarrow Ryz)
\bigr).
$$

**Verdadera.**

Por ejemplo, 2.3 y 3.2 tienen como único dependiente a 3.4. Lo mismo ocurre con 3.3.

### vii. Existe una cadena de seis relaciones de dependencia

$$
\begin{aligned}
\exists x_1\cdots\exists x_7
\bigl(
&R x_1x_2\land R x_2x_3\land R x_3x_4\\
&\land R x_4x_5\land R x_5x_6\land R x_6x_7
\bigr).
\end{aligned}
$$

**Falsa.**

La mayor cadena tiene cinco pasos. Un ejemplo es:

$$
1.3,\ 1.4,\ 2.1,\ 3.1,\ 5.1,\ 5.2.
$$

Aunque la fórmula no exige explícitamente que las siete variables reciban objetos distintos, una repetición produciría un ciclo. Como no hay ciclos, esa posibilidad no permite alargar la cadena.

### viii. Tres secciones incomparables no tienen un dependiente común

Para abreviar, llamemos:

$$
\operatorname{Inc}(x,y)
$$

a:

$$
x\ne y\land\neg Rxy\land\neg Ryx.
$$

Es una abreviatura de fórmula, no un predicado nuevo.

La afirmación es:

$$
\begin{aligned}
\forall x_1\forall x_2\forall x_3
\bigl(
&\operatorname{Inc}(x_1,x_2)
\land\operatorname{Inc}(x_1,x_3)
\land\operatorname{Inc}(x_2,x_3)\\
&\to
\neg\exists y(Rx_1y\land Rx_2y\land Rx_3y)
\bigr).
\end{aligned}
$$

**Falsa.**

Las secciones 2.3, 3.2 y 3.3 son incomparables entre sí, pero 3.4 depende de las tres.

### ix. Una condición sobre dos secciones incomparables y sus dependientes

La fórmula es:

$$
\forall x\forall y
\Bigl(
\operatorname{Inc}(x,y)
\to
\neg\exists z\exists w
\bigl(
\operatorname{Inc}(z,w)
\land Rxz\land Ryz\land Ryw
\bigr)
\Bigr).
$$

Dice que, si x e y son incomparables, no puede haber dos secciones incomparables z y w tales que z dependa de ambas y w dependa de y.

**Falsa.**

Elegimos:

- $x=2.2$.
- $y=3.1$.
- $z=3.4$.
- $w=4.1$.

Las secciones 2.2 y 3.1 son incomparables. Las secciones 3.4 y 4.1 también.

Además:

- 3.4 depende de 2.2.
- 3.4 depende de 3.1.
- 4.1 depende de 3.1.

Es exactamente la configuración que la fórmula pretende excluir.

---

## 33. Ejercicio 12b: puntos, líneas y estar entre

El dominio contiene cinco puntos y cuatro líneas:

$$
D=\{P_1,P_2,P_3,P_4,P_5,l_1,l_2,l_3,l_4\}.
$$

Usamos:

- $Px$: x es un punto.
- $Lx$: x es una línea.
- $Sxy$: el punto x está sobre la línea y.
- $Exyz$: el punto y está entre los puntos x y z.

Las incidencias son:

| Línea | Puntos sobre ella |
|---|---|
| $l_1$ | $P_3,P_4,P_5$ |
| $l_2$ | $P_2,P_3$ |
| $l_3$ | $P_1,P_2,P_4$ |
| $l_4$ | $P_1,P_5$ |

La relación E contiene exactamente:

$$
(P_1,P_2,P_4),
$$

$$
(P_4,P_2,P_1),
$$

$$
(P_3,P_4,P_5),
$$

$$
(P_5,P_4,P_3).
$$

Por tanto, $P_2$ está entre $P_1$ y $P_4$, y $P_4$ entre $P_3$ y $P_5$.

Los puntos y líneas del dominio son únicamente los enumerados. No incorporamos automáticamente todas las líneas o intersecciones del plano geométrico.

### i. Ser línea equivale a estar sobre alguna línea

$$
\forall x(Lx\leftrightarrow\exists ySxy).
$$

**Falsa.**

El lado derecho caracteriza a los puntos que están sobre alguna línea, no a las líneas.

En este modelo sí sería verdadera:

$$
\forall x(Px\leftrightarrow\exists ySxy).
$$

La posición de cada argumento importa.

### ii. Cualesquiera dos líneas tienen un punto del dominio en común

La fórmula cerrada que expresa esto es:

$$
\forall x\forall y
\bigl(
(Lx\land Ly)
\to
\exists z(Pz\land Szx\land Szy)
\bigr).
$$

**Falsa.**

Las líneas $l_2$ y $l_4$ no comparten ninguno de los cinco puntos del dominio.

Debemos distinguir esta fórmula de:

$$
\bigl(\forall x\forall y(Lx\land Ly)\bigr)
\to
\exists z(Pz\land Szx\land Szy).
$$

En esta segunda expresión, las variables $x$ e $y$ del consecuente quedan libres. Además, el antecedente afirma que todos los objetos son líneas, lo cual es falso en este modelo. El condicional resulta verdadero por ese antecedente falso y no expresa la condición que queríamos comprobar.

### iii. Cualesquiera dos puntos están sobre alguna línea del dominio

$$
\forall x\forall y
\bigl(
(Px\land Py)
\to
\exists z(Lz\land Sxz\land Syz)
\bigr).
$$

**Falsa.**

No hay una línea del dominio que contenga tanto a $P_2$ como a $P_5$.

El orden correcto es $Sxz$: el punto x está sobre la línea z. Escribir $Szx$ afirmaría que la línea z está sobre el punto x, algo que la interpretación de S no permite.

### iv. Dos líneas cubren todos los puntos

$$
\exists x\exists y\forall z
\bigl(
Pz\to(Szx\lor Szy)
\bigr).
$$

**Verdadera.**

Podemos elegir $l_1$ y $l_3$.

La primera contiene $P_3,P_4,P_5$ y la segunda $P_1,P_2,P_4$.

### v. Existe una línea con exactamente tres puntos

$$
\begin{aligned}
\exists x\exists y_1\exists y_2\exists y_3
\bigl(
&y_1\ne y_2\land y_1\ne y_3\land y_2\ne y_3\\
&\land
\forall z((Pz\land Szx)
\leftrightarrow
(z=y_1\lor z=y_2\lor z=y_3))
\bigr).
\end{aligned}
$$

**Verdadera.**

Sirven tanto $l_1$ como $l_3$.

### vi. Dos puntos diferentes están sobre dos líneas diferentes comunes

$$
\begin{aligned}
\exists x_1\exists y_1\exists x_2\exists y_2
\bigl(
&x_1\ne x_2\land y_1\ne y_2\\
&\land Sx_1y_1\land Sx_1y_2
\land Sx_2y_1\land Sx_2y_2
\bigr).
\end{aligned}
$$

**Falsa.**

Ningún par de líneas del modelo comparte dos puntos distintos.

### vii. Invertir los extremos conserva la relación de estar entre

$$
\forall x\forall y\forall z(Exyz\to Ezyx).
$$

**Verdadera.**

Cada triple de E tiene también su versión con los extremos invertidos.

El punto intermedio sigue ocupando el segundo lugar.

### viii. Toda línea contiene tres puntos, uno entre los otros dos

$$
\forall x
\bigl(
Lx\to
\exists y\exists z\exists w
(Syx\land Szx\land Swx\land Eyzw)
\bigr).
$$

**Falsa.**

Las líneas $l_2$ y $l_4$ contienen solamente dos puntos del dominio.

### ix. Entre tres puntos diferentes de una misma línea, alguno está entre los otros dos

$$
\begin{aligned}
\forall x\forall y\forall z
\bigl(
&(x\ne y\land x\ne z\land y\ne z\\
&\qquad\land\exists w(Sxw\land Syw\land Szw))\\
&\to
(Exyz\lor Eyzx\lor Ezxy)
\bigr).
\end{aligned}
$$

**Verdadera.**

Los únicos conjuntos de tres puntos diferentes sobre una misma línea son:

$$
\{P_1,P_2,P_4\}
$$

y:

$$
\{P_3,P_4,P_5\}.
$$

En cada uno existe un punto intermedio.

### x. Todo punto sobre dos líneas está entre otros dos puntos

$$
\forall x
\Bigl(
\exists y_1\exists y_2
(y_1\ne y_2\land Sxy_1\land Sxy_2)
\to
\exists z_1\exists z_2Ez_1xz_2
\Bigr).
$$

**Falsa.**

Por ejemplo, $P_1$ está sobre $l_3$ y $l_4$, pero no aparece como punto intermedio en ningún triple de E.

Estar en la intersección de dos líneas no garantiza estar entre dos de los puntos representados.

---

## 34. Ejercicio 13: construir todas las interpretaciones posibles

Ahora no nos dan una relación para evaluar una fórmula. Nos dan la fórmula y debemos encontrar relaciones que la hagan verdadera.

El dominio tiene tres objetos:

$$
D=\{a,b,c\}.
$$

La fórmula es:

$$
\forall x\forall y(Rxy\lor Ryx\lor x=y)
\land
\forall x\forall y(Rxy\to\neg Ryx).
$$

El primer componente exige conexidad. El segundo exige asimetría.

Por tanto:

- No puede haber lazos.
- Para cada par de objetos diferentes debe haber una relación en alguna dirección.
- No puede haber relaciones en ambas direcciones.

Entre cada par debemos elegir exactamente una dirección.

Hay tres pares:

$$
\{a,b\},\qquad\{a,c\},\qquad\{b,c\}.
$$

Cada uno admite dos elecciones. En total:

$$
2^3=8
$$

interpretaciones.

| Relación entre a y b | Relación entre a y c | Relación entre b y c | ¿Transitiva? |
|---|---|---|---|
| $aRb$ | $aRc$ | $bRc$ | Sí |
| $aRb$ | $aRc$ | $cRb$ | Sí |
| $aRb$ | $cRa$ | $bRc$ | No: ciclo |
| $aRb$ | $cRa$ | $cRb$ | Sí |
| $bRa$ | $aRc$ | $bRc$ | Sí |
| $bRa$ | $aRc$ | $cRb$ | No: ciclo |
| $bRa$ | $cRa$ | $bRc$ | Sí |
| $bRa$ | $cRa$ | $cRb$ | Sí |

Cada fila describe toda la relación: contiene las tres parejas indicadas y ninguna otra.

Seis interpretaciones forman órdenes estrictos transitivos. Dos forman ciclos dirigidos.

La fórmula no exige transitividad. Por eso admite también los ciclos.

---

## 35. Ejercicio 14: fórmulas que restringen el tamaño del dominio

### 35.1. Una fórmula sin modelos

$$
\exists x\forall y(Rxy\leftrightarrow\neg Ryy).
$$

Si existiera un testigo $d$, al asignar también $d$ a $y$ tendríamos:

$$
Rdd\leftrightarrow\neg Rdd.
$$

Es imposible.

Por tanto, la fórmula no tiene modelos de ningún tamaño.

### 35.2. Una fórmula cuyos modelos tienen a lo sumo dos objetos

$$
\forall x\forall y(Rxy\lor Ryx\lor x=y)
\land
\forall x\forall y(Rxy\leftrightarrow\neg(Px\leftrightarrow Py)).
$$

El segundo componente afirma que dos objetos están relacionados exactamente cuando tienen valores diferentes respecto de P.

Podemos pensar en dos clases:

- Los objetos que tienen P.
- Los objetos que no tienen P.

Si dos objetos pertenecen a la misma clase, no están relacionados en ninguna dirección.

Pero la conexidad exige que cualquier par de objetos diferentes esté relacionado en alguna dirección.

Por tanto, no puede haber dos objetos diferentes dentro de una misma clase.

Como solo hay dos clases, el dominio tiene a lo sumo dos objetos.

También existen modelos:

**Un objeto.** La relación R es vacía. P puede ser verdadera o falsa de ese objeto.

**Dos objetos.** Uno debe tener P y el otro no. R contiene las dos parejas que conectan objetos distintos y ningún lazo.

No puede haber tres objetos: al menos dos compartirían el valor de P.

### 35.3. Una fórmula que exige un dominio infinito

Consideremos la conjunción:

$$
\forall x\exists yRxy,
$$

$$
\forall x\neg Rxx,
$$

$$
\exists x\forall y\neg Ryx,
$$

$$
\forall x\forall y\forall z
\bigl(
(Rxz\land Ryz)\to x=y
\bigr).
$$

Las condiciones dicen:

1. Cada objeto tiene alguna relación saliente.
2. No hay lazos.
3. Algún objeto no recibe ninguna relación.
4. Ningún objeto recibe relaciones desde dos objetos diferentes.

Supongamos que el dominio tuviera n objetos.

La primera condición exige al menos n parejas en R: una salida para cada objeto.

La cuarta permite a lo sumo una pareja por objeto de llegada.

Como, además, algún objeto no recibe ninguna pareja, podría haber a lo sumo n menos una parejas.

Tendríamos simultáneamente:

$$
|R|\geq n
$$

y:

$$
|R|\leq n-1.
$$

Es imposible.

Por tanto, no existen modelos finitos.

Sí existe un modelo infinito:

$$
D=\mathbb N,
$$

$$
Rxy
\quad\text{si y solo si}\quad
y=x+1.
$$

Cada natural tiene sucesor. Ninguno es su propio sucesor. El cero no tiene predecesor natural. Y cada número recibe la relación desde a lo sumo un número.

La fórmula es satisfacible, pero únicamente en dominios infinitos.

---

## 36. Ejercicio 15: todos los modelos finitos de una función especial

Consideremos estas cuatro condiciones:

$$
\forall x\neg Rxx,
$$

$$
\forall x\exists yRxy,
$$

$$
\forall x\forall y\forall z
\bigl(
(Rxy\land Rxz)\to y=z
\bigr),
$$

$$
\forall x\forall y\forall z
\bigl(
(Rxz\land Ryz)\to x=y
\bigr).
$$

La segunda y la tercera dicen que R representa una función total.

La cuarta dice que esa función es inyectiva.

La primera dice que no tiene puntos fijos: ningún objeto es su propia salida.

En un dominio finito, una función inyectiva del dominio en sí mismo también es sobreyectiva. Si cada entrada tiene una salida distinta y hay tantas entradas como posibles salidas, ninguna salida puede quedar sin usar.

Por tanto, todos los objetos quedan organizados en ciclos. Como no hay puntos fijos, cada ciclo tiene al menos dos objetos.

### 36.1. Un objeto

No hay modelos.

El único objeto debería tener una salida, pero esa salida sería él mismo, produciendo un lazo prohibido.

### 36.2. Dos objetos

La única posibilidad es:

$$
aRb,\qquad bRa.
$$

Un ciclo de dos objetos.

### 36.3. Tres objetos

La única forma de los modelos es un ciclo de tres objetos.

Con etiquetas fijas, hay dos orientaciones:

$$
aRb,\quad bRc,\quad cRa,
$$

o:

$$
aRc,\quad cRb,\quad bRa.
$$

### 36.4. Cuatro objetos

Hay dos tipos:

- Un ciclo de cuatro objetos.
- Dos ciclos separados de dos objetos.

No puede haber un ciclo de tres y un objeto aislado: ese último necesitaría una salida y una entrada compatibles con las condiciones, lo que exigiría un lazo.

### 36.5. Cinco objetos

Hay dos tipos:

- Un ciclo de cinco objetos.
- Un ciclo de tres y otro de dos.

### 36.6. El caso general

Todos los modelos finitos se obtienen repartiendo el dominio en ciclos disjuntos de longitud al menos dos.

Así, los tamaños de los ciclos deben sumar el tamaño del dominio.

Por ejemplo, para seis objetos podemos tener ciclos de tamaños:

$$
6,\qquad 4+2,\qquad 3+3,\qquad 2+2+2.
$$

La descripción es exhaustiva: no puede haber ramas, porque dos entradas no pueden compartir salida; no puede haber finales, porque cada entrada tiene salida; y no puede haber cadenas finitas abiertas, porque en un dominio finito la función es también sobreyectiva.

---

## 37. Ejercicio 16: qué verdades sobreviven al ampliar un modelo

Llamaremos **persistente** a una fórmula cuya verdad se conserva al introducir nuevos objetos en el modelo.

Debemos precisar qué significa ampliar.

Usaremos esta condición:

> Los objetos antiguos permanecen y todas las fórmulas atómicas sobre objetos antiguos conservan su valor de verdad. Las constantes mantienen sus referentes.

Podemos agregar objetos y relaciones que involucren a los nuevos objetos, pero no cambiar las relaciones entre los antiguos.

### i. $\exists xPx$

**Es persistente.**

Si un objeto antiguo era testigo de P, sigue siendo testigo después de la ampliación.

### ii. $\forall xPx$

**No es persistente.**

Un modelo puede tener:

$$
D=\{a\},
\qquad
I(P)=\{a\}.
$$

El universal es verdadero.

Si agregamos $b$ sin atribuirle P, el universal se vuelve falso.

### iii. $\exists x\forall yRxy$

**No es persistente.**

En el modelo:

$$
D=\{a\},
\qquad
I(R)=\{(a,a)\},
$$

existe alguien que se relaciona con todos.

Agregamos $b$ y no agregamos ninguna pareja a R.

Ahora $a$ no se relaciona con $b$, y $b$ tampoco se relaciona con todos. La fórmula se vuelve falsa.

El testigo antiguo sigue existiendo, pero la condición que debía satisfacer se amplía a más objetos.

### iv. $\neg\forall x\forall yRxy$

**Es persistente.**

La fórmula equivale a:

$$
\exists x\exists y\neg Rxy.
$$

Si existía una pareja antigua no relacionada, esa pareja sigue siendo un contraejemplo después de la ampliación.

La precisión sobre conservar las fórmulas atómicas es importante. Si permitiéramos agregar también relaciones antes ausentes entre objetos antiguos, podríamos eliminar ese contraejemplo.

Introducir nuevos objetos y modificar la interpretación sobre objetos existentes son transformaciones diferentes.

---

## 38. Práctica proposicional sobre metateoría: tres errores frecuentes

### 38.1. Ejercicio 1.3.2.2, apartado b

Afirmación:

«Si $\psi\to\varphi$ es válida, entonces $\psi$ es una contradicción o $\varphi$ es válida».

Es falsa.

Tomemos:

$$
\psi=p,\qquad\varphi=p.
$$

Entonces:

$$
p\to p
$$

es válida.

Pero $p$ no es una contradicción ni una tautología.

Una implicación puede ser válida por la relación entre sus componentes, sin que uno de ellos tenga un valor constante.

### 38.2. Ejercicio 1.3.2.2, apartado c

Afirmación:

«Si $\psi$ es contingente, entonces $\varphi\to\psi$ es contingente».

Es falsa.

Tomemos nuevamente:

$$
\varphi=\psi=p.
$$

El consecuente es contingente, pero:

$$
p\to p
$$

es válido.

### 38.3. Ejercicio 1.3.2.3, apartados i y j

**Todas las tautologías son equivalentes entre sí.**

Verdadero: tienen valor 1 en todas las valuaciones.

De igual manera, todas las fórmulas universalmente válidas son equivalentes entre sí.

**Todas las contingencias son equivalentes entre sí.**

Falso.

$p$ y $q$ son contingentes, pero una valuación puede hacer verdadero $p$ y falso $q$.

Clasificar dos fórmulas en la misma categoría no garantiza que coincidan en cada interpretación.

---

## 39. Una práctica final que conecta toda la parte

Trabajemos sobre:

$$
D=\mathbb N=\{0,1,2,\ldots\}.
$$

Usamos un símbolo de función $f$ interpretado como sucesor:

$$
I(f)(n)=n+1.
$$

También un predicado binario R interpretado mediante:

$$
Rxy
\quad\text{si y solo si}\quad
y=f(x).
$$

### 39.1. ¿Cada objeto tiene exactamente una salida?

Sí:

$$
\forall x\exists!yRxy.
$$

Cada natural tiene un único sucesor.

### 39.2. ¿La función es inyectiva?

Sí:

$$
\forall x\forall y(f(x)=f(y)\to x=y).
$$

Si:

$$
x+1=y+1,
$$

entonces:

$$
x=y.
$$

### 39.3. ¿La función es sobreyectiva?

No.

La condición sería:

$$
\forall y\exists x(f(x)=y).
$$

Pero el cero no es sucesor de ningún natural.

Esto muestra que una función total e inyectiva de un dominio infinito en sí mismo puede no ser sobreyectiva.

### 39.4. ¿La relación R es transitiva?

No.

Tenemos:

$$
R(0,1)
$$

y:

$$
R(1,2),
$$

pero no:

$$
R(0,2).
$$

Ser sucesor inmediato no es una relación transitiva.

### 39.5. ¿La relación R es asimétrica e irreflexiva?

Sí.

Si $y=x+1$, no puede cumplirse simultáneamente $x=y+1$.

Además, ningún natural es igual a su sucesor.

### 39.6. ¿Es conexa?

No.

Entre 0 y 2 no hay relación en ninguna dirección:

$$
\neg R(0,2),
\qquad
\neg R(2,0).
$$

### 39.7. ¿Qué expresa la negación de que todos tengan predecesor?

La afirmación de que todos tienen predecesor es:

$$
\forall y\exists xRxy.
$$

Su negación es:

$$
\exists y\forall x\neg Rxy.
$$

El cero es su testigo.

### 39.8. ¿Cómo expresamos que el cero es el único objeto sin predecesor?

Si $c$ designa al cero:

$$
\forall y
\bigl(
\neg\exists xRxy
\leftrightarrow
y=c
\bigr).
$$

También podemos afirmar existencia única sin nombrar ese objeto:

$$
\exists!y\neg\exists xRxy.
$$

La primera fórmula identifica el objeto mediante una constante. La segunda afirma que existe exactamente uno, sin decir cuál mediante un nombre.

### 39.9. ¿Qué cambia si R significa «ser menor que»?

Si reinterpretamos R como:

$$
Rxy
\quad\text{si y solo si}\quad
x<y,
$$

la relación pasa a ser transitiva y conexa.

Pero deja de representar una función: un mismo natural se relaciona con muchas salidas.

Por ejemplo, 0 se relaciona con 1, con 2 y con 3.

Así, la condición:

$$
\forall x\forall y\forall z
\bigl(
(Rxy\land Rxz)\to y=z
\bigr)
$$

se vuelve falsa.

Para comprobar que una relación representa una función, no basta con que cada entrada tenga alguna salida: debemos verificar que tenga exactamente una.
