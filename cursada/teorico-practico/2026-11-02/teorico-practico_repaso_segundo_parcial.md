# Lógica — Repaso y orientaciones para el segundo parcial

## Datos de la clase

| Campo | Información |
|---|---|
| Fecha | Lun 02/11/26 |
| Tipo | Teórico-práctico |
| Docente | Javier Castro Albano |
| Tema | Relación entre consecuencia sintáctica y consecuencia semántica; corrección, completitud y propiedades estructurales de la consecuencia lógica; orientaciones para el parcial |
| Bibliografía mencionada | No identificada |
| Link a la ficha | No identificado |

**Fuente:** [audio unido](teorico-practico_repaso_segundo_parcial.m4a) de 1:08:48, sin recomprimir, y [transcripción con localizadores](teorico-practico_repaso_segundo_parcial.txt). Se contrastaron dos transcripciones completas y se revisaron por separado diez intervalos. La grabación comienza con una derivación en marcha; las fórmulas no identificables y el intercambio organizativo final se dejan señalados, sin completarlos por conjetura.

**Materiales para el parcial:** [extra exhaustivo](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/extra_clase_0211.md) · [cuadernillo PDF](../../../output/pdf/cuadernillo_segundo_parcial_teorico_2026.pdf) · [ficha de la clase](notas.md). La autorización para usar apuntes fue confirmada por el estudiante; no se atribuye al cierre poco claro de la grabación.

## Objetivos de la clase

- Comprender la diferencia entre consecuencia sintáctica y consecuencia semántica.
- Entender cómo las nociones de prueba y de preservación de la verdad se vuelven rigurosas en lógica.
- Reconocer el papel de los teoremas de corrección y completitud en la conexión entre sintaxis y semántica.
- Identificar propiedades estructurales de la consecuencia lógica, como transitividad, reflexividad, monotonía y redundancia de premisas repetidas.
- Revisar el alcance de la semántica sustitucional y sus límites frente a la semántica por asignación en lógica de predicados.
- Precisar qué tipo de comprensión conceptual se espera en el parcial teórico.

## Mapa conceptual

| Tema | Relación | Nota |
|---|---|---|
| Consecuencia sintáctica | Se define por | Derivaciones y reglas de inferencia |
| Consecuencia semántica | Se define por | Modelos, verdad en un modelo, preservación de la verdad |
| Noción preteórica de validez | Se aclara mediante | Dos vías técnicas: sintáctica y semántica |
| Corrección | Conecta | De derivabilidad a consecuencia semántica |
| Completitud | Conecta | De consecuencia semántica a derivabilidad |
| Propiedades estructurales | Se aplican a | La relación de consecuencia, tanto sintáctica como semántica |
| Semántica sustitucional | Sirve para | Trabajar con cuantificadores cuando los objetos del dominio tienen nombre |
| Semántica por asignación | Se introduce porque | La semántica sustitucional no alcanza en dominios con elementos innombrables |
| Parcial teórico | Exige | Explicar conceptos, no solo ejecutar técnicas |

## Desarrollo

### 1. Cierre de una derivación con cuantificadores y sentido general de la prueba

La clase comienza con una derivación ya empezada en el pizarrón. El docente retoma el tramo final de una prueba en lógica de predicados. Se distingue primero el uso de eliminación universal para quitar cuantificadores universales y obtener instancias con las que ya se puede operar mediante reglas de la lógica proposicional. Luego aparecen dos aplicaciones de eliminación del condicional, una descarga de supuesto y finalmente una introducción universal.

#### Idea central

El punto no era reconstruir mecánicamente una derivación extensa, sino mostrar cómo una prueba en lógica de predicados puede combinar:

- reglas cuantificacionales, como eliminación universal e introducción universal;
- reglas proposicionales, como eliminación del condicional;
- control de supuestos y de las condiciones de descarga.

El docente subraya especialmente que la introducción universal tiene condiciones: la constante usada debe ser arbitraria y no aparecer en las premisas ni en otros supuestos abiertos de los que dependa la conclusión. En el ejemplo había aparecido en un supuesto auxiliar, pero ese supuesto ya estaba cerrado. No se recupera con seguridad la secuencia literal de fórmulas del pizarrón.

#### Aclaración importante

La prueba en el pizarrón se usa para recordar una idea metateórica: si la conclusión es derivable de las premisas, entonces el razonamiento es válido en el sentido sintáctico. La secuencia de fórmulas constituye una prueba, y esa prueba muestra que la conclusión depende legítimamente de las premisas.

#### Alcance pedagógico del ejemplo

A partir de ese cierre de derivación, el docente vuelve sobre una distinción general: una cosa es tener un razonamiento formulado en lenguaje ordinario, y otra formalizarlo y analizarlo con herramientas lógicas. La derivación no es un fin en sí mismo, sino una herramienta para determinar validez.

### 2. Razonamientos, formalización y herramienta lógica

Después de cerrar la prueba, el docente insiste en que los razonamientos aparecen en lenguaje natural, en la vida cotidiana, en medios de comunicación y en cualquier contexto donde los seres humanos argumentan. La lógica no reemplaza ese ámbito, sino que ofrece una reconstrucción formal para analizarlo.

#### Definición o idea central

La lógica trabaja sobre razonamientos reformulados en términos formales. Esa reformulación hace posible el uso de técnicas que permiten determinar si un razonamiento es válido o no.

#### Aclaración importante

El docente remarca que los instrumentos formales no deben confundirse con el fenómeno original. La formalización es una herramienta de análisis, no el razonamiento cotidiano mismo.

### 3. Transitividad del condicional y transitividad de la consecuencia

A partir de una pregunta de clase, se introduce una distinción importante entre dos cosas que pueden parecer cercanas pero no son lo mismo.

#### Distinción central

Por un lado, puede mostrarse algo como la transitividad del condicional material en un esquema del tipo:

- si $A \to B$,
- y $B \to C$,
- entonces $A \to C$.

Por otro lado, la transitividad de la consecuencia lógica dice otra cosa:

- si $B$ se deriva de $A$,
- y $C$ se deriva de $B$,
- entonces $C$ se deriva de $A$.

#### Aclaración importante

Aunque ambos enunciados puedan expresarse condicionalmente, no se trata de la misma propiedad. En el primer caso se habla de fórmulas con conectivas; en el segundo, de una relación de consecuencia entre fórmulas o entre conjuntos de premisas y conclusión.

#### Error frecuente señalado implícitamente en clase

Confundir una propiedad interna de una conectiva con una propiedad metateórica de la relación de consecuencia.

### 4. Lenguaje natural, lenguaje formal y metalenguaje

A partir de otra intervención, el docente aclara que no debe pensarse la relación entre lenguaje natural, lenguaje lógico y metalenguaje como una simple cadena homogénea de “niveles”.

#### Definición o idea central

Hay que distinguir dos pares diferentes:

- lenguaje natural / lenguaje formal;
- lenguaje objeto / metalenguaje.

No son exactamente la misma distinción.

#### Reconstrucción de la explicación

- El lenguaje natural es el castellano ordinario.
- El lenguaje de la lógica de primer orden es un lenguaje formal construido para representar ciertos rasgos inferenciales.
- El metalenguaje es el lenguaje en el que hablamos sobre ese sistema lógico: por ejemplo, cuando decimos que una lógica es correcta o completa.

Ese metalenguaje suele seguir siendo castellano, aunque ampliado con símbolos técnicos.

#### Aclaración importante

La relación entre el castellano y el lenguaje lógico es la de formalización o traducción. En cambio, la relación entre el metalenguaje y el lenguaje lógico es la de hablar acerca del sistema: atribuirle propiedades, enunciar teoremas, definir relaciones, etc. Son funciones distintas.

### 5. Consecuencia sintáctica y consecuencia semántica

El núcleo más importante de la clase aparece cuando el docente formula explícitamente dos enunciados metateóricos: uno sintáctico y otro semántico.

#### Definición o idea central

La consecuencia sintáctica se entiende en términos de derivabilidad: una fórmula es consecuencia sintáctica de un conjunto de premisas si puede ser derivada de ellas mediante reglas de inferencia.

La consecuencia semántica se entiende en términos de modelos: una fórmula es consecuencia semántica de un conjunto de premisas si todo modelo que hace verdaderas las premisas hace verdadera también la conclusión.

#### Formulación general

Sintácticamente:

$$
\Gamma \vdash \varphi
$$

quiere decir que $\varphi$ es derivable a partir de $\Gamma$.

Semánticamente:

$$
\Gamma \vDash \varphi
$$

quiere decir que todo modelo que satisface todas las fórmulas de $\Gamma$ satisface también $\varphi$.

#### Explicación del docente

La noción semántica intenta capturar rigurosamente una intuición preteórica: un razonamiento válido preserva la verdad. Decirlo de manera intuitiva no alcanza; la lógica lo aclara técnicamente mediante modelos.

La noción sintáctica intenta capturar otra intuición preteórica: si un razonamiento es bueno, entonces la conclusión debe poder establecerse a partir de las premisas por medio de reglas legítimas. Esa intuición se aclara mediante la noción de prueba.

#### Aclaración importante

Estas dos nociones son distintas porque se definen con recursos diferentes:

- la una con pruebas, secuencias de fórmulas y reglas;
- la otra con modelos, verdad y satisfacción.

Pero ambas apuntan a aclarar una única noción preteórica: la de consecuencia lógica.

### 6. Prueba y preservación de la verdad como nociones teóricas

El docente enfatiza que la teoría lógica no comienza desde cero, sino desde intuiciones previas. Llegamos a la lógica con ideas informales sobre qué es razonar bien.

#### Idea central

Hay al menos dos intuiciones preteóricas fundamentales:

1. un razonamiento válido no lleva de premisas verdaderas a conclusión falsa;
2. un razonamiento válido permite establecer la conclusión a partir de las premisas.

La teoría lógica vuelve rigurosas esas intuiciones por dos caminos:

| Intuición preteórica | Aclaración teórica |
|---|---|
| Preservación de la verdad | Semántica: modelos, satisfacción, consecuencia semántica |
| Posibilidad de probar la conclusión | Sintaxis: derivaciones, reglas, consecuencia sintáctica |

#### Aclaración importante

La lógica no debe entenderse como una mera colección de técnicas aplicables de manera mecánica. También es una teoría sobre cómo se aclaran y evalúan esas intuiciones previas.

### 7. Corrección y completitud

Una vez diferenciadas las dos nociones de consecuencia, aparece el problema de su conexión. El docente sostiene que el gran resultado es que ambas coinciden en la lógica clásica trabajada en el curso.

#### Definición o idea central

- **Corrección:** todo lo derivable sintácticamente es también consecuencia semántica.
- **Completitud:** todo lo que es consecuencia semántica es también derivable sintácticamente.

#### Esquema general

Corrección:

$$
\Gamma \vdash \varphi \Rightarrow \Gamma \vDash \varphi
$$

Completitud:

$$
\Gamma \vDash \varphi \Rightarrow \Gamma \vdash \varphi
$$

#### Alcance filosófico y teórico

Estos teoremas muestran que las nociones técnicas introducidas no son arbitrarias. La prueba y la semántica “van juntas”. Lo que se construye sobre la base de derivaciones coincide con lo que se construye sobre la base de modelos.

#### Aclaración importante

El docente insiste en que esto no es una curiosidad secundaria. Sirve para evaluar la calidad del sistema lógico:

- un sistema incorrecto permitiría derivaciones que no preservan la verdad;
- un sistema incompleto dejaría sin prueba algunas consecuencias que sí preservan la verdad.

Ambos defectos serían graves si el objetivo del sistema es captar adecuadamente la validez deductiva.

### 8. Propiedades estructurales de la consecuencia lógica

El siguiente tramo se dedica a propiedades generales de la relación de consecuencia. El interés no está en fórmulas particulares, sino en rasgos abstractos de la operación de consecuencia.

#### 8.1. Transitividad

La transitividad se formula primero sintácticamente y luego semánticamente.

**Versión sintáctica**

Si $B$ es derivable de $A$, y $C$ es derivable de $B$, entonces $C$ es derivable de $A$.

**Versión semántica**

Si todo modelo que hace verdadera $A$ hace verdadera $B$, y todo modelo que hace verdadera $B$ hace verdadera $C$, entonces todo modelo que hace verdadera $A$ hace verdadera $C$.

**Explicación pedagógica**

En el plano sintáctico, la idea es muy intuitiva: si una prueba lleva de $A$ a $B$ y otra lleva de $B$ a $C$, se pueden concatenar ambas pruebas. Esto también explica por qué en matemática y en lógica se trabaja con lemas: se prueba un resultado intermedio y luego se lo usa para alcanzar la conclusión final.

#### 8.2. Reflexividad

La reflexividad expresa que cualquier fórmula se sigue de sí misma.

**Versión sintáctica**

Una fórmula $A$ es derivable a partir de $A$.

**Versión semántica**

Todo modelo que hace verdadera $A$ hace verdadera $A$.

**Observación didáctica**

El docente vincula esto con la regla de repetición: en una derivación, una premisa puede repetirse.

#### 8.3. Redundancia de premisas repetidas

El docente explica que repetir premisas no cambia la consecuencia.

**Idea central**

Si una conclusión se sigue de un conjunto de premisas, no hace falta multiplicar idénticamente una premisa para volverla más fuerte. Las repeticiones son redundantes.

**Aclaración filosófica**

El docente menciona que hay lógicas no clásicas donde estas propiedades pueden fallar. Esto ayuda a ver que las propiedades estructurales no son triviales ni universales para toda lógica imaginable.

#### 8.4. Monotonía

La monotonía recibe una explicación especialmente importante, porque luego vuelve a aparecer en preguntas sobre el parcial.

**Definición**

Si una fórmula $B$ se deriva de un conjunto de premisas $\Gamma$, entonces también se deriva de cualquier conjunto que contenga a $\Gamma$ y agregue más premisas.

En esquema:

$$
\text{si } \Gamma \vdash B,\ \text{entonces } \Gamma \cup \Delta \vdash B
$$

y análogamente en semántica:

$$
\text{si } \Gamma \vDash B,\ \text{entonces } \Gamma \cup \Delta \vDash B
$$

**Explicación intuitiva**

Agregar premisas no destruye lo que ya estaba garantizado deductivamente. Si algo ya quedó demostrado a partir de ciertas premisas, sumar información adicional no invalida esa derivación.

**Contraste con razonamientos no deductivos**

El docente pone un ejemplo informal: de “este animal tiene alas” puede inferirse razonablemente que vuela; pero si agregamos que es un pingüino, la inferencia se cae. Eso muestra un caso de razonamiento no deductivo o revisable. La consecuencia deductiva clásica, en cambio, es monótona.

#### 8.5. Clausura deductiva e idempotencia

Ante una pregunta específica, el docente responde que estas cuestiones pueden aparecer como definiciones o propiedades a comprender. No desarrolla técnicamente una teoría extensa de clausura deductiva, pero deja claro que hay que entender qué se está diciendo cuando se habla de monotonía, idempotencia o propiedades afines.

#### Aclaración importante

El énfasis está menos en memorizar nombres que en comprender el contenido de las propiedades y su sentido para la consecuencia deductiva.

### 9. Ejercicios de conexión entre sintaxis y semántica

El docente dedica un tramo importante a explicar qué clase de ejercicios pueden pedir que conecten ambos planos.

#### Idea central

Si un ejercicio dice “dado esto semántico, pruebe esto sintáctico”, el puente conceptual es la completitud.

Si un ejercicio dice “dado esto sintáctico, pruebe esto semántico”, el puente conceptual es la corrección.

#### Ejemplo general de procedimiento

- Si ya se sabe que algo vale semánticamente, por completitud se puede pasar a una afirmación de derivabilidad.
- Si ya se sabe que algo vale sintácticamente, por corrección se puede pasar a una afirmación sobre modelos.

El docente combina, en el ejemplo de la clase, un paso por completitud con una introducción de la disyunción. Primero se obtiene una afirmación de derivabilidad a partir de una afirmación semántica; después se aplica una regla del cálculo. La fórmula exacta del pizarrón no se identifica con suficiente seguridad, pero sí la diferencia entre las dos justificaciones. También pueden combinarse los puentes entre sintaxis y semántica con propiedades estructurales.

En el sentido inverso, el docente explica que un contramodelo permite saber que no existe ninguna prueba legítima de la conclusión desde las premisas: si la hubiera, corrección garantizaría la consecuencia semántica, incompatible con ese contramodelo. No se trata de haber buscado una prueba sin encontrarla, sino de justificar por qué no puede haberla.

#### Advertencia metodológica para el parcial

No alcanza con poner unos pocos símbolos y “mostrar el formato”. Hay que explicar los pasos. Si se usa una conexión entre sintaxis y semántica, debe decirse por qué vale: corrección, completitud, o la propiedad estructural pertinente.

> **Dificultad frecuente:** creer que alcanza con escribir el símbolo correcto sin explicar la relación conceptual que autoriza el paso.
Respuesta reconstruida: en teoría importa explicar qué se está usando y por qué ese paso está justificado.

### 10. Explicar conceptos, no solo ejecutar técnicas

Este es uno de los núcleos más insistentes de la clase, y aparece explícitamente en relación con el parcial.

#### Idea central

La definición importa más que el mero procedimiento gráfico. En particular, cuando se analiza validez con tablas, la tabla no sustituye la definición de validez.

#### Reconstrucción de la explicación

Si se quiere explicar por qué un razonamiento proposicional es válido, no basta con exhibir una tabla de verdad. La formulación correcta debe incluir la definición:

- un razonamiento es válido si toda evaluación que hace verdaderas las premisas hace verdadera también la conclusión.

La tabla es un recurso para mostrar que, en ese caso particular, esa condición se cumple. Pero la tabla no es la definición; solo la ilustra.

#### Advertencia explícita

Este punto puede ser objeto de examen. El error típico consiste en responder “es válido porque la tabla da bien” o “porque preserva la verdad” sin desarrollar qué significa eso en términos técnicos.

#### Aclaración importante

La preservación de la verdad es una intuición inicial, no una explicación completa. La explicación lógica exige modelos, evaluaciones y formulación rigurosa de la condición de validez.

### 11. Leyes lógicas, satisfacibilidad, consistencia y derivabilidad sin premisas

En la parte final del desarrollo aparecen preguntas sobre satisfacibilidad, consistencia y leyes lógicas. El docente distingue los planos semántico y sintáctico.

#### 11.1. Satisfacibilidad y consistencia semántica

Una fórmula es satisfacible si hay al menos un modelo en el que resulta verdadera. En ese sentido, la satisfacibilidad funciona como contraparte semántica de una forma de consistencia.

En cambio:

- una fórmula falsa en todos los modelos es contradictoria;
- una fórmula verdadera en todos los modelos es una ley lógica.

#### 11.2. Contraparte sintáctica

Una ley lógica, vista sintácticamente, es una fórmula que puede probarse sin premisas. Es decir, una fórmula cuya derivación depende solo de supuestos auxiliares luego cancelados, y no de premisas no descargadas.

#### Aclaración importante

El docente ofrece un ejemplo de ley lógica en el pizarrón, pero la grabación no permite reconstruir con seguridad la fórmula exacta ni su derivación completa. El punto conceptual sí queda claro: lo que vale en todos los modelos puede probarse sin premisas, y esa es precisamente la conexión entre noción semántica y noción sintáctica para el caso de las leyes lógicas.

### 12. Cuantificadores: qué conviene entender teóricamente

Hacia el final de la clase aparece una pregunta sobre si en el parcial teórico podrían pedir ejercicios con reglas como introducción o eliminación de cuantificadores. El docente responde con cautela.

#### Idea central

No asegura exactamente qué tipo de ejercicio habrá, pero indica que en el parcial teórico no espera una derivación técnica del estilo de prácticos. Lo que normalmente se espera es comprender el significado sintáctico y semántico de los cuantificadores.

#### Qué se debe entender

- qué expresa el cuantificador universal;
- qué expresa el cuantificador existencial;
- cómo se relacionan esos cuantificadores con las técnicas vistas;
- qué condiciones rigen algunas de sus reglas inferenciales básicas.

#### Advertencia

El docente no garantiza la ausencia absoluta de cualquier ejercicio, pero sí orienta a que el foco teórico está en el significado y el uso conceptual, no en reproducir largas derivaciones técnicas con cuantificadores.

### 13. Semántica sustitucional y límites de su alcance

El docente señala este tramo como importante para comprender la semántica de los cuantificadores y para preparar el parcial de teóricos.

#### Definición o idea central

La semántica sustitucional trabajada en clase supone que todo objeto del dominio tiene al menos un nombre. Bajo esa suposición, para evaluar cuantificadores se puede sustituir la variable por nombres de objetos del dominio.

#### Reconstrucción detallada

En la semántica sustitucional:

- los objetos del dominio deben ser nombrables;
- al menos debe haber un nombre para cada objeto;
- puede haber más de un nombre para el mismo objeto, pero no puede haber objetos completamente innombrables si se quiere que la técnica funcione como procedimiento general.

#### Límite señalado por el docente

Esa condición no siempre puede cumplirse. Puede haber dominios con más objetos que nombres disponibles. En ese caso:

- no todo objeto del dominio puede recibir un nombre;
- sustituir por todos los nombres disponibles ya no garantiza recorrer todo el dominio;
- por lo tanto, la técnica sustitucional deja de ser adecuada como semántica general.

#### Consecuencia teórica

El docente concreta el problema mediante el tamaño de los conjuntos: en el lenguaje considerado puede haber, como máximo, tantos nombres como números naturales, mientras que existen dominios con más elementos. Enumerar o poner subíndices a los nombres no alcanza para nombrar todos los elementos de esos dominios. El problema no consiste en que un objeto tenga dos nombres; consiste en que algunos objetos no tengan ninguno.

Por eso se introduce la semántica por asignación en lógica de predicados. La función de asignación permite tratar a las variables como nombres temporarios, sin requerir que cada objeto del dominio tenga un nombre propio del lenguaje.

#### Corrección de referencia técnica

La explicación corresponde a lógica de predicados. La grabación automática tiene una pasada errónea al decir “lógica proposicional”, pero el contexto hace claro que se trata de la semántica oficial de la lógica de predicados.

### 14. Semántica por asignación: qué sí y qué no se espera en el examen

A las 1:04:31 aproximadamente, el docente formula una orientación muy precisa que conviene conservar.

#### Indicación explícita

No esperan ejercicios semánticos de semántica por asignación. Los ejercicios semánticos que podrían pedir serían de sustitución.

#### Pero sí hay que comprender

Aunque no se esperen ejercicios técnicos con asignaciones, sí hay que entender por qué se las necesita:

- porque la semántica sustitucional no alcanza como tratamiento general;
- porque no siempre todos los objetos del dominio tienen nombre;
- porque la semántica por asignación evita ese problema.

#### Aclaración importante

El docente sugiere que en los teóricos pueden preguntar precisamente eso: explicar por qué la semántica por sustitución no alcanza, o por qué la semántica oficial de la lógica de predicados es la de asignación.

### 15. Orientaciones generales sobre el parcial

El cierre de la clase está dominado por orientaciones para el examen, con varias cautelas.

#### Idea central

El parcial teórico no busca repetir el parcial práctico. No se trata de exigir largas técnicas mecánicas, sino comprensión conceptual de cómo las herramientas formales aclaran nociones lógicas.

#### Qué sí parece esperable

- analizar un razonamiento sencillo en castellano;
- formalizarlo;
- determinar si es válido o no;
- explicarlo por medio de la definición pertinente;
- conectar un dato sintáctico con uno semántico mediante corrección o completitud;
- explicar propiedades estructurales de la consecuencia;
- comprender el significado de cuantificadores y el límite de la semántica sustitucional.

#### Qué no conviene suponer

El docente repite que no sabe exactamente qué ejercicio habrá. No conviene transformar sus orientaciones en una lista cerrada de contenidos garantizados. La orientación es prudente: indica tendencias, no una promesa exacta.

#### Advertencia final sobre el nivel de formalización

La complejidad matemática debería ser acotada: el formalismo aparece al servicio de una explicación conceptual. Importa menos ejecutar mucho cálculo que saber qué está mostrando ese cálculo.

## Distinciones fundamentales

| Distinción | Primer término | Segundo término | Clave de la clase |
|---|---|---|---|
| Verdad / validez | Propiedad de fórmulas en modelos o evaluaciones | Propiedad de razonamientos | No confundir verdad de una fórmula con validez de una inferencia |
| Sintaxis / semántica | Derivaciones, reglas, pruebas | Modelos, satisfacción, preservación de la verdad | Son distintas pero coinciden en lógica clásica por corrección y completitud |
| Lenguaje natural / lenguaje formal | Castellano ordinario | Lenguaje lógico de primer orden | La lógica formaliza razonamientos formulados primero en lenguaje natural |
| Lenguaje objeto / metalenguaje | El sistema lógico mismo | El lenguaje con el que hablamos sobre ese sistema | Decir “esta lógica es completa” pertenece al metalenguaje |
| Condicional / consecuencia | Conectiva dentro de fórmulas | Relación metateórica entre fórmulas o conjuntos de fórmulas | La transitividad del condicional no es la transitividad de la consecuencia |
| Explicación intuitiva / definición formal | “Preserva la verdad” | Condición sobre todos los modelos o evaluaciones | La intuición no reemplaza la definición técnica |
| Semántica por sustitución / semántica por asignación | Requiere nombres para todos los objetos del dominio | Usa asignaciones a variables | La segunda evita el problema de los objetos innombrables |
| Razonamiento deductivo / no deductivo | Monótono, garantía necesaria de la conclusión | Revisable frente a nueva información | El ejemplo del animal con alas ilustra el contraste |

## Ejemplos centrales de la clase

### 1. Derivación con cuantificadores al inicio de la clase

1. **Enunciado:** una derivación en lógica de predicados ya iniciada en el pizarrón, cerrada mediante eliminación universal, dos eliminaciones del condicional, descarga de supuesto e introducción universal.
2. **Qué concepto ilustra:** la articulación entre reglas cuantificacionales y reglas proposicionales, y las condiciones para introducir un cuantificador universal.
3. **Análisis del docente:** primero se eliminan cuantificadores universales para obtener instancias sin cuantificadores; luego se trabaja proposicionalmente; finalmente se introduce el cuantificador universal verificando que la constante usada no quede ligada a supuestos abiertos indebidos.
4. **Error frecuente:** aplicar introducción universal sin controlar las restricciones sobre constantes y supuestos descargados.

### 2. Transitividad del condicional versus transitividad de la consecuencia

1. **Enunciado:** distinguir entre un esquema con condicionales encadenados y la propiedad metateórica según la cual, si $B$ se deriva de $A$ y $C$ de $B$, entonces $C$ se deriva de $A$.
2. **Qué concepto ilustra:** diferencia entre propiedades de fórmulas y propiedades de la relación de consecuencia.
3. **Análisis del docente:** aunque ambos casos admiten formulación condicional, hablan de niveles diferentes. Uno pertenece al lenguaje objeto; el otro, al metalenguaje.
4. **Error frecuente:** creer que porque dos cosas se expresan “condicionalmente” son la misma propiedad.

### 3. Validez y tablas de verdad

1. **Enunciado:** determinar si un razonamiento proposicional es válido usando tabla de verdad.
2. **Qué concepto ilustra:** la relación entre procedimiento técnico y definición.
3. **Análisis del docente:** la tabla sirve para mostrar qué pasa con todas las evaluaciones posibles. Pero la explicación correcta de la validez debe citar la definición: no hay evaluación que haga verdaderas las premisas y falsa la conclusión.
4. **Error frecuente:** responder solo “es válido porque la tabla lo muestra” sin reconstruir la definición de validez.

### 4. Monotonía y razonamientos no deductivos

1. **Enunciado:** del dato “este animal tiene alas” inferir que vuela; luego agregar que es un pingüino.
2. **Qué concepto ilustra:** contraste entre inferencia revisable y consecuencia deductiva monótona.
3. **Análisis del docente:** en razonamientos no deductivos, agregar información puede bloquear una conclusión antes aceptable. En cambio, en lógica deductiva clásica, si una conclusión ya se sigue de ciertas premisas, agregar nuevas premisas no la invalida.
4. **Error frecuente:** trasladar rasgos de inferencias cotidianas revisables al concepto técnico de consecuencia deductiva.

### 5. Semántica sustitucional y objetos sin nombre

1. **Enunciado:** una semántica que evalúa cuantificadores por sustitución de nombres no alcanza si hay objetos del dominio sin nombre.
2. **Qué concepto ilustra:** límite estructural de la semántica sustitucional y necesidad de la semántica por asignación.
3. **Análisis del docente:** si el dominio tiene más objetos que nombres disponibles, la sustitución por nombres no recorre todos los elementos del dominio. Por eso hace falta una función de asignación para tratar variables como nombres temporarios.
4. **Error frecuente:** pensar que la semántica sustitucional es la semántica general de la lógica de predicados.

## Aspectos técnicos

### Notación metateórica básica

- $\Gamma \vdash \varphi$: consecuencia sintáctica, derivabilidad.
- $\Gamma \vDash \varphi$: consecuencia semántica.
- Corrección: de $\vdash$ a $\vDash$.
- Completitud: de $\vDash$ a $\vdash$.

### Formulaciones generales trabajadas

#### Consecuencia sintáctica

$$
\Gamma \vdash \varphi
$$

Se lee: $\varphi$ es derivable a partir de $\Gamma$.

#### Consecuencia semántica

$$
\Gamma \vDash \varphi
$$

Se lee: todo modelo de $\Gamma$ es modelo de $\varphi$.

#### Corrección

$$
\Gamma \vdash \varphi \Rightarrow \Gamma \vDash \varphi
$$

#### Completitud

$$
\Gamma \vDash \varphi \Rightarrow \Gamma \vdash \varphi
$$

### Propiedades estructurales mencionadas

#### Transitividad

Sintácticamente:

$$
\text{si } A \vdash B \text{ y } B \vdash C,\ \text{entonces } A \vdash C
$$

Semánticamente:

$$
\text{si } A \vDash B \text{ y } B \vDash C,\ \text{entonces } A \vDash C
$$

#### Reflexividad

$$
A \vdash A
\qquad
A \vDash A
$$

#### Monotonía

$$
\text{si } \Gamma \vdash B,\ \text{entonces } \Gamma \cup \Delta \vdash B
$$

y análogamente:

$$
\text{si } \Gamma \vDash B,\ \text{entonces } \Gamma \cup \Delta \vDash B
$$

#### Premisas repetidas

La repetición de una misma premisa no altera la relación de consecuencia en la lógica trabajada en clase. El docente la presenta como una redundancia estructural.

### Cuantificadores y reglas

La clase presupone reglas como:

- eliminación universal;
- introducción universal;
- condiciones de descarga de supuestos;
- articulación entre reglas cuantificacionales y proposicionales.

No se reconstruye una derivación detallada del pizarrón cuando la grabación no permite fijar con seguridad las fórmulas concretas.

### Leyes lógicas y prueba sin premisas

Una ley lógica puede caracterizarse de dos maneras conectadas:

- semánticamente: verdadera en todos los modelos;
- sintácticamente: demostrable sin premisas no descargadas.

### Semántica sustitucional y semántica por asignación

#### Semántica sustitucional

- Evalúa cuantificadores mediante sustitución por nombres.
- Presupone que todo objeto del dominio posee al menos un nombre.

#### Semántica por asignación

- Usa funciones de asignación sobre variables.
- Permite referir a objetos aunque no tengan nombre propio en el lenguaje.
- Es la semántica general de la lógica de predicados.

## Alcance filosófico

La clase insiste en que la lógica no es meramente una técnica de cálculo. Su tarea teórica consiste en aclarar nociones preteóricas que ya usamos al argumentar: qué significa razonar bien, qué significa que una inferencia preserve la verdad, qué significa poder probar una conclusión.

La distinción entre sintaxis y semántica no fragmenta la idea de consecuencia lógica, sino que la enriquece. La sintaxis muestra cómo se construyen pruebas; la semántica muestra qué relación hay entre premisas y conclusión en términos de verdad en modelos. Corrección y completitud indican que ambas perspectivas coinciden en la lógica clásica estudiada, y por eso el sistema tiene robustez teórica.

También aparece una advertencia filosófica importante respecto de la formalización. El hecho de que una noción tenga una intuición inicial —por ejemplo, “validez es preservación de la verdad”— no significa que ya esté explicada. La teoría lógica comienza precisamente cuando esa intuición se vuelve técnicamente precisa.

Por último, la discusión sobre semántica sustitucional y por asignación muestra un límite interno de ciertas reconstrucciones simples: no toda técnica intuitiva alcanza como semántica general. La lógica debe poder justificar por qué adopta un aparato técnico más abstracto cuando el caso lo exige.

## Relación con la bibliografía

| Tema de la clase | Texto o sección mencionada |
|---|---|
| Corrección y completitud | No identificado |
| Semántica de modelos | No identificado |
| Propiedades estructurales de la consecuencia | No identificado |
| Semántica por asignación y por sustitución | No identificado |

## Qué conviene saber después de esta clase

- [ ] Explicar con precisión la diferencia entre consecuencia sintáctica y consecuencia semántica.
- [ ] Definir validez semántica en términos de modelos o evaluaciones.
- [ ] Explicar qué es una prueba o derivación desde el punto de vista sintáctico.
- [ ] Enunciar qué dicen corrección y completitud y para qué sirven.
- [ ] Distinguir transitividad del condicional y transitividad de la consecuencia.
- [ ] Explicar la monotonía de la consecuencia deductiva y contrastarla con inferencias no deductivas.
- [ ] Comprender por qué una tabla de verdad no sustituye la definición de validez.
- [ ] Explicar qué significa que una ley lógica pueda probarse sin premisas.
- [ ] Entender el sentido semántico y sintáctico de los cuantificadores universal y existencial.
- [ ] Explicar por qué la semántica por sustitución no basta como semántica general de la lógica de predicados.

## Errores frecuentes

- Confundir la verdad de una fórmula con la validez de un razonamiento.
- Decir que un razonamiento “es válido porque preserva la verdad” sin explicar técnicamente qué significa eso.
- Creer que la tabla de verdad define la validez, en vez de mostrar un caso de la definición.
- Confundir una propiedad del condicional material con una propiedad de la relación de consecuencia.
- Pensar que lenguaje natural / lenguaje formal y lenguaje objeto / metalenguaje son exactamente la misma distinción.
- Suponer que la semántica por sustitución es la semántica oficial y general de la lógica de predicados.
- Reducir el estudio para el parcial a hacer ejercicios mecánicos sin poder explicar conceptos.

## Preguntas de autoevaluación

1. ¿Qué diferencia hay entre $\Gamma \vdash \varphi$ y $\Gamma \vDash \varphi$?
2. ¿Cómo se formula técnicamente la idea de preservación de la verdad?
3. ¿Qué problema resuelven los teoremas de corrección y completitud?
4. ¿Por qué no es lo mismo la transitividad del condicional que la transitividad de la consecuencia lógica?
5. ¿Qué quiere decir que la consecuencia deductiva es monótona?
6. ¿Por qué la repetición de premisas no cambia nada en la lógica trabajada en clase?
7. ¿Qué significa que una fórmula sea una ley lógica desde el punto de vista semántico? ¿Y desde el sintáctico?
8. ¿Por qué la semántica por sustitución presupone que todos los objetos del dominio tienen nombre?
9. ¿Qué aporta la semántica por asignación que la sustitucional no puede garantizar?
10. Si un ejercicio pide pasar de una afirmación semántica a una sintáctica, ¿qué teorema conviene usar y por qué?

## Síntesis final

La clase articula un tramo práctico de derivación en lógica de predicados con una reflexión teórica amplia sobre la consecuencia lógica. El inicio retoma una prueba ya comenzada en el pizarrón y permite revisar el uso combinado de reglas cuantificacionales y proposicionales, especialmente eliminación universal, eliminación del condicional, descarga de supuestos e introducción universal bajo sus restricciones. A partir de ese ejemplo, el docente desplaza la atención desde la técnica puntual hacia el marco general: las derivaciones son herramientas para analizar validez, no un fin aislado.

El núcleo de la exposición consiste en distinguir dos nociones de consecuencia lógica. La consecuencia sintáctica se define en términos de derivabilidad mediante reglas de inferencia; la consecuencia semántica, en términos de modelos y preservación de la verdad. Ambas aclaran de forma rigurosa intuiciones preteóricas que ya poseemos antes de hacer lógica: que un buen razonamiento no lleva de premisas verdaderas a conclusión falsa, y que una buena conclusión debe poder probarse a partir de sus premisas. La teoría lógica vuelve precisas esas intuiciones.

La conexión entre ambas perspectivas se establece por medio de los teoremas de corrección y completitud. Gracias a ellos, en lógica clásica lo derivable coincide con lo semánticamente válido. Sobre esa base, el docente introduce propiedades estructurales de la consecuencia, como transitividad, reflexividad, monotonía y redundancia de premisas repetidas, remarcando además que no deben confundirse con propiedades internas de conectivas particulares.

Un punto central de las orientaciones para el parcial es que no alcanza con aplicar técnicas: hay que explicar conceptos. Una tabla de verdad, por ejemplo, no sustituye la definición de validez, sino que solo muestra un caso de ella. Del mismo modo, en ejercicios que conecten sintaxis y semántica hay que decir expresamente si se apela a corrección o a completitud. Finalmente, la clase revisa el sentido de los cuantificadores y subraya el límite de la semántica sustitucional: como presupone que todos los objetos del dominio tienen nombre, no sirve como semántica general de la lógica de predicados. Por eso se requiere la semántica por asignación, aunque el docente aclara que no esperan ejercicios técnicos con asignaciones, sino comprensión conceptual de por qué se las necesita.

## Glosario

| Término | Definición breve |
|---|---|
| Consecuencia sintáctica | Relación de derivabilidad entre premisas y conclusión mediante reglas de inferencia |
| Consecuencia semántica | Relación por la cual todo modelo de las premisas es también modelo de la conclusión |
| Derivación | Secuencia de fórmulas cuyos pasos están justificados por reglas |
| Modelo | Estructura en la que las fórmulas pueden resultar verdaderas o falsas |
| Preservación de la verdad | Idea de que un razonamiento válido no lleva de premisas verdaderas a conclusión falsa |
| Corrección | Teorema según el cual todo lo derivable es semánticamente válido |
| Completitud | Teorema según el cual toda consecuencia semántica es derivable |
| Transitividad | Si se llega de un punto a un segundo y de ese segundo a un tercero, se llega del primero al tercero |
| Reflexividad | Toda fórmula se sigue de sí misma |
| Monotonía | Agregar premisas no destruye consecuencias ya obtenidas |
| Ley lógica | Fórmula verdadera en todos los modelos; sintácticamente, demostrable sin premisas |
| Satisfacibilidad | Propiedad de una fórmula verdadera en al menos un modelo |
| Semántica sustitucional | Evaluación de cuantificadores por sustitución de variables con nombres |
| Semántica por asignación | Evaluación que usa funciones que asignan objetos del dominio a variables |
| Metalenguaje | Lenguaje en el que hablamos acerca del sistema lógico |
| Lenguaje objeto | El lenguaje formal cuyas fórmulas son objeto de análisis |
