## Problemas nuevos · Fundamentos y sintaxis

### p01 | P01 · Verdad efectiva y validez | §§1.1, 4.2.1 · análisis y contraejemplo

**Consigna.** Se sostiene: «Si premisas y conclusión son verdaderas, el argumento es válido; si la conclusión es falsa, es inválido». Evalúe ambas afirmaciones. Construya ejemplos formales que separen verdad e inferencia y determine qué combinación efectiva sí excluye la validez. Explique qué cambia si las premisas son conjuntamente insatisfacibles.

**Resolución.** Ambas afirmaciones son falsas. `p/q` es inválido: tiene contraejemplo `p=1,q=0`; pero bajo `p=q=1` premisa y conclusión son verdaderas. Por otro lado, `p/p` es válido y bajo `p=0` tiene conclusión falsa. También `p→q,p/q` es válido con `p=q=0`: la primera premisa es verdadera, la segunda falsa y la conclusión falsa. Una fila efectiva con **todas** las premisas verdaderas y conclusión falsa sí prueba invalidez porque ya constituye un contraejemplo.

Si las premisas son insatisfacibles, no hay interpretación que las haga todas verdaderas; por ello implican cualquier conclusión. Así `p,¬p/q` es válido para toda q. Esta validez no lo convierte en una fuente de conclusiones verdaderas en la situación efectiva: sus premisas no pueden aceptarse todas como verdaderas. La definición cuantifica sobre casos admisibles y no evalúa sólo el caso actual.

### p02 | P02 · Condiciones necesarias y suficientes | §§2.2–2.3 · formalización argumentada

**Consigna.** Formalice: «Se habilita el laboratorio sólo si funciona la ventilación. Si hay autorización, se habilita. No se habilita a menos que haya supervisión. Hay autorización, pero no supervisión». Determine si las afirmaciones pueden ser conjuntamente verdaderas y si implican que funciona la ventilación. Indique qué expresa realmente «a menos que».

**Resolución.** Diccionario: h=se habilita, v=funciona la ventilación, a=hay autorización, s=hay supervisión. Las premisas son `h→v`, `a→h`, `¬s→¬h` y `a∧¬s`. La tercera equivale a `h→s`; no a `¬h↔¬s`. De la cuarta se obtienen a y ¬s; de a y `a→h`, h; de ¬s y la tercera, ¬h. Por tanto son conjuntamente insatisfacibles.

Sí implican v. Hay una ruta que no necesita usar la inconsistencia: `a∧¬s` da a, luego h, luego v mediante dos E→. Además, por explosión el conjunto completo implica cualquier fórmula. Conviene distinguir ambas justificaciones: v ya se sigue del subconjunto satisfacible `{h→v,a→h,a∧¬s}`. «No se habilita a menos que haya supervisión» prohíbe habilitar sin supervisión; no asegura que supervisar baste para habilitar. La dirección del condicional es decisiva.

### p03 | P03 · Composicionalidad y límites de las tablas | §§1.2, 2.1–2.2 · explicación con casos

**Consigna.** Un estudiante traduce tanto «A y B» como «A porque B» por `p∧q`, pues en ambos casos afirma A y B. Evalúe la propuesta. Explique por qué la composicionalidad no implica que toda operación semántica sea veritativo-funcional. Analice también «A pero B» y el orden temporal sugerido por «A y luego B».

**Resolución.** La conjunción fija un valor para cada par de valores de sus componentes. «Porque» exige además una relación causal, explicativa o justificativa. A y B pueden ser verdaderas sin que B explique A: «El vidrio se rompió porque recibió un golpe» y «El vidrio se rompió porque dos es par» no quedan equiparadas por la verdad de los componentes. La traducción como conjunción pierde información relevante si esa relación interviene en el argumento.

Composicionalidad exige que el significado del todo dependa de sus partes y su combinación; no exige que esos significados sean únicamente valores 0/1 ni que toda combinación sea una función de esos valores. «Pero» comparte con «y» condiciones veritativas básicas, añadiendo un contraste de uso. «Luego» introduce orden temporal: invertir los miembros puede cambiar lo afirmado sobre la secuencia. La formalización proposicional resulta adecuada sólo para las dependencias veritativas que efectivamente conserva.

### p04 | P04 · Niveles de lenguaje y fuerza lógica | §§1.4–1.6, 2.5 · diagnóstico conceptual

**Consigna.** Clasifique y evalúe: (a) `p↔q`; (b) `⊨(p↔q)`; (c) «“p↔q” es una fórmula»; (d) «Si `V(p)=V(q)=1`, p y q son lógicamente equivalentes». Explique la diferencia entre usar y mencionar una expresión, y por qué el bicondicional no es el signo de equivalencia lógica del metalenguaje.

**Resolución.** (a) es una fórmula del lenguaje objeto, contingente: verdadera con 11 y 00, falsa con 10 y 01. (b) es una afirmación metalingüística de tautologicidad; es falsa, por ejemplo con `p=1,q=0`. (c) menciona una expresión y afirma correctamente su pertenencia a la clase de fórmulas. (d) es falsa: establece coincidencia en una valuación, mientras que equivalencia exige coincidencia en **todas**.

En la presentación del lenguaje formal, los símbolos impresos también pueden funcionar como nombres metalingüísticos de expresiones; no es necesario convertir una fórmula en su propio nombre. La notación `p≡q` afirma equivalencia lógica y no forma una nueva fórmula de LP. C2.T1 conecta niveles: `φ≡ψ` sii `⊨(φ↔ψ)`. La conexión no los identifica. Análogamente, usar «Roma» para hablar de una ciudad y mencionarlo para contar letras atribuye propiedades a objetos distintos.

### p05 | P05 · Gramática, forma lógica y presuposición | §§1.4–1.5 · desarrollo comparativo

**Consigna.** Relacione la crítica de Frege al privilegio del sujeto gramatical, la tesis de Russell sobre la forma engañosa y la respuesta de Strawson al caso del rey de Francia. Explique qué dificultad lógica resuelve cada propuesta y por qué el tratamiento formal del lenguaje natural de Montague no equivale a abandonar la composicionalidad.

**Resolución.** Activa y pasiva pueden invertir sujeto gramatical sin modificar las relaciones afirmadas: quien derrota y quien es derrotado conservan sus posiciones semánticas. Frege representa predicados relacionales con varias posiciones argumentales, sin privilegiar una como sujeto lógico; también representa cuantificación múltiple mediante construcción paso a paso.

Russell señala que una descripción con aspecto de nombre puede sugerir indebidamente que ya designa un objeto. Su análisis de «El F es G» incorpora existencia, unicidad y predicación; si no existe F, la afirmación falla sin postular un objeto inexistente. Strawson distingue afirmar y presuponer: el uso de la descripción presupone referencia; la falla no se trata como una falsedad ordinaria. Sus análisis discrepan sobre la contribución semántica de la existencia.

Montague sostiene la posibilidad de una teoría matemática común para sintaxis y semántica natural y formal. No identifica estructura gramatical superficial con inferencias, ni reduce todo significado a valores de verdad: asigna tipos y reglas de composición precisos. Las tres discusiones muestran por qué analizar forma es más que sustituir palabras por letras.

### p06 | P06 · Construcción, principal y subfórmulas | §2.3 · análisis sintáctico

**Consigna.** Para `F=¬((p→q)∧¬r)↔(q∨p)`, exhiba su construcción, identifique la conectiva principal y enumere las subfórmulas distintas. Decida si `¬r↔q` es una subfórmula y si quitar todos los paréntesis conserva una expresión inequívoca. Distinga ocurrencias de conectivas y tipos de conectivas.

**Resolución.** Comenzar con p,q,r. Formar `p→q`, `¬r` y `q∨p`; de las dos primeras, `(p→q)∧¬r`; negar ese resultado; finalmente unirlo por ↔ con `q∨p`. La principal es ↔, no la primera negación que aparece escrita.

Las subfórmulas distintas son `p,q,r,p→q,¬r,(p→q)∧¬r,¬((p→q)∧¬r),q∨p,F`: nueve. p y q tienen dos ocurrencias cada una; r, una. Hay seis ocurrencias de conectivas: dos negaciones y una de cada →,∧,∨,↔; hay cinco tipos. `¬r↔q` no corresponde a ningún nodo del árbol y no es subfórmula.

Eliminar todos los paréntesis deja indeterminado el alcance de la negación inicial o lo modifica conforme a convenciones usuales. Omitir paréntesis exteriores no es lo mismo que borrar agrupaciones internas. El árbol y la definición inductiva permiten reconstruir inequívocamente qué operación se aplicó en cada paso.

### p07 | P07 · Una propiedad estructural de toda fórmula | §2.3 · inducción estructural

**Consigna.** Sea a(φ) el número de ocurrencias de letras y b(φ) el de conectivas binarias. Demuestre que `a(φ)=b(φ)+1` para toda fórmula del lenguaje proposicional sin constantes 0-arias. Explique por qué contar letras distintas invalidaría el enunciado y qué sucede al incorporar ⊥ como fórmula básica.

**Resolución.** **Base:** para una letra p, `a(p)=1` y `b(p)=0`. **Negación:** si vale la igualdad para ψ, en ¬ψ no cambian a ni b, luego sigue valiendo. **Paso binario:** si vale para ψ y χ, entonces `a(ψ○χ)=a(ψ)+a(χ)=b(ψ)+b(χ)+2`; como `b(ψ○χ)=b(ψ)+b(χ)+1`, resulta `a=b+1`. El cierre de la definición de fórmula garantiza que los casos cubren todas las fórmulas.

La prueba cuenta ocurrencias: `p∧p` contiene dos hojas atómicas pero una sola letra distinta. Contando letras distintas daría `1=2`, falso. Si ⊥ es básica y se siguen contando sólo letras, `a(⊥)=0`, `b(⊥)=0` viola la igualdad. Puede repararse a contando **todas las ocurrencias de fórmulas básicas**, incluidas las constantes. La restricción del vocabulario es parte de las hipótesis, no un detalle dispensable.

### p08 | P08 · Por qué una asignación determina la valuación | §§2.3–2.5 · existencia y unicidad

**Consigna.** Justifique que una asignación de valores a todas las letras admite una única extensión a fórmulas que respete las tablas. Deduzca que agregar letras que no aparecen en φ no altera su valor y que bastan 2ⁿ filas para estudiar una fórmula con n átomos distintos.

**Resolución.** **Existencia:** definir el valor de las básicas por la asignación; para ¬ψ aplicar la función de negación al valor ya definido de ψ; para `ψ○χ`, aplicar la función binaria correspondiente. Toda fórmula se construye en finitos pasos y su descomposición sintáctica es única, de modo que el procedimiento asigna un valor sin conflicto.

**Unicidad:** supongamos V y W extensiones de la misma asignación. Coinciden en letras. Si coinciden en ψ, coinciden en ¬ψ por la misma tabla; si coinciden en ψ y χ, coinciden en `ψ○χ`. Por inducción coinciden en toda fórmula.

La misma prueba localizada muestra que basta concordar en los átomos de φ. Aunque una asignación total incluya infinitas letras, sólo sus restricciones a esos n átomos afectan φ. Hay dos elecciones independientes por átomo, es decir 2ⁿ restricciones. La finitud de la fórmula, no la del lenguaje completo, hace posible la tabla finita.

## Problemas nuevos · Semántica y funciones

### p09 | P09 · Tabla compuesta y clasificación | §2.5 · evaluación completa

**Consigna.** Estudie `F=((p→q)∧(q→r))→(p→r)` mediante tabla de verdad. Explique la única forma posible de falsificar el condicional principal y úsela como una segunda demostración. ¿Qué garantiza el resultado sobre las instancias con fórmulas complejas en lugar de p,q,r?

**Resolución.** A abrevia la conjunción antecedente; B, `p→r`.

| pqr | p→q | q→r | A | B | F |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 111 | 1 | 1 | 1 | 1 | 1 |
| 110 | 1 | 0 | 0 | 0 | 1 |
| 101 | 0 | 1 | 0 | 1 | 1 |
| 100 | 0 | 1 | 0 | 0 | 1 |
| 011 | 1 | 1 | 1 | 1 | 1 |
| 010 | 1 | 0 | 0 | 1 | 1 |
| 001 | 1 | 1 | 1 | 1 | 1 |
| 000 | 1 | 1 | 1 | 1 | 1 |

F es tautología. Si fuera falsa, B sería falsa, luego p=1,r=0, mientras ambas premisas serían verdaderas. `p→q=1` obligaría q=1; `q→r=1` obligaría r=1, contradicción. La imposibilidad elimina **todos** los candidatos a contraejemplo, no sólo una fila.

Por sustitución uniforme, reemplazar letras por cualesquiera fórmulas proposicionales mantiene la tautologicidad; por C4.T13, sustituirlas por oraciones de predicados mantiene validez universal. Algunas combinaciones de valores de las fórmulas sustituidas podrían no realizarse, pero ninguna combinación realizable falsifica el esquema.

### p10 | P10 · Lo que la clasificación de las partes no determina | §2.5 · prueba y refutación

**Consigna.** Suponga que φ y ψ son contingentes. Para cada combinación `φ∧ψ`, `φ∨ψ`, `φ→ψ` y `φ↔ψ`, determine qué clasificaciones son posibles. Justifique las imposibilidades y dé ejemplos para las posibilidades; no suponga independencia de φ y ψ.

**Resolución.** **Conjunción:** puede ser contradicción (`p∧¬p`) o contingencia (`p∧p`); no tautología, porque ésta forzaría a cada componente a ser verdadero en toda V. **Disyunción:** puede ser tautología (`p∨¬p`) o contingencia (`p∨p`); no contradicción, porque una valuación que verifica el contingente φ ya verifica la disyunción.

**Condicional:** puede ser tautología (`p→p`) o contingencia (`p→¬p≡¬p`); no contradicción, pues toda valuación con φ falsa lo hace verdadero, y φ contingente tiene alguna. **Bicondicional:** admite las tres: `p↔p` es tautología; `p↔¬p`, contradicción; `p↔q`, contingencia.

El punto común es que la clasificación individual sólo informa de la existencia de valores para cada parte; no informa cómo se correlacionan bajo una misma valuación. Para determinar una operación entre ellas se requiere precisamente esa relación conjunta. Usar tablas con φ y ψ como si siempre variaran independientemente puede inventar combinaciones imposibles.

### p11 | P11 · Condicional contradictorio y recíprocas | §2.5 · ejercicio 11

**Consigna.** Demuestre que `φ→ψ` es contradictoria sii φ es tautológica y ψ contradictoria. Después evalúe: «Si `φ→ψ` es tautológica, entonces φ es contradictoria o ψ tautológica». Determine qué se obtiene de una tautología condicional cuando sólo se sabe que φ es satisfacible.

**Resolución.** Si el condicional es falso en toda V, la cláusula semántica exige, para cada V, `V(φ)=1` y `V(ψ)=0`. Así φ es tautológica y ψ contradictoria. A la inversa, esas clasificaciones fijan siempre el único patrón que falsifica →, por lo que el condicional es contradictorio.

La afirmación sobre un condicional tautológico es falsa: `p→p` es tautología, con antecedente y consecuente contingentes. La validez del condicional exige la inclusión de modelos de φ entre los de ψ, no que alguno de esos conjuntos sea vacío o universal.

Si además φ es satisfacible, existe una V con φ=1. Por la tautologicidad del condicional, en esa misma V ψ=1; por tanto ψ es satisfacible. No se sigue que ψ sea tautológica: nuevamente `p→p` lo refuta. Indicar expresamente «en esa misma V» evita reemplazar una relación conjunta por dos afirmaciones existenciales desconectadas.

### p12 | P12 · Disyunción tautológica y vocabularios disjuntos | §2.5 · ejercicio 11(iii)

**Consigna.** Demuestre: si φ y ψ no comparten átomos, `φ∨ψ` es tautología sii al menos una de ellas lo es. Muestre por qué la hipótesis es indispensable y qué cambia si se sustituye la disyunción por conjunción.

**Resolución.** Si alguna es tautología, la disyunción vale 1 bajo cualquier V, tengan o no átomos comunes. Para la otra dirección, razonar por contrapositiva: si ninguna es tautología, existen V₁ que falsifica φ y V₂ que falsifica ψ. Como los vocabularios son disjuntos, definir V tomando de V₁ los valores de los átomos de φ y de V₂ los de ψ, y completarla arbitrariamente fuera de ellos. No hay asignaciones incompatibles. Por dependencia exclusiva de los átomos presentes, V falsifica ambas; por tanto falsifica su disyunción.

Sin disjunción de vocabularios, `φ=p`, `ψ=¬p` es contraejemplo: ninguna es tautológica, pero su disyunción sí. Sus valuaciones falsificadoras no se pueden combinar porque exigirían a p valores distintos.

Para conjunción no se necesita la hipótesis: `φ∧ψ` es tautología sii ambas lo son. En toda V, la conjunción es verdadera exactamente cuando lo son sus dos componentes. Este resultado usa cuantificación universal y conjunción, no la combinación de testigos del argumento anterior.

### p13 | P13 · Información como eliminación de posibilidades | §2.5 · acumulación de información

**Consigna.** Sobre p,q,r, parta de todas las valuaciones. Agregue sucesivamente `p∨q`, `p→r` y `¬r`. Liste las posibilidades restantes en cada paso. Determine si la información final implica q y si implica ¬p. Explique qué haría agregar p al final.

**Resolución.** Escribiendo triples pqr, el estado inicial contiene los ocho triples. Después de `p∨q` quedan `{111,110,101,100,011,010}`: se eliminan 001 y 000. Al agregar `p→r`, se eliminan 110 y 100, quedando `{111,101,011,010}`. Finalmente ¬r deja únicamente `{010}`.

El conjunto final implica q y ¬p porque su único modelo tiene q=1,p=0. También implica ¬r, que es una de sus premisas. Esto no significa que cada una de las tres premisas por separado implique q. Lo relevante es la intersección de sus conjuntos de modelos.

Agregar p elimina 010 y deja el conjunto vacío; la información resulta insatisfacible y semánticamente implica cualquier fórmula. Una actualización puede reducir posibilidades o mantenerlas, pero nunca agregar mundos antes excluidos. Una tautología no cambiaría ningún estado; una contradicción lo vaciaría inmediatamente. En el último caso no se ha descrito un mundo sumamente preciso: se ha dejado de describir cualquier mundo posible.

### p14 | P14 · Construir una función de verdad | §2.6 · C2.T5

**Consigna.** Sea f(p,q,r) verdadera exactamente en 101,011,010. Construya su FND canónica y su FNC canónica; simplifique la primera y pruebe que conserva la tabla. Explique cómo adaptar el procedimiento a una función siempre falsa o siempre verdadera.

**Resolución.** Cada fila verdadera produce un mintermino:

`F=(p∧¬q∧r)∨(¬p∧q∧r)∨(¬p∧q∧¬r)`.

Los dos últimos se simplifican a `¬p∧q∧(r∨¬r)`, de modo que `F≡(p∧¬q∧r)∨(¬p∧q)`. El primer disyunto verifica sólo 101; el segundo verifica 011 y 010. No hay otras filas verdaderas.

Las falsas son 111,110,100,001,000. La FNC es la conjunción de:

`(¬p∨¬q∨¬r)`, `(¬p∨¬q∨r)`, `(¬p∨q∨r)`, `(p∨q∨¬r)`, `(p∨q∨r)`.

Cada cláusula excluye precisamente la fila usada para construirla. Por ello la conjunción falla en todas y sólo las filas falsas.

Si la función es siempre falsa, la FND no tiene filas seleccionadas: puede usarse `p∧¬p`. Si siempre verdadera, la FNC no tiene cláusulas: puede usarse `p∨¬p`. Las convenciones de conjunción vacía=⊤ y disyunción vacía=⊥ son abreviaturas, no nuevas letras del lenguaje de partida. El método constituye una prueba de representabilidad general, aunque no de mínima longitud.

### p15 | P15 · Completitud de NOR sin apelar a intuiciones | §2.6 · ejercicio 13

**Consigna.** Usando `φ↓ψ≡¬(φ∨ψ)`, pruebe que `{↓}` es funcionalmente completo. Traduzca `p→q` a una fórmula que contenga sólo ↓. Explique por qué definir únicamente negación no alcanzaría para probar completitud.

**Resolución.** `φ↓φ≡¬(φ∨φ)≡¬φ`. Para disyunción, `(φ↓ψ)↓(φ↓ψ)≡¬¬(φ∨ψ)≡φ∨ψ`. Ya se han expresado con ↓ las dos operaciones de la base completa `{¬,∨}`. Reemplazando recursivamente cada negación y disyunción de una fórmula por esas construcciones, se obtiene una fórmula sólo con ↓ y la misma tabla. Por C2.T5 y la reducción de conjunción, cualquier función de verdad resulta representable.

Como `p→q≡¬p∨q`, tomar `A=(p↓p)↓q`, que expresa `¬(¬p∨q)`. Entonces **`A↓A`** expresa el condicional; sin abreviatura: `((p↓p)↓q)↓((p↓p)↓q)`.

Definir sólo negación no bastaría: las fórmulas hechas de átomos y negaciones dependen de un único átomo y no representan, por ejemplo, una conjunción genuinamente binaria. La prueba necesita recuperar una base ya demostrada completa, o proporcionar directamente un procedimiento que produzca toda tabla.

### p16 | P16 · Cuántas funciones expresa sólo → | §2.6 · ejercicio 14

**Consigna.** Sin constantes veritativas, considere fórmulas con p,q y sólo →. Demuestre que no forman una base completa. Determine además todas sus clases de equivalencia, justificando que su lista no omite fórmulas de mayor longitud.

**Resolución.** Toda fórmula vale 1 bajo `p=q=1`: las letras valen 1 y `1→1=1`; la propiedad se preserva inductivamente. Por eso no puede expresar ¬p ni contradicción. Una restricción más fuerte permite clasificar todas las fórmulas: hay exactamente **seis** funciones, representadas por

`p`, `q`, `p→q`, `q→p`, `p∨q`, `⊤`.

Las dos últimas son expresables: `p∨q≡(p→q)→q`, y `⊤≡p→p`. Las seis son distintas por sus tablas. Para verificar exhaustividad, representar cada función por su conjunto de filas falsas en el orden 11,10,01,00. Los seis conjuntos son `{01,00}`, `{10,00}`, `{10}`, `{01}`, `{00}`, `∅`.

Si Z(F) y Z(G) son conjuntos de ceros, **`Z(F→G)=Z(G)\Z(F)`**. La familia listada está cerrada bajo esas diferencias (puede comprobarse cada par); contiene las letras iniciales. Una inducción sobre las fórmulas prueba que ninguna construcción adicional sale de ella. Probar sólo preservación de 1 habría dado una cota de ocho funciones, no la respuesta exacta de seis.

### p17 | P17 · Asociatividad no significa unicidad | §2.6 · iteración de conectivas

**Consigna.** Compare `(p⊕q)⊕r`, `(p↔q)↔r`, «exactamente una de p,q,r» y «p,q,r tienen el mismo valor». Establezca equivalencias y diferencias por filas decisivas y dé fórmulas correctas para las dos lecturas verbales. Explique qué autoriza realmente la asociatividad.

**Resolución.** Con tres argumentos, las dos fórmulas iteradas son equivalentes: son verdaderas en 111,100,010,001. XOR calcula paridad impar; el bicondicional es la negación de XOR y dos aplicaciones de esa negación producen el mismo patrón ternario.

«Exactamente una» es verdadera sólo en 100,010,001. La fila 111 separa esa lectura de ambas iteraciones. Puede expresarse como `(p∨q∨r)∧¬(p∧q)∧¬(p∧r)∧¬(q∧r)`.

«Todos tienen el mismo valor» es verdadera en 111 y 000; su fórmula es `(p↔q)∧(q↔r)`. La fila 000 la separa de la iteración de ↔; la fila 100 muestra la diferencia inversa.

Asociatividad permite cambiar agrupación conservando la misma operación binaria: `(p⊕q)⊕r≡p⊕(q⊕r)`. No permite reinterpretar la operación como una relación n-aria distinta. Conmutatividad, por su parte, permite permutar argumentos. Ninguna propiedad decide por sí sola qué lectura cotidiana expresa una cadena.

### p18 | P18 · Interpretación de una subordinante | §2.7 · categorías y tipos

**Consigna.** Reconstruya sintáctica y semánticamente «si p, entonces q» en el análisis subordinante. Determine el tipo de cada expresión y calcule su valor para p=0,q=0 y p=1,q=0. Evalúe la afirmación: «La interpretación de la subordinante es una función de verdad binaria ordinaria».

**Resolución.** p y q pertenecen a la categoría fórmula; ↦ a la de subordinantes. Aplicar ↦ a p forma `↦(p)`, conectiva **unaria compuesta**; aplicarla a q forma `(↦(p))(q)`, una fórmula. La sintaxis realiza dos aplicaciones y no una única combinación coordinante.

Sea `I(↦)=g`, con `g(0)=f₁` (función constante 1) y `g(1)=id`. Entonces `I((↦(p))(q))=g(I(p))(I(q))`. Si p=0,q=0: `g(0)(0)=f₁(0)=1`. Si p=1,q=0: `g(1)(0)=id(0)=0`. Los otros dos pares dan 1, coincidiendo con →.

La afirmación es falsa como identificación de tipos: g toma **un valor** y devuelve **una función unaria**. Su tipo es `{0,1}→({0,1}→{0,1})`; una función de verdad binaria toma un par y devuelve un valor. Ambas representaciones se corresponden por aplicación sucesiva, pero tienen dominios y codominios diferentes. La interpretación explícita de todas las categorías materializa el principio de composicionalidad.

### p19 | P19 · Filas, funciones y clases de equivalencia | §§2.5–2.6 · conteo y justificación

**Consigna.** Para un vocabulario de tres letras, determine: número de filas de una tabla, número de funciones de verdad, número de clases de equivalencia de fórmulas y número de clases contingentes. Explique cómo pueden existir infinitas fórmulas y sólo finitas clases. ¿Cuántas clases tienen exactamente cuatro filas verdaderas?

**Resolución.** Hay `2³=8` filas. Una función elige independientemente 0 o 1 en cada una: `2⁸=256` funciones. Dos fórmulas están en la misma clase exactamente si su columna final coincide; por completitud funcional, toda columna se realiza. Por tanto hay 256 clases, de las cuales una es tautológica y otra contradictoria; quedan **254 contingentes**.

Hay infinitas expresiones sintácticamente distintas, por ejemplo `p`, `¬¬p`, `¬¬¬¬p`, etc., todas equivalentes. Contar expresiones y contar comportamientos semánticos son problemas diferentes. También pueden existir fórmulas que escriban las tres letras pero semánticamente no dependan de alguna: `p∧(q∨¬q)∧(r∨¬r)≡p`.

Para exactamente cuatro filas verdaderas hay que elegir cuatro de las ocho: `C(8,4)=70` clases. No se multiplica nuevamente por 2: una vez seleccionadas las filas verdaderas, todas las restantes deben ser falsas. La misma relación vale para n letras: 2ⁿ filas y `2^(2ⁿ)` clases.

## Problemas nuevos · Consecuencia y equivalencia

### p20 | P20 · Argumento, condicional y refutación | §4.2.2 · C4.T1–T2

**Consigna.** Pruebe en ambas direcciones que `Γ,φ⊨ψ` sii `Γ⊨φ→ψ`. Deduzca, para Γ finito, la equivalencia entre validez, tautologicidad del condicional asociado e insatisfacibilidad de premisas más negación de conclusión. Aplique a `p→q,q→r/p→r`.

**Resolución.** Suponga `Γ,φ⊨ψ` y tome V que satisface Γ. Si φ=0, `φ→ψ=1`; si φ=1, la hipótesis obliga ψ=1 y el condicional también vale 1. Inversamente, si `Γ⊨φ→ψ` y V satisface Γ y φ, el condicional verdadero con antecedente 1 obliga ψ=1.

Iterando se obtiene `γ₁,…,γₙ⊨χ` sii `⊨(γ₁∧…∧γₙ)→χ`. El condicional sería falso exactamente cuando todas las γ son verdaderas y χ falsa. Eso equivale a que `{γ₁,…,γₙ,¬χ}` tenga modelo; negar la existencia establece la equivalencia con insatisfacibilidad.

En la aplicación, falsificar `p→r` fija p=1,r=0. Satisfacer `p→q` obliga q=1 y satisfacer `q→r` obliga r=1, imposible. El argumento es válido y `[(p→q)∧(q→r)]→(p→r)` es tautología. Esta prueba utiliza una V arbitraria compatible con las hipótesis; no supone que p sea de hecho verdadera.

### p21 | P21 · Propiedades estructurales y sus límites | §4.2.1 · demostraciones semánticas

**Consigna.** Demuestre monotonía y corte para consecuencia semántica. Evalúe sus aparentes recíprocas: (a) si `Γ,θ⊨φ`, entonces `Γ⊨φ`; (b) si `Γ⊨φ`, entonces Γ implica cada premisa de toda derivación válida de φ. Proporcione contraejemplos precisos.

**Resolución.** **Monotonía:** si `Γ⊆Δ`, todo modelo de Δ es modelo de Γ. Si `Γ⊨φ`, ese mismo modelo satisface φ; por tanto `Δ⊨φ`. **Corte:** si Γ implica cada fórmula de Δ y Δ implica φ, tomar un modelo arbitrario de Γ; por la primera hipótesis satisface toda Δ, y por la segunda φ. Así `Γ⊨φ`.

(a) es falsa: `{p}⊨p`, pero `∅⊭p`, como muestra p=0. Eliminar una premisa puede introducir nuevos modelos, incluidos contraejemplos.

(b) es falsa: Γ={p} implica p. El argumento con premisa `p∧q` y conclusión p es válido, pero Γ no implica `p∧q`: p=1,q=0 es contraejemplo. Que una conclusión se siga por una ruta no obliga a satisfacer las premisas suficientes de cualquier otra.

Ambas refutaciones respetan la validez de los argumentos afirmados en la hipótesis. Un ejemplo donde ya falla esa hipótesis no refutaría una afirmación condicional general.

### p22 | P22 · Contraejemplo por restricciones | §§2.5, 4.2.1 · análisis de invalidez

**Consigna.** Decida si `p→(q∨r), q→s, ¬s / ¬p` es válido. Si no lo es, encuentre todas las valuaciones contraejemplo. Determine si agregar `r→s` repara el argumento y justifique sin hacer una tabla de dieciséis filas.

**Resolución.** Para que ¬p sea falsa debe valer p=1. La tercera premisa fija s=0. La segunda, con consecuente 0, obliga q=0. La primera, con p=1, exige `q∨r=1`; como q=0, obliga r=1. Se obtiene el único candidato **p=1,q=0,r=1,s=0**. Verificación: `p→(q∨r)=1`, `q→s=1` porque q=0, `¬s=1`, pero ¬p=0. Es un contraejemplo, luego el argumento es inválido.

Agregar `r→s` elimina ese candidato: con r=1,s=0 la nueva premisa vale 0. Más generalmente, toda interpretación de las cuatro premisas tiene s=0; los condicionales hacia s fuerzan q=r=0; entonces `p→(q∨r)` fuerza p=0 y ¬p=1. El argumento ampliado es válido.

La reparación no consiste en cambiar el valor de la conclusión en la valuación hallada; consiste en excluir esa valuación como modelo de todas las premisas. La búsqueda por restricciones es exhaustiva porque cada valor fue forzado por el patrón de contraejemplo.

### p23 | P23 · Equivalencia relativa y sustitución contextual | §4.2.2 · C4.T4–T7

**Consigna.** Sea Γ={p→q,q→p}. Pruebe que Γ implica la equivalencia entre `¬(p∧r)∨s` y `¬(q∧r)∨s`. Determine si las fórmulas son equivalentes sin Γ y exhiba una valuación que lo decida. Explique qué ocurriría conservando sólo `p→q`.

**Resolución.** En todo modelo de Γ, si p=1 entonces q=1, y si q=1 entonces p=1; por tanto p=q y `Γ⊨p↔q`. Aplicando C4.T7 al contexto `C[X]=¬(X∧r)∨s`, se obtiene `Γ⊨C[p]↔C[q]`.

Sin Γ no son equivalentes: con p=1,q=0,r=1,s=0, `C[p]=0` y `C[q]=1`. Esa valuación satisface `q→p`, pero no `p→q`, mostrando por qué importa el conjunto completo.

Con sólo `p→q` tampoco se garantiza equivalencia: p=0,q=1,r=1,s=0 satisface esa premisa y da `C[p]=1,C[q]=0`. Sí hay una dirección: en ese contexto negativo, `p→q` permite `C[q]→C[p]`. Si `C[q]` es verdadera por s, también lo es `C[p]`; si s=0, ¬(q∧r) y p→q impiden p∧r. La equivalencia requiere las dos direcciones, no simplemente una consecuencia entre componentes.

### p24 | P24 · Sustitución uniforme y esquema inválido | §4.2.2 · C4.T13

**Consigna.** Justifique por qué sustituir uniformemente letras por oraciones de LPO preserva validez proposicional. Aplique el resultado a modus ponens con `p:=∀xPx` y `q:=∃yQy`. Luego refute: «Si alguna instancia de un esquema es válida, el esquema es válido».

**Resolución.** Suponga que la instancia tuviera contramodelo M. Defina la valuación proposicional V asignando a cada letra el valor en M de la oración que la sustituye. Por composicionalidad, cada fórmula original tiene bajo V el mismo valor que su instancia bajo M. V haría verdaderas todas las premisas y falsa la conclusión del esquema válido, contradicción. La sustitución debe ser uniforme: cada aparición de la misma letra recibe la misma oración.

De `p→q,p/q` resulta `∀xPx→∃yQy, ∀xPx / ∃yQy`, válido. No es necesario analizar internamente los cuantificadores para esta inferencia.

La recíproca falla: `p/q` es inválido (p=1,q=0), pero al sustituir ambas letras por `∀xPx` se obtiene una instancia reflexiva válida. Otra instancia puede perder posibilidades de combinación de valores al identificar expresiones. La sustitución preserva las restricciones de un esquema válido; no garantiza que conserve los contraejemplos de uno inválido.

### p25 | P25 · Consistencia de premisas y de su unión | §4.4 · C4.T17–T18

**Consigna.** Evalúe: (a) si cada fórmula de Γ es satisfacible, Γ es satisfacible; (b) si Γ y Δ son consistentes, su unión lo es; (c) si Γ∪Δ es consistente, ambos lo son. Dé pruebas o contraejemplos y explique el cambio entre satisfacibilidad y consistencia.

**Resolución.** (a) es falsa: p y ¬p son satisfacibles por separado, pero `{p,¬p}` no tiene una valuación común. La condición correcta requiere **un mismo** modelo que satisfaga todas las premisas. (b) es falsa tomando Γ={p}, Δ={¬p}. Cada conjunto tiene modelo y es consistente por corrección, pero su unión deriva ⊥ por E¬.

(c) es verdadera. Sintácticamente, si Γ derivara ⊥, la misma derivación sería una derivación desde Γ∪Δ; lo mismo para Δ. Por contrapositiva, la consistencia de la unión obliga la de cada parte. Semánticamente, un modelo de la unión es modelo de ambos subconjuntos.

Consistencia significa `Γ⊬⊥`; satisfacibilidad, existencia de modelo. No son la misma definición. En el cálculo clásico correcto y completo del libro coinciden por C4.T17–T18. Para un cálculo arbitrario al que se retiren o agreguen reglas, habría que revisar esos metateoremas antes de inferir una noción a partir de la otra.

### p26 | P26 · No implicar no es implicar lo contrario | §§4.2, 4.4 · cuatro situaciones

**Consigna.** Compare `Γ⊨φ`, `Γ⊨¬φ`, `Γ⊭φ` y `Γ⊭¬φ`. Construya conjuntos que impliquen sólo φ, sólo ¬φ, ninguna de las dos y ambas. Determine qué situaciones son posibles cuando Γ es consistente.

**Resolución.** Para φ=p: Γ={p} implica p y no ¬p, con p=1 como testigo de lo segundo. Γ={¬p} implica sólo ¬p. Γ=∅ no implica ninguna: p=0 refuta la primera consecuencia y p=1 refuta la segunda. Γ={q,¬q} implica ambas, porque no tiene modelos; en el cálculo deriva ambas por EFSQ.

Si Γ es consistente, tiene modelo por completitud. No puede implicar p y ¬p simultáneamente, porque su modelo debería satisfacer ambas. Las otras tres situaciones siguen siendo posibles. «Ninguna» indica que hay modelos de Γ con φ y modelos con ¬φ; no indica una tercera posibilidad de valor dentro de una misma valuación.

Por eso `Γ⊭φ` sólo garantiza un modelo de Γ con ¬φ, mientras `Γ⊨¬φ` exige que **todos** los modelos de Γ tengan ¬φ. Existencia y universalidad no son intercambiables. La misma distinción se traduce a derivabilidad mediante corrección y completitud, sin identificar `Γ⊬φ` con `Γ⊢¬φ`.

### p27 | P27 · Equivalencia de condicionales con antecedente común | §§2.5, 4.2.2 · razonamiento general

**Consigna.** Suponga `φ→ψ ≡ φ→χ`. ¿Se sigue `ψ≡χ`? Refute o pruebe. Establezca luego qué equivalencia sí se sigue bajo la premisa φ y determine una condición adicional sobre φ que haga válida la conclusión irrestricta.

**Resolución.** No se sigue en general. Tome `φ=p`, `ψ=p`, `χ=p∨q`. Ambos condicionales, `p→p` y `p→(p∨q)`, son tautologías y por tanto equivalentes. Pero p y `p∨q` difieren con p=0,q=1.

Sí se sigue **`φ⊨ψ↔χ`**. En una valuación que satisface φ, el valor de `φ→ψ` coincide con el de ψ y el de `φ→χ` con el de χ. La equivalencia supuesta obliga entonces igualdad de ψ y χ. Fuera de los modelos de φ, los dos condicionales son automáticamente verdaderos y no informan si ψ y χ coinciden.

Si φ es tautológica, todas las valuaciones son modelos de φ; la equivalencia relativa se vuelve absoluta, `ψ≡χ`. También basta cualquier otra hipótesis que fuerce coincidencia fuera de φ, pero la tautologicidad del antecedente es una condición suficiente clara. Si φ es contradictoria, la hipótesis inicial no impone restricción alguna sobre ψ y χ.

### p28 | P28 · Conjunción y disyunción en el metalenguaje | §§4.2–4.3.7 · metarreglas

**Consigna.** Demuestre `Γ⊨φ∧ψ` sii `Γ⊨φ` y `Γ⊨ψ`. Compare con `Γ⊨φ∨ψ` sii (`Γ⊨φ` o `Γ⊨ψ`). Analice también si de `Γ⊨φ→ψ` se sigue que `Γ⊭φ` o `Γ⊨ψ`.

**Resolución.** La equivalencia de conjunción es verdadera: todo modelo de Γ satisface `φ∧ψ` exactamente si satisface ambos componentes; la cuantificación universal se distribuye sobre «y». Para disyunción sólo vale la dirección desde la derecha: si todos los modelos verifican un mismo disyunto, todos verifican la disyunción. La otra falla con Γ vacío, φ=p y ψ=¬p: todos verifican la disyunción, pero no el mismo disyunto.

La tercera afirmación es **verdadera**. Si `Γ⊭φ`, ya se cumple la primera alternativa. Si no, entonces `Γ⊨φ`; junto con `Γ⊨φ→ψ`, modus ponens semántico da `Γ⊨ψ`, la segunda alternativa. Una refutación exigiría a la vez `Γ⊨φ` y `Γ⊭ψ`, lo que contradice la hipótesis del condicional. Con Γ vacío y `φ=ψ=p`, ambas consecuencias atómicas fallan pero se cumple la alternativa `Γ⊭φ`; el caso no refuta el enunciado.

Esto no equivale a afirmar que φ sea insatisfacible o ψ tautológica: la negación metalingüística de una consecuencia debe leerse literalmente.

### p29 | P29 · Premisas redundantes e independencia | §§4.2.1–4.2.2 · modelos completos

**Consigna.** Sea Γ={p→q,q→r,p→r}. Determine si alguna premisa es redundante y si las dos primeras son independientes entre sí. Explique si quitar una premisa redundante conserva sólo la conclusión p→r o todas las consecuencias del conjunto.

**Resolución.** `p→r` es redundante: se sigue de las dos primeras por transitividad del condicional. Cualquier modelo de `{p→q,q→r}` ya satisface la tercera, de modo que el conjunto de modelos de Γ es exactamente el del subconjunto de dos premisas.

Las dos primeras son independientes: `p→q` no implica `q→r`, pues p=0,q=1,r=0 hace verdadera la primera y falsa la segunda; `q→r` no implica `p→q`, pues p=1,q=0,r=0 hace verdadera la segunda y falsa la primera. Incluso en presencia de la tercera, cada una sigue siendo indispensable para recuperar todo Γ: para falsificar sólo la primera usar 101; para falsificar sólo la segunda usar 010.

Quitar la premisa redundante conserva **todas** las consecuencias semánticas porque conserva exactamente los modelos, no sólo el valor de una conclusión elegida. Una premisa puede ser innecesaria para una conclusión particular sin ser redundante respecto del conjunto: de `{p,q}` se sigue p sin usar q, pero eliminar q pierde la consecuencia q.

## Problemas nuevos · Deducción natural proposicional

### p30 | P30 · Exportación por deducción natural | §§4.3.2–4.3.3 · prueba en dos direcciones

**Consigna.** Derive `p→(q→r)` desde `(p∧q)→r` y derive la primera premisa desde la conclusión. Use sólo reglas básicas y señale la descarga de cada supuesto. Explique qué establece el par de derivaciones.

**Resolución.** Primera dirección:

```text
1  (p∧q)→r            Premisa
2  │ p                Supuesto
3  │ │ q              Supuesto
4  │ │ p∧q            I∧ 2,3
5  │ │ r              E→ 1,4
6  │ q→r              I→ 3–5
7  p→(q→r)            I→ 2–6
```

Segunda dirección:

```text
1  p→(q→r)            Premisa
2  │ p∧q              Supuesto
3  │ p                E∧ 2
4  │ q                E∧ 2
5  │ q→r              E→ 1,3
6  │ r                E→ 5,4
7  (p∧q)→r            I→ 2–6
```

La primera descarga q en 6 y p en 7; la segunda descarga p∧q en 7. Las únicas dependencias finales son las respectivas premisas de línea 1. Se establece interderivabilidad; por corrección, consecuencia semántica en ambas direcciones y por C4.T3 equivalencia lógica. No se ha probado cada fórmula sin premisas; se ha probado una desde la otra. El bicondicional entre ellas sí puede demostrarse sin dependencias finales cerrando ambas direcciones.

### p31 | P31 · Casos con una conclusión negativa | §§4.3.4–4.3.5 · derivación

**Consigna.** Derive ¬r de `p∨q`, `p→¬r`, `q→s`, `s→¬r`, en el formato de E∨ usado por Gamut. Justifique por qué no sería legítimo elegir directamente p de la primera premisa.

**Resolución.** El caso p ya está representado por la segunda premisa; construir el condicional correspondiente al caso q:

```text
1  p∨q                Premisa
2  p→¬r               Premisa
3  q→s                Premisa
4  s→¬r               Premisa
5  │ q                Supuesto
6  │ s                E→ 3,5
7  │ ¬r               E→ 4,6
8  q→¬r               I→ 5–7
9  ¬r                 E∨ 1,2,8
```

La línea 9 depende sólo de las cuatro premisas; q fue descargada en 8. La regla recibe una disyunción y dos condicionales con **el mismo consecuente**. No obliga a que se pruebe cuál disyunto es verdadero.

Extraer p de `p∨q` sería inválido: con p=0,q=1 la premisa es verdadera y p falsa. La eliminación de disyunción no funciona como la de conjunción. En el argumento completo, p=0,q=1,s=1,r=0 satisface las cuatro premisas y muestra que p ni siquiera es una consecuencia del conjunto, aunque ¬r sí lo sea.

### p32 | P32 · Contraposición y argumento inverso | §§2.5, 4.3.5 · prueba y contramodelo

**Consigna.** Derive `¬q→¬p` desde `p→q` sin RAA clásica. Evalúe si también puede derivarse `¬p→¬q`. Proporcione un contraejemplo y explique qué regla o esquema distingue los dos casos.

**Resolución.** La contraposición se obtiene con I¬:

```text
1  p→q                Premisa
2  │ ¬q               Supuesto
3  │ │ p              Supuesto
4  │ │ q              E→ 1,3
5  │ │ ⊥              E¬ 2,4
6  │ ¬p               I¬ 3–5
7  ¬q→¬p              I→ 2–6
```

No se usa eliminación de doble negación ni EFSQ; la derivación cabe en lógica minimal. En cambio, la inversa `¬p→¬q` no se sigue: p=0,q=1 hace verdadera la premisa `p→q` y falsa esa conclusión. Por corrección, no existe una derivación clásica correcta de la inversa desde esa sola premisa.

Semánticamente, el condicional excluye p verdadera con q falsa. La contrapositiva excluye exactamente el mismo patrón. La inversa excluye p falsa con q verdadera, una situación que la premisa permite. Pasar de `p→q` y ¬p a ¬q es la falacia de negación del antecedente. El razonamiento legítimo toma la negación del **consecuente** para obtener la negación del antecedente.

### p33 | P33 · De Morgan y uso genuino de lo clásico | §4.3.5 · comparación de pruebas

**Consigna.** Derive `¬p∨¬q` desde `¬(p∧q)` y localice el paso clásico. Explique por qué la dirección inversa puede probarse sin eliminación de doble negación. No utilice De Morgan como regla, pues es lo que debe demostrar.

**Resolución.** Sea A la fórmula `¬p∨¬q`:

```text
1  ¬(p∧q)             Premisa
2  │ ¬A               Supuesto
3  │ │ ¬p             Supuesto
4  │ │ A              I∨ 3
5  │ │ ⊥              E¬ 2,4
6  │ ¬¬p              I¬ 3–5
7  │ p                ¬¬ 6
8  │ │ ¬q             Supuesto
9  │ │ A              I∨ 8
10 │ │ ⊥              E¬ 2,9
11 │ ¬¬q              I¬ 8–10
12 │ q                ¬¬ 11
13 │ p∧q              I∧ 7,12
14 │ ⊥                E¬ 1,13
15 ¬¬A                I¬ 2–14
16 A                  ¬¬ 15
```

Son clásicos los pasos 7,12,16. Para la inversa, desde A abrir p∧q; extraer p y q. En el caso ¬p se obtiene ⊥ con p; en el caso ¬q, con q. Cerrar ambos casos, aplicar E∨ para obtener ⊥ y descargar p∧q por I¬. No se necesita ¬¬ ni EFSQ. Una equivalencia clásica puede reunir direcciones de fuerza deductiva diferente.

### p34 | P34 · La ley de Peirce | §§2.5, 4.3.5 · teorema clásico

**Consigna.** Demuestre `((p→q)→p)→p` por deducción natural, indicando todos los supuestos descargados. Señale dónde se usa un principio clásico y explique por qué la fórmula es un teorema aunque la prueba introduzca supuestos.

**Resolución.**

```text
1  │ (p→q)→p          Supuesto
2  │ │ ¬p             Supuesto
3  │ │ │ p            Supuesto
4  │ │ │ ⊥            E¬ 2,3
5  │ │ │ q            EFSQ 4
6  │ │ p→q            I→ 3–5
7  │ │ p              E→ 1,6
8  │ │ ⊥              E¬ 2,7
9  │ ¬¬p              I¬ 2–8
10 │ p                ¬¬ 9
11 ((p→q)→p)→p        I→ 1–10
```

En 6 se descarga p; en 9, ¬p; en 11, `(p→q)→p`. No queda ninguna premisa abierta. Por ello la conclusión es teorema y, por corrección, tautología.

El paso específicamente clásico es 10, eliminación de doble negación; EFSQ en 5 ya está disponible intuicionísticamente. La estrategia no puede trasladarse sin cambios a ese sistema. Introducir supuestos durante una prueba no contradice «sin premisas»: la condición se refiere a las dependencias de la conclusión final, no a la ausencia total de líneas etiquetadas como supuesto.

### p35 | P35 · Del condicional a una disyunción | §4.3.5 · equivalencia clásica

**Consigna.** Pruebe `¬p∨q` desde `p→q` sin usar la equivalencia material como regla. Explique cómo derivar la dirección inversa y cuál de las dos necesita recursos clásicos en general.

**Resolución.** Sea A=`¬p∨q`:

```text
1  p→q                Premisa
2  │ ¬A               Supuesto
3  │ │ ¬p             Supuesto
4  │ │ A              I∨ 3
5  │ │ ⊥              E¬ 2,4
6  │ ¬¬p              I¬ 3–5
7  │ p                ¬¬ 6
8  │ q                E→ 1,7
9  │ A                I∨ 8
10 │ ⊥                E¬ 2,9
11 ¬¬A                I¬ 2–10
12 A                  ¬¬ 11
```

La dirección inversa se demuestra suponiendo p y razonando por casos sobre `¬p∨q`. Del caso ¬p, junto a p, se obtiene ⊥ y por EFSQ q; del caso q, se reitera q. E∨ da q y se descarga p para obtener `p→q`.

La primera dirección requiere en general principios clásicos; la segunda es intuicionísticamente válida, aunque la ruta descrita usa EFSQ y no es una justificación minimal. Mostrar equivalencia con una tabla clásica no demuestra que ambas direcciones tengan una prueba en todos los sistemas que comparten algunos símbolos.

### p36 | P36 · Explosión y alcance de una negación | §4.3.5 · distinción entre sistemas

**Consigna.** Desde `p∧¬p`, derive una fórmula arbitraria r en el cálculo clásico y luego determine qué pasos subsisten en el minimal. Muestre además que `p⊢¬¬p` no requiere EFSQ ni eliminación de doble negación. Explique por qué los dos ejercicios no prueban que minimal y clásica coincidan.

**Resolución.** De `p∧¬p`, E∧ da p y ¬p; E¬ da ⊥; EFSQ da r. Hasta ⊥ los pasos son minimales. El último paso no está autorizado en minimal: tener ⊥ no permite automáticamente cualquier conclusión en ese cálculo.

Para introducción de doble negación:

```text
1  p                  Premisa
2  │ ¬p               Supuesto
3  │ ⊥                E¬ 1,2
4  ¬¬p                I¬ 2–3
```

Al cerrar la hipótesis ¬p, I¬ produce su negación ¬¬p. Esto no elimina ninguna doble negación ni emplea explosión. La dirección inversa `¬¬p⊢p` sí es un principio clásico que no puede agregarse sin cambiar el sistema.

La confusión suele surgir de tratar «prueba por contradicción» como una sola regla. Derivar **una negación** a partir de un supuesto contradictorio es I¬; derivar **φ** a partir de una contradicción bajo ¬φ exige además pasar de ¬¬φ a φ. La semántica bivalente de las notas no constituye por sí sola un criterio de derivabilidad minimal.

### p37 | P37 · Una línea cerrada no queda disponible | §4.3.3 · reparación de prueba

**Consigna.** Revise la secuencia: 1 `[p]`; 2 `p∨q` por I∨; 3 `p→(p∨q)` por I→ 1–2; 4 `p∨q` por Rep 2. Determine cuál es la primera línea incorrecta, qué se ha probado realmente y si puede haber otra prueba correcta de la supuesta conclusión sin premisas.

**Resolución.** Las líneas 1–3 son correctas. En 3 se cierra el supuesto p; la línea 2 dependía de él y ya no es accesible fuera de esa subderivación. Por eso 4 es la primera incorrecta: Rep no reabre dependencias descargadas. La prueba válida termina en `⊢p→(p∨q)`.

No puede repararse el paso 4 agregando una referencia diferente sin añadir alguna premisa o cambiar la conclusión. Bajo p=q=0, `p∨q` es falsa, de modo que no es tautología; por corrección, no hay prueba clásica de ella sin premisas. El condicional de línea 3, en cambio, sí es verdadero en esa valuación, pues tiene antecedente falso.

Si se conserva p como premisa externa, hay una derivación legítima de `p∨q` por I∨; pero entonces se afirma `p⊢p∨q`, una consecuencia diferente de `⊢p∨q`. Descargar un supuesto permite afirmar un condicional, no conservar por separado cualquier conclusión obtenida bajo el supuesto.

### p38 | P38 · Casos que no llegan a la misma conclusión | §4.3.4 · error y reparación

**Consigna.** Se parte de `p∨q`, `p→r`, `q→s`. Un estudiante deriva r bajo p y s bajo q, cierra ambos casos y concluye `r∧s` por E∨. Diagnostique el error, refute la conclusión y derive una conclusión disyuntiva correcta mediante el formato de Gamut.

**Resolución.** E∨ exige un mismo consecuente χ en los dos condicionales. Las ramas r y s no autorizan su conjunción. Contraejemplo: p=1,q=0,r=1,s=0 satisface las tres premisas y falsifica `r∧s`.

La conclusión que sí se sigue es `r∨s`:

```text
1  p∨q                Premisa
2  p→r                Premisa
3  q→s                Premisa
4  │ p                Supuesto
5  │ r                E→ 2,4
6  │ r∨s              I∨ 5
7  p→(r∨s)            I→ 4–6
8  │ q                Supuesto
9  │ s                E→ 3,8
10 │ r∨s              I∨ 9
11 q→(r∨s)            I→ 8–10
12 r∨s                E∨ 1,7,11
```

La disyunción de resultados se construye **dentro de cada rama**, de modo que ambas concluyen literalmente la misma fórmula. No se combinan dos hechos disponibles a la vez; se demuestra una conclusión que vale cualquiera sea el caso verdadero.

## Problemas nuevos · Cuantificadores y extensionalidad

### p39 | P39 · Universal, testigo y conclusión existencial | §4.3.6 · derivación con restricciones

**Consigna.** Derive `∃x(Qx∧Rx)` desde `∀x(Px→Qx)` y `∃x(Px∧Rx)`. Use un parámetro nuevo y formule las tres condiciones que habilitan la última E∃. Explique por qué no se permite terminar en Qa.

**Resolución.** Sea A=`∃x(Qx∧Rx)` y a una constante nueva:

```text
1  ∀x(Px→Qx)          Premisa
2  ∃x(Px∧Rx)          Premisa
3  │ Pa∧Ra            Supuesto
4  │ Pa               E∧ 3
5  │ Ra               E∧ 3
6  │ Pa→Qa            E∀ 1
7  │ Qa               E→ 6,4
8  │ Qa∧Ra            I∧ 7,5
9  │ A                I∃ 8
10 (Pa∧Ra)→A          I→ 3–9
11 A                  E∃ 2,10
```

En 11, a no aparece en las premisas todavía abiertas (1 y 2), en la matriz `Px∧Rx` ni en la conclusión A. La instancia especial de 3 ya fue descargada. Qa sí contiene a, por lo que no podría ser conclusión de esa E∃: el existencial no afirma que una constante previamente fijada sea su testigo.

El procedimiento retiene lo que se sabe de **algún** individuo sin convertirlo en información sobre un individuo nombrado arbitrariamente. La nueva conclusión existencial conserva el vínculo entre Q y R en el mismo testigo.

### p40 | P40 · Dos existenciales, dos testigos posibles | §§4.2.1, 4.3.6 · contramodelo

**Consigna.** Analice `∃xPx, ∃xQx / ∃x(Px∧Qx)`. Un intento de prueba instancia ambos existenciales como Pa y Qa. Explique por qué falla, construya un contramodelo y compare con la inferencia de sentido inverso.

**Resolución.** Tome `D={0,1}`, `P={0}`, `Q={1}`. Ambos existenciales son verdaderos, pero ningún objeto pertenece a las dos extensiones, por lo que la conclusión es falsa. La inferencia es inválida y no tiene derivación correcta por corrección.

Al abrir el primer existencial, un parámetro a representa su testigo. Abrir el segundo con el mismo a presupone sin justificación que hay un testigo común. En la formulación de E∃, el parámetro de la segunda eliminación aparecería en el supuesto aún abierto de la primera, incumpliendo frescura. Usar a y b distintos tampoco permite inferir que designan objetos distintos: sólo evita su identificación injustificada.

La inversa sí vale. Desde `∃x(Px∧Qx)`, suponer `Pa∧Qa` con a nuevo; extraer Pa y Qa, introducir `∃xPx` y `∃xQx`, conjuntarlas y descargar la instancia. E∃ concluye `∃xPx∧∃xQx`, donde a no figura. Un testigo común garantiza testigos para cada propiedad, aunque tener testigos por separado no garantice uno común.

### p41 | P41 · Intercambio de cuantificadores | §4.3.6 · prueba y modelo

**Consigna.** Derive `∀y∃xRxy` desde `∃x∀yRxy`. Refute la recíproca y explique por qué intercambiar cuantificadores del mismo tipo no plantea la misma dificultad. Indique las condiciones sobre los parámetros de su prueba.

**Resolución.** Con a,b nuevas y distintas como símbolos:

```text
1  ∃x∀yRxy            Premisa
2  │ ∀yRay            Supuesto
3  │ Rab              E∀ 2
4  │ ∃xRxb            I∃ 3
5  (∀yRay)→∃xRxb      I→ 2–4
6  ∃xRxb              E∃ 1,5
7  ∀y∃xRxy            I∀ 6
```

E∃ es legítima porque a no aparece en la conclusión de 6, en la matriz de 1 ni en las premisas abiertas. I∀ es legítima porque b no aparece en la premisa 1 ni en la matriz final `∃xRxy`. El testigo a puede servir para cualquier b; b no debe confundirse con a.

Para la recíproca, `D={0,1}`, R=identidad. Para cada y hay x=y con Rxy, pero ningún x se relaciona con todos los y. Con dos universales se exige recorrer todos los pares sin importar el orden; con dos existenciales se pide algún par y también pueden permutarse. Alternar ∃ y ∀ modifica la dependencia permitida de los testigos.

### p42 | P42 · Dos restricciones diferentes de I∀ | §4.3.6 · auditoría de derivaciones

**Consigna.** Analice los pasos (a) `Pa` como premisa, luego `∀xPx` por I∀; (b) `∀xRxx`, luego `Raa` por E∀, luego `∀yRay` por I∀. Identifique qué restricción se viola en cada caso y dé un contramodelo. Explique qué generalización sí sería legítima en (b).

**Resolución.** En (a), a aparece en un supuesto no descargado, Pa, y por ello no es arbitraria. Contramodelo: D={0,1}, I(a)=0 y P={0}; Pa es verdadera y el universal falso.

En (b), a no aparece en la premisa universal, pero sí en la **matriz** `Ray` de la pretendida conclusión. Aunque `[a/y]Ray=Raa`, sólo se generaliza una de las dos posiciones correlacionadas por la misma constante. Contramodelo: D={0,1}, R=identidad e I(a)=0. Toda diagonal Rxx es verdadera; `∀yRay` es falsa en y=1.

Sí puede generalizarse Raa a `∀xRxx`: a no aparece en la matriz Rxx ni en la premisa abierta. Se sustituyen las dos apariciones libres de x al formar la instancia, conservando la correlación diagonal. Las dos condiciones de I∀ son independientes: verificar sólo la ausencia de a en premisas no basta. La generalidad proviene de cómo se obtuvo la instancia y de qué posiciones se generalizan.

### p43 | P43 · Equivalencia abierta y cierre universal | §4.2.2 · C4.T8–T10

**Consigna.** Evalúe `Px↔Qx ⊨ (∀xPx↔∀xQx)` interpretando fórmulas abiertas con una misma asignación. Dé un contramodelo si corresponde. Formule una premisa suficiente para obtener esa conclusión y justifique por qué la cláusula de clausura universal de T9 resuelve el problema.

**Resolución.** La inferencia escrita es inválida. Tome D={0,1}, P={0,1}, Q={0} y g(x)=0. La premisa abierta es verdadera: P y Q coinciden en 0. Pero `∀xPx` es verdadera y `∀xQx` falsa; su bicondicional es falso. La coincidencia en el objeto asignado no controla lo que ocurre al variar x dentro del cuantificador.

La premisa suficiente es **`∀x(Px↔Qx)`**. Ahora para cada d del dominio, Pd y Qd tienen el mismo valor. Por tanto todos los objetos satisfacen P sii todos satisfacen Q, y se sigue el bicondicional de los universales.

C4.T9 exige clausurar todas las variables libres de las fórmulas que se reemplazan. El contexto puede alterar la asignación al evaluar un cuantificador, y la clausura garantiza coincidencia también bajo esas variaciones. Si φ y ψ ya son equivalentes en todos los modelos y asignaciones, T8 suministra esa clausura como validez universal; una coincidencia local nunca basta para ese paso.

### p44 | P44 · Identidad, congruencia y captura | §4.2.2 · C4.T11–T12

**Consigna.** Justifique que `a=b` implica `P(f(a))↔P(f(b))`. Distinga la sustitución de términos idénticos de la sustitución de fórmulas equivalentes. Después explique por qué reemplazar x por y directamente en `∀yRxy` no es una sustitución libre legítima y realice la operación correctamente.

**Resolución.** Si a y b designan el mismo d, la función interpretada f les asigna el mismo objeto; por congruencia, f(a)=f(b). La relación P se aplica al mismo objeto en ambos casos, de modo que las fórmulas reciben el mismo valor. T11 autoriza reemplazar los términos cerrados y T12 expresa la congruencia funcional general.

En la sustitución de fórmulas equivalentes se conserva el valor de verdad de un componente; en la de términos idénticos se conserva el objeto designado, lo que preserva la verdad de las predicaciones extensionales. No son la misma categoría sintáctica ni el mismo tipo semántico.

En `[y/x]∀yRxy`, escribir `∀yRyy` captura la y introducida: la convierte en ligada y cambia el significado. Renombrar primero la variable ligada a z da `∀zRxz`; sustituir luego produce **`∀zRyz`**, con y libre. La equivalencia por renombramiento de ligadas no autoriza alterar arbitrariamente la dependencia de variables libres.

## Problemas nuevos · Metateoría e integración

### p45 | P45 · Consistencia al añadir una oración | §4.4 · C4.T16

**Consigna.** Pruebe `Γ,ψ` inconsistente sii `Γ⊢¬ψ`. Deduzca que `Γ,¬ψ` es consistente sii `Γ⊬ψ` en lógica clásica. Localice el uso de un principio clásico y explique por qué la afirmación no dice que, si Γ no prueba ψ, sí prueba ¬ψ.

**Resolución.** Si `Γ,ψ⊢⊥`, tomar esa derivación y descargar el supuesto ψ mediante I¬; resulta `Γ⊢¬ψ`. Inversamente, si Γ deriva ¬ψ, la misma prueba sigue disponible al añadir ψ; E¬ produce ⊥. Negando ambos lados, `Γ,ψ` es consistente sii `Γ⊬¬ψ`.

Sustituyendo ψ por ¬ψ se obtiene: `Γ,¬ψ` consistente sii `Γ⊬¬¬ψ`. En el cálculo clásico, Γ deriva ¬¬ψ sii deriva ψ: una dirección introduce doble negación, la otra la elimina. Por tanto `Γ⊬¬¬ψ` sii `Γ⊬ψ`. El paso de eliminación es el componente clásico.

La conclusión habla de la posibilidad de **añadir** ¬ψ sin contradicción, no de que ¬ψ estuviera ya entre las consecuencias de Γ. Con Γ vacío y ψ=p, ni p ni ¬p son teoremas, mientras `{¬p}` es consistente. Por completitud, esa consistencia proporciona un modelo que refuta p; no convierte ¬p en válida bajo todas las interpretaciones.

### p46 | P46 · Qué prueba un fallo de corrección o completitud | §4.4 · C4.T14–T15

**Consigna.** Considere un cálculo S para LP clásica. En S se deriva p sin premisas, pero p es falsa en una valuación. En otro cálculo T hay una tautología sin derivación. Determine qué propiedad falla en cada caso y si puede concluirse que S es incompleto o T incorrecto. Explique también qué prueba un contramodelo acerca de la derivabilidad en el cálculo de Gamut.

**Resolución.** S es **incorrecto**: hay una derivación cuyo resultado no es consecuencia semántica del conjunto vacío. No se sigue que sea incompleto. Un cálculo que permita derivar cualquier fórmula es incorrecto pero completo respecto de la lógica clásica, porque incluye todas las tautologías además de muchas fórmulas inválidas.

T es **incompleto**: alguna consecuencia semántica carece de prueba. No se sigue que sea incorrecto; por ejemplo, un cálculo que sólo permita reiterar premisas puede ser correcto pero no demostrar todas las tautologías.

En un cálculo correcto como el de Gamut, un contramodelo de `Γ/φ` implica `Γ⊬φ` por contrapositiva de corrección. Para concluir que una no derivabilidad implica la existencia de contramodelo se necesita completitud. «No encontré una derivación» no es una demostración de no derivabilidad. Las dos metapropiedades fijan inclusiones opuestas entre lo derivable y lo válido; ninguna inclusión por sí sola garantiza la otra.

### p47 | P47 · Completitud como existencia de modelos | §4.4 · C4.T17–T18

**Consigna.** Explique cómo «todo conjunto finito consistente de oraciones tiene modelo» permite demostrar completitud para argumentos finitos. Demuestre la dirección inversa usando el teorema de completitud. Indique cuál es el papel separado de corrección en «consistente sii satisfacible».

**Resolución.** Suponga `Γ⊨φ` pero `Γ⊬φ`. Por C4.T16(c), `Γ,¬φ` es consistente. Por la propiedad de existencia de modelos, tiene un modelo M. Ese M verifica Γ y ¬φ, por tanto falsifica φ: contradice `Γ⊨φ`. Luego `Γ⊢φ`, que es completitud.

Para la inversa, suponga Γ consistente pero sin modelo. Al no tener modelo, Γ implica cualquier oración, en particular una contradicción χ como `A∧¬A` (con A una oración del lenguaje). Por completitud, `Γ⊢A∧¬A`; E∧ y E¬ producen `Γ⊢⊥`, contra la consistencia. Por tanto Γ tiene modelo.

La otra dirección, modelo ⇒ consistencia, procede de **corrección**: si Γ tuviera modelo y derivara ⊥, ese modelo tendría que satisfacer ⊥, imposible. Las dos mitades usan metateoremas distintos. El argumento presentado trata conjuntos finitos, como los enunciados del capítulo; extenderlo a conjuntos arbitrarios requiere formular la versión correspondiente y sus hipótesis.

### p48 | P48 · Completitud compatible con indecidibilidad | §4.4 · Church y procedimientos

**Consigna.** Un estudiante afirma que la completitud de LPO proporciona un algoritmo de decisión: enumera pruebas hasta encontrar una de φ o una de ¬φ. Diagnostique el error. Describa el procedimiento que sí se obtiene y compare con tablas de verdad de LP y con semántica plena de segundo orden.

**Resolución.** Completitud garantiza prueba de φ cuando φ es universalmente válida. No garantiza que, si φ no es válida, ¬φ lo sea: una oración puede ser verdadera en unos modelos y falsa en otros. En ese caso ni φ ni ¬φ tiene prueba sin premisas, y la búsqueda paralela no termina. La completitud del cálculo no implica que la teoría vacía decida todas las oraciones.

Enumerar pruebas sí **semidecide** validez: toda oración válida aparecerá como conclusión de alguna prueba finita. La verificación de cada candidato es efectiva; lo que no existe, por Church, es un procedimiento que termine con respuesta correcta para todos los casos positivos y negativos de LPO.

En LP, la fórmula usa finitos átomos y se inspeccionan las 2ⁿ valuaciones relevantes; el procedimiento siempre termina. En segundo orden con semántica plena, la limitación es más fuerte: no hay cálculo efectivo correcto y completo que enumere todas las valideces. No debe confundirse falta de algoritmo decisorio con falta de axiomatización completa.

### p49 | P49 · Por qué no bastan los modelos finitos | §4.4 · Löwenheim y Trahtenbrot

**Consigna.** Considere las premisas «R es irreflexiva» y «R es transitiva», y la conclusión «existe un elemento sin sucesor R». Pruebe que la inferencia se cumple en todo dominio finito no vacío pero es inválida en LPO. Relacione el ejemplo con los límites de buscar contramodelos finitos y con Löwenheim.

**Resolución.** Las fórmulas son `∀x¬Rxx`, `∀x∀y∀z((Rxy∧Ryz)→Rxz)` y `∃x∀y¬Rxy`. En un dominio finito, si no hubiera un elemento maximal, desde cualquier objeto podría elegirse sucesivamente un sucesor. La secuencia acabaría repitiendo un objeto; la transitividad convertiría ese ciclo en Raa, contra irreflexividad. Debe existir un maximal.

Sin embargo, en `D=ℕ` con `R=<`, las premisas son verdaderas y la conclusión falsa: cada n tiene un sucesor mayor. La inferencia no es válida en todos los modelos. Enumerar únicamente modelos finitos no encontrará este contraejemplo ni certificará la validez general.

Löwenheim permite, para el caso del libro, contramodelos contablemente infinitos cuando hay uno infinito; no los reduce a finitos. El resultado de Trahtenbrot señala además que la validez restringida a finitos tiene obstáculos propios para una axiomatización efectiva completa. El ejemplo prueba la diferencia entre clases de modelos; por sí solo no demuestra todo ese metateorema.

### p50 | P50 · Resolución integrada y premisas indispensables | capítulos 2 y 4 · semántica, prueba y metateoría

**Consigna.** Sea Γ={p→(q∨r),q→s,r→s,¬s}. (a) Derive ¬p. (b) Determine si Γ es consistente. (c) Pruebe que cada premisa es indispensable para esa conclusión dando contramodelos al retirarla. (d) Exprese el resultado como tautología y como insatisfacibilidad.

**Resolución.**

```text
1  p→(q∨r)            Premisa
2  q→s                Premisa
3  r→s                Premisa
4  ¬s                 Premisa
5  │ p                Supuesto
6  │ q∨r              E→ 1,5
7  │ s                E∨ 6,2,3
8  │ ⊥                E¬ 4,7
9  ¬p                 I¬ 5–8
```

Γ tiene modelo **0000** en el orden pqrs; por corrección es consistente. De hecho, ¬s fuerza s=0, los dos condicionales siguientes q=r=0 y el primero p=0, así que es su único modelo sobre esos cuatro átomos.

Contramodelos al retirar respectivamente las premisas 1,2,3,4: **1000**, **1100**, **1010**, **1101**. Cada triple de premisas restantes es verdadero y ¬p falsa; verifique también que la premisa retirada es falsa en su testigo. Así el conjunto es mínimo para obtener ¬p, aunque no sea inconsistente.

Por C4.T2, `⊨[(p→(q∨r))∧(q→s)∧(r→s)∧¬s]→¬p`. Por refutación, `Γ∪{p}` es insatisfacible. Añadir la negación de la conclusión, aquí ¬¬p equivalente a p, produce el contraste con la consistencia de Γ solo.
