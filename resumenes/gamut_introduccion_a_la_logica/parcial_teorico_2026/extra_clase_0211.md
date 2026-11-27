# Extra del segundo parcial: claves del teórico-práctico del 2/11

Parcial de teóricos: **miércoles 4 de noviembre de 2026**. Este recurso complementa la [guía integral](guia.md) con el repaso de Javier Castro Albano del lunes 2/11: [apunte completo](../../../cursada/teorico-practico/2026-11-02/teorico-practico_repaso_segundo_parcial.md) · [audio unido](../../../cursada/teorico-practico/2026-11-02/teorico-practico_repaso_segundo_parcial.m4a). No debe confundirse con el segundo parcial de prácticos del 9/11. [Cuadernillo imprimible](../../../output/pdf/cuadernillo_segundo_parcial_teorico_2026.pdf).

Los ejemplos desarrollados aquí son **elaboraciones didácticas**, salvo indicación expresa. Conservan las distinciones y los tipos de tarea explicados en clase; no son preguntas anunciadas del examen ni transcripciones de fórmulas del pizarrón. Los minutos remiten al audio unido. El uso de apuntes en el parcial fue confirmado por el estudiante el 2/11; no se atribuye esa confirmación a una frase que no pueda localizarse en la grabación.

## B1. Qué cambia en la preparación después de esta clase

La orientación central es que el parcial de teóricos busca comprender **qué hacen nuestras herramientas y qué nociones aclaran**. Las tablas, las reglas de deducción y los modelos sirven para explicar rigurosamente la validez, la prueba y la preservación de verdad. Una ejecución mecánica puede ser parte de una respuesta, pero no reemplaza la explicación del concepto aplicado.

| Énfasis de la clase | Qué preparar | Cómo se refleja en este extra |
| --- | --- | --- |
| No quedarse en «preservar la verdad» como eslogan | Desplegar la definición con todas las interpretaciones y la ausencia de contramodelos | B2 y B7 |
| Dos explicaciones de consecuencia | Diferenciar derivación mediante reglas de verdad en modelos | B2 y B5 |
| Conectar sintaxis y semántica | Elegir corrección o completitud según la dirección | B5, con ejemplos resueltos |
| Propiedades generales de consecuencia | Entender transitividad, reflexividad, monotonía y contracción, no sólo sus nombres | B4 y B6 |
| Pregunta sobre clausura deductiva | Comprender la definición y propiedades; el docente admite que podrían aparecer | B6 |
| Semántica sustitucional y por asignaciones | Explicar el problema de los objetos sin nombre y cómo lo resuelven las asignaciones | B9 |
| Diferencia entre teóricos y prácticos | Usar procedimientos para justificar nociones y resultados; no preparar sólo ejercicios mecánicos | B7 y B10 |

**Prioridad nueva muy alta:** poder explicar por qué la semántica sustitucional no alcanza como semántica general de LPO. El docente presenta esa pregunta como importante y distingue su comprensión del entrenamiento en cálculos con asignaciones. Mantener los ejercicios de asignaciones de la guía sirve como apoyo para entender; no hace falta convertirlos en el centro exclusivo del repaso.

**Indicación explícita del tramo 1:04:31–1:05:23:** el docente afirma que no les pedirán ejercicios de semántica por asignaciones; si les piden ejercicios semánticos, serán de sustitución. Lo que sí deben comprender y poder explicar es por qué la semántica general de predicados usa asignaciones y no queda limitada a sustitución. Esta orientación actualiza la prioridad de los ejercicios de modelos/asignaciones de la guía anterior, cuyo contenido se conserva completo.

**Precisión sobre el alcance:** la clase orienta hacia una complejidad matemática acotada y una exigencia conceptual clara. Algunas respuestas sobre el formato de ejercicios son tentativas. No se convierten en una garantía de exclusión de toda derivación, formalización o tabla. Sí se conserva la distinción insistente: en teóricos importa explicar y justificar lo que esas herramientas permiten establecer.

## B2. De las intuiciones previas a las definiciones lógicas

Antes de aprender lógica ya distinguimos, de manera todavía imprecisa, entre razonar bien y mal. Dos intuiciones organizan la clase: un buen razonamiento **no lleva de verdad a falsedad**, y su conclusión **puede probarse a partir de las premisas**. La teoría construye dos nociones precisas para aclararlas.

### Preservación de verdad: explicación semántica

La definición de consecuencia semántica dice que $\Gamma\models A$ cuando **toda** interpretación que hace verdaderas **todas** las fórmulas de $\Gamma$ hace verdadera $A$. Equivalentemente, no existe una interpretación con todas las premisas verdaderas y la conclusión falsa. En LP hablamos de valuaciones; en LPO, de estructuras y, cuando corresponda, asignaciones.

Es una condición sobre todos los casos admisibles, no sobre lo que ocurre de hecho. Tampoco afirma que las premisas sean verdaderas: afirma qué pasaría **si** lo fueran. La misma interpretación debe usarse para evaluar todas las premisas y la conclusión.

**Respuesta desarrollada posible:** «El razonamiento es válido cuando no admite un contramodelo: ninguna interpretación del lenguaje hace verdaderas conjuntamente sus premisas y falsa su conclusión. Así se precisa la idea intuitiva de preservar verdad. Una tabla completa permite revisar las valuaciones relevantes en LP, pero el criterio que aplicamos es esa definición».

### Prueba: explicación sintáctica

$\Gamma\vdash A$ afirma la existencia de una derivación finita de $A$ cuyos supuestos abiertos pertenecen a $\Gamma$. Las reglas determinan qué pasos son legítimos. Los supuestos temporales pueden introducirse, pero tienen que descargarse según las reglas si no han de quedar como premisas de la conclusión.

La justificación inmediata de una línea sintáctica es una regla y las líneas o subderivaciones a las que se aplica. En cambio, una justificación semántica habla de valores de verdad, modelos y condiciones de satisfacción. Son nociones distintas aunque coincidan en el cálculo clásico correcto y completo.

### Por qué no alcanza una frase intuitiva

El docente advierte que responder solamente «válido significa que preserva la verdad» deja pendiente la aclaración buscada por el curso. Hay que mostrar qué significa garantizar esa preservación. No alcanza con decir «la conclusión es verdadera», porque podría serlo en un argumento inválido; tampoco con señalar una fila favorable de una tabla, porque la validez exige excluir todas las filas desfavorables.

| Respuesta incompleta | Qué falta |
| --- | --- |
| «Preserva la verdad» | Precisar todas las interpretaciones y el caso excluido |
| «La tabla da verdadero» | Indicar qué columna o filas se consideran y por qué aplican a validez |
| «Pude llegar a la conclusión» | Identificar reglas legítimas y supuestos de los que depende |
| «Las dos cosas son lo mismo» | Distinguir definiciones y explicar su conexión por metateoremas |

## B3. Lenguaje natural, lenguaje objeto y metalenguaje

**Lenguaje natural / formal** y **lenguaje objeto / metalenguaje** no son la misma clasificación. La primera diferencia modos de expresión. La segunda distingue el lenguaje estudiado del lenguaje con el que hablamos acerca de él.

Podemos formalizar una oración castellana en LPO y luego estudiar esa fórmula mediante castellano acompañado de símbolos técnicos. Ese castellano cumple la función de metalenguaje. No necesitamos inventar necesariamente un tercer cálculo formal para hablar rigurosamente del primero.

| Expresión | Nivel y función |
| --- | --- |
| «Todos los estudiantes leen» | Oración del lenguaje natural que puede formalizarse |
| $\forall x(Ex\to Lx)$ | Fórmula del lenguaje objeto de LPO |
| «La fórmula anterior es satisfacible» | Afirmación metalingüística sobre una fórmula |
| $\Gamma\vdash A$ | Afirmación metalingüística sobre existencia de derivación |
| «La relación de consecuencia es transitiva» | Propiedad metateórica de una relación |
| «La lógica clásica es correcta y completa» | Metateoremas que relacionan cálculo y semántica |

**Trampa frecuente:** creer que escribir letras griegas convierte automáticamente una expresión en fórmula de LPO. $\Gamma$ representa un conjunto de fórmulas; $\vdash$ y $\models$ expresan relaciones del metalenguaje. No se comportan como una letra proposicional o una conectiva dentro del lenguaje objeto.

La clase señala que también sería posible formalizar el metalenguaje. Pero esa posibilidad no borra la distinción de niveles ni es una tarea necesaria para las explicaciones del curso.

## B4. Transitividad del condicional y transitividad de consecuencia

Una pregunta de clase permite distinguir dos afirmaciones relacionadas. El esquema con condicionales $A\to B,B\to C\models A\to C$ expresa una inferencia válida acerca de esas fórmulas. La transitividad de consecuencia es una propiedad de la relación: si $A\models B$ y $B\models C$, entonces $A\models C$. Sus antecedentes son afirmaciones de consecuencia, no premisas que contengan únicamente la conectiva $\to$.

### Ejemplo didáctico con condicionales

De $p\to q$ y $q\to r$, suponemos temporalmente $p$. Obtenemos $q$ por eliminación del condicional, después $r$ por la misma regla, y descargamos $p$ para concluir $p\to r$. Es una derivación particular que utiliza reglas sobre una conectiva.

### Prueba de la propiedad semántica general

Supongamos $A\models B$ y $B\models C$. Sea $M$ una interpretación arbitraria que satisface $A$. Por la primera hipótesis satisface $B$. Por la segunda satisface $C$. Toda interpretación de $A$ satisface $C$; por tanto, $A\models C$. La letra $M$ representa aquí una interpretación adecuada al lenguaje, con asignación si hay variables libres.

### Prueba de la propiedad sintáctica general

Si existe una derivación de $B$ desde $A$ y otra de $C$ desde $B$, podemos componerlas: la primera proporciona el resultado intermedio requerido por la segunda. Obtenemos una derivación de $C$ desde $A$, respetando dependencias y condiciones de las reglas. En LPO, se renombran parámetros si hace falta para conservar su carácter nuevo o arbitrario.

La clase relaciona esta composición con el uso de **lemas**: probar un resultado intermedio y usarlo después para alcanzar otro. Un lema es un resultado auxiliar probado, no una premisa agregada sin justificación.

**Cómo contestar la distinción:** «En un caso aparecen condicionales como fórmulas; en el otro afirmamos una propiedad de la relación de consecuencia entre fórmulas o conjuntos. Los resultados pueden conectarse, pero sus enunciados y niveles no son idénticos».

## B5. Pasar entre sintaxis y semántica: ejercicios resueltos

La clase presenta como tipo relevante de ejercicio el uso de corrección y completitud para conectar hipótesis de un plano con conclusiones del otro. La estrategia es mirar **desde dónde partís y adónde querés llegar**. Los siguientes ejemplos reconstruyen ese tipo de tarea; no se atribuyen como fórmulas literales del pizarrón.

| Dirección | Metateorema | Lectura |
| --- | --- | --- |
| $\Gamma\vdash A\Rightarrow\Gamma\models A$ | Corrección | Una prueba legítima garantiza consecuencia semántica |
| $\Gamma\models A\Rightarrow\Gamma\vdash A$ | Completitud | Toda consecuencia semántica tiene prueba |

### Ejemplo 1: de una consecuencia semántica a una disyunción derivable

**Consigna propia:** si $\Gamma\models A$, mostrar que $\Gamma\vdash A\lor B$.

1. Por completitud, de $\Gamma\models A$ obtenemos $\Gamma\vdash A$.
2. A la derivación existente agregamos una aplicación de introducción de la disyunción.
3. Obtenemos $\Gamma\vdash A\lor B$.

No se necesita que $B$ sea verdadera ni que se derive de $\Gamma$. La regla permite introducirla como disyunto porque basta la verdad del otro miembro para la disyunción. Completitud autoriza el cambio de plano; la regla autoriza el paso siguiente. Son justificaciones distintas.

### Ejemplo 2: de una conjunción derivable a una consecuencia semántica

**Consigna propia:** si $\Gamma\vdash A\land B$, mostrar que $\Gamma\models A$.

Por eliminación de la conjunción, la derivación de $A\land B$ puede prolongarse hasta $A$, de modo que $\Gamma\vdash A$. Por corrección, $\Gamma\models A$. También puede usarse corrección primero y luego la cláusula semántica de la conjunción. En cualquiera de las dos rutas hay que nombrar correctamente el puente.

### Ejemplo 3: un contramodelo demuestra que no hay prueba

**Consigna propia:** mostrar que $p\to q,q\nvdash p$ en el cálculo clásico.

La valuación $v(p)=0,v(q)=1$ hace verdaderas las premisas $p\to q$ y $q$, y falsa la conclusión $p$. Por tanto, $p\to q,q\not\models p$. Si existiera una derivación, corrección obligaría a la consecuencia semántica, contra el contramodelo. Luego no hay derivación. Se usó la **contrapositiva de corrección**, no completitud.

### Ejemplo 4: combinar un puente con monotonía y corte

**Consigna propia:** supongamos $\Gamma\models A$ y $\Gamma,A\vdash B$. Mostrar que $\Gamma,\Delta\models B$.

Por completitud, $\Gamma\vdash A$. Por corte con la segunda hipótesis, $\Gamma\vdash B$. Por monotonía, $\Gamma,\Delta\vdash B$. Finalmente, por corrección, $\Gamma,\Delta\models B$. Esta respuesta hace visible qué se usa en cada paso; no hace falta construir una derivación concreta de fórmulas desconocidas.

### Qué pasa si falta una de las dos propiedades

Un cálculo incorrecto podría acreditar una inferencia con contramodelo. Un cálculo incompleto podría dejar sin prueba una inferencia semánticamente válida. Por eso la coincidencia de las dos nociones es un resultado significativo: proporciona una evaluación de las herramientas introducidas. No se obtiene por definir ambas de la misma manera.

## B6. Propiedades estructurales y clausura deductiva

Las propiedades estructurales se aplican a la relación de consecuencia independientemente de la forma particular de las fórmulas. Por eso se enuncian con metavariables y conjuntos de premisas.

### Reflexividad, contracción y monotonía

**Reflexividad:** $A\vdash A$ y $A\models A$. Sintácticamente se usa la premisa o su reiteración; semánticamente, todo modelo que satisface $A$ satisface $A$.

**Contracción:** repetir una premisa no aumenta su fuerza en lógica clásica. Si tratamos las premisas como listas, de $\Gamma,A,A\vdash B$ pasamos a $\Gamma,A\vdash B$. Si las tratamos como conjuntos, la repetición ya desaparece por la definición de conjunto. No autoriza a borrar premisas distintas que resulten necesarias.

**Monotonía:** si $\Gamma\vdash B$, entonces $\Gamma,\Delta\vdash B$. La prueba ya disponible sigue siendo una prueba: no estamos obligados a usar todas las premisas agregadas. Semánticamente, los modelos de $\Gamma\cup\Delta$ son también modelos de $\Gamma$; si todos estos últimos satisfacen $B$, los primeros también.

**Advertencia clave:** agregar premisas puede destruir satisfacibilidad o consistencia. No destruye las consecuencias clásicas previas. De $p$ se deriva $p$; al agregar $\neg p$ se sigue derivando $p$, aunque el conjunto ampliado sea inconsistente.

### El ejemplo del animal con alas

El docente contrapone la monotonía deductiva a inferencias revisables cuando aparece información nueva: atribuir vuelo a un animal con alas y después enterarse de que es un pingüino. El ejemplo ilustra un razonamiento presuntivo, no una deducción clásica desde una premisa universal verdadera.

**Aclaración didáctica:** si escribiéramos literalmente «todos los animales con alas vuelan» como premisa universal, agregar «este animal es un pingüino» no eliminaría la consecuencia clásica. Lo que revisamos en el razonamiento ordinario es la generalización o la expectativa por defecto. Esta aclaración evita usar el ejemplo contra el propio teorema de monotonía.

### Clausura: consecuencias disponibles, no conocimientos del estudiante

Definamos $Cn(\Gamma)=\{A:\Gamma\vdash A\}$. Entonces $Cn(\Gamma)$ reúne todo lo derivable desde $\Gamma$, incluso lo que todavía no encontramos. Un conjunto es deductivamente cerrado cuando contiene todas sus consecuencias: $Cn(\Gamma)=\Gamma$.

| Propiedad de $Cn$ | Justificación |
| --- | --- |
| $\Gamma\subseteq Cn(\Gamma)$ | Cada premisa es derivable desde el conjunto que la contiene |
| Si $\Gamma\subseteq\Delta$, entonces $Cn(\Gamma)\subseteq Cn(\Delta)$ | La prueba que usa premisas de $\Gamma$ sigue disponible desde $\Delta$ |
| $Cn(Cn(\Gamma))=Cn(\Gamma)$ | Las consecuencias de consecuencias ya eran consecuencias; se usa composición/corte |

**Idempotencia en dos inclusiones.** Por extensividad aplicada a $Cn(\Gamma)$, tenemos $Cn(\Gamma)\subseteq Cn(Cn(\Gamma))$. Para la inclusión inversa, tomemos $A\in Cn(Cn(\Gamma))$: existe una prueba de $A$ que utiliza finitas premisas de $Cn(\Gamma)$. Cada una tiene una prueba desde $\Gamma$. Al componer esas pruebas obtenemos $\Gamma\vdash A$; luego $A\in Cn(\Gamma)$.

La pregunta de un estudiante menciona expresamente clausura, monotonía e idempotencia. El docente responde que podrían aparecer y remite a entender las definiciones. No anuncia un ejercicio concreto ni excluye otros contenidos.

## B7. Formalizar, construir una tabla y justificar la validez

La clase contempla un razonamiento en castellano que deba analizarse con las herramientas aprendidas. Para un caso proposicional, una tabla completa permite decidir la validez. Pero la tabla es la representación de los casos: **la explicación incluye el criterio que usamos para leerla**.

### Ejemplo propio: argumento válido

«Si estudio, comprendo el tema. Estudio. Por tanto, comprendo el tema». Diccionario: $p$ = estudio; $q$ = comprendo el tema. Esquema: $p\to q,p\models q$.

| $p$ | $q$ | $p\to q$ | ¿Todas las premisas verdaderas? | ¿Conclusión falsa? |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Sí | No |
| 1 | 0 | 0 | No | Sí |
| 0 | 1 | 1 | No | No |
| 0 | 0 | 1 | No | Sí |

**Justificación:** un argumento es válido si ninguna valuación hace verdaderas conjuntamente sus premisas y falsa su conclusión. La única fila que satisface ambas premisas es la primera y en ella $q$ es verdadera. Las otras filas no son contramodelos porque incumplen alguna premisa. Por tanto, el argumento es válido.

No decimos que el argumento sea inválido porque la conclusión es falsa en alguna fila. Esa fila sólo importa como contramodelo si también satisface todas las premisas.

### Ejemplo propio: argumento inválido

«Si estudio, comprendo el tema. Comprendo el tema. Por tanto, estudio». Con el mismo diccionario, el esquema es $p\to q,q\models p$. La fila $p=0,q=1$ hace verdaderas ambas premisas y falsa la conclusión. Es un contramodelo; por tanto la inferencia es inválida. Se trata de afirmación del consecuente.

La explicación no depende de si en la vida real se puede comprender sin estudiar. La formalización conserva la estructura relevante, y la valuación demuestra que esa estructura admite el caso prohibido.

### Qué escribir cuando el ejercicio exige justificar

1. Definir el diccionario, si el argumento está en lenguaje natural.
2. Presentar premisas y conclusión formalizadas sin cambiar su alcance.
3. Indicar el criterio semántico de validez.
4. Mostrar cómo los casos examinados cumplen o incumplen ese criterio.
5. Concluir válido/inválido. Si además se pregunta por derivabilidad, añadir el metateorema que permite el paso.

## B8. Satisfacibilidad, consistencia y leyes lógicas

La clase vuelve sobre la diferencia entre ser verdadera en algún modelo, ser verdadera en todos y no poder ser verdadera en ninguno. Para una fórmula, estos casos se conectan con satisfacibilidad, validez y contradicción.

| Caso semántico | Ejemplo | Lectura sintáctica en el cálculo clásico correcto y completo |
| --- | --- | --- |
| Verdadera en todos los modelos | $p\lor\neg p$ | Es un teorema: se prueba sin premisas abiertas |
| Verdadera en algunos y falsa en otros | $p$ | No es teorema ni lo es su negación |
| Falsa en todos los modelos | $p\land\neg p$ | Como premisa permite derivar contradicción y, por explosión, cualquier fórmula |

**Satisfacible no equivale a contingente:** una tautología también es satisfacible. **No válida no equivale a contradictoria:** $p$ no es válida y sin embargo tiene modelos.

En el vocabulario oral puede hablarse de «consistencia semántica» para referirse a satisfacibilidad. Para contestar con precisión, conviene declarar el sentido: satisfacibilidad = existencia de modelo; consistencia sintáctica = imposibilidad de derivar contradicción. Su equivalencia depende de las propiedades del cálculo.

### Una ley lógica puede probarse usando supuestos temporales

Para demostrar $\vdash p\to p$, suponemos $p$, la reiteramos y descargamos la suposición mediante introducción del condicional. La prueba contiene una suposición, pero la conclusión no depende de una premisa abierta. «Sin premisas» no significa «sin ninguna suposición en ningún momento».

### Modelo y consistencia: explicación completa

Sea $\Gamma=\{p\lor q,\neg p\}$. La valuación $p=0,q=1$ satisface ambas fórmulas. Si hubiera una derivación de $\bot$ desde $\Gamma$, por corrección ese mismo modelo tendría que satisfacer $\bot$, imposible. Luego $\Gamma$ es consistente.

Para el paso inverso, si $\Gamma$ es consistente y no tuviera modelos, tendríamos $\Gamma\models\bot$ por vacuidad. Completitud implicaría $\Gamma\vdash\bot$, contradicción. Luego existe un modelo. Estas son aplicaciones de los metateoremas; no constituyen una prueba independiente de completitud.

## B9. La pregunta decisiva: por qué no alcanza la sustitución

La semántica por sustitución trabaja con instancias obtenidas al reemplazar variables por nombres. Para que esas instancias cubran el dominio, **cada objeto debe tener al menos un nombre**. Puede haber más de un nombre para el mismo objeto; lo indispensable es que no queden objetos sin nombrar.

### Contraejemplo mínimo: un objeto sin nombre

Tomemos un lenguaje cuya única constante es $a$. Sea $D=\{1,2\}$, $I(a)=1$ e $I(P)=\{1\}$. La única instancia con nombre disponible, $Pa$, es verdadera. Pero $\forall xPx$ es falsa porque 2 no pertenece a la extensión de $P$. Revisar todas las instancias con nombres no revisó todos los objetos.

El problema también afecta al existencial. Si en la misma estructura cambiamos $I(P)$ por $\{2\}$, entonces $\exists xPx$ es verdadera, aunque la única instancia $Pa$ sea falsa. Un testigo sin nombre puede hacer verdadero el existencial.

| Qué se evalúa | Con $P^M=\{1\}$ | Con $P^M=\{2\}$ |
| --- | --- | --- |
| Instancia $Pa$ | Verdadera | Falsa |
| Universal objetual $\forall xPx$ | Falso por 2 | Falso por 1 |
| Existencial objetual $\exists xPx$ | Verdadero por 1 | Verdadero por 2, aunque 2 no tenga nombre |

**La condición exacta:** la interpretación de las constantes debe cubrir el dominio, es decir, para todo $d\in D$ debe existir una constante $c$ tal que $I(c)=d$. No se exige una correspondencia uno a uno. Tener constantes distintas no garantiza que nombren objetos distintos.

### Por qué no se soluciona siempre agregando nombres

En el lenguaje numerable considerado en el curso, las expresiones disponibles pueden enumerarse. Un dominio no numerable tiene más objetos que nombres disponibles, de modo que no pueden quedar todos nombrados. El problema no es que nos falte paciencia para terminar una lista: es una limitación de cardinalidad.

También puede faltar cobertura en un dominio finito si el lenguaje concreto tiene pocos nombres o éstos designan el mismo objeto. Por eso «el dominio es finito» no basta: hay que comprobar que los nombres efectivamente lo cubran. Para este punto conceptual no hace falta reproducir una demostración completa del teorema de Cantor.

### Cómo resuelve el problema una asignación

Una asignación $g$ envía variables a objetos del dominio. La variante $g[x/d]$ asigna $d$ a $x$ y conserva los valores de las demás variables. Podemos considerar cualquier $d\in D$, aunque ninguna constante lo nombre.

$$
M,g\models\forall xA\quad\Longleftrightarrow\quad\text{para todo }d\in D,\ M,g[x/d]\models A.
$$

$$
M,g\models\exists xA\quad\Longleftrightarrow\quad\text{para algún }d\in D,\ M,g[x/d]\models A.
$$

No hay que cambiar el dominio ni la interpretación de los predicados. No se sustituye necesariamente una variable por una constante escrita. Se cambia su valor semántico. La imagen de «nombres temporarios» usada en clase ayuda a entender la función de las variables bajo una asignación, pero la asignación es una función matemática, no una operación de bautizar permanentemente todos los objetos.

### Respuesta breve, completa y adaptable

«La semántica sustitucional evalúa cuantificadores mediante instancias con nombres. Ese procedimiento necesita que todos los objetos del dominio estén nombrados. Si hay objetos sin nombre, las instancias pueden omitir un contraejemplo al universal o un testigo del existencial. En un lenguaje numerable no se puede garantizar la cobertura de todo dominio no numerable. La semántica por asignaciones evita esa limitación: evalúa el cuerpo de la fórmula con variantes de una asignación que hacen corresponder a la variable cada objeto del dominio, sin exigir una constante que lo nombre».

Para que la respuesta no quede como fórmula memorizada, agregá el dominio de dos objetos del ejemplo y explicá cuál queda fuera de las instancias. Es un caso pequeño que muestra el mecanismo antes de mencionar el argumento general de cardinalidad.

## B10. Verdadero/falso y respuestas conceptuales con justificación

Para justificar, indicá la definición o el metateorema pertinente. Si la afirmación es falsa, mostrale un contraejemplo concreto.

| Afirmación | Evaluación y justificación |
| --- | --- |
| «Si agrego premisas, puedo perder una consecuencia deductiva clásica» | Falsa. Monotonía conserva las consecuencias; sí puede perderse consistencia |
| «Todo argumento con conclusión verdadera es válido» | Falsa. La validez depende de excluir contramodelos, no de un hecho favorable |
| «Una tabla de verdad define por sí sola la validez» | Falsa como explicación conceptual. Representa valuaciones a las que se aplica la definición |
| «Todo lo semánticamente válido es derivable» | Verdadera para el cálculo completo considerado; es completitud |
| «Si hay contramodelo, no hay prueba en un sistema correcto» | Verdadera por contrapositiva de corrección |
| «No encontrar una prueba permite aplicar completitud y afirmar que hay contramodelo» | Falsa. No encontrar no demuestra inexistencia |
| «Toda fórmula satisfacible es una ley lógica» | Falsa. $p$ es satisfacible y contingente |
| «Un teorema no puede contener supuestos temporales en su prueba» | Falsa. Puede contenerlos si se descargan |
| «En sustitución, cada objeto debe tener un único nombre» | Falsa. Debe tener al menos uno; puede tener varios |
| «Una asignación interpreta los predicados» | Falsa. Asigna objetos a variables; la estructura interpreta los predicados |
| «El metalenguaje necesariamente es otro lenguaje formal» | Falsa. Puede ser castellano enriquecido con notación técnica |
| «La clausura deductiva representa lo que efectivamente sé demostrar ahora» | Falsa. Reúne lo derivable, independientemente de mi conocimiento |

### Doce afirmaciones adicionales

| Afirmación | Evaluación y justificación |
| --- | --- |
| «Si $\Gamma\models A$, entonces $\Gamma\cup\{\neg A\}$ es insatisfacible» | Verdadera. Un modelo de ese conjunto sería precisamente un contramodelo de la consecuencia |
| «Si $\Gamma\models A$, entonces $\Gamma$ es insatisfacible» | Falsa. $\{p\}\models p$, pero $p=1$ es un modelo de las premisas |
| «$\Gamma\nvdash A$ implica $\Gamma\vdash\neg A$» | Falsa. Desde el vacío no se deriva $p$ ni $\neg p$ en el cálculo clásico correcto |
| «Si cada fórmula de $\Gamma$ es satisfacible, $\Gamma$ es satisfacible» | Falsa. $p$ y $\neg p$ tienen modelos por separado; juntos no tienen un modelo común |
| «Agregar premisas conserva la consistencia porque la consecuencia es monótona» | Falsa. $\{p\}$ es consistente y $\{p,\neg p\}$ no. Se conservan consecuencias, no consistencia |
| «Si $Cn(\Gamma)=\Gamma$, el conjunto ya es deductivamente cerrado» | Verdadera. Contiene todas sus consecuencias. No exige que todas ellas hayan sido descubiertas |
| «Idempotencia significa que las consecuencias de consecuencias ya eran consecuencias» | Verdadera. $Cn(Cn(\Gamma))=Cn(\Gamma)$; se justifica mediante corte y extensividad |
| «Compacidad garantiza que todo conjunto satisfacible tiene un modelo finito» | Falsa. Garantiza soporte finito de consecuencias o satisfacibilidad desde todas las partes finitas; no limita el tamaño de los modelos |
| «Completitud garantiza un procedimiento que termina tanto en válidos como en inválidos» | Falsa. Garantiza pruebas en válidos. LPO es completa e indecidible; falta terminación general en los negativos |
| «Un contramodelo debe satisfacer todas las premisas y falsar la conclusión en una misma interpretación» | Verdadera. Usar una interpretación diferente para cada fórmula no refuta consecuencia |
| «Si el dominio es finito, cualquier lista de nombres permite usar sustitución» | Falsa. Con $D=\{1,2\}$ e $I(a)=1$, el objeto 2 puede quedar sin nombre |
| «De $\forall x\exists yRxy$ se sigue $\exists y\forall xRxy$» | Falsa. En $D=\{1,2\}$, $R^M=\{(1,2),(2,1)\}$, cada objeto tiene algún relacionado, pero ninguno sirve para todos |

### Seis respuestas que conviene poder escribir sin rodeos

**¿Qué diferencia hay entre consecuencia sintáctica y semántica?** La primera se define mediante la existencia de una derivación según reglas; la segunda, mediante la preservación de verdad bajo todas las interpretaciones apropiadas. Corrección y completitud garantizan que coincidan para la lógica clásica estudiada, sin borrar la diferencia de definición.

**¿Por qué las propiedades estructurales no son simplemente reglas de conectivas?** Porque describen el comportamiento de la relación de consecuencia ante el uso, agregado, repetición o composición de premisas, cualquiera sea la estructura interna de las fórmulas. Una regla como eliminación de la conjunción requiere una conectiva específica; monotonía no.

**¿Cómo se conecta una prueba formal con la validez de un argumento en castellano?** Primero hay que representar adecuadamente su estructura mediante una formalización y un diccionario. Una derivación legítima establece consecuencia sintáctica entre las fórmulas. Corrección garantiza la consecuencia semántica de esa formalización. El uso del resultado para el argumento original depende además de que la formalización preserve su estructura relevante.


**¿Cómo pruebo que no hay derivación sin revisar todas las pruebas posibles?** Construyo un contramodelo: una misma interpretación satisface todas las premisas y hace falsa la conclusión. Si hubiera una derivación en un cálculo correcto, corrección exigiría que esa interpretación también satisficiera la conclusión, contradicción. Por eso no hay prueba. No es un uso de completitud ni una conclusión basada en haber buscado poco.

**¿Por qué la compacidad se sigue de corrección, completitud y finitud de las pruebas?** De $\Gamma\models A$ paso a $\Gamma\vdash A$ por completitud fuerte. Elijo una prueba finita y reúno en $\Gamma_0\subseteq\Gamma$ sus premisas efectivamente usadas: son finitas y $\Gamma_0\vdash A$. Por corrección, $\Gamma_0\models A$. No basta decir «hay un subconjunto finito»: debe conservar la consecuencia buscada.

**¿Qué cambia al pasar de sustitución a asignaciones?** Sustitución evalúa instancias formadas con nombres y necesita que cubran el dominio. Una asignación relaciona variables con objetos; sus variantes permiten considerar cualquier objeto, aunque no haya una constante que lo nombre. En ambas se mantiene fija la estructura al evaluar una fórmula. Lo que cambia es el modo de recorrer el dominio, no el significado de las conectivas.

## B11. Cómo combinar este extra con la guía anterior

La guía de Barrio sigue aportando las definiciones desarrolladas, las pruebas de compacidad, los ejemplos de deducción y la comparación de metapropiedades. Este extra refuerza la explicación conceptual que Castro Albano vuelve a exigir. No reemplaza el alcance del primer repaso por el de una sola clase posterior.

| Necesidad de consulta | Ubicación |
| --- | --- |
| Definir validez, prueba, modelos y contramodelos | Guía §§1–5; extra B2 |
| Recordar reglas y condiciones de cuantificadores | Guía §6 |
| Distinguir niveles y transitividades | Extra B3–B4 |
| Resolver un pasaje sintáctico/semántico | Extra B5; guía §9 |
| Monotonía, corte, contracción, clausura e idempotencia | Extra B6; guía §7 |
| Justificar una tabla y una formalización | Extra B7; guía §§3 y 8 |
| Consistencia, satisfacibilidad y teoremas | Extra B8; guía §10 |
| Sustitución frente a asignaciones | Extra B9; guía §4 |
| Compacidad y decidibilidad | Guía §§11–12 |
| Ampliación técnica de completitud, separada del foco evaluable indicado por Barrio | Guía §13 |
| Practicar y comprobar respuestas | Extra B10; cuaderno de práctica y simulacro |

El cuadernillo reúne la consulta rápida, este extra, la guía integral y la práctica resuelta. Los números de página del índice se calculan después de maquetar. Durante el examen, conviene buscar por el problema de la consigna: «contramodelo», «puente», «clausura» o «sustitución», y adaptar la explicación al caso concreto.

## B12. Dónde localizar las indicaciones en el audio

Los intervalos son aproximados y están referidos a la grabación unida, en orden parte 1, parte 2 y parte 3. Las tres partes suman 1:08:48. La tabla permite volver a la evidencia sin confundir las ampliaciones de este recurso con expresiones literales de la clase.

| Tramo del audio | Contenido verificable | Uso en este recurso |
| --- | --- | --- |
| 00:00–06:25 | Eliminación de universales, pasos proposicionales, descarga e introducción universal; la grabación empieza con una prueba ya en marcha | Contexto de reglas y de la función de una derivación |
| 06:25–14:00 | Orientación del teórico, transitividad del condicional frente a consecuencia, lenguaje natural y metalenguaje | B1, B3 y B4 |
| 17:00–28:30 | Consecuencia sintáctica y semántica; intuiciones de prueba y preservación; corrección y completitud | B2 y B5 |
| 29:00–35:20 | Transitividad, reflexividad, repetición de premisas, contracción y monotonía | B4 y B6 |
| 37:45–42:55 | Tipo de ejercicio que conecta semántica y sintaxis; introducción de disyunción; explicar los pasos en castellano con notación | B5 |
| 43:00–47:15 | No quedarse en la idea intuitiva de preservar verdad; formalización y tablas completas; la tabla muestra y la definición justifica | B2 y B7 |
| 47:20–53:20 | Función de corrección/completitud, contramodelos, composición de pruebas y lemas; orientación conceptual del examen | B4, B5 y B10 |
| 53:25–55:55 | Pregunta sobre clausura e idempotencia; aclaración de monotonía y ejemplo del pingüino | B6 |
| 56:00–61:00 | Satisfacibilidad, consistencia, fórmulas válidas y pruebas sin premisas abiertas | B8 |
| 61:00–65:25 | Significado de los cuantificadores; límites de sustitución; objetos sin nombre; asignaciones y orientación explícita de repaso | B1 y B9 |
| 65:50–67:25 | Complejidad matemática acotada y necesidad de explicar la validez; diferencia con prácticos | B7 y B10 |

La transcripción tiene referencias deícticas («esto», «acá») a fórmulas del pizarrón. Cuando el audio no permite identificar sus símbolos, el apunte lo señala y este extra ofrece ejemplos propios claramente separados. La guía de Barrio y Gamut aportan el desarrollo adicional de compacidad y decidibilidad, que no se presenta como un tema desarrollado en este audio.
