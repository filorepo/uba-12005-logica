# Lógica — Práctico 1
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-08-05 |
| Tipo | Práctico / Clase introductoria |
| Docente | (no informado) |
| Tema principal | Introducción a la lógica proposicional: forma vs materia, lenguaje formal, sintaxis y semántica mínima |
| Bibliografía mencionada | Gamut — capítulos/secciones referidas: cap. 1; secciones 2.2–2.5 |
| Link a la ficha | |

## Objetivos de la clase
- Comprender la distinción aristotélica entre forma y materia del razonamiento y su traslado a la lógica formal.
- Conocer las constantes lógicas básicas (¬, ∧, ∨, →, ↔) y su papel en la lógica proposicional.
- Aprender la idea de formalización: traducir razonamientos del lenguaje natural al lenguaje formal proposicional.
- Entender la gramática (sintaxis) mínima del lenguaje proposicional y la noción de fórmula.
- Introducir la semántica elemental: bivalencia, tablas de verdad y la preservación de la verdad (validez).

## Mapa conceptual

| Paso | Tema |
| --- | --- |
| 1 | Historia breve |
| 2 | Aristóteles: forma lógica |
| 3 | Forma vs materia |
| 4 | Lenguaje formal (proposicional) |
| 5a | Sintaxis: 4 reglas |
| 5b | Semántica: bivalencia y tablas |
| 6 | Validez y preservación de la verdad |
| 7 | Lógicas alternativas (no-clásicas / no-deductivas) |

---

## Desarrollo

### 1. Origen y idea central: forma lógica (núcleo aristotélico)
#### Definición o idea central
- La gran intuición de Aristóteles: la corrección (validez) del razonamiento depende de su forma, no del contenido particular de las oraciones.  
- Forma: la estructura formal construida a partir de partículas constantes (las "constantes lógicas").  
- Materia: el contenido (las oraciones concretas: «llueve», «viene Juan», etc.).

#### Comentario didáctico
- Esta distinción permite una teoría general del razonamiento aplicable a cualquier dominio (matemáticas, física, ética, etc.) porque abstrae del vocabulario concreto.

---

### 2. Constantes lógicas y su función
- Conectivas (mencionadas en clase): negación (no / ¬), conjunción (y / ∧), disyunción (o / ∨ — inclusiva), condicional material (si... entonces / →), bicondicional (si y solo si / ↔).  
- Cuantificadores (introducidos como tema de la lógica de predicados: todos, algunos) — quedan para la segunda parte del cuatrimestre.  
- Observación: hay otras partículas (p. ej. necesariamente, posiblemente) cuya consideración como constantes lógicas depende del sistema lógico elegido.

---

### 3. Lenguaje formal y formalización
#### Idea central
- Construir un lenguaje artificial (sistema de símbolos) que haga explícita la estructura lógica de razonamientos en cualquier lengua natural.
- Formalizar = traducir del lenguaje natural (castellano, inglés, japonés, etc.) al lenguaje formal proposicional para análisis.

#### Ejemplo de formalización simple (visto en clase)
- Lenguaje natural: "Si llueve, entonces voy al cine; llueve; por lo tanto voy al cine."
- Formalización: P → Q, P ⊢ Q (donde P = "llueve", Q = "voy al cine").
- El esquema P → Q; P; por tanto Q es el patrón formal (modus ponens). Su validez depende sólo de la forma.

---

### 4. Sintaxis: gramática mínima del lenguaje proposicional
La gramática (según la clase, sec. 2.3 del texto) se define por cuatro cláusulas generadoras:

1. Cualquier letra proposicional (P, Q, R, P1, P2, ...) es una fórmula.  
2. Si ϕ es fórmula, entonces ¬ϕ es fórmula.  
3. Si ϕ y ψ son fórmulas, entonces (ϕ ∧ ψ), (ϕ ∨ ψ), (ϕ → ψ) y (ϕ ↔ ψ) son fórmulas.  
4. Solo se pueden formar fórmulas mediante las reglas anteriores (cláusula de cierre).

Notas sobre notación y paréntesis:
- Los paréntesis ayudan a evitar ambigüedad; convenciones sintácticas permiten omitirlos cuando no generan ambigüedad.
- Las letras griegas (α, β, γ, ...) se usan en el metalenguaje para hablar de "cualquier fórmula".

---

### 5. Semántica elemental: bivalencia y tablas de verdad
#### Bivalencia (presupuesto)
- En lógica clásica cada oración tiene exactamente uno de dos valores: Verdadero (1) o Falso (0). No hay tercer valor (esto se abandonará en lógicas no clásicas).

#### Tablas de verdad básicas (interpretación intuitiva)
- Negación (¬ϕ): invierte el valor de verdad.
  - Si ϕ es V → ¬ϕ es F; si ϕ es F → ¬ϕ es V.
- Conjunción (ϕ ∧ ψ): verdadera sólo si ambas son verdaderas; tiene cuatro combinaciones posibles (VV, VF, FV, FF).
- Disyunción inclusiva (ϕ ∨ ψ): verdadera si al menos una de las disyunciones es verdadera; también verdadera cuando ambas lo son.
- Condicional material (ϕ → ψ): su tabla presenta un rasgo crucial y a veces contraintuitivo: cuando el antecedente ϕ es falso, el condicional es verdadero (explicación formal pendiente de la sección de semántica y funciones).
- Bicondicional (ϕ ↔ ψ): verdadero cuando ambos tienen el mismo valor (ambos V o ambos F).

Observación: la clase subrayó que algunas de estas interpretaciones (especialmente la del condicional) requieren justificación conceptual; la explicación formal se verá con la noción de valuación/función en semántica (secciones 2.4–2.5).

---

### 6. Validez, verdad y preservación de la verdad
- Verdad/falsedad: propiedades de proposiciones (órdenes de enunciado).
- Validez: propiedad de razonamientos/argumentos. Un argumento es válido si no existen circunstancias (modelos/valuaciones) en las cuales todas las premisas sean verdaderas y la conclusión falsa.  
- Preservación de la verdad: la validez garantiza que la verdad de las premisas preserva la verdad de la conclusión. En símbolos: si en toda valuación v (premisas v = 1) entonces (conclusión v = 1).
- Importante: existen argumentos válidos con conclusiones falsas (posibles si las premisas son falsas); validez no garantiza verdad de las premisas.

---

### 7. Deductivo vs no-deductivo (breve)
- Razonamiento deductivo: conclusividad máxima: si premisas verdaderas → conclusión necesariamente verdadera (p. ej. modus ponens).
- Razonamiento no-deductivo (inductivo, probabilístico): ofrece grado de apoyo, no garantía (ej.: "El 70% de fumadores tiene problemas respiratorios; Juan fuma; por lo tanto Juan tiene problemas respiratorios" — razonamiento inductivo no concluyente).
- La clase diferenció la lógica formal (matematizada) de la lógica informal (retórica, contexto, persuasión).

---

### 8. Lógicas alternativas y consecuencias filosóficas
- La lógica clásica es bivalente y deductiva; se elige por ser simple y matemáticamente manejable.
- Existen lógicas no clásicas: multi‑valoradas, intuicionistas, paraconsistentes (por ejemplo dialécticas), etc.
- Elección de un sistema lógico tiene implicaciones metafísicas y epistemológicas: adoptar una lógica es aceptar ciertos compromisos sobre el mundo y el conocimiento. La clase enfatizó la importancia de ser conscientes de esos compromisos.

---

## Distinciones fundamentales
- Forma / Materia: forma = estructura (variables + conectivas); materia = contenido concreto de las proposiciones.
- Verdad / Validez:
  - Verdad: propiedad de proposiciones (V/F).
  - Validez: propiedad de argumentos (preservación de la verdad).
- Sintaxis / Semántica:
  - Sintaxis = reglas de formación (gramática del lenguaje).
  - Semántica = asignación de valores (tablas, funciones de evaluación).
- Lenguaje natural / Lenguaje formal:
  - Lenguaje natural: complejo, con variaciones gramaticales y pragmáticas.
  - Lenguaje formal: artificial, diseñado para aislar la estructura lógica.
- Lenguaje objeto / Metalenguaje:
  - Lenguaje objeto: el que se estudia (aquí, el lenguaje proposicional).
  - Metalenguaje: lengua en la que hablamos del lenguaje objeto (aquí: castellano ampliado y símbolos).

---

## Ejemplos centrales de la clase

1) Modus ponens (ejemplo central)
- Enunciado: "Si P entonces Q; P; por lo tanto Q."
- Ilustra: validez dependiente de la forma.
- Análisis: Esquema formal: P → Q, P ⊢ Q. Es válido: no hay valuación que haga verdaderas ambas premisas y falsa la conclusión.

2) Condicional con antecedente falso (ejemplo explicativo)
- Enunciado natural: "Si llueve, voy al cine" y complemento: "No llueve".
- Ilustra: interpretación de la implicación material y su tabla (cuando antecedente es falso, el condicional resulta verdadero).
- Error frecuente: confundir uso coloquial de "si... entonces" con la tabla formal del condicional material.

3) Disyunción inclusiva vs exclusiva
- Enunciado: "Estudia o tiene suerte" (inclusiva) → verdadera si ambas se cumplen; versus "o... o..." coloquial (exclusiva) → verdadera sólo si exactamente una se cumple.
- Ilustra: necesidad de formalizar con la disyunción apropiada; en lógica proposicional se usa normalmente la disyunción inclusiva (∨).

4) Razonamiento inductivo (ejemplo probabilístico)
- Enunciado: "El 70% de los fumadores tiene problemas respiratorios; Juan fuma; por lo tanto Juan tiene problemas respiratorios."
- Ilustra: no-deductividad; apoyo probabilístico, no garantía lógica.

---

## Aspectos técnicos (síntesis formal mínima)

Símbolos principales usados:
- Letras proposicionales: P, Q, R, P1, ...
- Conectivas: ¬ (negación), ∧ (conjunción), ∨ (disyunción inclusiva), → (condicional material), ↔ (bicondicional).
- Paréntesis: ( , ) para agrupar.

Gramática (resumida):
- Regla 1: toda letra proposicional es fórmula.
- Regla 2: si ϕ es fórmula, ¬ϕ es fórmula.
- Regla 3: si ϕ, ψ son fórmulas, (ϕ ∧ ψ), (ϕ ∨ ψ), (ϕ → ψ), (ϕ ↔ ψ) son fórmulas.
- Regla 4: clausura: nada más es fórmula salvo que se obtenga por las reglas anteriores.

Semántica (intuición):
- Una valuación v asigna a cada letra P un valor v(P) ∈ {0,1}.  
- Extensión inductiva: v(¬ϕ) = 1 − v(ϕ);  
  v(ϕ ∧ ψ) = min(v(ϕ), v(ψ));  
  v(ϕ ∨ ψ) = max(v(ϕ), v(ψ));  
  v(ϕ → ψ) = 0 solo si v(ϕ) = 1 y v(ψ) = 0; en los demás casos es 1.  
  v(ϕ ↔ ψ) = 1 si v(ϕ) = v(ψ), sino 0.

(La clase anuncia tratar formalmente la noción de función/valuación en las secciones 2.4–2.5).

---

## Alcance filosófico (énfasis de la clase)
- La lógica formal es una herramienta con consecuencias filosóficas; elegir una lógica no es neutro: implica compromisos metafísicos/epistemológicos.
- La lógica clásica se adopta como punto de partida por simplicidad y utilidad matemática; sin embargo, hay contextos (ciertos problemas filosóficos, física cuántica, teorías constructivistas) donde se exploran lógicas alternativas.
- Ser consciente del sistema lógico que se emplea es parte de la formación crítica: usar una lógica implica adoptar ciertos supuestos sobre verdad, existencia y demostración.

---

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Introducción histórica y forma lógica | Gamut — cap. 1 (final) |
| Formalización y conectivas | Gamut — sección 2.2 |
| Sintaxis (reglas de formación) | Gamut — sección 2.3 |
| Semántica: funciones y tablas | Gamut — secciones 2.4 y 2.5 |

---

## Qué conviene saber después de esta clase
- [ ] Diferenciar forma vs materia en ejemplos concretos.
- [ ] Traducir frases sencillas del castellano al lenguaje proposicional (formalizar).
- [ ] Identificar letras proposicionales y conectivas en un enunciado.
- [ ] Aplicar las cuatro reglas de formación para reconocer fórmulas.
- [ ] Construir tablas de verdad básicas para ¬, ∧, ∨, →, ↔.
- [ ] Explicar la diferencia entre verdad de proposiciones y validez de argumentos.
- [ ] Reconocer un argumento válido (por ejemplo modus ponens).
- [ ] Entender la noción intuitiva de valuación/función semántica.
- [ ] Leer las secciones 2.2–2.5 del texto recomendado.

---

## Errores frecuentes
1. Confundir la verdad de la conclusión con la validez del razonamiento.  
2. Interpretar la disyunción lógica (∨) como exclusiva cuando en lógica proposicional se usa la inclusiva por defecto.  
3. Tomar la tabla del condicional material por la interpretación coloquial de "si... entonces" sin más justificación.  
4. Olvidar la clausura sintáctica: suponer como fórmula expresiones que no se construyen por las reglas.  
5. Pensar que la lógica formal agota todos los modos de razonamiento (ignorar la lógica informal y no-deductiva).  
6. Asumir que elegir una lógica no tiene consecuencias filosóficas.

---

## Preguntas de autoevaluación
1. ¿Cuál es la diferencia precisa entre forma y materia? Da un ejemplo.  
2. Formaliza en lenguaje proposicional: "Si estudio, entonces apruebo; no estudié; por lo tanto, no apruebo." ¿Es válido? ¿Por qué?  
3. Construye la tabla de verdad de la conjunción y explica cada fila.  
4. ¿Por qué el condicional material es verdadero cuando su antecedente es falso? Da una explicación intuitiva y señala por qué puede resultar contraintuitivo.  
5. ¿Qué significa que un argumento preserve la verdad? Formaliza esa idea con valuaciones.  
6. Da un ejemplo de razonamiento inductivo y explica por qué no es deductivamente válido.  
7. ¿Qué se entiende por lenguaje objeto y metalenguaje? Da un caso concreto.  
8. ¿Qué cambios introduce la lógica de predicados respecto de la proposicional? Menciona al menos una novedad (sin formalizarla).  
9. ¿Qué implicaciones filosóficas puede tener elegir una lógica no clásica?  
10. ¿Qué se aprende en las secciones 2.4–2.5 del texto según la clase?

---

## Síntesis final
La clase sostuvo que la lógica formal arranca del núcleo aristotélico: la validez de un razonamiento depende de su forma, no del contenido particular de las proposiciones. A partir de esa intuición se construye un lenguaje artificial (la lógica proposicional) que aísla partículas constantes —negación, conjunción, disyunción, condicional y bicondicional— y permite analizar la corrección de argumentos de manera general y aplicable a cualquier dominio. Se presentó la idea de formalización (traducir del lenguaje natural al formal) como procedimiento central: una vez formalizado un argumento, su validez puede evaluarse sintáctica y semánticamente. Sintácticamente, la lógica proposicional se define mediante cuatro reglas simples que generan todas las fórmulas; semánticamente, la lógica clásica asume bivalencia y define tablas de verdad que extienden el valor de letras proposicionales a fórmulas compuestas. Se subrayó la distinción crucial entre verdad (propiedad de oraciones) y validez (propiedad de argumentos) y la garantía que ofrece la validez: preservación de la verdad. Además, la clase introdujo diferencias entre lógica formal y lógica informal, y entre razonamiento deductivo y no‑deductivo, advirtiendo que la elección del sistema lógico tiene consecuencias filosóficas (metafísicas y epistemológicas). Finalmente, se señaló que la lógica proposicional es la base sobre la cual se ampliará el estudio hacia la lógica de predicados (introducción de cuantificadores y noción de existencia) y que las secciones del texto (2.2–2.5) contienen las explicaciones formales (tablas, funciones) que sustentan lo visto.

---

## Glosario
| Término | Definición breve |
|---|---|
| Forma lógica | Estructura formal de un razonamiento, determinada por la disposición de variables y conectivas. |
| Materia | Contenido concreto de las proposiciones (p. ej. "llueve"). |
| Letras proposicionales | Símbolos (P, Q, R, ...) que representan proposiciones atómicas. |
| Conectivas / constantes lógicas | Símbolos que combinan proposiciones: ¬, ∧, ∨, →, ↔. |
| Fórmula | Expresión bien formada del lenguaje proposicional según las reglas de formación. |
| Validez | Propiedad de un argumento: preserva la verdad de premisas a conclusión. |
| Bivalencia | Principio según el cual cada proposición es o verdadera o falsa (dos valores). |
| Formalización | Traducción de un enunciado o argumento del lenguaje natural al lenguaje formal. |
| Metalenguaje | Lenguaje usado para hablar del lenguaje objeto (aquí: castellano técnico y simbolismo). |
| Valuación / función de verdad | Asignación de valores de verdad a letras proposicionales que se extiende a fórmulas. |
