# Lógica — clase teórica 1
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-08-19 |
| Tipo | Teórico |
| Docente | Eduardo Barrio |
| Tema principal | Validez lógica, definiciones recursivas (WFF y evaluaciones), relación con recursividad y computabilidad |
| Bibliografía mencionada | (se mencionaron históricamente Turing y la tesis Church–Turing) |
| Link a la ficha |  |

## Objetivos de la clase
- Entender la noción de validez como propiedad de la forma (estructura) de un argumento, independiente del contenido.
- Introducir la idea de definiciones recursivas aplicadas a: números naturales, gramática, fórmulas bien formadas (WFF) y evaluaciones.
- Aprender el procedimiento básico para juzgar validez: formalizar, abstraer forma y buscar una evaluación que haga verdaderas las premisas y falsa la conclusión.
- Comparar condicionales en lenguaje natural con el condicional material formal (y explicar su tabla de verdad).
- Conectar la lógica proposicional con la noción de computabilidad: qué se puede decidir automáticamente y qué no (breve referencia a la tesis Church–Turing y al problema de la parada).

## Mapa conceptual
| Tema | Relación | Nota |
|---|---:|---|
| Validez | se define sobre la forma | preservación de verdad en todas las evaluaciones |
| Fórmula bien formada (WFF) | definida recursivamente | cláusulas base + clausulas composicionales + clausula de cierre |
| Evaluación / valoración | función recursiva: WFF → {0,1} | respeta las funciones de verdad de las constantes lógicas |
| Conectivas (¬, ∧, ∨, →, ↔) | funciones de verdad | su definición determina la semántica composicional |
| Recursividad | método general para definir conjuntos infinitos a partir de casos base y reglas finitas | ejemplos: naturales, gramática, música, ajedrez |
| Computabilidad | problemas recursivos ⇄ problemas computables (tesis Church–Turing) | validez proposicional decidible; en lenguajes más ricos puede ser indecible |

---

## Desarrollo

### 1. Validez lógica: idea central
#### Definición (intuitiva)
Un argumento es válido cuando no existe ninguna evaluación (interpretación de sus componentes atómicos) que haga verdaderas todas las premisas y falsa la conclusión. La validez es propiedad de la forma, no de casos particulares.

- Enunciado clave del docente: la validez "no es una propiedad del caso, es una propiedad de la forma de la estructura".
- Implicación práctica: al juzgar validez primero se abstrae la forma del argumento (sustituyendo el contenido por símbolos), y luego se analiza la estructura.

#### Procedimiento mecánico para decidir validez (esquema)
1. Formalizar el argumento en lenguaje proposicional (identificar premisas y conclusión; asignar letras proposicionales).
2. Construir la forma abstracta (conectivos y paréntesis correctos).
3. Buscar (si existe) una evaluación v: {letras} → {0,1} tal que v(premisas)=1 en todas y v(conclusión)=0.
   - Si existe tal evaluación → argumento inválido.
   - Si no existe → argumento válido.
4. Técnica típica: análisis por casos o búsqueda de contraejemplo; también reducción al absurdo (suponer que existe la evaluación y derivar contradicción).

#### Ejemplo pedagógico (recogido de la clase)
- Ejemplo informal de circularidad inválida: "Soy profesor y la pizarra es blanca; por lo tanto la pizarra es blanca."  
  — Aquí la conclusión está contenida en la premisa: no es un argumento que establezca preservación de verdad independiente de contenido; formalmente la forma es A → A (tautológica si la forma fuera así), pero el problema pedagogico es creer que incluir la conclusión en las premisas prueba algo nuevo. La cuestión relevante es: ¿las premisas justifican la conclusión en todas las interpretaciones independientes del contenido?

#### Aclaración importante
Validez ≠ verdad de las premisas ni verdad de la conclusión. La validez exige preservación de verdad en todas las valoraciones posibles (respecto del lenguaje formal elegido).

---

### 2. Condicionales: lenguaje natural vs condicional material
#### Distinción conceptual
- Lenguaje natural: los condicionales suelen expresar relaciones causales, modales, de dependencia o de suficiencia; su lectura no es monolítica.
- Lógica proposicional (condicional material, →): se define por una función de verdad concreta: A → B es falsa sólo cuando A es verdadera y B falsa; en cualquier otro caso es verdadera (si A es falsa, A → B es verdadera).

#### Ejemplo en clase (ilustrativo)
- "Todos los metales se dilatan con el calor." + (situación hipotética: ya no hay metales en el universo)  
  — ¿Es verdadera la afirmación si no hay metales? En lógica material, la universal condicional o la implicación material puede resultar verdadera en casos con antecedente falso. Esto revela la diferencia entre la semántica formal y la lectura científica natural (donde la intención puede ser más que una mera implicación material).

#### Tabla de verdad (resumen funcional)
- ¬A: invierte el valor de A (función NOT).
- A ∧ B: 1 sólo si A=1 y B=1.
- A ∨ B: 0 sólo si A=0 y B=0.
- A → B (material): 0 sólo si A=1 y B=0; en otro caso 1.
- A ↔ B: 1 cuando A y B tienen el mismo valor.

---

### 3. Definiciones recursivas: idea y aplicación en lógica
#### Idea central
Una definición recursiva describe un conjunto (o función) infinito usando:
- cláusulas base (casos simples),
- reglas composicionales (cómo construir casos complejos a partir de casos más simples),
- clausula de cierre (nada más pertenece si fue generado por las reglas anteriores).

Ejemplos variados que explicó el docente: números naturales, gramática (creatividad lingüística), música (combinaciones sobre un repertorio finito de notas), ajedrez (partida generada por reglas finitas).

#### Números naturales (modelo simple)
- Caso base: 1 es un número natural.
- Regla sucesor: si n es número natural, entonces S(n) (o n+1) es número natural.
- Implicación: conjunto infinito generado por una regla finita y un caso base.

#### Gramática y creatividad lingüística
- Gramática = conjunto finito de reglas + operaciones composicionales ⇒ posibilidad de oraciones infinitas y nuevas.
- Por eso una mente finita puede aprender un lenguaje: aprende las reglas finitas que permiten generar/analizar oraciones (proceso recursivo).

---

### 4. Aplicación: WFF (fórmulas bien formadas) y evaluaciones (valoraciones)
#### Definición recursiva de WFF (esquema)
1. Clausulas base: cada variable proposicional (p, q, r, ...) es una WFF.
2. Clausulas composicionales:
   - Si A es WFF, entonces ¬A es WFF.
   - Si A y B son WFF, entonces (A ∧ B), (A ∨ B), (A → B), (A ↔ B) son WFF.
3. Clausula de cierre: nada es WFF salvo lo generado por 1 y 2.

(Nota: las letras en mayúscula A,B acá funcionan como metavariables que pueden representar cualquier WFF.)

#### Definición recursiva de evaluación / valoración v
- Dominio: conjunto de WFF; contradominio: {0,1}.
- Regla base: para cada variable proposicional p, v(p) ∈ {0,1} (la valoración asigna 0 o 1 arbitrariamente a cada átomo).
- Regla composicional: v(¬A) = 1 − v(A); v(A ∧ B) = min(v(A),v(B)) (o la regla booleana correspondiente); v(A ∨ B) = max(...); v(A → B) = 0 sólo si v(A)=1 y v(B)=0; etc.
- Clausula de cierre: la valoración de cualquier WFF se determina recursivamente a partir de las valoraciones de sus subfórmulas atómicas.

#### Consecuencia práctica
Dadas las definiciones recursivas de WFF y de evaluación, la búsqueda de una evaluación que haga verdaderas las premisas y falsa la conclusión puede sistematizarse y, para lógica proposicional, automatizarse.

---

### 5. Lógica, recursividad y computabilidad
#### Hechos reseñados en clase
- Muchas tareas de la lógica proposicional son computables: existe procedimiento algorítmico (y programas) que deciden validez en proposicional.
- El docente distinguió dos fases:
  1. Lenguajes proposicionales (sintaxis/semántica simples): validez decidible, se puede construir un algoritmo que determine validez.
  2. Lenguajes más expresivos (por ejemplo Lógica de primer orden u otros sistemas con mayor riqueza sintáctica): el problema general de validez puede ser indecidible — es decir, no existe algoritmo que decida la validez para todas las fórmulas de esos lenguajes.

#### Referencias históricas y concepto clave
- Tesis Church–Turing (mencionada): la clase de funciones computables coincide con las funciones recursivas (intuición general que "lo recursivo coincide con lo computable" en sentido amplio).
- Problema de la parada (halting problem) / indecidibilidad: Turing demostró que existe al menos un problema natural (determinación general de si un programa se detiene) que no es computable.

#### Consecuencia docente
- Para la lógica proposicional clásica: tenemos "garantías" de que la validez es decidible (existen algoritmos); en cursos posteriores se estudiarán lenguajes con sintaxis más rica donde la decidibilidad se pierde y aparecerán ejemplos donde programas (como un verificador automático) pueden "colgarse".

---

## Distinciones fundamentales
- verdad / validez  
  - verdad: propiedad de una fórmula en una interpretación (v(A)=1).  
  - validez: preservación de verdad de premisas a conclusión en todas las evaluaciones; propiedad de forma.
- forma / materia  
  - forma: la estructura formal abstracta del argumento.  
  - materia: los contenidos concretos (pizarra blanca, metales, etc.).
- sintaxis / semántica  
  - sintaxis: reglas de construcción (WFF).  
  - semántica: valores de verdad, evaluaciones, funciones de verdad.
- lenguaje natural / lenguaje formal  
  - lenguaje natural: ambigüedades, condicionales con lectura variada.  
  - lenguaje formal: notación precisa, funciones de verdad bien definidas.
- lenguaje objeto / metalenguaje  
  - lenguaje objeto: expresiones que formalizamos.  
  - metalenguaje: lenguaje en el que hablamos de la sintaxis y semántica.
- deductivo / no deductivo  
  - deductivo: preservación necesaria de verdad (validez).  
  - no deductivo: inferencias que no preservan verdad en todas las evaluaciones (probabilísticas, inductivas, etc.).

---

## Ejemplos centrales de la clase
1. Circularidad (premisa contiene la conclusión)
   - Enunciado: "Soy profesor y la pizarra es blanca; por lo tanto la pizarra es blanca."
   - Concepto ilustrado: no confundir una premisa que reproduce la conclusión con una demostración de preservación de verdad; el juicio de validez exige independencia del contenido.
   - Error frecuente: aceptar como válida una "justificación" que es sólo repetición.

2. Reducción al absurdo / método de contraejemplo
   - Enunciado general: suponer una evaluación donde todas las premisas son verdaderas y la conclusión falsa; si esto lleva a contradicción, la forma es válida.
   - Concepto ilustrado: procedimiento técnico para probar validez; búsqueda de evaluación contraria.

3. Condicional y caso "no hay metales"
   - Enunciado: "Todos los metales se dilatan con el calor." (pero supongamos que ya no hay metales).
   - Concepto ilustrado: la implicación material puede resultar verdadera si el antecedente es falso; esto choca con intuiciones de lenguaje natural sobre condicionales científicos.
   - Error frecuente: interpretar la verdad material del condicional como equivalencia con la relación causal o científica.

4. Recursividad: números naturales / gramática / música / ajedrez
   - Enunciado: números naturales generados por 1 y sucesor; gramática con reglas finitas que permiten oraciones nuevas; música como combinaciones recursivas de notas.
   - Concepto ilustrado: cómo estructuras finitas generan infinitud; fundamento para definir WFF y evaluaciones recursivamente.

5. WFF + valoración automática
   - Enunciado: definir WFF recursivamente y la valoración recursiva de sus valores de verdad; implica que podemos construir algoritmos (programas) que: verificar si una cadena es WFF, calcular su valor bajo una valoración dada, y buscar contraejemplos.
   - Concepto ilustrado: fundamento formal para construir verificadores automáticos en lógica proposicional.

---

## Aspectos técnicos (notación y procedimientos)
- Notación usada:
  - Letras proposicionales: p, q, r, ...
  - Conectivas: ¬ (negación), ∧ (conjunción), ∨ (disyunción), → (condicional material), ↔ (bicondicional).
- Definición recursiva (esquema pseudoformal):
  - Base: p ∈ Var ⇒ p ∈ WFF.
  - Si A ∈ WFF ⇒ ¬A ∈ WFF.
  - Si A,B ∈ WFF ⇒ (A ∧ B), (A ∨ B), (A → B), (A ↔ B) ∈ WFF.
- Evaluación v: Var → {0,1}, extendida recursivamente:
  - v(¬A) = 1 − v(A)
  - v(A ∧ B) = min(v(A),v(B)) (equivalente a la tabla booleana)
  - v(A ∨ B) = max(...)
  - v(A → B) = 0 iff v(A)=1 and v(B)=0
  - etc.
- Procedimiento para decidir validez (formulación algorítmica simple):
  1. Enumerar todas las valoraciones (2^n para n variables) — método exhaustivo.
  2. Para cada valoración calcular v(premisas) y v(conclusión).
  3. Si aparece valoración con premisas todas 1 y conclusión 0 ⇒ inválido; si ninguna, ⇒ válido.
  - Observación: el método exhaustivo es factible en proposicional con pocas variables; existen algoritmos más eficientes (tablas de verdad, métodos de resolución, SAT solvers, etc.).

---

## Alcance filosófico (énfasis del docente)
- La lógica formal se ocupa de formas abstractas que permiten estudiar argumentos infinitos mediante reglas finitas; no pretende en esta etapa resolver debates ontológicos sobre la existencia de las entidades que aparecen (p. ej. números).
- Elegir trabajar con estructuras formales es una decisión metodológica: permite criterios neutrales para comparar posiciones metafísicas (p. ej. platonismo vs nominalismo). La teoría formal queda "por fuera" de las decisiones ontológicas; su objetivo es ofrecer criterios de corrección argumentativa.
- Hay límites: la decidibilidad depende del lenguaje. La lógica proposicional clásica da "superpoderes" para decidir validez; lenguajes más expresivos pueden llevar a la indecidibilidad (e.g. problemas relacionados con la parada). Esto muestra un límite formal a la automatización completa del razonamiento humano.

---

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Computabilidad / indecidibilidad | Referencia histórica a Alan Turing (problema de la parada) |
| Fundamentos de recursividad | Mención general a la tesis Church–Turing |

(Ningún texto preciso fue citado en la grabación; las referencias anteriores son las mencionadas por el docente.)

---

## Qué conviene saber después de esta clase (checklist)
- [ ] Formalizar un argumento en lenguaje proposicional (identificar premisas y conclusión).
- [ ] Escribir correctamente WFFs usando paréntesis y conectivos.
- [ ] Aplicar la definición recursiva de WFF para verificar si una cadena es bien formada.
- [ ] Calcular evaluaciones de WFFs dada una asignación atómica.
- [ ] Buscar una valoración que convierta en verdadero un conjunto de premisas y en falso la conclusión (contraejemplo).
- [ ] Distinguir lectura intuitiva de condicional en lenguaje natural y condicional material formal.
- [ ] Reconocer cuándo una tarea lógica es decidible (proposicional) o potencialmente indecidible (lenguajes más ricos).
- [ ] Explicar por qué la validez depende de la forma y no del contenido.
- [ ] Entender el esquema general de definiciones recursivas (base + reglas + cierre).

---

## Errores frecuentes (anticipados por la clase)
- Confundir verdad de las premisas con validez del argumento.
- Tomar una premisa que reproduce la conclusión como prueba de validez (circularidad).
- Interpretar el condicional material con la fuerza semántica del condicional causal o científico del lenguaje natural.
- Olvidar la necesidad de evaluar todas las variables atómicas relevantes (o de formalizar correctamente) antes de aplicar la prueba de validez.
- Creer que porque un problema es formalizable, siempre puede resolverse automáticamente en cualquier lenguaje (ignorando indecidibilidad).
- Suponer que una definición circular es siempre ilegítima (las definiciones recursivas son legítimas y útiles cuando están bien formuladas).

---

## Preguntas de autoevaluación
1. ¿Qué significa que la validez sea una propiedad de la forma y no del contenido?
2. Dado el argumento: p → q; p ⊢ q — ¿es válido? Explica el procedimiento formal para comprobarlo.
3. Describe la definición recursiva de WFF en proposicional y da tres ejemplos de WFF y tres no-WFF.
4. Explica por qué A → B es verdadero cuando A es falso (en la semántica del condicional material).
5. ¿Cómo se construye recursivamente una evaluación v y cómo se calcula v(¬(p ∨ q) → r) dado v(p)=1, v(q)=0, v(r)=1?
6. ¿Por qué la lógica proposicional permite algoritmos de decisión mientras que lenguajes más expresivos pueden no hacerlo?
7. Resume la tesis Church–Turing en una frase y justifica su relevancia para la lógica.
8. Da un ejemplo concreto de un contraejemplo (valoración) que muestre la invalidez de (p ∧ q) ⊢ p ∨ r.
9. ¿Qué es un método reductio ad absurdum aplicado a la validez?
10. ¿Cuándo es lícito usar una definición recursiva y cuándo no? Da criterios breves.

---

## Síntesis final
La clase desarrolla la intuición y los cimientos formales para entender por qué la validez lógica es una propiedad formal de las estructuras argumentativas y no una consecuencia simple de los contenidos. El procedimiento central que se enseña es mecánico: formalizar un argumento, extraer su forma (WFF), y verificar si existe alguna evaluación que haga verdaderas las premisas y falsa la conclusión. Esta búsqueda se programa mediante definiciones recursivas: las fórmulas bien formadas se generan por reglas finitas a partir de casos base; las evaluaciones también se definen recursivamente para asignar valores de verdad a fórmulas complejas a partir de valores atómicos. El docente utiliza analogías (números naturales, gramática, música, ajedrez) para mostrar que procesos creativos e infinitos se sostienen sobre reglas finitas —eso hace posible que una mente finita aprenda y manipule estructuras infinitas. Se enfatiza además la distinción entre el condicional material (definido por su tabla de verdad) y las lecturas de condicional en lenguaje natural, y se advierte sobre límites computacionales: en proposicional la validez es decidible (existen algoritmos y programas que la determinan), pero en lenguajes más ricos el problema general puede volverse indecidible (remitiendo a resultados tipo Turing / halting problem). La clase busca, en suma, dotar de herramientas metodológicas (formalización, abstracción, búsqueda sistemática de valoraciones) y conceptuales (recursividad, semántica composicional, alcance epistemológico) para enfrentar argumentos nuevos y variados sin depender de memorizar casos concretos.

---

## Glosario
| Término | Definición breve |
|---|---|
| Validez | Propiedad de un argumento: ninguna evaluación hace verdaderas todas las premisas y falsa la conclusión. |
| WFF (well-formed formula) | Fórmula bien formada: cadena del lenguaje construida conforme a reglas sintácticas recursivas. |
| Evaluación / valoración | Función que asigna 0/1 a variables proposicionales y, recursivamente, a WFFs. |
| Condicional material (A → B) | Conectivo cuya función de verdad da 0 sólo cuando A=1 y B=0; en otro caso 1. |
| Recursividad | Método para definir conjuntos infinitos por caso base y reglas composicionales finitas. |
| Clausula base / composicional / de cierre | Componentes de una definición recursiva: casos iniciales, reglas de construcción y la clausula que cierra el conjunto. |
| Tesis Church–Turing | Conjetura según la cual las funciones intuitivamente computables coinciden con las funciones computables formalmente (máquina de Turing, 𝜆‑cálculo, funciones recursivas). |
| Indecidibilidad | Propiedad de un problema de no admitir algoritmo que lo resuelva correctamente para todos los casos posibles. |
| Reducción al absurdo (reductio) | Método: suponer la existencia de una evaluación contraria y derivar contradicción para probar validez. |
