# Respuestas y procedimientos de examen

## B1. Qué escribir para que una respuesta quede justificada

**Énfasis docente: definir, aplicar y concluir.** No alcanza con nombrar una propiedad ni con mostrar un cálculo: explicá qué condición se verifica y por qué permite la conclusión.

| Si te piden… | Respuesta que hay que construir | Desarrollo |
| --- | --- | --- |
| Explicar validez | «Toda interpretación que satisface todas las premisas satisface la conclusión». Mostrar por qué no hay contramodelo, o dar uno si es inválido | B2 y B7 |
| Pasar de semántica a prueba | Nombrar completitud, obtener la derivación y aplicar la regla necesaria | B5 |
| Pasar de prueba a semántica | Nombrar corrección y explicitar la consecuencia obtenida | B5 |
| Explicar una propiedad tarskiana | Enunciar reflexividad, monotonía o corte; explicar qué cambia entre premisas y conclusión | B6; guía §7 |
| Explicar clausura e idempotencia | Definir $Cn(\Gamma)$ y mostrar por qué las consecuencias de consecuencias ya estaban incluidas | B6 |
| Justificar una tabla | Identificar todas las filas con premisas verdaderas y comprobar la conclusión en ellas | B7 |
| Relacionar consistencia y modelo | Modelo → consistencia: corrección. Consistencia → modelo: completitud | B8 |
| Explicar por qué no basta sustitución | Mostrar un objeto sin nombre, el caso que las instancias omiten y cómo una asignación permite evaluarlo | B9 |

**Plantilla adaptable:** «Por definición, … . En este caso, … . Aplicando [regla/propiedad/metateorema], … . Por tanto, …». Reemplazá cada espacio por una condición o un paso concreto; no basta mencionar los nombres.

### Ejemplo de respuesta que justifica el paso

**Consigna:** sabemos que $\Gamma\models A\land B$. ¿Se puede derivar $B$ desde $\Gamma$?

**Respuesta:** sí. Por completitud, $\Gamma\vdash A\land B$. A esa derivación se añade eliminación de la conjunción y se obtiene $\Gamma\vdash B$. Completitud justifica pasar de modelos a pruebas; eliminación de la conjunción justifica seleccionar $B$. Escribir sólo «sí, por lógica» omite ambos pasos.

## B2. Validez y prueba: definiciones y respuestas

**Dos criterios que debés distinguir:** la semántica precisa la preservación de verdad; la sintaxis precisa la existencia de una prueba. Corrección y completitud conectan ambos criterios.

### Preservación de verdad: explicación semántica

La definición de consecuencia semántica dice que $\Gamma\models A$ cuando **toda** interpretación que hace verdaderas **todas** las fórmulas de $\Gamma$ hace verdadera $A$. Equivalentemente, no existe una interpretación con todas las premisas verdaderas y la conclusión falsa. En LP hablamos de valuaciones; en LPO, de estructuras y, cuando corresponda, asignaciones.

Es una condición sobre todos los casos admisibles, no sobre lo que ocurre de hecho. Tampoco afirma que las premisas sean verdaderas: afirma qué pasaría **si** lo fueran. La misma interpretación debe usarse para evaluar todas las premisas y la conclusión.

**Respuesta desarrollada posible:** «El razonamiento es válido cuando no admite un contramodelo: ninguna interpretación del lenguaje hace verdaderas conjuntamente sus premisas y falsa su conclusión. Así se precisa la idea intuitiva de preservar verdad. Una tabla completa permite revisar las valuaciones relevantes en LP, pero el criterio que aplicamos es esa definición».

### Prueba: explicación sintáctica

$\Gamma\vdash A$ afirma la existencia de una derivación finita de $A$ cuyos supuestos abiertos pertenecen a $\Gamma$. Las reglas determinan qué pasos son legítimos. Los supuestos temporales pueden introducirse, pero tienen que descargarse según las reglas si no han de quedar como premisas de la conclusión.

La justificación inmediata de una línea sintáctica es una regla y las líneas o subderivaciones a las que se aplica. En cambio, una justificación semántica habla de valores de verdad, modelos y condiciones de satisfacción. Son nociones distintas aunque coincidan en el cálculo clásico correcto y completo.

### Por qué no alcanza una frase intuitiva

**Énfasis docente: desplegar la definición.** Escribí: «No existe una interpretación que haga verdaderas todas las premisas y falsa la conclusión». Después verificá esa condición en el argumento. No alcanza con decir «la conclusión es verdadera», porque podría serlo en un argumento inválido; tampoco con señalar una fila favorable de una tabla, porque la validez exige excluir todas las filas desfavorables.

| Respuesta incompleta | Qué falta |
| --- | --- |
| «Preserva la verdad» | Precisar todas las interpretaciones y el caso excluido |
| «La tabla da verdadero» | Indicar qué columna o filas se consideran y por qué aplican a validez |
| «Pude llegar a la conclusión» | Identificar reglas legítimas y supuestos de los que depende |
| «Las dos cosas son lo mismo» | Distinguir definiciones y explicar su conexión por metateoremas |

### Dos casos para separar verdad y validez

**Caso 1: premisa falsa, inferencia válida.** $p\land\neg p\models q$ es válido: ninguna valuación satisface la premisa, de modo que no puede existir una valuación con premisa verdadera y conclusión falsa. No se afirma que $q$ sea una tautología. La consecuencia es válida por falta de modelos de las premisas.

**Caso 2: premisas y conclusión verdaderas, inferencia inválida.** En $p\to q,q\models p$, la valuación $p=q=1$ hace verdaderas las tres fórmulas. Eso no prueba validez: $p=0,q=1$ hace verdaderas las premisas y falsa la conclusión. Una fila favorable no elimina el contramodelo.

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

El metalenguaje también puede formalizarse. Su función sigue siendo hablar sobre el lenguaje objeto; no se define por estar escrito en castellano o mediante símbolos.

### Ejemplo: clasificar y traducir sin mezclar niveles

«Si Ana estudia, aprueba» se formaliza como $p\to q$: es una fórmula del lenguaje objeto. «De que Ana estudia se sigue que aprueba» formalizado como $p\models q$ es una afirmación metalingüística distinta, y es falsa porque $p=1,q=0$ la refuta. La primera fórmula puede ser verdadera en muchas valuaciones sin que la segunda afirmación sea verdadera.

En cambio, $\models p\to p$ y $p\models p$ son ambas afirmaciones verdaderas del metalenguaje. La primera atribuye validez a una fórmula condicional; la segunda enuncia un caso de reflexividad.

## B4. Transitividad del condicional y transitividad de consecuencia

El esquema con condicionales $A\to B,B\to C\models A\to C$ expresa una inferencia válida acerca de esas fórmulas. La transitividad de consecuencia es una propiedad de la relación: si $A\models B$ y $B\models C$, entonces $A\models C$. Sus antecedentes son afirmaciones de consecuencia, no premisas que contengan únicamente la conectiva $\to$.

### Ejemplo con condicionales

De $p\to q$ y $q\to r$, suponemos temporalmente $p$. Obtenemos $q$ por eliminación del condicional, después $r$ por la misma regla, y descargamos $p$ para concluir $p\to r$. Es una derivación particular que utiliza reglas sobre una conectiva.

### Prueba de la propiedad semántica general

Supongamos $A\models B$ y $B\models C$. Sea $M$ una interpretación arbitraria que satisface $A$. Por la primera hipótesis satisface $B$. Por la segunda satisface $C$. Toda interpretación de $A$ satisface $C$; por tanto, $A\models C$. La letra $M$ representa aquí una interpretación adecuada al lenguaje, con asignación si hay variables libres.

### Prueba de la propiedad sintáctica general

Si existe una derivación de $B$ desde $A$ y otra de $C$ desde $B$, podemos componerlas: la primera proporciona el resultado intermedio requerido por la segunda. Obtenemos una derivación de $C$ desde $A$, respetando dependencias y condiciones de las reglas. En LPO, se renombran parámetros si hace falta para conservar su carácter nuevo o arbitrario.

Esta composición permite usar **lemas**: probar un resultado intermedio y usarlo después para alcanzar otro. Un lema es un resultado auxiliar probado, no una premisa agregada sin justificación.

**Cómo contestar la distinción:** «En un caso aparecen condicionales como fórmulas; en el otro afirmamos una propiedad de la relación de consecuencia entre fórmulas o conjuntos. Los resultados pueden conectarse, pero sus enunciados y niveles no son idénticos».

### Ejemplo de corte con premisas compartidas

Sea $\Gamma=\{p,p\to q\}$ y $\Delta=\{q\to r\}$. De $\Gamma$ obtenemos $q$; de $\Delta,q$ obtenemos $r$. Por corte, $\Gamma,\Delta\vdash r$: las premisas finales son $p,p\to q,q\to r$. El resultado intermedio $q$ no se agregó sin razón: quedó probado desde las premisas iniciales.

Semánticamente, cualquier valuación que satisface esas tres premisas hace verdadero $p$, luego $q$ por el primer condicional y finalmente $r$ por el segundo. Así también se obtiene $\Gamma,\Delta\models r$.

## B5. Pasar entre sintaxis y semántica: ejercicios resueltos

**Procedimiento:** identificá el signo de la hipótesis y el de la conclusión. Si cambiás de plano, nombrá el metateorema que habilita el paso; después justificá las reglas o propiedades adicionales.

| Dirección | Metateorema | Lectura |
| --- | --- | --- |
| $\Gamma\vdash A\Rightarrow\Gamma\models A$ | Corrección | Una prueba legítima garantiza consecuencia semántica |
| $\Gamma\models A\Rightarrow\Gamma\vdash A$ | Completitud | Toda consecuencia semántica tiene prueba |

<div class="concept-map" role="img" aria-label="Puentes entre derivación y consecuencia semántica">
<div class="map-title">PRUEBAS Y MODELOS: DOS DIRECCIONES</div>
<div class="map-row"><div class="map-box"><strong>Sintaxis</strong><div>$\Gamma\vdash A$</div><small>Existe una prueba</small></div><div class="map-bridge"><strong>Corrección →</strong><span>← Completitud</span></div><div class="map-box"><strong>Semántica</strong><div>$\Gamma\models A$</div><small>No hay contramodelo</small></div></div>
<div class="map-note">Con negaciones: contramodelo → no hay prueba (corrección). No hay prueba → hay contramodelo (completitud).</div>
</div>

### Ejemplo 1: de una consecuencia semántica a una disyunción derivable

**Consigna:** si $\Gamma\models A$, mostrar que $\Gamma\vdash A\lor B$.

1. Por completitud, de $\Gamma\models A$ obtenemos $\Gamma\vdash A$.
2. A la derivación existente agregamos una aplicación de introducción de la disyunción.
3. Obtenemos $\Gamma\vdash A\lor B$.

No se necesita que $B$ sea verdadera ni que se derive de $\Gamma$. La regla permite introducirla como disyunto porque basta la verdad del otro miembro para la disyunción. Completitud autoriza el cambio de plano; la regla autoriza el paso siguiente. Son justificaciones distintas.

### Ejemplo 2: de una conjunción derivable a una consecuencia semántica

**Consigna:** si $\Gamma\vdash A\land B$, mostrar que $\Gamma\models A$.

Por eliminación de la conjunción, la derivación de $A\land B$ puede prolongarse hasta $A$, de modo que $\Gamma\vdash A$. Por corrección, $\Gamma\models A$. También puede usarse corrección primero y luego la cláusula semántica de la conjunción. En cualquiera de las dos rutas hay que nombrar correctamente el puente.

### Ejemplo 3: un contramodelo demuestra que no hay prueba

**Consigna:** mostrar que $p\to q,q\nvdash p$ en el cálculo clásico.

La valuación $v(p)=0,v(q)=1$ hace verdaderas las premisas $p\to q$ y $q$, y falsa la conclusión $p$. Por tanto, $p\to q,q\not\models p$. Si existiera una derivación, corrección obligaría a la consecuencia semántica, contra el contramodelo. Luego no hay derivación. Se usó la **contrapositiva de corrección**, no completitud.

### Ejemplo 4: combinar un puente con monotonía y corte

**Consigna:** supongamos $\Gamma\models A$ y $\Gamma,A\vdash B$. Mostrar que $\Gamma,\Delta\models B$.

Por completitud, $\Gamma\vdash A$. Por corte con la segunda hipótesis, $\Gamma\vdash B$. Por monotonía, $\Gamma,\Delta\vdash B$. Finalmente, por corrección, $\Gamma,\Delta\models B$. Esta respuesta hace visible qué se usa en cada paso; no hace falta construir una derivación concreta de fórmulas desconocidas.

### Qué pasa si falta una de las dos propiedades

Un cálculo incorrecto podría acreditar una inferencia con contramodelo. Un cálculo incompleto podría dejar sin prueba una inferencia semánticamente válida. Por eso la coincidencia de las dos nociones es un resultado significativo: proporciona una evaluación de las herramientas introducidas. No se obtiene por definir ambas de la misma manera.

### Ejemplo 5: negar una consecuencia, no su conclusión

**Consigna:** si $\Gamma\not\models A$, ¿se sigue $\Gamma\vdash\neg A$?

No. Tomá $\Gamma=\varnothing$ y $A=p$. Hay una valuación con $p=0$, así que $\not\models p$; pero también hay una con $p=1$, así que $\not\models\neg p$. Por corrección, no se puede derivar ninguna de las dos desde el vacío. Lo que sí se concluye de la hipótesis es $\Gamma\nvdash A$, por contrapositiva de corrección.

### Ejemplo 6: pasar dos hipótesis al mismo plano

**Consigna:** de $\Gamma\models A$ y $\Gamma\vdash A\to B$, obtener $\Gamma\models B$.

Por corrección aplicada a la segunda hipótesis, $\Gamma\models A\to B$. Tomá un modelo arbitrario de $\Gamma$: satisface $A$ por la primera hipótesis y $A\to B$ por el paso anterior. La cláusula del condicional obliga a satisfacer $B$. Por tanto, $\Gamma\models B$. También se puede usar completitud sobre la primera hipótesis, modus ponens sintáctico y corrección al final.

## B6. Propiedades tarskianas y clausura deductiva

**Tarskianas = reflexividad, monotonía y transitividad/corte.** En el operador de clausura: extensividad, monotonía e idempotencia. Son propiedades de la consecuencia en general; no exigen una conectiva específica. Permutación, asociación y contracción son otras propiedades estructurales.

### Reconocer reflexividad, monotonía, corte y contracción

**Reflexividad:** $A\vdash A$ y $A\models A$. Sintácticamente se usa la premisa o su reiteración; semánticamente, todo modelo que satisface $A$ satisface $A$.

**Transitividad/corte:** si $\Gamma\vdash B$ y $\Delta,B\vdash A$, entonces $\Gamma,\Delta\vdash A$. Usá la primera prueba para reemplazar la premisa intermedia $B$ de la segunda. Semánticamente, un modelo común de $\Gamma$ y $\Delta$ satisface primero $B$ y después $A$.

**Contracción:** repetir una premisa no aumenta su fuerza en lógica clásica. Si tratamos las premisas como listas, de $\Gamma,A,A\vdash B$ pasamos a $\Gamma,A\vdash B$. Si las tratamos como conjuntos, la repetición ya desaparece por la definición de conjunto. No autoriza a borrar premisas distintas que resulten necesarias.

**Monotonía:** si $\Gamma\vdash B$, entonces $\Gamma,\Delta\vdash B$. La prueba ya disponible sigue siendo una prueba: no estamos obligados a usar todas las premisas agregadas. Semánticamente, los modelos de $\Gamma\cup\Delta$ son también modelos de $\Gamma$; si todos estos últimos satisfacen $B$, los primeros también.

**Advertencia clave:** agregar premisas puede destruir satisfacibilidad o consistencia. No destruye las consecuencias clásicas previas. De $p$ se deriva $p$; al agregar $\neg p$ se sigue derivando $p$, aunque el conjunto ampliado sea inconsistente.

### El ejemplo del animal con alas

Una inferencia por defecto es revisable: «Tiene alas; normalmente volará». Saber que es un pingüino permite retirar esa expectativa. Es un ejemplo de razonamiento no monótono, no una deducción clásica desde una premisa universal verdadera.

**Cuidado:** si escribiéramos literalmente «todos los animales con alas vuelan» como premisa universal, agregar «este animal es un pingüino» no eliminaría la consecuencia clásica. Lo que revisamos en el razonamiento ordinario es la generalización o la expectativa por defecto. Esta aclaración evita usar el ejemplo contra el propio teorema de monotonía.

### Clausura: consecuencias disponibles, no conocimientos del estudiante

Definamos $Cn(\Gamma)=\{A:\Gamma\vdash A\}$. Entonces $Cn(\Gamma)$ reúne todo lo derivable desde $\Gamma$, incluso lo que todavía no encontramos. Un conjunto es deductivamente cerrado cuando contiene todas sus consecuencias: $Cn(\Gamma)=\Gamma$.

| Propiedad de $Cn$ | Justificación |
| --- | --- |
| $\Gamma\subseteq Cn(\Gamma)$ | Cada premisa es derivable desde el conjunto que la contiene |
| Si $\Gamma\subseteq\Delta$, entonces $Cn(\Gamma)\subseteq Cn(\Delta)$ | La prueba que usa premisas de $\Gamma$ sigue disponible desde $\Delta$ |
| $Cn(Cn(\Gamma))=Cn(\Gamma)$ | Las consecuencias de consecuencias ya eran consecuencias; se usa composición/corte |

**Idempotencia en dos inclusiones.** Por extensividad aplicada a $Cn(\Gamma)$, tenemos $Cn(\Gamma)\subseteq Cn(Cn(\Gamma))$. Para la inclusión inversa, tomemos $A\in Cn(Cn(\Gamma))$: existe una prueba de $A$ que utiliza finitas premisas de $Cn(\Gamma)$. Cada una tiene una prueba desde $\Gamma$. Al componer esas pruebas obtenemos $\Gamma\vdash A$; luego $A\in Cn(\Gamma)$.

**Cómo reconocer idempotencia:** si la consigna dice «tomar consecuencias de todas las consecuencias», se trata de $Cn(Cn(\Gamma))$. La igualdad con $Cn(\Gamma)$ se justifica con extensividad en una dirección y transitividad/corte en la otra.

### Ejemplo: reconocer la propiedad en cada movimiento

Partimos de $\Gamma=\{p,p\to q\}$. (1) $\Gamma\vdash p$: **reflexividad**, porque $p$ es premisa. (2) $\Gamma\vdash q$ y luego $\Gamma,r\vdash q$: **monotonía**, porque la prueba sigue disponible con una premisa adicional. (3) Desde $q$ obtenemos $q\lor s$ y componemos con la prueba anterior: **corte**. (4) Pasar de $\Gamma,p,p$ a $\Gamma,p$ elimina copias de una premisa: **contracción**.

**Caso de clausura:** para $\Gamma=\{p\}$, $p\lor q\in Cn(\Gamma)$, pero $q\notin Cn(\Gamma)$: $p=1,q=0$ es un contramodelo para $\Gamma\models q$. Si ahora tomás $Cn(Cn(\Gamma))$, no aparece $q$; idempotencia conserva exactamente $Cn(\Gamma)$.

## B7. Formalizar, construir una tabla y justificar la validez

**Criterio:** buscá una fila con todas las premisas verdaderas y la conclusión falsa. Si existe, el argumento es inválido. Si la tabla es completa y no existe ninguna, es válido. La respuesta debe explicitar esta condición.

### Ejemplo: argumento válido

«Si estudio, comprendo el tema. Estudio. Por tanto, comprendo el tema». Diccionario: $p$ = estudio; $q$ = comprendo el tema. Esquema: $p\to q,p\models q$.

| $p$ | $q$ | $p\to q$ | ¿Todas las premisas verdaderas? | ¿Conclusión falsa? |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Sí | No |
| 1 | 0 | 0 | No | Sí |
| 0 | 1 | 1 | No | No |
| 0 | 0 | 1 | No | Sí |

**Justificación:** un argumento es válido si ninguna valuación hace verdaderas conjuntamente sus premisas y falsa su conclusión. La única fila que satisface ambas premisas es la primera y en ella $q$ es verdadera. Las otras filas no son contramodelos porque incumplen alguna premisa. Por tanto, el argumento es válido.

No decimos que el argumento sea inválido porque la conclusión es falsa en alguna fila. Esa fila sólo importa como contramodelo si también satisface todas las premisas.

### Ejemplo: argumento inválido

«Si estudio, comprendo el tema. Comprendo el tema. Por tanto, estudio». Con el mismo diccionario, el esquema es $p\to q,q\models p$. La fila $p=0,q=1$ hace verdaderas ambas premisas y falsa la conclusión. Es un contramodelo; por tanto la inferencia es inválida. Se trata de afirmación del consecuente.

La explicación no depende de si en la vida real se puede comprender sin estudiar. La formalización conserva la estructura relevante, y la valuación demuestra que esa estructura admite el caso prohibido.

### Qué escribir cuando el ejercicio exige justificar

1. Definir el diccionario, si el argumento está en lenguaje natural.
2. Presentar premisas y conclusión formalizadas sin cambiar su alcance.
3. Indicar el criterio semántico de validez.
4. Mostrar cómo los casos examinados cumplen o incumplen ese criterio.
5. Concluir válido/inválido. Si además se pregunta por derivabilidad, añadir el metateorema que permite el paso.

### Ejemplo: «sólo si» y una formalización que cambia la respuesta

«Me inscribo sólo si pago. Me inscribo. Por tanto, pago». Sea $p$ = me inscribo y $q$ = pago. «Sólo si» introduce una condición necesaria: la primera premisa es $p\to q$. El argumento es $p\to q,p\models q$, válido por modus ponens. Si todas las premisas son verdaderas, $p=1$; para que el condicional sea verdadero, $q$ debe valer 1.

Si la segunda premisa fuera «Pago» y la conclusión «Me inscribo», el argumento sería $p\to q,q\models p$. Es inválido por $p=0,q=1$. Pagar es necesario para inscribirse según la premisa, pero no se afirmó que fuera suficiente.

### Ejemplo: silogismo disyuntivo y disyunción inclusiva

«Estudio en casa o en la biblioteca. No estudio en casa. Por tanto, estudio en la biblioteca». Con $p$ = estudio en casa, $q$ = estudio en la biblioteca, queda $p\lor q,\neg p\models q$. Si $\neg p$ es verdadera, $p=0$; para que $p\lor q$ sea verdadera, $q=1$. Es válido. En cambio, de $p\lor q,p$ no se sigue $\neg q$: $p=q=1$ satisface las premisas y refuta la conclusión. La disyunción clásica permite que ambos miembros sean verdaderos.

## B8. Satisfacibilidad, consistencia y leyes lógicas

**Primero identificá el cuantificador:** «algún modelo» define satisfacibilidad; «todos» define validez; «ninguno» define insatisfacibilidad.

| Caso semántico | Ejemplo | Lectura sintáctica en el cálculo clásico correcto y completo |
| --- | --- | --- |
| Verdadera en todos los modelos | $p\lor\neg p$ | Es un teorema: se prueba sin premisas abiertas |
| Verdadera en algunos y falsa en otros | $p$ | No es teorema ni lo es su negación |
| Falsa en todos los modelos | $p\land\neg p$ | Como premisa permite derivar contradicción y, por explosión, cualquier fórmula |

**Satisfacible no equivale a contingente:** una tautología también es satisfacible. **No válida no equivale a contradictoria:** $p$ no es válida y sin embargo tiene modelos.

Si aparece «consistencia semántica», se usa como satisfacibilidad. Distinguí: satisfacibilidad = existencia de modelo; consistencia sintáctica = imposibilidad de derivar contradicción. Su equivalencia depende de las propiedades del cálculo.

### Una ley lógica puede probarse usando supuestos temporales

Para demostrar $\vdash p\to p$, suponemos $p$, la reiteramos y descargamos la suposición mediante introducción del condicional. La prueba contiene una suposición, pero la conclusión no depende de una premisa abierta. «Sin premisas» no significa «sin ninguna suposición en ningún momento».

### Modelo y consistencia: explicación completa

Sea $\Gamma=\{p\lor q,\neg p\}$. La valuación $p=0,q=1$ satisface ambas fórmulas. Si hubiera una derivación de $\bot$ desde $\Gamma$, por corrección ese mismo modelo tendría que satisfacer $\bot$, imposible. Luego $\Gamma$ es consistente.

Para el paso inverso, si $\Gamma$ es consistente y no tuviera modelos, tendríamos $\Gamma\models\bot$ por vacuidad. Completitud implicaría $\Gamma\vdash\bot$, contradicción. Luego existe un modelo. Estas son aplicaciones de los metateoremas; no constituyen una prueba independiente de completitud.

### Ejemplo: conjunto consistente, ampliación inconsistente

Sea $\Gamma=\{p\to q,\neg q\}$. Tiene un modelo con $p=q=0$, luego es consistente por corrección. Además, $\Gamma\models\neg p$: cualquier modelo de $\Gamma$ tiene $q=0$, y para satisfacer $p\to q$ debe tener $p=0$.

Al agregar $p$, el conjunto $\Delta=\Gamma\cup\{p\}$ es inconsistente: de $p$ y $p\to q$ obtenemos $q$ y, junto con $\neg q$, contradicción. Monotonía mantiene las consecuencias anteriores, incluida $\neg p$; no mantiene la consistencia.

### Ejemplo: verdad lógica y teorema

$\neg(p\land\neg p)$ es una tautología: $p\land\neg p$ vale 0 en ambas valuaciones de $p$. Por completitud, tiene una prueba sin premisas. En una prueba directa se supone temporalmente $p\land\neg p$, se extraen $p$ y $\neg p$, se obtiene contradicción y se descarga la suposición por introducción de la negación. La existencia de esa suposición temporal no impide que el resultado sea un teorema.

## B9. La pregunta decisiva: por qué no alcanza la sustitución

La semántica por sustitución trabaja con instancias obtenidas al reemplazar variables por nombres. Para que esas instancias cubran el dominio, **cada objeto debe tener al menos un nombre**. Puede haber más de un nombre para el mismo objeto; lo indispensable es que no queden objetos sin nombrar.

### Cómo resolver un ejercicio por sustitución

1. Escribí el dominio, los nombres y sus denotaciones. Verificá que **cada objeto tenga algún nombre**.
2. Para $\forall xA$, evaluá todas las instancias con nombres: todas deben ser verdaderas. Para $\exists xA$, alcanza una instancia verdadera.
3. Evaluá cada fórmula atómica según la extensión del predicado; después aplicá las conectivas.
4. En cuantificadores anidados, respetá el orden. En $\forall x\exists y$, el nombre elegido para $y$ puede cambiar con $x$. En $\exists y\forall x$, debe funcionar un mismo nombre de $y$ para todos los $x$.
5. Concluí y señalá el testigo o el contraejemplo. Si no todos los objetos están nombrados, ese procedimiento no garantiza la evaluación objetual correcta.

**Ejemplo completo.** $D=\{1,2\}$, $I(a)=1$, $I(b)=2$ y $I(R)=\{(1,2),(2,1)\}$. Los nombres cubren el dominio. Por la extensión de $R$, $Raa=0$, $Rab=1$, $Rba=1$ y $Rbb=0$.

| Fórmula | Sustitución sobre este dominio | Resultado y razón |
| --- | --- | --- |
| $\forall x\exists yRxy$ | $(Raa\lor Rab)\land(Rba\lor Rbb)$ | $(0\lor1)\land(1\lor0)=1$. Para $a$ sirve $b$; para $b$ sirve $a$ |
| $\exists y\forall xRxy$ | $(Raa\land Rba)\lor(Rab\land Rbb)$ | $(0\land1)\lor(1\land0)=0$. Ni $a$ ni $b$ sirven como único segundo término para todos |

**Frase de cierre:** «La primera es verdadera porque cada objeto tiene algún objeto con el que se relaciona. La segunda es falsa porque no hay un mismo objeto con el que se relacionen todos. El orden de cuantificadores cambia la condición».

### Contraejemplo mínimo: un objeto sin nombre

Tomemos un lenguaje cuya única constante es $a$. Sea $D=\{1,2\}$, $I(a)=1$ e $I(P)=\{1\}$. La única instancia con nombre disponible, $Pa$, es verdadera. Pero $\forall xPx$ es falsa porque 2 no pertenece a la extensión de $P$. Revisar todas las instancias con nombres no revisó todos los objetos.

El problema también afecta al existencial. Si en la misma estructura cambiamos $I(P)$ por $\{2\}$, entonces $\exists xPx$ es verdadera, aunque la única instancia $Pa$ sea falsa. Un testigo sin nombre puede hacer verdadero el existencial.

| Qué se evalúa | Con $P^M=\{1\}$ | Con $P^M=\{2\}$ |
| --- | --- | --- |
| Instancia $Pa$ | Verdadera | Falsa |
| Universal objetual $\forall xPx$ | Falso por 2 | Falso por 1 |
| Existencial objetual $\exists xPx$ | Verdadero por 1 | Verdadero por 2, aunque 2 no tenga nombre |

**La condición exacta:** la interpretación de las constantes debe cubrir el dominio, es decir, para todo $d\in D$ debe existir una constante $c$ tal que $I(c)=d$. No se exige una correspondencia uno a uno. Tener constantes distintas no garantiza que nombren objetos distintos.

<div class="concept-map" role="img" aria-label="Un objeto sin nombre puede ser alcanzado por una asignación">
<div class="map-title">OBJETO SIN NOMBRE: QUÉ CASO QUEDA AFUERA</div>
<div class="map-row"><div class="map-box"><strong>Único nombre: $a$</strong><div>$I(a)=1$</div><small>Sustituir da $Pa$: verdadera</small></div><div class="map-arrow">→</div><div class="map-box"><strong>Objeto 1</strong><div>$1\in P^M$</div><small>Queda cubierto</small></div></div>
<div class="map-row"><div class="map-box"><strong>Variante de asignación</strong><div>$g[x/2]$</div><small>Permite evaluar $Px$ en 2</small></div><div class="map-arrow">→</div><div class="map-box"><strong>Objeto 2: sin nombre</strong><div>$2\notin P^M$</div><small>Refuta $\forall xPx$</small></div></div>
<div class="map-note">Dominio: {1, 2}. La sustitución disponible sólo mira 1; la cláusula universal exige también el objeto 2.</div>
</div>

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

No hay que cambiar el dominio ni la interpretación de los predicados. No se sustituye necesariamente una variable por una constante escrita. Se cambia su valor semántico. Las variables funcionan como «nombres temporarios»: la asignación es una función matemática, no una operación de bautizar permanentemente todos los objetos.

### Respuesta breve, completa y adaptable

«La semántica sustitucional evalúa cuantificadores mediante instancias con nombres. Ese procedimiento necesita que todos los objetos del dominio estén nombrados. Si hay objetos sin nombre, las instancias pueden omitir un contraejemplo al universal o un testigo del existencial. En un lenguaje numerable no se puede garantizar la cobertura de todo dominio no numerable. La semántica por asignaciones evita esa limitación: evalúa el cuerpo de la fórmula con variantes de una asignación que hacen corresponder a la variable cada objeto del dominio, sin exigir una constante que lo nombre».

Para que la respuesta no quede como fórmula memorizada, agregá el dominio de dos objetos del ejemplo y explicá cuál queda fuera de las instancias. Es un caso pequeño que muestra el mecanismo antes de mencionar el argumento general de cardinalidad.

### Ejemplo: tener dos nombres no garantiza cubrir dos objetos

Sea $D=\{1,2\}$, con dos constantes $a,b$, pero $I(a)=I(b)=1$ y $I(P)=\{1\}$. Ambas instancias $Pa$ y $Pb$ son verdaderas. Sin embargo, $\forall xPx$ es falsa por el objeto 2. Contar nombres y objetos no alcanza: hay que verificar qué denota cada nombre.

Si cambiamos a $I(b)=2$, los nombres cubren el dominio y $Pb$ resulta falsa: ahora la revisión sustitucional sí detecta el contraejemplo. La condición es cobertura, no unicidad de nombres.

### Ejemplo: negar cuantificadores al evaluar por sustitución

Sea $D=\{1,2\}$, $I(a)=1$, $I(b)=2$ e $I(P)=\{1\}$. Para $\neg\forall xPx$ calculamos $\neg(Pa\land Pb)=\neg(1\land0)=1$. Para $\exists x\neg Px$, calculamos $\neg Pa\lor\neg Pb=0\lor1=1$: el testigo es $b$.

En cambio, $\forall x\neg Px$ es falsa, porque exige $\neg Pa\land\neg Pb=0\land1=0$. **Negar «todos» da «alguno no», no «ninguno».**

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
