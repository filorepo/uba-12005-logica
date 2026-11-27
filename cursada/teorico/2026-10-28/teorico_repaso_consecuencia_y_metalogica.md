# Lógica — Teórico del 28/10/2026: repaso integrador de consecuencia y metalógica
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | Mié 28/10/26 |
| Tipo | teorico |
| Docente | Eduardo Barrio |
| Tema principal | Propiedades tarskianas y estructurales de la consecuencia; paso de lógica proposicional a lógica de primer orden; corrección, completitud y compacidad; modelos, contramodelos y estrategia metalógica de la prueba de completitud (esquema); decidibilidad y semidecidibilidad |
| Bibliografía mencionada | Gamut (mencionado en clase) |
| Link a la ficha | No identificado |

## Objetivos de la clase
- Repasar las propiedades abstractas (tarskianas) y estructurales de la noción de consecuencia lógica y su justificación conceptual.
- Precisar la noción de prueba (deducción natural), prueba finitaria y su relación con la existencia/ausencia de contramodelos.
- Explicar cómo y por qué se amplía el lenguaje al pasar de la lógica proposicional a la lógica de primer orden: nuevos conectivos, nuevas reglas y la estructura de modelos.
- Presentar la estrategia metalógica de la demostración de completitud (esquema mediante conjuntos maximales consistentes y modelo canónico) y dejar claro qué parte no será evaluada en el parcial.
- Contrastar corrección, completitud y compacidad, y discutir consecuencias conceptuales como decidibilidad/indecidibilidad.

## Mapa conceptual
| Tema | Relación | Nota |
|---|---|---|
| Consecuencia lógica (noción general) | Opera como relación entre conjuntos de fórmulas y fórmulas | Se caracteriza mediante teoría de la prueba y teoría de modelos |
| Propiedades tarskianas | Son condiciones abstractas sobre la relación de consecuencia | Reflexividad, monotonía, transitividad (clausura deductiva) |
| Propiedades estructurales | Permutación, asociatividad, contracción | En la presentación del curso, las premisas son conjuntos; los duplicados no cuentan |
| Lógica proposicional → Lógica de primer orden | Extensión del lenguaje y de la semántica | Nuevas reglas para cuantificadores; modelos como estructuras con dominio e interpretación |
| Prueba (deducción natural) | Secuencia finita de pasos aplicando reglas | Permite definir prueba finitaria y corrección del sistema |
| Contramodelo / modelo | Un contramodelo satisface las premisas y refuta la conclusión; un modelo de un conjunto satisface todas sus fórmulas | Tener algún modelo no es carecer de contramodelos |
| Corrección, completitud, compacidad | Metapropiedades metalógicas | Estrategias de demostración y consecuencias (decidibilidad, semidecidibilidad) |
| Construcción de modelo canónico | Lema de Lindenbaum → conjuntos maximales consistentes → modelo canónico | Esquema de la prueba de completitud; construcción técnica no será evaluada en detalle |

## Desarrollo

### Apertura: carácter integrador y alcance del examen

La clase comienza anunciando dos partes: un repaso de los contenidos que hay que poder utilizar en el parcial y una ampliación final sobre la demostración de completitud. El parcial de teóricos es integrador: no se puede estudiar primer orden olvidando lo aprendido sobre proposicional. El docente compara el crecimiento del lenguaje con capas que se incorporan conservando lo anterior. Los esquemas proposicionales válidos siguen siendo válidos en primer orden, pero hay inferencias válidas cuya estructura cuantificacional no puede capturarse con el análisis puramente proposicional.

La exclusión del detalle de completitud se anuncia al comienzo y se repite antes de la exposición final. También se aclara que no se pedirá una verificación exhaustiva de todas las reglas para demostrar corrección: interesa conocer la estrategia de preservación de verdad. Sobre las propiedades tarskianas, el énfasis está en reconocerlas y explicar cómo se cumplen. La demostración de Cantor sirve de antecedente para comprender la motivación de las asignaciones; no se pide reproducirla en este parcial. Estas exclusiones no eliminan los enunciados y aplicaciones de las metapropiedades del temario.

### 1. Noción de prueba, existencialidad y cancelación de supuestos
#### Definición o idea central
Una prueba es una secuencia finita y ordenada de fórmulas: cada paso es una premisa, un supuesto temporal admitido por el sistema o el resultado de aplicar una regla a pasos o subpruebas anteriores disponibles. En deducción natural también hay que registrar las dependencias y la cancelación de supuestos. La afirmación "existe una prueba de $A$ a partir de $\Gamma$" es un cuantificador existencial sobre el objeto matemático llamado prueba: existe un objeto (la prueba) que es finito y cumple ciertas condiciones de correctitud sintáctica.

#### Puntos didácticos trabajados en clase
- La prueba es un objeto finitario: aunque el conjunto de argumentos válidos sea infinito, cada prueba que certifica una consecuencia particular es finita.
- La cancelación de supuestos: muchas reglas de deducción natural permiten introducir supuestos provisionales que luego se cancelan (por ejemplo, en pruebas por descarga para condicionales o reductio ad absurdum).
- No confundir "existencia de prueba" con "premisas verdaderas de hecho": validez en el sentido sintáctico (tener una prueba) no presupone que las premisas son verdaderas en la realidad; la prueba solo garantiza que si las premisas fueran verdaderas, la conclusión también lo sería.

#### Ejemplo trabajado en clase
El docente recordó la estructura de una prueba sencilla por deducción natural y recalcó el papel de la numeración de pasos y de la cancelación de supuestos en las reglas de introducción/eliminación.

#### Aclaración importante
Cuando se habla de "hay una prueba", se afirma existencia de un objeto matemático finito; no se afirma que alguien la haya escrito o verificado efectivamente.

#### La segunda definición: ausencia de contramodelo

La definición sintáctica afirma que existe cierto objeto: una prueba. La definición semántica puede expresarse como una existencia negada: no existe un contramodelo. En LP, no existe una valuación que asigne 1 a todas las fórmulas de $\Gamma$ y 0 a $A$. El docente subraya que las otras combinaciones de valores no refutan la validez. Un argumento válido puede tener premisas falsas; lo prohibido es que una misma interpretación verifique todas las premisas y haga falsa la conclusión.

La clase insiste en que la numeración de las líneas no es accidental: una prueba es una secuencia, no una bolsa desordenada de fórmulas. A la vez, una descripción que diga que todos los pasos proceden de anteriores queda incompleta, porque también hay premisas y supuestos. Los supuestos temporales deben cancelarse de acuerdo con las reglas; no basta con borrarlos del papel. La relación $\Gamma\vdash A$ registra de qué premisas depende el resultado al concluir la prueba.

### 2. Propiedades tarskianas: reflexividad, monotonía y transitividad
#### Definición o idea central
Las propiedades tarskianas caracterizan la noción de consecuencia tratada en el curso. El docente las presenta como condiciones abstractas y luego contrasta este marco con lógicas no monótonas; no se está afirmando que toda relación estudiada bajo el nombre de lógica las satisfaga. Se enuncian así:

- Reflexividad (identidad): si $A\in\Gamma$ entonces $\Gamma \vdash A$ (o semánticamente, no hay contramodelo que haga verdaderas las premisas y falsa la conclusión cuando la conclusión es una premisa).
- Monotonía: si $\Gamma \vdash B$ entonces $\Gamma\cup\Delta \vdash B$ (agregar premisas no invalida una consecuencia deductiva en lógica clásica).
- Transitividad (cierre bajo consecuencia): si $\Gamma \vdash B$ y $\Delta\cup\lbrace B\rbrace \vdash C$ entonces $\Gamma\cup\Delta\vdash C$.

A partir de una relación con estas propiedades se define el operador de clausura deductiva: a cada conjunto de premisas se le asigna el conjunto de todas sus consecuencias. La relación entre premisas y conclusión y el operador sobre conjuntos están asociados; no son objetos del mismo tipo.

#### Ejemplo trabajado en clase
- Reflexividad: si ya tengo $A$ en las premisas, puedo repetirla en cualquier paso posterior de la prueba.
- Monotonía ilustrada: si de $\Gamma$ se sigue $B$, entonces aun agregando $C$ a $\Gamma$ seguirá $B$. Se destacó la relación con la explosión: en sistemas clásicos, una contradicción en las premisas permite derivar cualquier fórmula por explosión; así la monotonía y la presencia de explosión llevan a que conjuntos contradictorios cierren en todo.

#### Aclaración importante
El docente recalcó que estas propiedades son abstractas y previas a la elección concreta de conectivos o reglas: son requisitos estructurales para una noción de consecuencia "tarskiana". Sin embargo, hay lógicas no clásicas (no monótonas) donde la monotonicidad falla y eso tiene motivaciones aplicativas (bases de datos, razonamiento defeasible).

#### Por qué importa la clausura en una teoría

El docente explica la transitividad mediante el uso de corolarios: si desde los principios de una teoría se demuestra un resultado, y luego ese resultado se usa para demostrar algo más, queremos poder atribuir también esta nueva consecuencia a los principios iniciales. El ejemplo alude a probar un teorema sobre triángulos y luego utilizarlo para obtener otros resultados. Si ese encadenamiento no estuviera permitido, disponer de un teorema no garantizaría que sus aplicaciones siguieran respaldadas por la teoría original.

Por eso una teoría no se considera simplemente una colección desordenada de afirmaciones. Su organización deductiva permite pasar de principios a consecuencias y reutilizar resultados. Las lógicas minimal, intuicionista y clásica mencionadas en el curso pueden diferir en sus reglas y teoremas y, sin embargo, compartir las propiedades tarskianas. No hay que confundir compartir esa estructura general con probar exactamente las mismas fórmulas.

### 3. Propiedades estructurales: permutación, asociatividad y contracción
#### Definición o idea central
En la presentación de la clase, las premisas son conjuntos de fórmulas. Esa elección hace irrelevantes su orden y sus repeticiones:

- Permutación: el orden de las premisas no altera la consecuencia.
- Asociatividad: la agrupación de premisas (por comas) es irrelevante para la consecuencia.
- Contracción: tener dos copias de la misma premisa es equivalente a tener una sola copia (las premisas se tratan, en el nivel más básico, como conjuntos; la repetición no crea nueva fuerza inferencial).

#### Ejemplo trabajado en clase
Se mostró informalmente que estas propiedades se leen como propiedades de la coma que separa premisas: la coma se interpreta, en la lógica clásica, como conjunción (conmutativa, asociativa y permutable), de modo que la estructura de conjuntos de premisas induce estas propiedades.

#### Aclaración importante
El docente distingue las propiedades tarskianas de estas otras propiedades estructurales. La distinción clasificatoria no es una demostración de independencia lógica entre ellas. Todas describen el comportamiento de los contextos de premisas sin depender de la forma interna de una conectiva particular.

#### Contracción y eliminación de una premisa distinta

El contraste del pizarrón es entre $A,A\vdash B$ y $A,C\vdash B$. En el primer caso, contraer las dos apariciones de $A$ conserva el mismo conjunto de premisas. En el segundo, no está autorizado concluir $A\vdash B$: $C$ puede estar cumpliendo un papel indispensable. La propiedad no dice que las premisas sean prescindibles, sino que la repetición del mismo elemento no produce otro conjunto.

Permutar premisas tampoco autoriza a desordenar una derivación. La clase señala que un supuesto debe abrirse antes de cancelarse y que las referencias de la prueba conservan una organización. La indiferencia al orden corresponde al contexto de premisas, no a la dependencia entre pasos. La comparación de las comas con la conjunción expresa que las premisas se toman conjuntamente; no identifica literalmente una coma metalingüística con una conectiva del lenguaje.

### 4. Paso de lógica proposicional a lógica de primer orden: nuevas reglas y estructura del modelo
#### Definición o idea central
Al introducir cuantificadores en la lógica de primer orden se extiende tanto la sintaxis (más reglas) como la semántica (modelos más ricos). En deducción natural aparecen cuatro reglas nuevas asociadas a los cuantificadores (introducción y eliminación para $\forall$ y $\exists$), y los modelos dejan de ser meras valuaciones booleanas para convertirse en estructuras formales.

#### Elementos de la estructura de un modelo de primer orden
- Un dominio no vacío $D$ (conjunto de objetos).
- Una interpretación $I$ de los símbolos no lógicos: las constantes denotan objetos del dominio y los predicados se interpretan mediante sus extensiones. La estructura se presenta como el par $M=\langle D,I\rangle$.
- Para evaluar fórmulas, una función de asignación (denotada en clase por $g$) que asigna a variables elementos de $D$; esta función es un objeto matemático y no tiene temporalidad: es una función total sobre el conjunto de variables con valores en $D$.

#### Distinción entre modelos por sustitución y por asignación
- Modelos por sustitución: se razona sustituyendo variables por constantes/nombres del lenguaje; requieren suficientes constantes para nombrar objetos del dominio.
- Modelos por asignación: la verdad de fórmulas con variables libres se evalúa respecto de asignaciones $g$ que mapean variables a objetos del dominio. Esta distinción es importante teórica y práctica: en prácticos suelen construirse modelos por sustitución (más concretos y manejables), mientras que la semántica general usa asignaciones.

#### Ejemplo trabajado en clase: $P(a)$
- Interpretación 1: tomar $a$ como el número $2$ y $P$ como el predicado "ser par", sobre el dominio $\mathbb{N}$; entonces $P(a)$ es verdadera en ese modelo.
- Interpretación 2: tomar $a$ como "Eduardo" y $P$ como "ser alumno del curso"; el docente, que no es alumno de ese curso, da así una interpretación en que $P(a)$ es falsa. El docente subrayó que esto ilustra la diferencia entre verdad en un modelo (satisfacibilidad) y verdad lógica (no existir contramodelo).

#### Aclaración importante
No confundir la existencia de un modelo que satisfaga una fórmula con la no existencia de contramodelos: una fórmula es lógicamente válida si no existe ningún contramodelo que la haga falsa; es diferente (más fuerte) que ser satisfacible en algún modelo.

#### La función de asignación no es un recorrido temporal

Al explicar $g[x/d]$, el docente parte de asignar a la variable un objeto del dominio y evaluar el predicado respecto de ese objeto. El universal exige que el cuerpo sea verdadero para todas las variantes relevantes; el existencial exige que lo sea para alguna. Una dificultad de los estudiantes consiste en imaginar que la función tiene que visitar primero 1, luego 2, después 3, esperando físicamente a completar ese recorrido. La respuesta es que una función matemática no se define por una ejecución temporal. La suma está definida para pares de números aunque nadie haya efectuado todas las sumas posibles; del mismo modo se puede definir la evaluación sin haber calculado cada caso.

La distinción entre sustitución y asignación se vuelve decisiva cuando no hay suficientes nombres para los objetos del dominio. La sustitución reemplaza una variable por una constante del lenguaje. La asignación relaciona variables con objetos sin requerir un nombre para cada uno. El docente conecta esta motivación con dominios infinitos de diferentes tamaños y con la discusión previa de Cantor. Para el lenguaje numerable considerado, no es posible nombrar todos los elementos de un dominio no numerable. La función de asignación permite formular las condiciones de verdad aun en esa situación.

Nota editorial: la motivación cardinal no debe reducirse a la expresión rápida «tener infinitos dígitos». Lo relevante es si el conjunto puede enumerarse mediante los naturales. La clase no desarrolla aquí nuevamente la demostración de Cantor.

#### No se refuta la aritmética al cambiar la interpretación

Una intervención pregunta si el contramodelo del ejemplo del número 2 demostraría que 2 no es par. El docente distingue la fórmula $Pa$ de la interpretación particular que le asignó significado aritmético. En el primer modelo, $a$ denota 2 y $P$ se interpreta por el conjunto de los pares. Para mostrar que la forma $Pa$ no es una verdad lógica se cambia la interpretación: ahora $a$ denota al docente y $P$ a los alumnos del curso. La fórmula resulta falsa porque el docente no pertenece a esa extensión. No se cambió un hecho aritmético dentro del primer modelo: se mostró que la misma forma puede tener otro valor en otra interpretación.

### 5. Verdades lógicas, prueba indirecta y prueba por contramodelo
#### Definición o idea central
- Verdadera en un modelo: la fórmula recibe valor verdad 1 en esa estructura concreta.
- Verdaderamente lógica (lógicamente válida): la fórmula es verdadera en todas las estructuras posibles (no existe contramodelo).
- Estrategia usual para probar validez: una prueba indirecta supone que existe un contramodelo y muestra que esa suposición lleva a contradicción.

#### Ejemplo y argumentación presentada
Para probar que una fórmula $A$ es lógicamente válida se puede suponer que existe una estructura y asignación que la hacen falsa; para un argumento desde $\Gamma$, se supone además que todas las premisas son verdaderas en esa misma interpretación, y luego mostrar que esa suposición conduce a una contradicción. Esa es precisamente la idea de "superpoderes" expuesta por el docente: la posibilidad de probar universalidades sin recorrer explícitamente todos los modelos, sino mediante argumentos metalógicos que capturan la imposibilidad de contramodelos.

#### Aclaración importante
La prueba de completitud sigue esta línea estratégica pero requiere técnicas (Lema de Lindenbaum, conjuntos maximales consistentes, modelo canónico) cuya exposición técnica y completa no será exigida en el parcial; se presentó el esquema y la intuición, no la demostración paso a paso.

#### La prueba general del tercero excluido cuantificado

El ejemplo central es $\forall x(Px\lor\neg Px)$. Si hubiera una estructura y asignación que hicieran falso el universal, habría algún objeto del dominio para el cual la disyunción fuera falsa. Para que una disyunción sea falsa tendrían que ser falsos sus dos miembros. Pero si $Px$ es falsa para ese objeto, $\neg Px$ es verdadera. La situación supuesta es imposible. La prueba no requiere conocer el tamaño del dominio, enumerar todos sus objetos ni elegir cómo se interpreta $P$.

La explicación responde a la sensación de que demostrar una afirmación universal exigiría inspeccionar una cantidad inabarcable de casos. El razonamiento sobre un supuesto contramodelo utiliza condiciones que tendría que satisfacer cualquiera de ellos. Por eso puede excluirlos todos sin recorrerlos individualmente. Este es el sentido de la metáfora docente de los «superpoderes» de la prueba: razonar de manera general mediante definiciones y consecuencias, no disponer de conocimiento empírico de cada objeto.

### 6. Propiedades operacionales y lógicas no monótonas
#### Definición o idea central
Las propiedades operacionales dependen de las constantes lógicas y las reglas concretas del sistema. La explosión, $A,\neg A\vdash B$, involucra la negación y se cumple en la lógica clásica estudiada. El contraste posterior con razonamientos no monótonos trata de la pérdida de consecuencias al agregar información; no hay que identificar esa cuestión con el rechazo de la explosión.

#### Ejemplo y excursus
El docente contrapone la deducción clásica con una generalización cotidiana sobre pájaros que vuelan. Si se usa como regularidad con excepciones, una información nueva acerca de un pájaro que no vuela puede obligar a retirar una conclusión previa. Si se afirma literalmente el universal estricto y luego se encuentra un pájaro que no vuela, en lógica clásica se refuta ese universal; no se ha refutado la monotonía. La excursión muestra por qué se investigan otras nociones de consecuencia.

#### Aclaración importante
Los ejercicios y la evaluación del curso siguen la lógica clásica y monótona; el docente introduce las lógicas no monótonas como perspectiva y motivación para entender cuándo la monotonicidad puede ser inapropiada.

### 7. Infinitud de reglas derivadas vs. base finita; completitud como suficiencia
#### Definición o idea central
Aunque en una presentación de un sistema natural se ofrecen un número finito de reglas básicas (por ejemplo, 8, 10 o 12 según la organización), de esas reglas básicas se derivan infinitas reglas derivadas (esquemas de inferencia) y teoremas del sistema. La completitud afirma que la base finita de reglas es suficiente para derivar todo lo que es semánticamente válido.

#### Argumento y justificación
- ¿Por qué basta un conjunto finito de reglas para generar todas las inferencias válidas? Porque completitud dice precisamente eso: si una fórmula es consecuencia semántica de $\Gamma$ (no existe contramodelo), entonces hay una prueba finita de $A$ a partir de $\Gamma$ usando las reglas del cálculo.
- La corrección garantiza la dirección opuesta: cualquier cosa que tenga prueba es semánticamente consecuencia (las reglas preservan verdad).

#### Aclaración importante
No se exigirá demostrar completitud formalmente en el parcial. Sí se espera entender su enunciado y sus aplicaciones, entre ellas el paso a compacidad mediante corrección y finitud de las pruebas.

#### Imaginar qué pasaría si fallaran las metapropiedades

El docente propone estudiar los condicionales preguntando cómo podrían ser falsos. Si completitud fallara, habría una consecuencia válida sin prueba: las reglas serían insuficientes para obtener todo lo permitido por la semántica. Si corrección fallara, habría una prueba de una inferencia que admite contramodelo: el cálculo permitiría perder verdad al pasar de premisas a conclusión. Estas son fallas diferentes, y entenderlas permite usar las definiciones en vez de sólo copiar dos flechas.

La discusión no pretende resolver una teoría filosófica general de la verdad. El punto es garantizar su preservación bajo los pasos inferenciales: si las premisas tienen la propiedad relevante de ser verdaderas, la conclusión la hereda. De ninguna manera se afirma que toda conclusión obtenida sea verdadera de hecho, con independencia de las premisas. El docente vuelve sobre esta condición para evitar la identificación entre argumentar válidamente y simplemente enunciar una conclusión verdadera.

#### Practicar resultados metalógicos

La clase recuerda el resultado: si $\models A\to B$ y $\models A$, entonces $\models B$. Se describe como clausura de la tautologicidad bajo modus ponens. No basta reconocer una forma de deducción natural: hay que usar además las definiciones que explican qué significa que el antecedente y el condicional sean tautologías. La recomendación es tomar inferencias válidas conocidas y reconstruir pruebas de sus versiones metalógicas, de manera directa o suponiendo un contraejemplo y mostrando que no puede darse.

El énfasis es práctico: no haber hecho este tipo de ejercicios deja sin entrenar una destreza que puede exigirse en la evaluación. Se pide entender qué se conserva, qué hipótesis están disponibles y por qué la conclusión se cumple para una valuación o modelo arbitrario. El objetivo no es memorizar una frase sobre «propiedades metalógicas» sino poder realizar el razonamiento que la respalda.

### 8. Corrección, completitud y compacidad (estrategias y consecuencias)
#### Definición o idea central
- Corrección: si $\Gamma \vdash A$ entonces $\Gamma \models A$ (todas las pruebas inducen verdades semánticas).
- Completitud: si $\Gamma \models A$ entonces $\Gamma \vdash A$ (todas las consecuencias semánticas tienen una prueba sintáctica).
- Compacidad: si cada subsistema finito de $\Gamma$ tiene modelo entonces $\Gamma$ tiene modelo; equivalentemente, si $\Gamma \models A$ entonces existe $\Gamma_0\subseteq\Gamma$ finito tal que $\Gamma_0\models A$.

#### Prueba conceptual de compacidad
Dado que las pruebas son finitas por definición (cada prueba utiliza un número finito de premisas), completitud + corrección implican compacidad: si $\Gamma\models A$, por completitud existe una prueba finita que usa sólo un subconjunto finito $\Gamma_0$ de $\Gamma$, luego por corrección $\Gamma_0\models A$. Así se obtiene que cada consecuencia semántica tiene un soporte finito de premisas; esto no da un algoritmo de decisión.

#### Aclaración importante
La compacidad es una propiedad semántica derivada de la finitud de pruebas y de la equivalencia sintáctico-semántica establecida por completitud y corrección.

### 9. Decidibilidad: proposicional vs. primer orden; semidecidibilidad e indecidibilidad
#### Definición o idea central
- Un problema (p. ej. la validez de fórmulas) es decidible si existe un algoritmo que para cualquier entrada da respuesta "sí" o "no" en tiempo finito.
- La lógica proposicional es decidible: hay procedimientos efectivos (tablas de verdad, algoritmos de satisfacibilidad) que determinan validez en tiempo finito para cada fórmula.
- La lógica de primer orden es semidecidible (recursivamente enumerable) en la dirección de validez: si una fórmula es válida (o una consecuencia es verdadera), el procedimiento (buscar pruebas) eventualmente terminará y lo demostrará; pero no existe algoritmo que en todos los casos diga "no" en tiempo finito cuando la fórmula no es válida. Dicho de otra forma: la validez de la lógica de primer orden es no decidible (indecidible), aunque el conjunto de las fórmulas demostrables es recursivamente enumerable.

#### Analogía y referencia informal
El docente comparó con el problema de parada (halting problem): hay programas que, al intentar decidir si otro programa termina o no, pueden no terminar; análogamente, un procedimiento sintáctico que busca pruebas en lógica de primer orden se detendrá si hay prueba, pero puede correr indefinidamente si no la hay.

#### Aclaración importante
No se exige ni se ofrece en la clase una demostración completa del teorema de indecidibilidad de la lógica de primer orden; se utilizó la analogía del programa que no termina para motivar la idea de indecidibilidad.

#### Cómo estudiar estos conceptos

El docente distingue leer el libro de estudiar activamente. Leer permite familiarizarse con los términos, pero después hay que interrogar las definiciones: para qué sirven, qué pasaría si una propiedad no se cumpliera, cómo se relaciona con otras y qué permite demostrar. La capacidad de discutir y explicar a otra persona funciona como comprobación: una sensación privada de comprensión puede desaparecer al intentar reconstruir el argumento en palabras precisas.

La comparación con aprender un juego apunta al vocabulario técnico. «Validez», «consecuencia», «modelo» y «prueba» tienen reglas de uso que no se reemplazan por impresiones de plausibilidad o por el gusto por una conclusión. En particular, para fórmulas de LPO el libro usa «universalmente válida» donde en LP se habla de tautología; para argumentos, la validez exige la imposibilidad de premisas verdaderas y conclusión falsa. La práctica consiste también en saber de cuál de estos objetos se está hablando.

### 10. Esquema de la prueba de completitud (Lindenbaum, maximales, modelo canónico) — exposición conceptual y límites
#### Definición o idea central
La prueba de completitud se organiza mediante una reducción semántica a la existencia de modelos de conjuntos maximales consistentes:

1. Reducir la afirmación "si $\Gamma\models A$ entonces $\Gamma\vdash A$" a la afirmación equivalente "si $\Gamma\not\vdash A$ entonces $\Gamma\not\models A$" (contrapositiva de la implicación).
2. Considerar el conjunto $\Gamma\cup\lbrace \neg A\rbrace $; si éste es consistente (no deriva una contradicción), entonces por el Lema de Lindenbaum se puede extenderlo a un conjunto maximal consistente $\Delta$.
3. Construir un modelo que satisfaga el conjunto maximal. La clase describe esta idea mediante la asignación de verdad a sus miembros; no proporciona una construcción completa del dominio y la interpretación para primer orden.
4. Mostrar que ese modelo canónico satisface $\Gamma$ y hace falsa a $A$, por lo que $\Gamma\not\models A$.

#### Lo explicitado en clase
- Se presentó el método de extender recursivamente un conjunto consistente añadiendo, fórmula por fórmula, o la fórmula o su negación, con la condición de preservar consistencia; esa extensión recursiva produce, por la elección adecuada, un conjunto maximal consistente.
- Se mencionó el lema de Lindenbaum como la garantía de que todo conjunto consistente puede extenderse a un maximal consistente.
- La construcción del modelo canónico fue descrita en términos intuitivos: asignarle valor 1 a las fórmulas que forman parte del maximal consistente, y usar esa base para definir interpretación y asignaciones. El docente subrayó que la descripción que dio es esquemática y que la prueba técnica completa (verificación de que todas las cláusulas semánticas se satisfacen) es larga y no será evaluada.

#### Aclaración importante
El tramo final se introduce expresamente como ampliación fuera del parcial. Hay que distinguir esa construcción técnica del conocimiento evaluable de qué afirma completitud y para qué se utiliza. La exposición no desarrolla todos los pasos de una construcción de modelos de primer orden.

#### Consistencia, extensión y modelo del conjunto original

La maniobra conceptual final relaciona $\Gamma\models A$ con que $\Gamma\cup\lbrace \neg A\rbrace $ no tenga modelo. Si un modelo satisficiera ese conjunto, haría verdaderas las premisas y falsa la conclusión, exactamente lo que la validez excluye. En el plano sintáctico, derivar una contradicción desde las premisas más la negación de la conclusión permite recuperar la conclusión mediante la negación clásica. La estrategia concentra entonces el esfuerzo en mostrar que todo conjunto consistente tiene modelo.

La ampliación a un conjunto maximal se presenta mediante una analogía: resolver una dificultad del conjunto original pasando a una construcción más amplia con propiedades adicionales. Si se consigue un modelo del conjunto ampliado, ese mismo modelo satisface la parte original. No hace falta atribuir al conjunto inicial toda la estructura de la extensión desde el comienzo.

El docente ilustra que puede haber diferentes extensiones consistentes. Una fórmula independiente del punto de partida puede agregarse, o puede agregarse su negación en otra extensión; ambas no pueden incorporarse juntas conservando consistencia. En cambio, si están $P$ y $P\to Q$, agregar $\neg Q$ produciría contradicción. La extensión debe respetar las consecuencias ya impuestas por sus miembros. «Maximal» significa que ninguna fórmula nueva puede añadirse sin perder consistencia, no que exista una única extensión posible.

El lema de Lindenbaum garantiza la extensión maximal consistente. El modelo canónico aparece como el modelo construido para satisfacerla. El docente reitera que está ofreciendo una descripción breve de una demostración que exige mucho más desarrollo técnico. Nota editorial: asignar informalmente verdad a los miembros de un conjunto no sustituye la verificación de todas las cláusulas semánticas de un modelo de primer orden; la exposición final no contiene esa verificación completa.

## Distinciones fundamentales
- verdad en un modelo / validez lógica: verdad en un modelo = satisfacibilidad en esa estructura concreta; validez lógica = verdad en todas las estructuras (no existe contramodelo).
- forma / materia: la noción de consecuencia es formal y preserva verdad por forma, no por contenido particular de las fórmulas.
- sintaxis / semántica: sintaxis = pruebas, reglas y derivaciones; semántica = modelos, interpretaciones y asignaciones.
- lenguaje natural / lenguaje formal: los predicados del lenguaje natural se formalizan como predicados y funciones; la formalización requiere cuidado para evitar ambigüedades.
- razonamiento deductivo / razonamiento no deductivo: deductivo = preservación de verdad (en sistemas clásicos por corrección), no deductivo = posibilidad de derrotabilidad ante nueva información.

## Ejemplos centrales de la clase
Ejemplo 1 — Pa con $a$ como 2

1. Enunciado: $P(a)$.
2. Concepto ilustrado: diferencia entre verdad en un modelo y validez lógica.
3. Análisis del docente: interpretar $a$ como el número 2 y $P$ como "ser par" en el dominio $\mathbb{N}$ hace a $P(a)$ verdadera en ese modelo; otra interpretación (por ejemplo, $a$ = Eduardo, $P$ = "ser alumno") puede cambiar la verdad.
4. Error frecuente: confundir que porque $P(a)$ es verdadera en algún modelo implica que $P(a)$ es lógicamente verdadera.

Ejemplo 2 — fórmula clásica de la ley del tercero excluido cuantificada

1. Enunciado: $\forall x\,(P(x)\lor\neg P(x))$.
2. Concepto ilustrado: verdad lógica por cuantificación universal sobre el dominio y el papel de la no existencia de contramodelos.
3. Análisis del docente: en semántica clásica y dominios no vacíos, para cada $d\in D$, la disyunción $Px\lor\neg Px$ es verdadera bajo $g[x/d]$, por lo que la universal es verdadera en cualquier estructura; la manera de probar universalidades es mostrar ausencia de contramodelos.
4. Error frecuente: confundir esta verdad lógica con verdades empíricas o pensar que la prueba necesita recorrer todos los elementos del dominio de forma temporal.

Ejemplo 3 — tautologías cerradas bajo modus ponens

1. Enunciado: si $\models A\to B$ y $\models A$, entonces $\models B$.
2. Concepto ilustrado: una afirmación metalógica sobre la transmisión de tautologicidad.
3. Análisis del docente: hay que usar las definiciones de valuación y tautología, además del razonamiento inferencial. La clase propone tomar ejercicios válidos de deducción natural y practicar sus versiones metalógicas, en lugar de limitarse a reconocer los símbolos.

Ejemplo 4 — contradicción y explosión

1. Enunciado: $\lbrace A,\neg A\rbrace \vdash B$.
2. Concepto ilustrado: propiedad operacional de la lógica clásica (explosión) y sus implicancias para la monotonía.
3. Análisis del docente: si premisas son contradictorias entonces, en lógica clásica, todo sigue; se contrastó con situaciones de razonamiento no monótono donde nueva información puede derrotar inferencias.

## Aspectos técnicos
- Notación de consecuencia sintáctica: $\Gamma \vdash A$.
- Notación de consecuencia semántica: $\Gamma \models A$.
- Propiedades tarskianas formales:
  - Reflexividad: $\forall A\ (A\in\Gamma \Rightarrow \Gamma\vdash A)$.
  - Monotonía: $(\Gamma\vdash B \Rightarrow \Gamma\cup\Delta\vdash B)$.
  - Transitividad (cierre): $(\Gamma\vdash B \land \Delta\cup\lbrace B\rbrace \vdash C) \Rightarrow \Gamma\cup\Delta\vdash C$.

- Compacidad (forma semántica): si $\Gamma \models A$ entonces existe $\Gamma_0\subseteq\Gamma$ finito tal que $\Gamma_0\models A$.
- Corrección: $\Gamma\vdash A \Rightarrow \Gamma\models A$.
- Completitud: $\Gamma\models A \Rightarrow \Gamma\vdash A$.
- Notas sobre cuantificadores en deducción natural: aparecen reglas de introducción y eliminación para $\forall$ y $\exists$; en la práctica hay condiciones (restricciones sobre variables libres, ocurrencia de nombres nuevos) que garantizan corrección de dichas reglas.

Ejemplo de fórmula y su análisis semántico en KaTeX:

- Validez de ley del tercero excluido en forma atómica por cuantificación: $$\models \forall x\,(P(x)\lor\neg P(x)).$$
Para cualquier estructura y cualquier $d\in D$, bajo la asignación $g[x/d]$ la fórmula $Px$ es verdadera o falsa; en ambos casos $Px\lor\neg Px$ es verdadera. Luego el universal es verdadero. El objeto $d$ no necesita tener un nombre en el lenguaje.

## Alcance filosófico
- Elección del sistema lógico: la lógica clásica se justifica por la preservación de verdad bajo sus reglas operacionales y por las propiedades tarskianas que garantizan clausura deductiva; no obstante, la elección de una lógica depende de los compromisos epistemológicos y del dominio de aplicación (bases de datos, razonamiento defeasible, etc.).
- Funciones y finitud humana: el docente enfatizó que una función matemática no es un recorrido temporal y que una prueba general permite razonar sobre estructuras que no podemos inspeccionar una por una.
- La lógica no es solo técnica: la práctica lógica forma vocabulario y disciplina conceptual; aprender lógica es aprender a jugar un juego con reglas y una jerga técnica que permite comunicarse con expertos.
- Límites del sistema: la completitud y corrección aseguran suficiencia sintáctica frente a semántica, pero la indecidibilidad de la lógica de primer orden indica límites computacionales en la verificación automática de validez.

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Pruebas metalógicas y completitud | Gamut (mencionado en clase) |

## Qué conviene saber después de esta clase
Checklist breve:

- [ ] Expresar con precisión la diferencia entre $\Gamma\vdash A$ y $\Gamma\models A$.
- [ ] Señalar y explicar las propiedades tarskianas: reflexividad, monotonía y transitividad.
- [ ] Identificar y motivar las propiedades estructurales: permutación, asociatividad y contracción.
- [ ] Describir la estructura de un modelo de primer orden: dominio, interpretación, asignación $g$.
- [ ] Explicar la distinción entre modelos por sustitución y por asignación y sus limitaciones.
- [ ] Enunciar las definiciones de corrección, completitud y compacidad y la relación entre ellas.
- [ ] Como ampliación fuera del parcial: reconocer el papel de los maximales consistentes y del modelo canónico en el esquema final.
- [ ] Reconocer por qué la lógica proposicional es decidible y por qué la lógica de primer orden no lo es (intuir semidecidibilidad).
- [ ] Aplicar la técnica de contramodelo para mostrar invalidez de argumentos concretos.
- [ ] Conversar y explicar los conceptos a un compañero como prueba de comprensión activa.

## Errores frecuentes
- Confundir "verdad en un modelo" con "verdad lógica" (satisfacibilidad ≠ validez).
- Creer que la existencia de una prueba implica que las premisas son verdaderas en la realidad.
- Asumir que la deducción natural necesita enumerar todos los modelos para probar validez.
- Interpretar funciones de asignación $g$ como procesos temporales o secuenciales en lugar de objetos matemáticos.
- Pensar que porque hay un número finito de reglas básicas no pueden derivarse infinitas reglas derivadas o teoremas.
- Mezclar la noción de validez con la noción de evidencia empírica o verificación factual.

## Preguntas de autoevaluación
1. ¿Cuál es la diferencia formal entre $\Gamma\vdash A$ y $\Gamma\models A$?
2. Escriba las tres propiedades tarskianas y explique con un ejemplo por qué cada una es deseable.
3. ¿En qué sentido la monotonía falla en lógicas no monótonas y por qué eso puede ser útil?
4. Explique qué es un contramodelo y cómo se usa para demostrar invalidez.
5. Explique qué fallaría en un cálculo si no se cumpliera la completitud.
6. ¿Por qué la lógica proposicional es decidible y la de primer orden no?
7. Como ampliación fuera del parcial: ¿qué papel tiene un conjunto maximal consistente en la explicación final?
8. ¿Qué garantiza la corrección del sistema de deducción natural?
9. Explique la diferencia entre modelos por sustitución y modelos por asignación con un ejemplo.
10. ¿Qué consecuencias filosóficas tiene aceptar la semántica de estructuras con dominios infinitos?

## Síntesis final
La clase integradora repasa y enlaza los elementos centrales de la teoría de la consecuencia lógica tanto desde la perspectiva sintáctica como desde la semántica. Se enfatiza que la lógica opera en dos niveles complementarios: la teoría de la prueba (deducción natural con reglas finitas y pruebas finitas) y la teoría de modelos (estructuras con dominios, interpretaciones y asignaciones). Las propiedades tarskianas —reflexividad, monotonía y transitividad— caracterizan la consecuencia estudiada, ya que garantizan que la operación de consecuencia sea un operador de clausura deductiva y que las teorías puedan ser manejadas como estructuras cerradas por consecuencia. Además, se distinguen propiedades estructurales (permutación, asociatividad, contracción) que derivan de interpretar las premisas como colecciones y que son previas a la elección concreta de conectivos.

El paso de la lógica proposicional a la lógica de primer orden implica tanto la introducción de nuevas reglas (dos por cuantificador en deducción natural) como una semántica más rica: modelos compuestos por un dominio no vacío, funciones de interpretación y funciones de asignación $g$. Esta semántica permite representar y evaluar fórmulas sobre dominios potencialmente infinitos y no numerables; la comprensión de funciones como objetos matemáticos y no procesos temporales fue subrayada mediante las variantes de una asignación que asignan a una variable cada objeto del dominio.

A nivel metalógico se conectan corrección y completitud: corrección garantiza que las derivaciones preserven verdad desde sus premisas; completitud asegura que toda consecuencia semántica tenga una derivación. Ambas, junto con la finitud de las pruebas, permiten obtener compacidad. Como ampliación final, el docente relaciona la validez con la insatisfacibilidad de $\Gamma\cup\lbrace \neg A\rbrace $ y explica la estrategia de demostrar que todo conjunto consistente tiene modelo. Para ello esboza la extensión de un conjunto consistente a uno maximal consistente y la construcción de su modelo. No se extiende un conjunto insatisfacible a uno consistente. La construcción técnica queda fuera del parcial; los enunciados y usos de las metapropiedades sí forman parte del repaso evaluable.

Finalmente se discutieron las diferencias computacionales entre los dos niveles: la lógica proposicional es decidible (procedimientos efectivos como tablas de verdad), mientras que la validez general de primer orden es indecidible aunque recursivamente enumerable; la búsqueda de pruebas puede terminar si hay una demostración, pero no existe algoritmo que siempre diga "no" en tiempo finito cuando no la hay. Concluye la clase una recomendación pedagógica: más allá de leer, el aprendizaje exige práctica (ejercicios de modelos por sustitución en prácticos), discusión con pares y la capacidad de explicar conceptos en la jerga técnica para demostrar la adquisición real del juego lógico.

## Glosario
| Término | Definición breve |
|---|---|
| Consecuencia sintáctica ($\vdash$) | Relación entre premisas y conclusión certificada por una prueba finita en un sistema formal. |
| Consecuencia semántica ($\models$) | Relación entre premisas y conclusión que se mantiene en todos los modelos (ausencia de contramodelo). |
| Contramodelo | Estructura que hace verdaderas todas las premisas y falsa la conclusión; prueba de invalidez. |
| Prueba (deducción natural) | Secuencia finita de fórmulas obtenidas por reglas de inferencia que termina en la conclusión. |
| Reflexividad | Si $A\in\Gamma$ entonces $\Gamma\vdash A$. |
| Monotonía | Añadir premisas no invalida consecuencias en lógica clásica. |
| Transitividad | Si $\Gamma\vdash B$ y $\Delta\cup\lbrace B\rbrace \vdash C$ entonces $\Gamma\cup\Delta\vdash C$. |
| Contracción | Repetir una premisa no aumenta el poder inferencial; trata las premisas como conjunto. |
| Permutación / Asociatividad | Propiedades estructurales que hacen irrelevante el orden y agrupamiento de premisas. |
| Modelo canónico | Modelo construido a partir de un conjunto maximal consistente que satisface exactamente las fórmulas de ese conjunto. |
| Lema de Lindenbaum | A partir de cualquier conjunto consistente se puede construir un conjunto maximal consistente que lo extiende. |
| Corrección | Toda fórmula demostrable es semánticamente consecuencia. |
| Completitud | Toda consecuencia semántica es demostrable. |
| Compacidad | Si $\Gamma\models A$ entonces existe $\Gamma_0\subseteq\Gamma$ finito con $\Gamma_0\models A$. |
| Decidibilidad | Existencia de un algoritmo que decide en tiempo finito si una entrada tiene la propiedad. |
| Semidecidibilidad | Existencia de un algoritmo que reconoce las instancias positivas (termina si la respuesta es sí), pero puede no terminar en las negativas. |
