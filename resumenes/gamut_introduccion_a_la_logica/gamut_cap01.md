## Resumen — Gamut, Cap. 1 (Introducción)

Fuente: [Gamut PDF][g] · pp. libro ~1–28 (antes de [§2.1 · PDF 42][§2.1]).  
Cursada: [README Lógica](../../README.md) · [Bibliografía](../../BIBLIOGRAFIA.md) · [Cronograma](../../CRONOGRAMA.md) · [Contenidos campus](../../README.md#contenidos-campus) · [guía](../../bibliografia/practica/guia_de_ejercicios.pdf) · [programa 2026](../../administracion/programa/programa_2026.pdf).  
Siguiente: [Cap. 2 · PDF 42][cap2] → [`gamut_cap02.md`](gamut_cap02.md) (pendiente).

### Objetivo del capítulo

No enseña aún a simbolizar ni a armar tablas de verdad. Responde una pregunta más profunda: **¿qué estudia exactamente la lógica?**  
La respuesta se construye por capas: argumento → validez → **forma / esquema** → significado de ciertas palabras → constantes y sistemas → por qué hace falta un lenguaje formal (con un marco histórico que explica por qué la lógica moderna es como es).

### Frase-síntesis (examen)

La lógica no estudia *de qué* hablan los argumentos, sino la **estructura** que hace que un argumento sea necesariamente correcto o incorrecto.

### Prioridad para aprobar

| Prioridad | Qué retener | Por qué |
| --- | --- | --- |
| Alta | Validez ≠ verdad fáctica; prueba con “si las premisas fueran V…” | Núcleo de todo el curso |
| Alta | Validez = **forma**; esquemas; abstraer contenido | Base de simbolización ([cap. 2 · PDF 42][cap2]–[cap. 3 · PDF 81][cap3]) |
| Alta | Esquema válido (11) vs inválido emparentado (12); (13) cuantificacional | Entrena el ojo formal |
| Alta | Constantes lógicas vs términos descriptivos | Qué se fija al formalizar |
| Media | Por qué lenguaje formal (ambigüedad, engaño gramatical) | Motiva la notación del práctico |
| Baja (1 pasada) | Historia [§1.4 · PDF 23][§1.4]–[§1.5 · PDF 30][§1.5] | Contexto; rara vez es el score del parcial |

Autotest express: ¿podés escribir un argumento válido con premisas falsas **y** su esquema? Si no → [Formas y estructuras](#formas-y-estructuras).

---

### Recorrido tutorial

#### Parte 1 — ¿Qué es un argumento?

Un **argumento** (sentido lógico, no pelea): secuencia de oraciones con **premisas** al inicio y **conclusión** al final. Puede tener subargumentos; Gamut los deja de lado por ahora ([§4.1 · PDF 133][§4.1]).

La lógica no pregunta primero “¿son verdaderas las premisas?”. Pregunta:

> Si las premisas **fueran** todas verdaderas, ¿la conclusión **tendría** que serlo también?

Eso es **validez**. La conclusión de un argumento válido es **consecuencia lógica** de sus premisas. Arranque del libro: [§1.1 · PDF 15][§1.1].

#### Parte 2 — La lógica estudia la forma, no el contenido

Da igual perros, política o extraterrestres: dos argumentos de temas distintos pueden compartir la **misma forma** y ser válidos (o inválidos) por la misma razón.

Sustituís “Juan” por “Pedro”, “fiesta” por “reunión”: si solo cambió el contenido descriptivo y se conservaron *o* / *no*, la validez se mantiene. Eso motiva los **esquemas de argumento** (letras + constantes fijas). → detalle en [Formas y estructuras](#formas-y-estructuras) ([§1.1 · PDF 15][§1.1]).

#### Parte 3 — ¿Por qué la forma importa?

Razonamos bien muchas veces sin conocer todos los hechos del mundo: basta el significado de ciertas palabras (*y*, *o*, *si… entonces*, *no*, *todos*, *alguno*). Esas expresiones **cargan** la inferencia. Investigar qué esquemas son válidos es, en parte, investigar su significado ([§1.2 · PDF 18][§1.2]).

#### Parte 4 — Constantes lógicas

¿Por qué *y* parece “lógica” y *perro* no? ([§1.3 · PDF 21][§1.3])

- **Constantes lógicas:** significado fijo **dentro del sistema**; dan validez **estructural** (*y*, *o*, *no*, *si… entonces*, *todo*, *alguno*…).
- **Términos descriptivos / variables lógicas:** cambian con el tema (*perro*, *Juan*, *rojo*) o, en el formalismo, letras sin significado fijo ($p,q,r$, etc.).

No hay frontera mágica perfecta (Gamut lo admite), pero el criterio operativo es: ¿la expresión aporta validez **por forma** o por contenido del mundo?

#### Parte 5 — Sistemas lógicos

No existe **una** lógica universal que capture todos los argumentos válidos. Hay **sistemas**: cada uno = **constantes + interpretación** → clase de esquemas válidos ([§1.3 · PDF 21][§1.3]).

- Lógica **proposicional** ([cap. 2 · PDF 42][cap2] / [§2.1 · PDF 42][§2.1]): conectivas / negación.
- Lógica de **predicados** ([cap. 3 · PDF 81][cap3] / [§3.1 · PDF 81][§3.1]): eso + cuantificadores.
- Otras: modal, temporal, epistémica, deóntica…; o las mismas constantes con otra lectura (p.ej. intuicionista, cf. [§4.3.5 · PDF 156][§4.3.5]).

#### Parte 6 — Historia (para qué sirve)

No es adorno: explica por qué la lógica moderna se volvió un **lenguaje formal preciso** y por qué desconfiamos de la gramática superficial. Bloque: [§1.4 · PDF 23][§1.4]–[§1.5 · PDF 30][§1.5].

| Hito | Idea útil para el curso |
| --- | --- |
| Aristóteles | Silogística; cuantificación simple; lógica ligada al razonamiento en lenguaje natural ([§1.4 · PDF 23][§1.4]) |
| Estoicos | Conectivas; paradoja del mentiroso → más tarde objeto/metalenguaje (Tarski) |
| Edad Media | Uso/mención; intentos con cuantificación múltiple |
| Leibniz | Ideal de cálculo de validez (*calculemus*) — inspirador; la lógica de predicados luego resulta **indecidible** ([§4.4 · PDF 169][§4.4]) |
| Frege (1879) | Relaciones n-arias; construcción paso a paso; cuantificación múltiple; composicionalidad |
| Russell | Forma gramatical engañosa ≠ forma lógica; descripciones definidas ([§1.5.1 · PDF 30][§1.5.1], luego [§5.2 · PDF 180][§5.2]) |
| Lenguaje ordinario / lingüística | Límites de la formalización ([§1.5.2 · PDF 33][§1.5.2], [§1.5.3 · PDF 35][§1.5.3]); semántica formal (Montague → vol. 2) |

#### Parte 7 — Forma lógica vs forma gramatical

La gramática puede engañar: oraciones con aspecto similar pueden tener formas lógicas distintas (y al revés). Eso es crítico cuando **traduzcas** lenguaje natural → formal ([§1.5.1 · PDF 30][§1.5.1]; [cap. 2 · PDF 42][cap2]–[cap. 3 · PDF 81][cap3]).

#### Parte 8 — ¿Por qué un lenguaje formal?

El natural tiene ambigüedad, vaguedad, estructuras engañosas. Un lenguaje formal fija vocabulario + sintaxis, desambigua (p.ej. con paréntesis) y permite hablar con precisión de *todas* las oraciones de cierta forma ([§1.6 · PDF 39][§1.6]). Constantes vs variables; lenguaje **objeto** vs **metalenguaje**; uso vs mención.

---

### Formas y estructuras

Esta es la pieza que el [cap. 1 · PDF 15][§1.1] está entrenando, aunque todavía sin tablas de verdad. Texto base: [§1.1 · PDF 15][§1.1].

#### Qué es un esquema

Abstracción de un argumento concreto: se **eliminan** los elementos que no afectan la validez (quién es Juan, qué es una fiesta) y se **conservan** las expresiones responsables de la forma (*o*, *no*, *todos*…).

- Letras $A,B$ (en [§1.1 · PDF 15][§1.1]): oraciones arbitrarias.
- En esquemas cuantificacionales: $P,Q$ = propiedades; $a$ = individuo.

Si **toda** sustitución de las letras por expresiones del tipo adecuado da un argumento válido → el esquema es **válido**.

#### Esquema central (11) — válido (*o* + *no*)

Idea del libro: premisa disyuntiva + negación de un disyunto ⊢ el otro disyunto.

$$
\begin{array}{c}
A \lor B \\
\neg A \\
\hline
B
\end{array}
$$

Instancia típica (ejemplo (1) del libro, [§1.1 · PDF 15][§1.1]): *Juan viene o María viene* / *Juan no viene* / *María viene*.  
Misma forma con Pedro/reunión → sigue válido: la validez no depende del contenido.

#### Esquema emparentado (12) — inválido (cambia la “conectiva”)

Si reemplazás la *o* por otra construcción (Gamut: “$A$ si $B$”), la forma **ya no es la misma** y el esquema **deja de ser válido**:

$$
\begin{array}{c}
A \text{ si } B \\
\neg A \\
\hline
B
\end{array}
$$

Lección de examen: no basta “hay dos oraciones y un no”; importa **qué** constante estructura la premisa.

#### Esquema (13) — válido (cuantificador *todos*)

$$
\begin{array}{c}
\text{Todos los } P \text{ son } Q \\
a \text{ es } P \\
\hline
a \text{ es } Q
\end{array}
$$

Acá las letras no son oraciones completas: $P,Q$ predicados, $a$ individuo. Misma idea de forma, otro “alfabeto”. En [cap. 3 · PDF 81][cap3] esto se vuelve $\forall x(Px \rightarrow Qx)$, $Pa$ ⊢ $Qa$.

#### Contrastes que fijan la idea de forma

| Caso | ¿Válido? | Lección |
| --- | --- | --- |
| Premisas falsas + forma buena (peces/mamíferos/Moby Dick) | Sí | Validez ≠ verdad de las premisas |
| Todo verdadero + forma mala (caballos → “todos los mamíferos son vertebrados”) | No | Verdad fáctica no alcanza |
| Mismo patrón (11) con otro contenido | Sí | Contenido irrelevante |
| Mismo “aspecto” pero otra constante (12) | No | La constante define la forma |

#### Ambigüedad estructural (motivo del formal) — [§1.6 · PDF 39][§1.6]

*Las mujeres y los hombres ancianos tienen prioridad* + *Mi madre es mujer* ⊢ *prioridad*: válido **solo** bajo una lectura del alcance de *ancianos*. El natural deja la estructura incierta; el formal la fuerza (paréntesis / árbol).

#### Mapa hacia caps. 2–4

| Forma que ya viste | Dónde se vuelve herramienta |
| --- | --- |
| Esquemas con oraciones + conectivas + ¬ | [Cap. 2 · PDF 42][cap2] ([§2.1 · PDF 42][§2.1], [§2.2 · PDF 43][§2.2]) |
| + cuantificadores / predicados / individuos | [Cap. 3 · PDF 81][cap3] ([§3.1 · PDF 81][§3.1]) |
| Validez semántica + DN | [Cap. 4 · PDF 133][cap4] ([§4.1 · PDF 133][§4.1], [§4.3 · PDF 147][§4.3]) |

---

### Conceptos clave (4 niveles)

#### Argumento

1. **Intuición:** Un paquete “por estas razones → esta conclusión”, no una discusión acalorada.
2. **Definición precisa:** Secuencia de oraciones: premisas al comienzo, conclusión al final ([§1.1 · PDF 15][§1.1]).
3. **Ejemplos / contraejemplos:** (1)–(5) del libro son argumentos (válidos). Una sola afirmación sin pretensión inferencial no es un argumento en este sentido.
4. **En el examen:** Identificar premisas vs conclusión antes de hablar de validez.

#### Validez

1. **Intuición:** “No hay manera de que las premisas sean V y la conclusión F.”
2. **Definición precisa:** Si todas las premisas son verdaderas, la conclusión **debe** serlo. Independiente de que de hecho lo sean ([§1.1 · PDF 15][§1.1]).
3. **Ejemplos / contraejemplos:** Válido con premisas falsas (5); inválido con todo verdadero (6).
4. **En el examen:** Trampa clásica: “las premisas son verdaderas, entonces el argumento es válido” → **falso**.

#### Esquema de argumento / forma

1. **Intuición:** La “plantilla” compartida por muchos argumentos concretos.
2. **Definición precisa:** Representación esquemática; letras por expresiones de cierta categoría; constantes fijas. Esquema válido = toda sustitución adecuada produce argumento válido ([§1.1 · PDF 15][§1.1]).
3. **Ejemplos / contraejemplos:** (11) válido; (12) inválido; (13) válido cuantificacional.
4. **En el examen:** Pedir la forma; o decidir validez **mirando solo la forma**; o detectar que dos textos “distintos” son el mismo esquema.

#### Constante lógica

1. **Intuición:** Palabra cuyo trabajo es estructurar inferencias, no describir el mundo.
2. **Definición precisa:** Expresión de significado fijo en un sistema; aporta validez estructural ([§1.3 · PDF 21][§1.3]).
3. **Ejemplos / contraejemplos:** *o*, *no*, *todos* sí; *mamífero*, *fiesta* no (en el sentido del criterio de Gamut).
4. **En el examen:** “¿Qué hay que cuidar al simbolizar?” → las constantes; el resto se vuelve letra.

#### Sistema lógico

1. **Intuición:** Un “paquete” de herramientas de validez, no “la” lógica.
2. **Definición precisa:** Constantes + interpretación → clase de esquemas válidos ([§1.3 · PDF 21][§1.3]).
3. **Ejemplos / contraejemplos:** Proposicional vs predicados; clásica vs intuicionista ([§4.3.5 · PDF 156][§4.3.5]).
4. **En el examen:** Saber en qué sistema estás (solo conectivas vs también $\forall,\exists$).

#### Composicionalidad (Frege)

1. **Intuición:** El significado de lo compuesto se arma con el de las partes + la regla de combinación.
2. **Definición precisa:** Principio de composicionalidad del significado ([§1.2 · PDF 18][§1.2], [§1.4 · PDF 23][§1.4]).
3. **Ejemplos / contraejemplos:** Construir $A\lor B$ y luego negar un disyunto; un cuantificador por paso en Frege.
4. **En el examen:** Más teórico aquí; vuelve fuerte en semántica de [cap. 2 · PDF 42][cap2]–[cap. 3 · PDF 81][cap3].

#### Forma lógica vs forma gramatical

1. **Intuición:** Cómo se comporta en la inferencia vs cómo “se ve” en la lengua.
2. **Definición precisa:** La apariencia gramatical puede desviar de la forma que rige la validez (Russell / [§1.5.1 · PDF 30][§1.5.1]).
3. **Ejemplos / contraejemplos:** Descripciones definidas ([§5.2 · PDF 180][§5.2]); pasiva vs activa (Frege: griegos/persas); *nada* vs *nieve* en Carnap.
4. **En el examen:** Al traducir: no calcar la gramática; buscar la forma lógica.

---

### No confundir

| A | B | Trampa |
| --- | --- | --- |
| Válido | Premisas verdaderas | Válido con premisas falsas es posible |
| Inválido | Conclusión falsa | Puede haber conclusión verdadera “de casualidad” |
| Misma gramática | Misma forma lógica | (12) se *parece* a (11) y no vale |
| Constante lógica | Término descriptivo | *todos* vs *avión* |
| Argumento concreto | Esquema | El esquema abstrae el contenido |
| Usar | Mencionar | Amsterdam ciudad vs «Amsterdam» palabra |
| Lenguaje objeto | Metalenguaje | Hablar *en* vs hablar *sobre* el formalismo ([§1.6 · PDF 39][§1.6]) |

---

### Puente a lo que sigue

| Este capítulo deja plantada… | …y el libro la desarrolla en |
| --- | --- |
| Esquemas con *o*, *y*, *si*, *no* | [Cap. 2 · PDF 42][cap2] — conectivas, tablas ([§2.1 · PDF 42][§2.1], [§2.2 · PDF 43][§2.2]) |
| Esquemas con *todos* / *alguno* | [Cap. 3 · PDF 81][cap3] — predicados ([§3.1 · PDF 81][§3.1]) |
| Validez como relación entre oraciones | [Cap. 4 · PDF 133][cap4] — semántica + DN ([§4.1 · PDF 133][§4.1], [§4.3 · PDF 147][§4.3]) |
| Forma engañosa / descripciones | [Cap. 5 · PDF 177][cap5] ([§5.2 · PDF 180][§5.2]) |
| Ambigüedad del natural | Traducción al formal ([§1.6 · PDF 39][§1.6]; vol. 1 y 2) |

El score de aprobación de la materia no está en memorizar Aristóteles: está en **ver formas** y luego calcular/derivar (guía, TAUT, DN).

---

### Autotest

1. Definí validez **sin** usar la palabra “correcto”.
2. Inventá un argumento válido con al menos una premisa absurda; escribí su esquema.
3. Tomá el esquema (11) y cambiá solo la constante que une $A$ y $B$ para obtener un esquema inválido (estilo (12)).
4. ¿Por qué (6) del libro (caballos/mamíferos/vertebrados) no es válido aunque todo sea verdadero?
5. Clasificá: *si… entonces*, *necesariamente*, *mesa*, *alguno* — ¿constante lógica (en algún sistema) o descriptivo? ¿Dónde dudás?
6. Dá un caso en que la gramática sugiera una forma y la lógica otra.

*(Conviene responder en papel antes de releer el [PDF][g].)*

---

### Una página para el examen

- Argumento = premisas + conclusión ([§1.1 · PDF 15][§1.1]).
- Válido ⟺ imposible premisas V y conclusión F; **no** exige premisas de hecho V.
- Verdad de premisas/conclusión: ni necesaria ni suficiente para validez.
- La lógica mira **forma** (esquemas), no el tema.
- Esquema válido = toda sustitución adecuada conserva validez.
- Conservar constantes (*o*, *no*, *todos*…); abstraer contenido en letras.
- (11) válido; cambiar la constante puede invalidar (12); (13) = patrón $\forall$-estilo.
- Sistema = constantes + interpretación ([§1.3 · PDF 21][§1.3]).
- Gramática ≠ forma lógica ([§1.5.1 · PDF 30][§1.5.1]); por eso simbolizamos.
- Formal: desambiguar y hacer explícita la estructura ([§1.6 · PDF 39][§1.6]).
- Historia: prioridad baja salvo que la teórica lo pida ([§1.4 · PDF 23][§1.4]–[§1.5 · PDF 30][§1.5]).

---

### Comentario / dudas

- El otro resumen-tutor acertó el arco pedagógico; lo que había que reforzar era **operacionalizar la forma** (11)/(12)/(13) y el criterio de sustitución.
- ¿Cuánto de [§1.4 · PDF 23][§1.4]–[§1.5 · PDF 30][§1.5] entra en parcial? Contrastar primera teórica / campus; estudiar como mapa, no como lista de fechas.
- Próximo esfuerzo de estudio: [Cap. 2 · PDF 42][cap2] [§2.1 · PDF 42][§2.1]–[§2.2 · PDF 43][§2.2] + ejercicios de la guía (ahí la forma se vuelve cálculo).

### Vínculo con la cursada

- **Unidad:** 1 ([Bibliografía](../../BIBLIOGRAFIA.md) — Gamut [cap. 1 · PDF 15][§1.1]–[cap. 2 · PDF 42][cap2]).
- **Para qué ahora:** vocabulario de validez/forma/constantes **antes** de conectivas y tablas.
- **Próximo paso:** [§2.1 · PDF 42][§2.1]–[§2.2 · PDF 43][§2.2] + guía; generar [`gamut_cap02.md`](gamut_cap02.md).
- **Pendientes:** confirmar en clase el peso evaluativo de la parte histórica.

---

[g]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf
[§1.1]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=15
[§1.2]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=18
[§1.3]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=21
[§1.4]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=23
[§1.5]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=30
[§1.5.1]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=30
[§1.5.2]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=33
[§1.5.3]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=35
[§1.6]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=39
[§2.1]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=42
[§2.2]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=43
[§3.1]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=81
[§4.1]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=133
[§4.3]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=147
[§4.3.5]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=156
[§4.4]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=169
[§5.2]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=180
[cap2]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=42
[cap3]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=81
[cap4]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=133
[cap5]: ../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf#page=177
