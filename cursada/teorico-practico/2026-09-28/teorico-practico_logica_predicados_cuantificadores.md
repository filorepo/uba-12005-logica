# Lógica — teorico-practico
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-09-28 |
| Tipo | teorico-practico |
| Docente | No identificado |
| Tema principal | Introducción a la lógica de predicados: sintaxis, variables, cuantificadores, alcance y variables libres/ligadas; diferencias entre predicación y existencia; reglas básicas de inferencia con cuantificadores |
| Bibliografía mencionada | No identificada |
| Link a la ficha | No identificado |

## Objetivos de la clase
- Introducir la sintaxis básica de la lógica de primer orden (predicados, términos, fórmulas atómicas).
- Presentar la noción de variables, constantes y la distinción entre fórmulas que son oraciones y fórmulas que no lo son (funciones proposicionales).
- Definir y ejemplificar cuantificadores universal y existencial, y explicar su semántica informal (dominio de discurso).
- Explicar alcance de cuantificadores y la distinción entre variables ligadas y libres; definir formalmente qué es una oración (fórmula sin variables libres).
- Mostrar reglas generales de manipulación de cuantificadores (eliminación del ∀, introducción del ∃) y el procedimiento típico de prueba en lógica de predicados: "desarmar" cuantificadores, operar proposicionalmente y volver a cuantificar.
- Aclarar la diferencia entre predicar una propiedad y afirmar existencia (por qué "existir" no es un predicado de la misma clase que "caminar").

## Mapa conceptual
| Tema | Relación | Nota |
|---|---:|---|
| Sintaxis de la lógica de predicados | amplía | incluye predicados n-arios, términos (constantes/variables), conectivas y cuantificadores |
| Términos individuales (constantes / variables) | constituyen | los argumentos de predicados |
| Fórmulas atómicas | base para | construcción recursiva de fórmulas con conectivas y cuantificadores |
| Cuantificadores (∀, ∃) | modifican | funciones proposicionales para producir oraciones |
| Alcance de cuantificadores | determina | qué variables quedan ligadas por cada cuantificador |
| Variables ligadas / libres | condicionan | si una fórmula es oración o función proposicional |
| Dominio del discurso | semántica | cuantificadores cuantifican sobre este conjunto |
| Inferencia con cuantificadores | método | eliminar cuantificadores → razonamiento proposicional → reintroducir cuantificadores |

---

## Desarrollo

### 1. Del lenguaje proposicional a la lógica de predicados
#### Idea central
En lógica proposicional tratamos a las proposiciones como unidades indivisibles (p, q, r). Cada letra proposicional representa una oración completa susceptible de verdad o falsedad. La lógica de predicados (lógica de primer orden) introduce una mirada "más fina": las expresiones elementales tienen estructura interna. En lugar de tratar a "P" como una unidad, ahora consideramos predicados aplicados a términos: por ejemplo, A(a) (donde A es un predicado monádico y a un nombre propio) o R(a,b) (predicado binario con dos argumentos). Eso permite expresar relaciones, propiedades y cuantificar sobre objetos.

Esta ampliación aumenta drásticamente el poder expresivo del lenguaje: puede formalizarse gran parte de la matemática y muchas expresiones científicas, pero a costa de una sintaxis y semántica más complejas.

#### Ejemplo trabajado en clase
- Predicado monádico: Camina(x).
  - Con una constante: Camina(s) — "Sócrates camina" (ejemplo: s = Sócrates).
  - Con una variable: Camina(x) — función proposicional; no es todavía una oración.

- Predicado binario: HermanoDe(x,y).
  - HermanoDe(a,b) — "a es hermano de b".
  - HermanoDe(x,y) — función proposicional que necesita la asignación de x e y para evaluarse.

#### Aclaración importante
No todas las fórmulas son oraciones. Una fórmula con variables libres (como Camina(x) o HermanoDe(x,y)) no tiene valor de verdad hasta que las variables se instancien (por constantes) o se liguen por cuantificadores. La clase enfatizó que ahora hay expresiones que no son verdaderas ni falsas por sí mismas: las denominó funciones proposicionales (o fórmulas abiertas).

---

### 2. Componentes del lenguaje: términos, predicados y aridad
#### Definición o idea central
- Términos individuales: entidades que denotan objetos del dominio. Hay dos clases básicas:
  - Constantes individuales: nombres propios (p.ej. s, a, b).
  - Variables individuales: x, y, z, x1, x2, ... (infinita cantidad).
- Letras predicativas: símbolos que representan propiedades o relaciones. Tienen una aridad n (monádicas, binarias, ternarias, ...). Se suelen escribir como P, Q, R o con letras descriptivas: G(x) (griego), E(x) (europeo), A(x,y) (amar).
- Fórmula atómica: una letra predicativa seguida de n términos singulares (constantes o variables). Ejemplo: P(t1,...,tn).

Reglas de composición (cláusulas esenciales, versión resumida):
1. Si A es una letra de predicado n-aria y t1,...,tn son términos singulares (constantes o variables), entonces A(t1,...,tn) es una fórmula (atómica).
2. Si φ es fórmula, entonces ¬φ es fórmula.
3. Si φ y ψ son fórmulas, entonces (φ ∧ ψ), (φ ∨ ψ), (φ → ψ), (φ ↔ ψ) son fórmulas.
4. Si φ es fórmula y x es una variable individual, entonces ∀x φ y ∃x φ son fórmulas.

La cuarta cláusula introduce cuantificadores y da lugar a la posibilidad de fórmulas atómicas con variables libres y a fórmulas cerradas (oraciones) cuando todas las variables quedan ligadas.

#### Ejemplo trabajado en clase
- "María ama a José": A(m,j).  
- "Alguien ama a María": ∃x A(x,m).
- "Todos aman a alguien": ∀x ∃y A(x,y).

#### Aclaración importante
La primera cláusula usa la noción de término singular: no distingue para la sintaxis entre constantes y variables. Para la semántica sí importará qué son constantes y qué son variables (las constantes denotan individuos fijos en la interpretación; las variables se asignan a distintos elementos).

---

### 3. Dominio del discurso y su papel semántico
#### Idea central
En semántica, los cuantificadores no son vagos: referencian un conjunto determinado de objetos llamado dominio del discurso (o universo de discurso). El significado de ∀x y ∃x depende de ese dominio.

- ∀x φ(x) quiere decir: "para todo objeto del dominio, φ se cumple".
- ∃x φ(x) quiere decir: "existe al menos un objeto del dominio para el cual φ se cumple".

El dominio puede ser cualquier conjunto que el hablante o el contexto fije: personas, números, dioses olímpicos, ciudades, etc. Elegir el dominio es parte de la interpretación. En lenguaje coloquial suele estar implícito por el contexto; en formalización hay que explicitarlo o acordarlo tácitamente.

#### Ejemplo trabajado en clase
- Si el dominio son personas, ∀x (Persona(x) → Ama(x,m)) se lee "todas las personas aman a María" (o "cada persona que es persona ama a María", dependiendo del predicado).
- Si el dominio incluye ciudades, objetos o eventos, predicados como Ama(x,m) podrían no tener sentido para todos los objetos; por eso, a menudo se agrega una condición (p.ej. Persona(x)) para restringir el cuantificador.

#### Aclaración importante
- Si se quiere mezclar dominios (por ejemplo, cuantificar separadamente sobre personas y sobre objetos), hay dos enfoques: (i) usar un dominio mixto y predicados que distingan las clases (Persona(x)), o (ii) usar lógica multirres (multi-sorted logic) con varios dominios. La clase mencionó que éstas son complicaciones posteriores; por ahora se trabaja con un dominio único por teoría.

---

### 4. Funciones proposicionales vs oraciones; cuantificadores como ligadores
#### Definición o idea central
- Función proposicional (fórmula abierta): una fórmula que contiene variables libres; no tiene valor de verdad hasta que las variables se instancien o se cuantifiquen.
- Oración (fórmula cerrada): una fórmula sin variables libres; puede ser verdadera o falsa relativas a una interpretación (dominio + asignación de constantes y predicados).
- Los cuantificadores "ligan" variables: cuando una variable aparece en el alcance de un cuantificador, esa ocurrencia de la variable queda ligada por ese cuantificador. Si no está en el alcance de ningún cuantificador que la ligue, queda libre.

Terminología:
- “Alcance” (scope) de una aparición del cuantificador ∀x o ∃x: la fórmula sobre la cual ese cuantificador actúa. El alcance depende de la estructura sintáctica (árbol de construcción) de la fórmula.

#### Ejemplo trabajado en clase (alcance y ambigüedad)
Se analizaron dos fórmulas que usan cuantificadores y conjunción:

1) (∃x Standing(x)) ∧ (∃x Sitting(x))  
2) ∃x (Standing(x) ∧ Sitting(x))

Interpretación:
- (1) dice: "al menos una persona está de pie, y al menos una (posiblemente otra) persona está sentada". Es verdadera si hay al menos una persona de pie y al menos una persona sentada (pueden ser distintas).
- (2) dice: "existe una persona que está tanto de pie como sentada". En general esto será falso en contextos normales (una misma persona no puede simultáneamente estar de pie y sentada). Por tanto, (1) puede ser verdadera y (2) falsa: el orden/alcance del cuantificador frente a la conjunción cambia el significado.

El error común sería confundir la conjunción de existenciales con la existencia de una conjunción; la diferencia es puramente sintáctica y semántica: dónde queda el cuantificador.

Otro ejemplo clásico (hermanos):
- ∀x ∃y HermanoDe(y,x): "para todo x, existe al menos un y tal que y es hermano de x" — cada individuo tiene algún hermano.
- ∃y ∀x HermanoDe(y,x): "existe algún y que es hermano de todos los x" — hay una persona que es hermano de todos (muy diferente).

#### Aclaración importante
El alcance no es un mero detalle: altera el significado y la verdad de las fórmulas. Reconocer el árbol sintáctico permite identificar correctamente qué variables quedan ligadas por qué cuantificador.

---

### 5. Variables ligadas y libres; definición de oración
#### Definición o idea central
- Una variable x aparece ligada en una fórmula si existe una ocurrencia de un cuantificador que la enlaza dentro de cuyo alcance aparece esa variable.
- Una variable que no se encuentra en el alcance de ningún cuantificador que la ligue se llama libre.
- Una fórmula sin variables libres es una oración (o fórmula cerrada); tiene valor de verdad relativo a una interpretación.
- Si una fórmula tiene al menos una variable libre decimos que es abierta o función proposicional.

La relación cuantificador–variable es local: un cuantificador liga únicamente las ocurrencias de la variable que están dentro de su alcance. Por eso, poner cuantificadores en diferentes lugares del árbol puede ligar variables distintas.

#### Ejemplo trabajado en clase
- Fórmula: ∃x P(x) ∧ ∃x Q(x).  
  Aquí hay dos ocurrencias distintas del cuantificador ∃x; cada uno tiene por alcance su fórmula respectiva. Las variables x que aparecen dentro de P y Q quedan ligadas por sus propios cuantificadores, pero no hay una sola x que sea la misma en ambos conjuntos.

- Fórmula: ∃x (P(x) ∧ Q(x)).  
  Aquí la misma variable x está dentro del alcance del mismo cuantificador y la conjunción exige que exista un mismo individuo que cumpla ambas propiedades.

- Fórmula abierta: P(x). No es oración; x es libre. Si anteponemos ∀x P(x) o ∃x P(x) obtenemos una oración.

#### Aclaración importante
Para transformar una función proposicional en oración hay dos maneras principales:
- Instanciar las variables con constantes individuales (p.ej. reemplazar x por s) — pero esto crea una oración acerca de ese individuo en concreto.
- Anteponer los cuantificadores necesarios (p.ej. ∀x o ∃x) para ligar todas las variables libres.

---

### 6. Reglas operativas: introducir y eliminar cuantificadores; esquema de razonamiento
#### Idea central
En el trabajo con argumentos en lógica de predicados hay un patrón recurrente:
1. Descomponer las premisas cuantificadas (eliminación de ∀ o instanciación de existenciales).
2. Operar con las fórmulas resultantes usando las reglas de la lógica proposicional (conjunción, condicional, etc.).
3. Re-armar la conclusión cuantificada si es necesario (introducción de ∀ o ∃).

Reglas básicas intuitivas (presentadas en clase; aquí se reconstruyen sin formalizar la notación de cada regla de deducción natural):

- Eliminación del cuantificador universal (∀-eliminación / instanciación universal):  
  De ∀x φ(x) se puede inferir φ(t) para cualquier término t (constante o término propio). Es decir: "si algo vale para todos, vale para cada individuo particular".

- Introducción del cuantificador existencial (∃-introducción / generalización existencial):  
  De φ(t) (donde t es un individuo concreto) se puede inferir ∃x φ(x). Es decir: "si algo vale para un individuo particular, entonces hay al menos uno que cumple φ."

Estas dos reglas son directas y naturales. Otras operaciones son más delicadas:
- Introducción del universal (∀-introducción) requiere cuidados para no generalizar a partir de premisas que dependan de supuestos particulares; la clase advirtió que introducir un ∀ no es tan trivial y suele estar sujeto a condiciones (p.ej. que la constante usada no dependa de premisas con supuestos particulares).
- Eliminación del existencial (∃-eliminación) también requiere estrategia (introducir un individuo arbitrario que satisface la propiedad, operar y finalmente retirar esa hipótesis de existencia).

En términos de práctica: muchos razonamientos con cuantificadores consisten en "sacar" los cuantificadores de las premisas para trabajar proposicionalmente y "volver a armar" los cuantificadores en la conclusión.

#### Ejemplo trabajado en clase (esquema de deducción)
Se presentó un argumento típico:

1. ∀x (G(x) → E(x))  — "Todos los griegos son europeos".
2. G(s)              — "Sócrates es griego".
-----------------------------------------
Conclusión: ∃x (G(x) ∧ E(x))  — "Existen (al menos) griegos que son europeos".

Procedimiento:
- De 1, por ∀-eliminación, tomamos la instancia para s: G(s) → E(s).
- De 2 y la instancia se aplica modus ponens para obtener E(s).
- De G(s) y E(s) se puede formar la conjunción G(s) ∧ E(s).
- Aplicando ∃-introducción, inferimos ∃x (G(x) ∧ E(x)).
Este esquema muestra cómo combinar ∀-eliminación y ∃-introducción para extraer un enunciado existencial a partir de una universal y una instancia.

La clase enfatizó que la universal no implica existencia. ∀x (G(x) → E(x)) por sí sola no afirma que exista ningún griego; sólo afirma una condicional general. La existencia aparece sólo cuando tenemos, por ejemplo, una instancia particular o una premisa existencial.

#### Aclaración importante
El cuantificador existencial formaliza la noción de existencia dentro del sistema lógico. No debe confundirse con un predicado que se atribuye a un sujeto. La existencia, en lógica de predicados, se expresa con el cuantificador ∃ y no con una propiedad predicativa como "es existente".

---

### 7. Sobre la semántica: funciones, conjuntos y teoría de conjuntos
#### Idea central
La semántica formal de la lógica de predicados requiere dos tipos de objetos:
- Un dominio D (conjunto de elementos).
- Una interpretación que asigna a cada constante un elemento de D, a cada predicado n-ario una relación n-aria sobre D (conjunto de n-uplas), y a cada función n-aria una función de D^n en D (si el lenguaje tiene símbolos funcionales).

Por eso la semántica suele abordarse con herramientas de teoría de conjuntos: las relaciones se representan como subconjuntos de productos cartesianos del dominio, las funciones como funciones en sentido matemático, etc. La clase adelantó que la sección de semántica en el texto vincula este punto con la teoría de conjuntos.

#### Aclaración importante
- La noción de interpretación hace que constantes "denoten" objetos fijos y que predicados correspondan a conjuntos o relaciones.
- Cambiar el dominio cambia el verdad de muchos enunciados. Por ejemplo, ∃x P(x) puede ser verdadero en un dominio y falso en otro.
- Cuando se formaliza en ejercicios hay que especificar o asumir el dominio para evitar ambigüedad.

---

### 8. Distinción: existencia vs predicación
#### Idea central
Una distinción filosóficamente relevante, subrayada en clase: “existir” no es un predicado ordinario del mismo tipo que “caminar” o “ser hermano de”. En la lógica de predicados clásica, la existencia se expresa por el cuantificador existencial. Tratar "existe" como un predicado (por ejemplo, E(x) signifique “x existe”) conduce a confusiones conceptuales — es el tipo de error histórico que Kant criticó en relación con el argumento ontológico (confundir predicado con una contribución a la existencia).

En términos formales:
- Predicados atribuyen propiedades o relaciones a los objetos del dominio.
- El cuantificador ∃ afirma que el dominio no está vacío con respecto a cierta propiedad; no atribuye una propiedad adicional al sujeto.

#### Ejemplo trabajado en clase
Frases naturales:
- "Existe un griego que es europeo" → formaliza como ∃x (G(x) ∧ E(x)).
- No es correcto traducir "existe" como un predicado monádico del sujeto en el mismo sentido de "es europeo".

La clase mencionó expresiones del lenguaje natural que en apariencias funcionan como predicados pero que, en la formalización lógica, corresponden a cuantificadores (p.ej. "hay alguien", "nadie", "algo").

#### Aclaración importante
Esta distinción es relevante también para el análisis de argumentos filosóficos: atribuir existencia como una propiedad añade un costo ontológico innecesario. La lógica de predicados separa la noción de predicación de la noción de existencia.

---

## Distinciones fundamentales
- Forma / materia: la lógica de predicados formaliza la forma (estructura argumentativa) separadamente del contenido (qué predicados y constantes se usan).
- Sintaxis / semántica: la sintaxis define reglas de formación; la semántica, la interpretación y la verdad.
- Oración / función proposicional: la primera es cerrada y susceptible de verdad/falsedad; la segunda es abierta y requiere cuantificación o instancia.
- Lenguaje natural / lenguaje formal: el primero suele dejar implícito el dominio y la referencia; el segundo exige explicitar esos supuestos.
- Predicado / cuantificador: predicados atribuyen propiedades a objetos; cuantificadores expresan extensión (todos, alguno) sobre el dominio.

---

## Ejemplos centrales de la clase
Selecciono 4 ejemplos trabajados en clase y reconstruyo su análisis.

1) Alcance y conjunción (standing/sitting)
- Enunciados:  
  (a) (∃x Standing(x)) ∧ (∃x Sitting(x))  
  (b) ∃x (Standing(x) ∧ Sitting(x))
- Concepto ilustrado: alcance del cuantificador y diferencia entre conjunción de existenciales y existencia de una conjunción.
- Análisis: (a) es verdadera si hay al menos una persona de pie y al menos una sentada (posiblemente distintas). (b) exige una misma persona que esté a la vez de pie y sentada. En la mayor parte de contextos (un aula) (a) puede ser verdadera y (b) falsa.
- Error frecuente: confundir ambas fórmulas como equivalentes.

2) Orden de cuantificadores (hermano)
- Enunciados:  
  (i) ∀x ∃y HermanoDe(y,x) — "cada persona tiene (al menos) un hermano".  
  (ii) ∃y ∀x HermanoDe(y,x) — "existe alguna persona que es hermano de todas".
- Concepto ilustrado: el orden de cuantificadores cambia el significado.
- Análisis: (i) y (ii) no son equivalentes; (i) puede ser verdadera sin que exista un único individuo hermano de todos.
- Error frecuente: pensar que el intercambio de orden es inofensivo.

3) Sillero/ejemplo de general→existencial (Greeks/Europeans / Sócrates)
- Premisas (reconstruidas):  
  1. ∀x (G(x) → E(x)).  
  2. G(s).  
  Conclusión: ∃x (G(x) ∧ E(x)).
- Concepto ilustrado: combinación de ∀-eliminación y ∃-introducción.
- Análisis: aplicar ∀-eliminación a (1) con t = s da G(s) → E(s). Con G(s) se obtiene E(s) → conjunción G(s) ∧ E(s) → ∃x (G(x) ∧ E(x)).
- Error frecuente: pensar que la universal implica por sí sola existencia.

4) Funciones proposicionales frente a oraciones
- Enunciado: Camina(x) es función proposicional; Camina(s) es oración (si s es constante).
- Concepto ilustrado: diferencia entre oración y fórmula abierta.
- Análisis: Camina(x) no tiene valor de verdad hasta cuantificar o instanciar x.

---

## Aspectos técnicos
A continuación se presenta un resumen técnico y notacional de los elementos básicos, con ejemplos en notación formal.

Símbolos y notación (convenciones usadas aquí):
- Variables: $x,y,z,\dots$
- Constantes individuales: $s,a,b,\dots$ (por ejemplo $s$ para Sócrates)
- Letras predicativas: $G, E, H, A,\dots$ (aridad indicada: $G$ monádico, $H$ binario, etc.)
- Conectivas proposicionales: $\lnot, \land, \lor, \to$
- Cuantificadores: $\forall, \exists$

Fórmulas atómicas:
- Si $P$ es predicado monádico y $t$ es término (constante o variable), entonces $P(t)$ es fórmula.
- Si $R$ es predicado binario y $t_1,t_2$ son términos, entonces $R(t_1,t_2)$ es fórmula.

Formación recursiva de fórmulas:
- Si $\varphi$ es fórmula, $\lnot\varphi$ es fórmula.
- Si $\varphi,\psi$ son fórmulas, $(\varphi\land\psi), (\varphi\lor\psi), (\varphi\to\psi)$ son fórmulas.
- Si $\varphi$ es fórmula y $x$ variable, $\forall x \varphi$ y $\exists x \varphi$ son fórmulas.

Definición de alcance:
- Sea $\forall x \varphi$ (o $\exists x \varphi$) una fórmula. La subfórmula $\varphi$ es el alcance (scope) de esa ocurrencia del cuantificador. Si dentro de $\varphi$ aparece una ocurrencia de la variable $x$, esa ocurrencia de $x$ queda ligada por dicho cuantificador.

Variables libres/ligadas:
- Una ocurrencia de variable es ligada si está dentro del alcance de un cuantificador que la cuantifica.
- Una ocurrencia de variable es libre si no está ligada por ningún cuantificador.
- Una fórmula es cerrada (oración) si no contiene variables libres.

Reglas informales básicas (esquema):
- ∀-eliminación: de $\forall x \varphi(x)$ inferir $\varphi(t)$ para cualquier término $t$.
- ∃-introducción: de $\varphi(t)$ inferir $\exists x \varphi(x)$.
- (para ejercicio posterior: ∃-eliminación y ∀-introducción requieren mayor formalización y condiciones; prestad atención a las reglas del sistema de deducción que uséis).

Ejemplo formal (esquema de prueba mostrado en clase):
$$
\begin{aligned}
1.\ & \forall x (G(x) \to E(x)) \\
2.\ & G(s) \\
\hline
3.\ & G(s) \to E(s) \quad (de\ 1\ \text{por}\ \forall\text{-elim.})\\
4.\ & E(s) \quad (de\ 2\ y\ 3\ por\, \text{MP})\\
5.\ & G(s)\land E(s) \quad (de\ 2\ y\ 4)\\
6.\ & \exists x (G(x)\land E(x)) \quad (de\ 5\ por\ \exists\text{-intro.})
\end{aligned}
$$

Nota técnica (sobre fórmulas "extrañas"): la definición sintáctica que admite cuantificar sobre fórmulas que ya no contienen variables es válida y simplifica la sintaxis; produce fórmulas que no suelen aportar semánticamente (cuantificadores vacuos), pero no son ilegítimas. Por ejemplo $\forall x P(a)$ es sintácticamente permitido aunque la variable $x$ no figure en $P(a)$; su semántica será equivalente a $P(a)$ (en lógicas estándar).

---

## Alcance filosófico
La clase enfatizó varias consecuencias filosóficas y metodológicas:

- Elegir la lógica de primer orden implica un compromiso con una estructura formal que modela la predicación y la cuantificación sobre dominios. Este sistema es potente y sirve para formalizar gran parte de la matemática, pero no es neutral respecto a ciertas distinciones (p.ej. predicados vs existencia).
- La lógica no es mera técnica: las reglas de cuantificación y la distinción entre variables libres y ligadas condicionan cuáles compromisos ontológicos se están haciendo cuando se formula un enunciado (p.ej. afirmaciones existenciales).
- El uso de cuantificadores exige explicitud sobre el dominio; el lenguaje natural tiende a ocultarlo y eso puede generar ambigüedades o errores de traducción.
- La confusión entre existencia como predicado y existencia como cuantificador ha sido fuente de errores históricos (referida la discusión kantiana sobre el argumento ontológico). La lógica de predicados ayuda a clarificar esa diferencia.
- El método de razonamiento en lógica de predicados combina técnicas de la lógica proposicional con reglas para manejar cuantificadores: la lógica de primer orden conserva la estructura deductiva clásica pero exige cuidados añadidos con las reglas de introducción/eliminación de cuantificadores.

---

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Definición de fórmulas y cuantificadores | Se mencionó la sección 3.3 (sintaxis) del texto usado en la materia (no identificada explícitamente en la transcripción) |
| Semántica y teoría de conjuntos | Se indicó que la semántica aparece en secciones 3.4/3.5 del texto (no identificadas con precisión) |

(No se inventaron referencias bibliográficas; la clase remite a secciones del material de curso.)

---

## Qué conviene saber después de esta clase
Checklist de capacidades prácticas:
- [ ] Identificar y formar fórmulas atómicas con predicados de distinta aridad.
- [ ] Distinguir fórmulas abiertas (funciones proposicionales) de oraciones cerradas.
- [ ] Determinar el alcance de cada cuantificador en una fórmula compuesta.
- [ ] Reconocer las ocurrencias libres y ligadas de una variable en una fórmula.
- [ ] Aplicar ∀-eliminación correctamente (instanciación).
- [ ] Aplicar ∃-introducción correctamente.
- [ ] Seguir el esquema general de prueba: eliminar cuantificadores de premisas → razonar proposicionalmente → reintroducir cuantificadores.
- [ ] Explicar por qué el cuantificador existencial formaliza la noción de existencia y por qué no lo es un predicado.
- [ ] Elegir y justificar un dominio de discurso coherente para una formalización dada.

---

## Errores frecuentes
1. Confundir la conjunción de existenciales con la existencia de una conjunción: (∃x P(x)) ∧ (∃x Q(x)) ≠ ∃x (P(x) ∧ Q(x)) en general.
2. Cambiar el orden de cuantificadores sin verificar consecuencias: ∀x ∃y φ(x,y) no equivale a ∃y ∀x φ(x,y).
3. Omitir el dominio del discurso, lo que lleva a traducciones ambiguas o incorrectas del lenguaje natural.
4. Tratar "existir" como un predicado de la misma categoría que "ser griego"; confundir cuantificación con predicación.
5. No distinguir ocurrencias libres y ligadas: creer que una variable está ligada cuando el cuantificador no la alcanza por la estructura sintáctica.
6. Instanciar incorrectamente un ∀ con una constante que depende de supuestos locales (problema para ∀-introducción en sistemas formales).
7. Creer que una premisa universal garantiza existencia por sí misma (falta de importación existencial).

---

## Preguntas de autoevaluación
1. ¿Qué distingue una fórmula atómica de una fórmula compuesta?
2. ¿Cómo se define el alcance (scope) de un cuantificador? Da un ejemplo en el que cambiar el alcance altera la verdad.
3. ¿Qué se entiende por variable libre? ¿Por variable ligada? ¿Cómo se transforma una fórmula abierta en una oración?
4. Traduce al lenguaje formal: "Alguien ama a María" y "Todos aman a alguien". ¿Son estas dos oraciones equivalentes?
5. ¿Por qué ∀x (P(x) → Q(x)) no implica ∃x P(x)? Da un ejemplo.
6. En el argumento: ∀x (G(x) → E(x)), G(s) ∴ ∃x (G(x) ∧ E(x)), ¿qué reglas se aplican y en qué orden?
7. Explica la diferencia entre interpretar "hay alguien" como un predicado y como un cuantificador.
8. ¿Qué problemas pueden surgir si el dominio del discurso incluye objetos heterogéneos (personas, ciudades, números) sin predicados que los distingan?
9. Construye un ejemplo donde (∃x P(x)) ∧ (∃x Q(x)) sea verdadero y ∃x (P(x) ∧ Q(x)) sea falso.
10. ¿Qué es la lógica multivariada (multi-sorted logic) mencionada en la clase y por qué puede ser útil?

---

## Síntesis final
La clase introdujo la lógica de predicados como una extensión natural y potente de la lógica proposicional: ahora las expresiones elementales (predicados aplicados a términos) tienen estructura interna y pueden expresar propiedades y relaciones. Se definió la sintaxis básica: términos individuales (constantes y variables), predicados n-arios, fórmulas atómicas, conectivas y cuantificadores. Un punto central fue distinguir entre funciones proposicionales (fórmulas abiertas con variables libres) y oraciones (fórmulas cerradas). Para comprender correctamente el significado de cuantificadores hay que atender al dominio del discurso: ∀x y ∃x cuantifican sobre ese conjunto. La noción de alcance del cuantificador es esencial porque determina qué ocurrencias de variables quedan ligadas; esa estructura sintáctica condiciona el sentido de las fórmulas, como se mostró con ejemplos de conjunción y cuantificación y con el clásico par ∀x ∃y R(y,x) frente a ∃y ∀x R(y,x). En cuanto a reglas de inferencia, la clase destacó la simplicidad relativa de dos operaciones básicas —la eliminación del universal (instanciación) y la introducción del existencial— y presentó el esquema típico de razonamiento: quitar cuantificadores, aplicar razonamiento proposicional y volver a articular cuantificadores en la conclusión. Filosóficamente, se recordó que la existencia se expresa mediante cuantificadores y no debe confundirse con un predicado; la distinción evita errores ontológicos clásicos. Finalmente, se señaló la necesidad de dominar la identificación de variables libres/ligadas y del alcance para poder formalizar correctamente enunciados del lenguaje natural y llevar a cabo deducciones en lógica de primer orden.

---

## Glosario
| Término | Definición breve |
|---|---|
| Predicado | Símbolo que expresa una propiedad o relación; tiene aridad n. |
| Término individual | Constante o variable que denota un objeto del dominio. |
| Fórmula atómica | Predicado aplicado a términos (p. ej. P(t1,...,tn)). |
| Función proposicional / fórmula abierta | Fórmula que contiene variables libres; no tiene aún valor de verdad. |
| Oración / fórmula cerrada | Fórmula sin variables libres; susceptible de verdad/falsedad. |
| Cuantificador universal ($\forall$) | Operador que afirma que una propiedad vale para todos los elementos del dominio. |
| Cuantificador existencial ($\exists$) | Operador que afirma que existe al menos un elemento del dominio que cumple la propiedad. |
| Alcance (scope) | La subfórmula sobre la que actúa un cuantificador; determina qué variables quedan ligadas. |
| Variable ligada | Ocurrencia de variable que está dentro del alcance de un cuantificador que la cuantifica. |
| Variable libre | Ocurrencia de variable que no está ligada por ningún cuantificador en la fórmula. |
| Dominio del discurso | Conjunto de objetos sobre los cuales cuantifican $\forall$ y $\exists$. |
| ∀-eliminación | Regla: de $\forall x φ(x)$ se infiere $φ(t)$ para cualquier término $t$. |
| ∃-introducción | Regla: de $φ(t)$ se infiere $\exists x φ(x)$ para el término $t$. |
