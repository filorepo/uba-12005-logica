## Consulta rápida

### inicio | Lógica · notas para el parcial | GAMUT · capítulos 1, 2 y 4

**Referencia de consulta en papel.** Definiciones, los 23 teoremas numerados de los capítulos 2 y 4, reglas con restricciones, procedimientos y respuestas desarrolladas. Marco por defecto: lógica clásica bivalente; en predicados, dominios no vacíos.

**Notación.** `p,q,r`: letras proposicionales. `φ,ψ,χ`: metavariables para fórmulas. `Γ,Δ`: conjuntos de premisas. `V`: valuación. `M`: modelo. `g`: asignación de individuos a variables. `≡`: equivalencia lógica (metalenguaje). `↔`: bicondicional (lenguaje objeto). `⇒` y «sii»: implicación y equivalencia en el metalenguaje. `[t/x]φ`: sustituir las apariciones libres de `x` por `t`.

**Localización.** Las referencias C2.T1 y C4.T1 distinguen la numeración de cada capítulo. B01–B24 conservan las consignas del banco del documento original; P01–P50 son problemas nuevos con soluciones. Los números de página de este índice corresponden a estas notas.

### mapa | Índice de consulta | Localizadores para papel

| Tema | Página |
|---|---|
| Fundamentos, significado e historia | @fundamentos |
| Sintaxis y formalización proposicional | @sintaxis |
| Semántica, equivalencias y tablas | @semantica |
| Funciones de verdad y completitud funcional | @funciones |
| Conectivas subordinantes | @subordinantes |
| Consecuencia, modelos y contraejemplos | @consecuencia |
| C4.T1–T13: deducción semántica y extensionalidad | @c4t1 |
| Deducción natural proposicional | @deduccion |
| Cuantificadores y restricciones | @cuantificadores |
| C4.T14–T18: corrección, completitud, consistencia | @correccion |
| Decidibilidad y otros resultados metalógicos | @metalogi |
| Banco original: B01–B24 | @b01 |
| Problemas nuevos: P01–P50 | @p01 |
| Índice de los 50 problemas | @indice-p |

### emergencia | Elegir el método | Consulta inmediata

| Consigna | Qué hay que producir |
|---|---|
| «¿Es válido?» | Prueba o imposibilidad de `Γ=1, φ=0`. Si es inválido, una interpretación completa con ese patrón. |
| «¿Es contingente?» | Un testigo con valor 1 **y otro** con valor 0. |
| «Pruebe para toda fórmula» | Argumento con valuación arbitraria, inducción o metateorema; ejemplos aislados no bastan. |
| «Refute» | Una instancia que cumpla todas las hipótesis y viole la conclusión. |
| «Derive» | Líneas, reglas, referencias y descarga de supuestos. Una tabla no es una derivación. |
| «Son equivalentes» | Igualdad en todas las valuaciones, dos consecuencias o validez del bicondicional. |
| «Es consistente» | Por definición, no deriva `⊥`; un modelo lo acredita por corrección. |

**Tres errores decisivos.** `Γ ⊭ φ` no equivale a `Γ ⊨ ¬φ`; `⊬ φ` no equivale a `⊢ ¬φ`; una instancia válida no vuelve válido un esquema inválido. «No encontré prueba» tampoco establece no derivabilidad.

## Capítulo 1 · Introducción

### fundamentos | Argumento, validez y forma | §§1.1–1.3 · pp. 1–8

**Argumento:** secuencia de oraciones declarativas organizadas como premisas y conclusión; puede contener subargumentos cuyas conclusiones funcionan como premisas posteriores. Identificar una conclusión es reconocer su función, no su posición en el texto.

**Validez deductiva:** es imposible que todas las premisas sean verdaderas y la conclusión falsa. No afirma la verdad efectiva de ninguna premisa. Un argumento válido puede tener premisas falsas e incluso conclusión falsa. Lo excluido es tener todas las premisas verdaderas **y** conclusión falsa. La verdad efectiva de premisas y conclusión tampoco basta para la validez. **Solidez** (terminología habitual): validez más premisas verdaderas.

**Esquema:** abstracción que conserva la estructura relevante, por ejemplo `A∨B, ¬A / B`. Un esquema válido admite únicamente instancias válidas mediante sustitución uniforme apropiada. La forma incluye el significado fijo de las constantes: cambiar `∨` por `→` puede destruir la validez.

**Constantes lógicas:** expresiones de interpretación fija dentro del sistema; su elección y su interpretación caracterizan el sistema. El vocabulario no lógico puede variar de interpretación. En LP las constantes son conectivas; en LPO se añaden cuantificadores y, cuando corresponde, identidad. La lógica **modal** trata posibilidad y necesidad; la **temporal**, tiempos y operadores como «siempre» o «alguna vez»; la **epistémica**, conocimiento y creencia; la **deóntica**, permiso y obligación. El conjunto de posibles constantes es abierto y la frontera entre contribución estructural y contenido descriptivo no es completamente nítida. No toda expresión significativa es una constante lógica.

### significado | Significado y composicionalidad | §§1.2–1.3

**Consecuencia lógica:** relación de preservación necesaria de verdad entre premisas y conclusión. Estudiar las inferencias autorizadas por una expresión esclarece parte de su significado; no agota necesariamente sus condiciones de uso.

**Composicionalidad de Frege:** el significado de una expresión compuesta queda determinado por el significado de sus componentes y el modo sintáctico de combinarlos. La estructura importa: `¬(p∧q)` y `¬p∧q` contienen los mismos símbolos principales, pero se construyen de distinto modo.

**Oraciones declarativas:** describen estados de cosas y, en el marco clásico, son verdaderas o falsas. Preguntas y órdenes no reciben sin más esos valores, aunque admiten relaciones semánticas análogas que pueden estudiarse con métodos lógicos. **Forma lógica** es la estructura pertinente para las inferencias; **forma gramatical** es la organización lingüística manifiesta. No tienen por qué coincidir.

### historia | Lógica y lingüística antes del siglo XX | §1.4 · pp. 9–15

**Aristóteles.** Silogística: inferencias de dos premisas con términos y proposiciones categóricas. Formas tradicionales: universal afirmativa «Todo A es B», universal negativa «Ningún A es B», particular afirmativa «Algún A es B», particular negativa «Algún A no es B». Se centra en cuantificación simple. «No todo A es B» no equivale a «Ningún A es B».

**Estoicos.** Inferencias dependientes de conectivas, como modus ponens; investigación de la verdad y paradojas. **Mentiroso:** si una oración afirma su propia falsedad, suponerla verdadera lleva a falsa y suponerla falsa lleva a verdadera. La distinción de Tarski entre lenguaje objeto y metalenguaje bloquea la atribución irrestricta de verdad al propio nivel.

**Gramática antigua.** Alejandría: clasificación y regularidades; Dionisio de Tracia sistematiza categorías gramaticales. Pérgamo enfatiza las irregularidades del lenguaje. La clasificación gramatical y el análisis lógico se influyen, pero persiguen fines distintos.

**Escolástica.** Teoría de la suposición: función referencial de los términos en contexto. *Suppositio formalis/materialis* anticipa uso/mención. **Distribución:** en «Todo A es B», se habla de todos los A, pero no necesariamente de todos los B. **Categoremáticos:** expresiones con referencia propia, como «hombre»; **sincategoremáticos:** «todo», «no», cuya contribución aparece al combinar expresiones. Los modistas buscan fundamentos racionales y una gramática universal; distinguen gramáticas descriptivas y especulativas.

**Cuantificación múltiple.** «Alguien es visto por todos» implica «Todos ven a alguien»; la inversa falla porque el individuo puede variar. **Leibniz:** *characteristica universalis* (lenguaje preciso), *ars combinatoria* (operaciones simbólicas) y *calculus ratiocinator* (cálculo de inferencias). **Frege:** relaciones de cualquier aridad, composición paso a paso, cuantificación múltiple; sustituye el privilegio del sujeto gramatical por posiciones argumentales. La indecidibilidad limita el ideal de un cálculo universal de decisión.

### sigloxx | Forma lógica, filosofía y lingüística | §§1.5.1–1.5.3 · pp. 16–24

**Russell:** la forma gramatical puede sugerir inferencias y compromisos ontológicos injustificados. Las descripciones definidas se analizan mediante existencia, unicidad y predicación. «El F es G» no obliga a aceptar un objeto inexistente como referente cuando no hay F. Así responde a la «barba de Platón» y a la ontología de objetos inexistentes de Meinong.

**Positivismo lógico / Carnap:** análisis lógico y construcción de lenguajes precisos para superar confusiones, con orientación empirista y antimetafísica. **Wittgenstein:** del análisis de la estructura lógica al estudio del uso y la disolución de confusiones filosóficas. **Ryle:** expresiones sistemáticamente engañosas; análisis del lenguaje ordinario. **Austin:** las distinciones acumuladas en el uso son un punto de partida para el análisis conceptual; el lenguaje ordinario puede perfeccionarse. Su teoría de actos de habla, desarrollada por Searle, contribuye a la pragmática. **Analítico / sintético:** verdad en virtud del significado frente a verdad que requiere cómo es el mundo; su delimitación es un problema filosófico y no coincide simplemente con una descripción empírica de usos. **Empirismo / racionalismo:** el debate sobre origen y justificación del conocimiento reaparece en la discusión del innatismo lingüístico.

**Russell / Strawson.** Para Russell, la existencia forma parte de lo afirmado por la descripción; para Strawson, es una **presuposición** de su uso. Si falla, el uso no resulta simplemente falso: en ese análisis no produce una afirmación verdadera o falsa. Presuponer no equivale a afirmar ni a implicar materialmente.

**Chomsky:** gramática generativo-transformacional, estructura superficial/profunda; la precisión sintáctica favorece el desarrollo semántico, pero estructura profunda y forma lógica no se identifican automáticamente. **Katz y Postal:** interpretación semántica ligada a la estructura profunda; la semántica generativa intenta una base semántica. **Bar-Hillel y Reichenbach:** puentes entre lógica y lingüística. **Davidson:** aplicar una teoría de la verdad al lenguaje natural. **Montague:** tratar lenguajes naturales y formales con herramientas matemáticas comunes y semántica composicional. La lingüística formula hipótesis empíricas; el análisis filosófico de conceptos no se reduce a recopilar usos.

### lenguaje | Lenguaje formal, niveles y uso/mención | §1.6 · pp. 25–27

**Lenguaje formal = vocabulario + sintaxis.** El vocabulario contiene constantes lógicas, variables lógicas y signos auxiliares. La sintaxis define las expresiones complejas mediante reglas explícitas; la semántica les asigna interpretaciones. «Variable lógica» es la denominación amplia del libro para expresiones de significado no fijado; no debe confundirse siempre con una variable individual de LPO.

**Tres razones para formalizar:** aislar esquemas, resolver ambigüedades estructurales y disponer de una clase de expresiones exactamente definida sobre la cual demostrar resultados generales. La traducción debe preservar el razonamiento relevante; formalizar no decide por sí solo cuál lectura del lenguaje natural quiso comunicar alguien.

**Lenguaje objeto:** aquello sobre lo que hablamos. **Metalenguaje:** con qué hablamos de él. Son funciones contextuales: el español puede desempeñar ambas. `p→q` es una fórmula; «`p→q` tiene tres símbolos» la menciona; `⊨(p→q)` formula una afirmación metalingüística sobre ella. `φ` y `ψ` son metavariables para fórmulas, no letras proposicionales adicionales.

**Uso/mención:** en «Roma es una ciudad» se usa el nombre; en «“Roma” tiene cuatro letras» se menciona la expresión. No trasladar propiedades de la palabra al objeto ni viceversa.

## Capítulo 2 · Lógica proposicional

### sintaxis | Definición inductiva de fórmula | §2.3 · Definición 1 · pp. 37–42

**Base:** cada letra proposicional de L es fórmula. **Paso unario:** si `φ` es fórmula, `¬φ` lo es. **Paso binario:** si `φ,ψ` son fórmulas, `(φ∧ψ)`, `(φ∨ψ)`, `(φ→ψ)` y `(φ↔ψ)` lo son. **Cierre:** sólo son fórmulas las obtenidas por un número finito de esas aplicaciones. El cierre excluye expresiones espurias e infinitas.

**Atómica:** letra proposicional. **Compuesta:** obtenida por una regla de formación. **Árbol constructivo:** exhibe las aplicaciones desde las hojas atómicas hasta la fórmula. **Conectiva principal:** la introducida en el último paso. **Subfórmulas:** la fórmula misma y, recursivamente, las de sus componentes inmediatos; una subcadena cualquiera no tiene por qué ser subfórmula. Distinguir una subfórmula de sus múltiples ocurrencias.

**Ejemplo:** en `¬(p∧q)→(r∨p)` la principal es `→`; las subfórmulas distintas son `p,q,r,p∧q,¬(p∧q),r∨p` y la fórmula total. `q→r` no es subfórmula.

**Paréntesis:** se pueden omitir los exteriores y aplicar convenciones explícitas. Negación liga más fuertemente; para combinaciones distintas o condicionales anidados, escribir paréntesis. La asociatividad semántica de `∧` y `∨` no hace idénticas sus distintas construcciones sintácticas. La sintaxis ordinaria introduce conectivas sincategoremáticamente: no son fórmulas por sí solas. §2.7 modifica esas categorías.

### conectivas | Conectivas y tablas básicas | §§2.1–2.2 · pp. 29–36

Una conectiva es **veritativo-funcional** si el valor de la compuesta depende sólo de los valores de sus argumentos. «Porque» añade una relación explicativa; dos oraciones verdaderas no bastan para hacer verdadero «A porque B». Tampoco se reducen sin más a tablas las actitudes «cree que» o la necesidad modal.

| φ | ψ | ¬φ | φ∧ψ | φ∨ψ | φ→ψ | φ↔ψ | φ⊕ψ | φ↓ψ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |

`⊕` abrevia disyunción exclusiva; `↓` es NOR o daga de Quine: `¬(φ∨ψ)`. La disyunción usual `∨` es inclusiva. **Condicional material:** sólo falso con antecedente verdadero y consecuente falso. No afirma causalidad, relevancia, sucesión temporal ni conocimiento del nexo. **Bicondicional:** verdadero cuando coinciden ambos valores.

### traduccion | Formalización: dirección, alcance y ambigüedad | §§2.2–2.3

| Lenguaje natural | Traducción |
|---|---|
| Si A, B / B si A / A basta para B | `A→B` |
| A sólo si B / B es necesario para A | `A→B` |
| A es necesario para B | `B→A` |
| A si y sólo si B | `A↔B` |
| A a menos que B | `¬B→A ≡ A∨B` |
| Ni A ni B | `¬A∧¬B ≡ ¬(A∨B)` |
| No ambos | `¬(A∧B)` |
| A o B, pero no ambos | `(A∨B)∧¬(A∧B)` |
| A aunque B / A pero B | `A∧B` (contenido veritativo) |

**Diccionario:** representar de modo uniforme cada oración atómica; no absorber una negación en una letra si luego se necesita relacionarla con la afirmación. **«A menos que»** no agrega por sí solo exclusividad: con A y B verdaderas la traducción inclusiva es verdadera. Si el contexto exige exclusión, explicitarla.

**Alcance:** «No A y B» puede ser `¬A∧B` o `¬(A∧B)`; se decide por la lectura del texto. **Suficiente / necesario:** en `A→B`, A es suficiente para B y B necesario para A. La recíproca `B→A` y la inversa `¬A→¬B` no se siguen; sí la contrapositiva `¬B→¬A`.

### semantica | Valuación y clasificación semántica | §2.5 · pp. 46–56

Una **valuación** `V: Form(L)→{0,1}` extiende una asignación arbitraria a letras proposicionales y respeta recursivamente:

`V(¬φ)=1` sii `V(φ)=0`.

`V(φ∧ψ)=1` sii ambos valen 1; `V(φ∨ψ)=1` sii alguno vale 1.

`V(φ→ψ)=0` sii `V(φ)=1` y `V(ψ)=0`.

`V(φ↔ψ)=1` sii `V(φ)=V(ψ)`.

La asignación a los átomos determina una única extensión: se calculan los componentes antes que la principal. Dos valuaciones que coinciden en los átomos de una fórmula coinciden en ella. Con n átomos distintos hay **2ⁿ filas**, aunque haya más ocurrencias.

**Tautología:** verdadera en toda V, `⊨φ`. **Contradicción:** falsa en toda V. **Contingencia:** verdadera en alguna V y falsa en otra. **Satisfacible:** verdadera en alguna V; incluye tautologías y contingencias. **Insatisfacible:** contradicción. Una fórmula no tautológica puede ser contradictoria o contingente.

**Equivalencia lógica:** `φ≡ψ` sii para toda V, `V(φ)=V(ψ)`. No exige identidad de símbolos, sentido pragmático ni sinonimia. Todas las tautologías son equivalentes entre sí; todas las contradicciones también; no todas las contingencias.

### c2t1 | Teoremas semánticos numerados | §2.5 · C2.T1–T4

**C2.T1.** `φ≡ψ` **sii** `⊨(φ↔ψ)`. Prueba: en cualquier V, el bicondicional vale 1 exactamente si los dos valores coinciden. Pasar de igualdad en una V a equivalencia universal sería un error de cuantificación.

**C2.T2.** Si φ es tautología, ¬φ es contradicción: para toda V, `V(φ)=1`, luego `V(¬φ)=0`.

**C2.T3.** Si φ es contradicción, ¬φ es tautología: el mismo argumento intercambia 0 y 1. Por doble negación, también valen las correspondientes recíprocas.

**C2.T4.** φ es contingente **sii** ¬φ es contingente. Los testigos `V₁(φ)=1`, `V₂(φ)=0` se convierten respectivamente en `V₁(¬φ)=0`, `V₂(¬φ)=1`; la inversa es idéntica.

**Cómo probar una afirmación general:** tomar una V arbitraria y aplicar definiciones. **Cómo refutarla:** dar fórmulas concretas y verificar hipótesis y fracaso de la conclusión. Que `φ∨ψ` sea tautología no fuerza que algún disyunto sea tautología: `p∨¬p`.

### leyes | Equivalencias de trabajo | §§2.5–2.6

| Ley | Esquema de equivalencia |
|---|---|
| Doble negación | `¬¬φ ≡ φ` |
| De Morgan | `¬(φ∧ψ) ≡ ¬φ∨¬ψ`; `¬(φ∨ψ) ≡ ¬φ∧¬ψ` |
| Condicional | `φ→ψ ≡ ¬φ∨ψ ≡ ¬(φ∧¬ψ)` |
| Negar condicional | `¬(φ→ψ) ≡ φ∧¬ψ` |
| Contraposición | `φ→ψ ≡ ¬ψ→¬φ` |
| Bicondicional | `φ↔ψ ≡ (φ→ψ)∧(ψ→φ)` |
| Otra forma de ↔ | `φ↔ψ ≡ (φ∧ψ)∨(¬φ∧¬ψ)` |
| Conmutatividad | `φ∧ψ ≡ ψ∧φ`; análoga para `∨,↔,⊕` |
| Asociatividad | `(φ∧ψ)∧χ ≡ φ∧(ψ∧χ)`; análoga para `∨,↔,⊕` |
| Distributividad | `φ∧(ψ∨χ) ≡ (φ∧ψ)∨(φ∧χ)`; intercambiar `∧/∨` da la dual |
| Idempotencia | `φ∧φ ≡ φ`; `φ∨φ ≡ φ` |
| Absorción | `φ∧(φ∨ψ) ≡ φ`; `φ∨(φ∧ψ) ≡ φ` |
| Exportación | `(φ∧ψ)→χ ≡ φ→(ψ→χ)` |
| Casos | `(φ∨ψ)→χ ≡ (φ→χ)∧(ψ→χ)` |

**Constantes abreviadas:** `⊤` es cualquier tautología y `⊥` cualquier contradicción (o falsum del cálculo). `φ∧⊤≡φ`; `φ∨⊥≡φ`; `φ∨⊤≡⊤`; `φ∧⊥≡⊥`; `φ→⊥≡¬φ`; `⊥→φ≡⊤`; `φ→⊤≡⊤`; `⊤→φ≡φ`.

### tautologias | Tautologías destacadas e información | §2.5 · ejercicios 8–12

**Esquemas:** identidad `φ→φ`; simplificación `(φ∧ψ)→φ`; adición `φ→(φ∨ψ)`; debilitamiento `φ→(ψ→φ)`; EFSQ `¬φ→(φ→ψ)`; tercero excluido `φ∨¬φ`; no contradicción `¬(φ∧¬φ)`; Peirce `((φ→ψ)→φ)→φ`; linealidad `(φ→ψ)∨(ψ→φ)`; distribución del condicional `[φ→(ψ→χ)]→[(φ→ψ)→(φ→χ)]`.

**Información como conjunto de posibilidades:** `Mod(φ)={V:V(φ)=1}`. Afirmar φ restringe las valuaciones compatibles; agregar ψ produce la intersección `Mod(φ)∩Mod(ψ)`. Menos posibilidades compatibles significan más información. Una tautología no excluye ninguna; una contradicción deja ninguna. Equivalencia = mismos modelos; consecuencia `φ⊨ψ` = inclusión `Mod(φ)⊆Mod(ψ)`.

**Átomos disjuntos:** si φ y ψ no comparten letras y ninguna es tautología, pueden combinarse sus respectivas valuaciones falsificadoras; por eso `φ∨ψ` tampoco es tautología. Sin independencia de vocabularios, esa combinación puede ser imposible, como ocurre con p y ¬p.

### funciones | Funciones y funciones de verdad | §§2.4, 2.6 · pp. 43–45, 57–60

**Función `f:A→B`:** asigna a cada elemento de A exactamente un valor de B. A es dominio. El **rango** de Gamut es B, lo que suele llamarse **codominio**; la imagen efectiva `f[A]` puede ser menor. Es **sobre B / sobreyectiva** si `f[A]=B`. No confundir función f con uno de sus valores f(a).

**Aridad:** número de argumentos; unaria, binaria, ternaria, n-aria. El dominio de una n-aria puede escribirse `A₁×…×Aₙ`. Notación prefija `f(x,y)` e infija `x f y`. Composición: aplicar una función a valores de otra cuando los tipos encajan.

**Conmutativa:** `f(x,y)=f(y,x)`. **Asociativa:** `f(x,f(y,z))=f(f(x,y),z)` cuando las composiciones están definidas. Son propiedades distintas. `∧,∨,↔,⊕` tienen ambas; `→` no tiene ninguna; NOR es conmutativa pero no asociativa.

**Función de verdad:** `f:{0,1}ⁿ→{0,1}`. Hay **2^(2ⁿ)** funciones n-arias: cada una de las 2ⁿ entradas recibe independientemente uno de dos valores. Para n=1: 4; n=2: 16; n=3: 256. No confundir cantidad de funciones con cantidad de filas. Las cuatro unarias son constante 1, identidad, negación y constante 0.

**Ejercicio 15 de §2.6:** f es conservadora si `f(x,y)=f(x,x∧y)`; es genuinamente binaria si depende de ambos argumentos. La condición exige `f(0,0)=f(0,1)`. Excluyendo constantes y funciones de un solo argumento, quedan `x∧y`, `x∧¬y`, `x→y` y `¬(x∧y)`.

### c2t5 | Completitud funcional y construcción normal | §2.6 · C2.T5

**C2.T5:** para toda función de verdad n-aria (n≥1) existe una fórmula φ sobre `p₁,…,pₙ` tal que para toda V, `V(φ)=f(V(p₁),…,V(pₙ))`. Un conjunto de conectivas es **funcionalmente completo** si permite representar todas esas funciones mediante fórmulas.

**Prueba constructiva / forma normal disyuntiva (FND):** por cada fila donde f vale 1, formar la conjunción de todos los átomos, afirmados si allí valen 1 y negados si valen 0; disyuntar esas conjunciones. Cada **mintermino** selecciona exactamente su fila. Si no hay filas verdaderas, usar `p₁∧¬p₁`. Esto prueba completitud de `{¬,∧,∨}`. Para funciones sin argumentos se requieren constantes veritativas si el lenguaje las incluye.

**Forma normal conjuntiva (FNC):** por cada fila falsa, formar una disyunción que sea falsa sólo allí: átomo afirmado si allí vale 0, negado si vale 1. Conjuntar esas cláusulas. Si no hay filas falsas, usar `p₁∨¬p₁`. FND y FNC no necesitan ser las expresiones más breves.

**Bases menores:** `{¬,∨}` porque `φ∧ψ≡¬(¬φ∨¬ψ)`; `{¬,∧}` por la dual; `{¬,→}` porque `φ∨ψ≡¬φ→ψ`. **NOR sola:** `¬φ≡φ↓φ`; `φ∨ψ≡(φ↓ψ)↓(φ↓ψ)`. **NAND** (`φ↑ψ≡¬(φ∧ψ)`, complemento práctico): `¬φ≡φ↑φ`; `φ∧ψ≡(φ↑ψ)↑(φ↑ψ)`.

**Probar incompletitud:** hallar una propiedad preservada por toda construcción e incompatible con alguna función. Sólo `∧,∨` produce funciones monótonas; sin constantes, sólo `→` preserva 1. Ninguno puede expresar negación.

### cadenas | Bicondicionales y disyunciones múltiples | §2.6 · cierre

Aunque ↔ y ⊕ son asociativas, su iteración no expresa automáticamente «todos iguales» ni «exactamente uno». Con tres argumentos, `(p↔q)↔r` y `(p⊕q)⊕r` son verdaderas cuando hay **un número impar** de valores verdaderos (uno o tres).

**Todos iguales:** `(p↔q)∧(q↔r)`, verdadera en 111 y 000. **Exactamente uno:** `(p∧¬q∧¬r)∨(¬p∧q∧¬r)∨(¬p∧¬q∧r)`, falsa en 111. En general, XOR iterada expresa paridad impar, no unicidad. Con cuatro argumentos, el bicondicional iterado expresa paridad par.

La lectura natural «o bien A, o bien B, o bien C» exige fijar si se trata de exclusión global. No basta duplicar la conectiva binaria exclusiva. Esta diferencia ilustra por qué una conectiva n-aria del lenguaje natural no siempre se interpreta como una simple iteración de su aparente versión binaria.

### subordinantes | Sintaxis categorial alternativa | §2.7 · pp. 61–67

**Coordinación / subordinación:** la sintaxis proposicional usual combina φ y ψ directamente mediante una conectiva binaria. En el análisis subordinante, «si φ» es una expresión que espera otra oración para producir «si φ, ψ». La coordinación sintáctica no implica conmutatividad semántica.

**Cuatro categorías:** fórmulas; conectivas unarias (básica ¬); coordinantes binarias (básicas ∧,∨); subordinantes (básica `↦`, aquí diferenciada de →).

**Reglas:** (i) toda expresión básica pertenece a su categoría; (ii) si φ es fórmula y s subordinante, `s(φ)` es unaria; (iii) si u es unaria y φ fórmula, `u(φ)` es fórmula; (iv) si b es binaria y φ,ψ fórmulas, `(φ)b(ψ)` es fórmula; (v) cierre por aplicaciones finitas. Así `↦(p)` es conectiva unaria compuesta y `(↦(p))(q)` una fórmula equivalente a `p→q`.

**Interpretación general I:** a las fórmulas asigna valores y a las conectivas funciones. `I(¬)=f¬`, `I(∧)=f∧`, `I(∨)=f∨`. Para la subordinante, `I(↦)=g`, donde **g(0)=constante 1** y **g(1)=identidad**. Tipo: `g:{0,1}→({0,1}→{0,1})`; g no devuelve directamente un valor de verdad.

**Cláusulas composicionales:** `I(s(φ))=I(s)(I(φ))`; `I(u(φ))=I(u)(I(φ))`; `I((φ)b(ψ))=I(b)(I(φ),I(ψ))`. Por tanto `I((↦(φ))(ψ))=g(I(φ))(I(ψ))=V(φ→ψ)`. Se modifica la sintaxis y se explicitan tipos semánticos, conservando las condiciones de verdad.

## Capítulo 4 · Argumentos e inferencias

### consecuencia | Validez semántica y modelos | §§4.1–4.2.1 · Definiciones 1–3

**C4.D1:** `φ₁,…,φₙ/ψ` es válido si todo modelo que interpreta su vocabulario y hace verdaderas todas las premisas hace verdadera ψ. El esquema no afirma que efectivamente haya modelos de las premisas.

**C4.D2(a): modelo apropiado.** Interpreta todas las letras de predicado, constantes y símbolos de función del argumento. **C4.D2(b):** `Γ⊨ψ` sii para todo modelo apropiado M, si `M⊨γ` para cada `γ∈Γ`, entonces `M⊨ψ`. Se formula aquí para oraciones cerradas. **C4.D3 (LP):** reemplazar modelos por valuaciones V y verdad por valor 1.

**Contraejemplo / contramodelo:** una interpretación apropiada que satisface todas las premisas y falsifica la conclusión. Su existencia establece `Γ⊭ψ`. Una sola premisa falsa impide que una interpretación sea contraejemplo, cualquiera sea el valor de la conclusión. Con Γ vacío, `⊨ψ` significa verdad en todas las interpretaciones.

**Postulado de significación:** premisa que fija relaciones de significado no garantizadas por la lógica. `G(a,b),G(b,c) ⊭ G(a,c)` para una relación arbitraria; añadir `∀x∀y∀z((Gxy∧Gyz)→Gxz)` hace válida la inferencia. La transitividad de «más grande que» no se debe atribuir a cualquier letra de predicado por su sola forma.

### modelos | Herramientas para leer el capítulo 4 | LPO · convenciones y contraejemplos

Un modelo `M=(D,I)` tiene dominio **D≠∅**; interpreta constantes como elementos, predicados n-arios como relaciones en Dⁿ y funciones n-arias como funciones en D. Una asignación g da valores a variables. Una oración cerrada no depende de g; una fórmula abierta sí puede depender.

`M,g⊨∀xφ` sii para todo `d∈D`, `M,g[x↦d]⊨φ`. `M,g⊨∃xφ` sii existe tal d. **Libre / ligada:** una ocurrencia está ligada por el cuantificador cuyo alcance la incluye; las demás son libres. **Clausura universal:** anteponer cuantificadores para todas las variables libres.

**Sustitución libre de captura:** `[t/x]φ` reemplaza sólo las ocurrencias libres de x y no debe ligar variables que eran libres en t. En `[y/x]∀yRxy`, reemplazar sin renombrar produciría incorrectamente `∀yRyy`; primero renombrar la ligada a z, obteniendo `∀zRyz`. La sustitución de constantes no introduce este problema.

**Contramodelo completo:** especificar D, cada constante y la extensión de cada predicado usado; evaluar las premisas y la conclusión. Para refutar `∀x∃yRxy ⊨ ∃y∀xRxy`, tomar `D={0,1}`, `R={(0,0),(1,1)}`. Cada x se relaciona con alguien, pero no hay un mismo y relacionado desde ambos x.

### propiedades | Consecuencia y satisfacibilidad | §§4.2–4.4 · herramientas derivadas

**Reflexividad:** si `φ∈Γ`, `Γ⊨φ`. **Monotonía:** si `Γ⊨φ` y `Γ⊆Δ`, entonces `Δ⊨φ`. **Corte / transitividad:** si Γ implica cada premisa de Δ y `Δ⊨φ`, entonces `Γ⊨φ`. El orden y las repeticiones de premisas no cambian la consecuencia.

**Refutación:** `Γ⊨φ` sii `Γ∪{¬φ}` es insatisfacible. Negando: `Γ⊭φ` sii `Γ∪{¬φ}` tiene un modelo. Si Γ no tiene modelos, implica cualquier fórmula: no puede existir el contraejemplo requerido. Si φ es universalmente válida, cualquier Γ la implica.

**Límites:** de `Γ⊭φ` no se sigue `Γ⊨¬φ`; con Γ vacío y φ=p, ni p ni ¬p son tautologías. De `Γ⊨φ∨ψ` no se sigue `Γ⊨φ` o `Γ⊨ψ`: con Γ vacío, usar p y ¬p. **Retirar premisas** puede destruir validez; **agregar** no puede destruirla, aunque sí puede destruir satisfacibilidad.

### c4t1 | Deducción semántica y equivalencia | §4.2.2 · C4.T1–T4 · pp. 129–131

**C4.T1(a):** `φ⊨ψ` sii `⊨(φ→ψ)`.

**C4.T1(b):** `Γ,φ⊨ψ` sii `Γ⊨(φ→ψ)`.

**Prueba en ambas direcciones:** los contraejemplos tienen exactamente el mismo patrón: todas las fórmulas de Γ verdaderas, φ verdadera, ψ falsa. Son precisamente los modelos de Γ donde `φ→ψ` resulta falsa. No confundir el condicional del lenguaje objeto con la relación metalingüística de consecuencia.

**C4.T2:** para n≥1, `φ₁,…,φₙ⊨ψ` sii `⊨[φ₁→(φ₂→…(φₙ→ψ)…)]` sii `⊨[(φ₁∧…∧φₙ)→ψ]`. Se obtiene por aplicaciones sucesivas de T1. Con cero premisas queda `⊨ψ`.

**C4.T3:** equivalen (i) `φ⊨ψ` y `ψ⊨φ`; (ii) `φ≡ψ`; (iii) `⊨(φ↔ψ)`. Prueba: si una es verdadera, la otra también; si fuera falsa sólo una, fallaría una de las consecuencias.

**C4.T4:** `(Γ,ψ⊨χ y Γ,χ⊨ψ)` sii `Γ⊨(ψ↔χ)`. Es equivalencia **bajo Γ**; no permite borrar Γ. Ejemplo: `{p}⊨(q↔(p∧q))`, aunque `q` y `p∧q` no son lógicamente equivalentes sin la premisa.

### c4t5 | Extensionalidad para oraciones | §4.2.2 · C4.T5–T7

Sea `C[φ]` una fórmula con una ocurrencia de la subfórmula φ; `C[ψ]` reemplaza esa ocurrencia por ψ. Aquí φ y ψ son **oraciones**, sin variables libres.

**C4.T5:** si `φ≡ψ`, entonces `C[φ]≡C[ψ]`. Se pueden reemplazar sucesivamente varias ocurrencias. La equivalencia de componentes se preserva por las construcciones extensionales; prueba por inducción en la construcción del contexto.

**C4.T6 (principio de extensionalidad):** `φ↔ψ ⊨ C[φ]↔C[ψ]`. En cualquier modelo donde φ y ψ coinciden, la sustitución de una por otra conserva el valor del todo.

**C4.T7:** si `Γ⊨φ↔ψ`, entonces `Γ⊨C[φ]↔C[ψ]`. Aplicar T6 a cada modelo de Γ. Es sustitución de equivalentes **relativa a premisas**.

**Aplicación:** como `∀x(Px∧Qx)≡(∀xPx∧∀xQx)`, puede sustituirse ese componente en `∀x(Px∧Qx)→∃yRy`. No es una regla para reemplazar cualquier subcadena, ni para contextos intensionales como «cree que» sin una teoría adicional.

### c4t8 | Extensionalidad para fórmulas abiertas | §4.2.2 · C4.T8–T10

Sean `x₁,…,xₙ` todas las variables libres de φ y ψ (pueden incluirse otras). Equivalencia de fórmulas abiertas exige igualdad de verdad **para todo modelo y toda asignación**.

**C4.T8:** `φ≡ψ` sii `⊨∀x₁…∀xₙ(φ↔ψ)`.

**C4.T9:** `∀x₁…∀xₙ(φ↔ψ) ⊨ C[φ]↔C[ψ]`.

**C4.T10:** si `Γ⊨∀x₁…∀xₙ(φ↔ψ)`, entonces `Γ⊨C[φ]↔C[ψ]`. Las ocurrencias reemplazadas se entienden como en T5; se mantienen las posiciones de las variables de φ y ψ, y se incluye su totalidad en la clausura. Para n=0 se recuperan los casos de oraciones.

**Por qué la clausura importa:** `Px↔Qx` puede ser verdadera para una asignación particular sin que `∀xPx↔∀xQx` lo sea. Con `D={0,1}`, `P=D`, `Q={0}`, la primera es verdadera para x=0, pero la segunda es falsa. La premisa `∀x(Px↔Qx)` sí autoriza la sustitución bajo el cuantificador.

**Significado extensional:** mismo comportamiento veritativo en todas las interpretaciones/asignaciones relevantes; no implica que dos expresiones tengan todos los mismos usos o matices lingüísticos.

### c4t11 | Identidad y sustitución uniforme | §4.2.2 · C4.T11–T13

**C4.T11:** si s y t son términos sin variables, `s=t ⊨ φ↔[t/s]φ`. Los términos que designan el mismo objeto son intercambiables en esos contextos extensionales.

**C4.T12:** si las variables de los términos `s₁,s₂,t` están entre `x₁,…,xₙ`, entonces `⊨∀x₁…∀xₙ(s₁=s₂ → [s₂/s₁]t=t)`. Es congruencia de los términos: si los argumentos coinciden, las funciones arrojan el mismo objeto. Ejemplo: `a=b ⊨ f(a)=f(b)`.

**C4.T13:** si `φ₁,…,φₙ⊨ψ` en LP y se reemplaza **simultánea y uniformemente** cada letra `pᵢ` por una oración χᵢ de un lenguaje de predicados, se obtiene un argumento válido de LPO. Una instancia de una tautología es universalmente válida. Prueba: un contramodelo de la instancia induciría la valuación `V(pᵢ)=V_M(χᵢ)`, contraejemplo del esquema original.

**No hay recíproca general:** una instancia válida puede provenir de un esquema inválido. `p/q` es inválido; al sustituir ambas letras por r se obtiene `r/r`. Una no tautología puede tener instancias tautológicas.

**Postulados de significación:** `∀x(Sx↔(Hx∧¬Cx))` permite sustituir «soltero» por «hombre no casado» bajo esa premisa; `∀x∀y(Gxy↔Pyx)` vincula «mayor que» y «menor que». Son restricciones a modelos admisibles, no verdades de cualquier interpretación del vocabulario.

## Capítulo 4 · Deducción natural

### deduccion | Derivaciones, supuestos y descarga | §§4.3.1–4.3.3

**Derivación:** secuencia finita de fórmulas justificada por premisas, supuestos y reglas del cálculo, con control de dependencias. `Γ⊢φ` significa que existe una derivación de φ cuyas premisas no descargadas pertenecen a Γ. No hace falta usar todas las premisas disponibles.

**Supuesto provisional:** abre una subderivación. **Descargar:** cerrar la dependencia respecto de ese supuesto mediante una regla que lo autoriza. No borra la fórmula de la página ni descarga otros supuestos por accidente. **Rep:** repetir una fórmula aún accesible. Una línea dentro de una subderivación ya cerrada no queda disponible por haber aparecido antes.

**Teorema:** fórmula derivable sin premisas no descargadas, `⊢φ`. Una prueba de teorema puede utilizar supuestos temporales, siempre que se descarguen. «Demostración» puede usarse ampliamente para una derivación; cuando se opone a derivación desde premisas, se refiere a una prueba sin dependencias finales.

**Reglas de introducción:** cómo obtener una fórmula de cierta conectiva principal. **Reglas de eliminación:** qué se obtiene al disponer de ella. Analizar siempre la conectiva principal; de `p→(q∧r)` no se extrae q por E∧.

### reglaslp | Reglas proposicionales del cálculo | §§4.3.2–4.3.5

| Regla | Datos y resultado |
|---|---|
| I∧ | `φ`, `ψ` permiten `φ∧ψ` |
| E∧ | `φ∧ψ` permite φ y permite ψ |
| E→ | `φ→ψ`, φ permiten ψ |
| I→ | Subprueba `[φ] … ψ`; descargar φ y obtener `φ→ψ` |
| I∨ | φ permite `φ∨ψ` y `ψ∨φ` |
| E∨ (Gamut) | `φ∨ψ`, `φ→χ`, `ψ→χ` permiten χ |
| E¬ | φ y ¬φ permiten `⊥` |
| I¬ | Subprueba `[φ] … ⊥`; descargar φ y obtener ¬φ |
| EFSQ | `⊥` permite cualquier φ |
| ¬¬ (clásica) | `¬¬φ` permite φ |
| Rep | Reiterar una línea accesible |

**E∨ por casos:** obtener χ bajo φ y bajo ψ, descargar ambos supuestos y concluir χ. La presentación de Gamut cierra antes cada caso por I→ y aplica E∨ a los dos condicionales. Ambas formas son equivalentes.

**↔ como abreviatura:** usar `(φ→ψ)∧(ψ→φ)`. Para introducirlo, derivar las dos direcciones; para eliminarlo, extraer la dirección que se necesita. No presentar como primitiva una regla derivada sin aclararlo si la consigna exige sólo reglas básicas.

### negacion | Minimal, intuicionista y clásica | §4.3.5

**Falsum ⊥:** símbolo tratado como siempre falso en la semántica clásica; en el cálculo registra contradicción. Negación se vincula a `φ→⊥`. De φ y ¬φ se obtiene ⊥ por E¬.

**Minimal:** reglas básicas, sin EFSQ ni eliminación general de doble negación. **Intuicionista:** minimal + EFSQ. **Clásica:** intuicionista + `¬¬φ/φ`. Añadir la regla clásica permite derivar tercero excluido y Peirce. La regla EFSQ ya es válida intuicionísticamente; no es lo que distingue por sí solo al cálculo clásico.

**RAA clásica:** si bajo ¬φ se obtiene ⊥, descargar ¬φ y concluir φ; se justifica con I¬ (produce ¬¬φ) y luego ¬¬. **I¬** no necesita ese último principio: de una contradicción bajo φ concluye ¬φ.

**Constructividad:** una prueba clásica de `∃xφ` puede establecer que negar la existencia es imposible sin exhibir un testigo concreto. No trasladar automáticamente a minimal o intuicionista equivalencias clásicas como `¬¬φ≡φ` o `¬∀xφ≡∃x¬φ`.

### estrategia | Diseñar y revisar una derivación | §§4.3.2–4.3.6

| Meta | Apertura de trabajo |
|---|---|
| `φ∧ψ` | Buscar ambos componentes, luego I∧. |
| `φ→ψ` | Suponer φ, buscar ψ, cerrar por I→. |
| `¬φ` | Suponer φ, buscar ⊥, cerrar por I¬. |
| `φ∨ψ` | Buscar un disyunto; si no alcanza, casos o RAA clásica. |
| χ con premisa `φ∨ψ` | Dos casos, misma conclusión χ. |
| `∀xφ` | Instancia con parámetro arbitrario y control de I∀. |
| `∃xφ` | Una instancia legítima, luego I∃. |
| χ desde `∃xφ` | Testigo fresco dentro de una subprueba; χ debe ser independiente de él. |

**Revisión:** numerar líneas; citar reglas y líneas/rangos; controlar qué supuestos quedan abiertos; no reutilizar líneas cerradas; no introducir ni retirar negaciones sin regla; en E∨ cubrir ambos casos; en I∀ y E∃ comprobar frescura. Una derivación prueba validez por corrección; para demostrar invalidez conviene un contramodelo, no narrar intentos fallidos.

### cuantificadores | Las cuatro reglas de cuantificadores | §4.3.6 · pp. 149–154

La presentación del libro trabaja con oraciones y una provisión ilimitada de constantes. Escribimos a para un parámetro individual.

**E∀:** de `∀xφ`, inferir `[a/x]φ`; a puede ser cualquier constante. **I∃:** de `[a/x]φ`, inferir `∃xφ`; no exige que a sea nuevo. En versiones con términos generales, t debe ser libre para x.

**I∀:** de `[a/x]φ`, inferir `∀xφ` **si a no aparece en ningún supuesto no descargado ni en φ**. a debe ser arbitrario. El segundo requisito evita, por ejemplo, generalizar `Raa` a `∀xRax`: a todavía aparece en la matriz `Rax`.

**E∃ (Gamut):** de `∃xφ` y `[a/x]φ→ψ`, inferir ψ **si a no aparece en los supuestos no descargados, en φ ni en ψ**. Para obtener el condicional se abre `[a/x]φ`, se deriva ψ y se descarga la instancia. En la versión por subprueba, a puede figurar en ese supuesto especial, pero no en ninguna otra dependencia abierta ni en la conclusión final.

**Consecuencias:** `∀xPx⊢∃xPx` por E∀ e I∃, usando dominio no vacío. `∃xPx⊬Pa` para una constante fija: el testigo puede ser otro objeto. `Pa⊬∀xPx`: el dato sobre a no autoriza universalizar. Usar testigos nuevos distintos al abrir existenciales distintos; no suponer que designan el mismo objeto ni que necesariamente designan objetos distintos.

### metareglas | Reglas sobre derivabilidad | §4.3.7 · i*–vii*

Las reglas sobre validez de §3.6.5 tienen contrapartes sintácticas:

**i*.** Si `Γ⊢φ` y `Γ⊢φ→ψ`, entonces `Γ⊢ψ` (concatenar derivaciones y E→).

**ii*.** Si `Γ⊢φ` y `Γ⊢ψ`, entonces `Γ⊢φ∧ψ`.

**iii*.** Si `Γ⊢φ∧ψ`, entonces `Γ⊢φ` (y también ψ).

**iv*.** Si `Γ⊢φ`, entonces `Γ⊢φ∨ψ`.

**v*.** Si `Γ⊢φ→ψ`, entonces `Γ⊢¬ψ→¬φ`.

**vi*.** `Γ⊢¬¬φ` sii `Γ⊢φ` en el cálculo clásico.

**vii*.** Para una oración θ con constante c, `⊢θ` sii `⊢∀x([x/c]θ)`, con sustitución libre de captura y x elegida fresca. Con premisas Γ se exige además que c no aparezca en Γ: de `Pc⊢Pc` no se obtiene `Pc⊢∀xPx`.

Las metarreglas hablan de la **existencia de derivaciones** y se prueban transformándolas. La corrección de una regla no depende de que ya se conozca la verdad efectiva de las fórmulas usadas. El contexto de supuestos y las condiciones de generalización siguen siendo indispensables.

## Capítulo 4 · Metateoría

### correccion | Corrección y completitud deductiva | §4.4 · C4.T14–T15

**C4.T14 (corrección):** para oraciones Γ,ψ del lenguaje de predicados, `Γ⊢ψ ⇒ Γ⊨ψ`. No se derivan consecuencias inválidas. Caso sin premisas: `⊢ψ ⇒ ⊨ψ`. **Contrapositiva:** `Γ⊭ψ ⇒ Γ⊬ψ`; un contramodelo impide que exista una derivación correcta.

**Idea de prueba:** inducción sobre la derivación; cada línea es verdadera en los modelos de sus supuestos abiertos. Verificar preservación de verdad en cada regla, incluidas las descargas y restricciones de parámetros.

**C4.T15 (completitud):** `Γ⊨ψ ⇒ Γ⊢ψ`. Toda consecuencia semántica posee una derivación finita. **Contrapositiva:** `Γ⊬ψ ⇒ Γ⊭ψ`; si no hay derivación, hay contramodelo.

**Juntas:** `Γ⊢ψ` sii `Γ⊨ψ`. En LP: teorema sii tautología. En LPO: teorema sii oración universalmente válida; no toda validez de predicados es una instancia de tautología proposicional.

**Tres completitudes distintas:** funcional, de una base de conectivas que expresa todas las funciones de verdad; deductiva, del cálculo respecto de su semántica; completitud de una teoría, que decide cada oración mediante `T⊢φ` o `T⊢¬φ`. El teorema de completitud de la lógica no afirma que cualquier teoría sea completa.

### consistencia | Consistencia y sus equivalencias | §4.4 · C4.D4 y C4.T16–T18

**C4.D4:** Γ es **inconsistente** sii `Γ⊢⊥`; es **consistente** sii `Γ⊬⊥`. Ésta es una definición sintáctica. **Satisfacibilidad:** existencia de un modelo de todas las premisas a la vez. No basta que cada una tenga algún modelo por separado.

**C4.T16(a):** `Γ∪{ψ}` es inconsistente sii `Γ⊢¬ψ`. De izquierda a derecha, descargar ψ por I¬; de derecha a izquierda, añadir ψ a la prueba de ¬ψ y aplicar E¬.

**C4.T16(b):** `Γ∪{ψ}` es consistente sii `Γ⊬¬ψ`. Es la negación de (a).

**C4.T16(c):** `Γ∪{¬ψ}` es consistente sii `Γ⊬ψ`. Usar (b) con ¬ψ y la equivalencia clásica entre derivar ψ y derivar ¬¬ψ.

**C4.T17 (consistencia / existencia de modelo):** si una cadena finita de oraciones es consistente, tiene modelo. Es una forma equivalente del teorema de completitud: la no derivabilidad de ψ mantiene consistente `Γ,¬ψ`, cuyo modelo es un contramodelo de `Γ/ψ`.

**C4.T18:** si una cadena de oraciones tiene modelo, es consistente. Es consecuencia de corrección, pues un modelo de Γ no puede satisfacer ⊥. **Resultado conjunto:** consistente sii satisfacible.

**Consecuencias prácticas:** la unión de conjuntos consistentes puede ser inconsistente (`{p}` y `{¬p}`). Si Γ es consistente, al menos una de `Γ,φ` o `Γ,¬φ` lo es; ambas pueden serlo. Una teoría inconsistente deriva cualquier fórmula en un cálculo con EFSQ.

### metalogi | Decidibilidad, pruebas y sus límites | §4.4 · pp. 157–163

**Metalógica:** estudio de lenguajes, cálculos y semánticas como objetos, incluyendo corrección, completitud, consistencia y decidibilidad. **Decidible:** existe un algoritmo que, para toda entrada, termina y responde correctamente sí o no. **Semidecidible:** garantiza terminar con sí para los casos positivos; puede no terminar en los negativos.

**LP:** la validez de argumentos y la tautologicidad son decidibles por tablas de 2ⁿ filas. **LPO (Church):** la validez universal es indecidible; por reducción también la validez de argumentos. Esto no impide decidir casos particulares ni fragmentos restringidos.

**Axiomatización efectiva:** se pueden reconocer y enumerar sistemáticamente pruebas finitas. Por completitud, buscar en esa enumeración semidecide validez de LPO: si es válida se encontrará prueba; si es inválida, la búsqueda puede continuar siempre. Verificar una prueba dada y encontrar/descartar toda prueba posible son problemas distintos.

**Fragmentos:** la lógica monádica relacional (predicados unarios, sin funciones de aridad positiva) es decidible. El ejercicio final trata la consecuencia entre oraciones universales del lenguaje relacional: la ausencia de funciones permite reducir la búsqueda relevante a ciertos modelos finitos. No extender estas afirmaciones indiscriminadamente al añadir funciones o más poder expresivo.

### metateoremas | Otros resultados expresos de §4.4 | pp. 159–163

**Löwenheim, versión del libro:** si una inferencia tiene contramodelo infinito, tiene uno enumerablemente infinito (en los lenguajes contables considerados). No afirma que necesariamente tenga contramodelo finito ni que todos sus modelos sean contables.

**Hilbert–Bernays, formulación expuesta:** si una inferencia tiene contraejemplo, puede obtenerse uno aritmético mediante sustituciones adecuadas de predicados. **Lectura sustitucional de Quine:** validez como preservación de verdad bajo sustituciones lingüísticas apropiadas; el resultado conecta ese enfoque con el de modelos y ofrece una motivación nominalista. No proporciona un algoritmo general de decisión.

**Modelos finitos / Trahtenbrot:** validez en todos los modelos finitos no coincide con validez en todos los modelos. Para lenguajes relacionales suficientemente expresivos, las valideces finitas no admiten un cálculo efectivo correcto y completo. Ejemplo: toda relación transitiva e irreflexiva sobre un dominio finito no vacío tiene un elemento maximal. `(ℕ,<)` satisface las dos propiedades y no tiene maximal; es un contramodelo infinito.

**Lindström:** caracteriza el poder de primer orden mediante propiedades metalógicas. El libro lo presenta informalmente en términos de completitud y Löwenheim, advirtiendo que hacen falta precisiones. La formulación técnica habitual usa compacidad y Löwenheim–Skolem descendente para lógicas abstractas con las condiciones estructurales correspondientes. No es un teorema sin condiciones sobre cualquier sistema imaginable.

**Segundo orden con semántica plena:** sus valideces no admiten axiomatización efectiva completa; puede haber cálculos correctos, pero no capturan todas las valideces. Distinguir esta limitación de la indecidibilidad de LPO, que sí posee cálculo efectivo completo. **Beth**, mencionado al cierre: la definibilidad implícita en primer orden puede convertirse en definibilidad explícita; vincula definiciones y estructura de las teorías.

### fuentes | Fuentes y alcance | Referencia editorial

**Fuente primaria:** L. T. F. Gamut, *Introducción a la lógica*, Eudeba, 2002: capítulo 1, pp. 1–27; capítulo 2, pp. 29–67; capítulo 4, pp. 121–164. La numeración T1–T5 y T1–T18 reproduce la de los capítulos 2 y 4. El índice temático sigue todas sus secciones y subsecciones. Las herramientas auxiliares de LPO hacen explícitos los prerrequisitos necesarios para leer el capítulo 4.

**Banco de origen:** 24 consignas tomadas del HTML aportado, que las rotula como procedentes de parciales anteriores. El archivo no proporciona fechas, cátedras ni copias de esos exámenes. Se conservan identificadas como B01–B24; no se les atribuye una frecuencia documentada. **Banco nuevo:** P01–P50, problemas originales basados en los temas y tipos de razonamiento del libro, con respuestas modelo. Son práctica exigente, no una predicción de las consignas del próximo examen.

**Convenciones de lectura:** las soluciones usan lógica clásica salvo indicación expresa. Las referencias por § o por teorema permiten volver al enunciado aplicable. Las demostraciones breves explicitan el paso decisivo; los ejercicios de deducción natural incluyen las líneas y las descargas.
