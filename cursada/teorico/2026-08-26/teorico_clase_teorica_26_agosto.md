# Lógica — Clase teórica  (n.º indefinido)

## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-08-26 |
| Tipo | Teórico |
| Docente | Eduardo Barrio |
| Tema principal | McTaggart: A‑series y B‑series; argumento reductio contra la realidad del tiempo; nociones de validez (modelo‑teórica) y prueba (sintáctica) |
| Bibliografía mencionada | J. M. E. McTaggart — distinción A‑series / B‑series (texto clásico sobre la irrealidad del tiempo). Menciones generales a teoría de modelos y teoría de la prueba (no se citaron títulos precisos). |
| Link a la ficha |  |

---

## Objetivos de la clase
- Introducir y explicar la distinción A‑series / B‑series (McTaggart) y sus implicaciones metafísicas.
- Reconstruir el argumento reductio de McTaggart: cómo la A‑series conduce a una contradicción y por qué McTaggart concluye que el tiempo no es real.
- Mostrar el procedimiento de análisis filosófico: paráfrasis → identificación de premisas → formalización → prueba de validez mediante modelos/valuaciones.
- Aclarar la diferencia entre noción modelo‑teórica de consecuencia lógica (validez semántica) y noción de prueba (consecuencia sintáctica), y sus roles en lógica.
- Enseñar criterios prácticos para evaluar la validez de un argumento en lenguaje natural mediante contra‑modelos y asignaciones de verdad.

---

## Mapa conceptual
| Tema | Relación | Nota |
|---|---:|---|
| A‑series (McTaggart) | tenses (pasado/presente/futuro) | Propiedades temporales cambiantes; implicaciones fenomenológicas. |
| B‑series (McTaggart) | orden anterioridad/posterioridad | Orden estático de eventos (antes/después), no tenso; no explica por sí solo el cambio. |
| Reductio ad absurdum (estrategia) | metodología | Suponer una tesis y derivar contradicción → negar la tesis. |
| Validez (modelo‑teórica) | preservación de verdad | No existe valuación que haga verdaderas todas las premisas y falsa la conclusión. |
| Prueba (sintáctica) | reglas y derivaciones | Secuencia finita de pasos reglados; relación con sistemas de deducción (⊢). |
| Condicional material | condición de verdad | Verdadero cuando antecedente falso; contra‑ejemplo = antecedente verdadero y consecuente falso. |

---

## Desarrollo

### 1. McTaggart: A‑series y B‑series
#### Idea central
McTaggart distingue dos formas de ordenar los eventos temporalmente:

- A‑series: clasificación de eventos por las propiedades tenses: pasado / presente / futuro. Estas propiedades son dinámicas: un evento puede ser futuro, luego presente, luego pasado.
- B‑series: relación estática de anterioridad/posterioridad (antes/depués) entre eventos. Es un orden fijo y atemporal en el sentido de no depender de «ahora».

McTaggart sostiene que:
1. La A‑series es necesaria para capturar el cambio real (las inflexiones temporales de las descripciones — p. ej. "hoy llueve").
2. Pero la A‑series es contradictoria porque atribuye simultáneamente a un mismo evento las propiedades de ser pasado, presente y futuro (en distinto momento del análisis), lo que conduce a una inconsistencia conceptual.
3. La B‑series por sí sola no explica el cambio: ordena pero no produce la "inflexión" que llamamos paso del tiempo.
4. Por tanto, dado que la A‑series es incoherente y la B‑series no basta para explicar el cambio, McTaggart concluye (por reducción) que el tiempo, entendido metafísicamente, no es real.

Nota: en la clase se discutió que esta consecuencia es metafísica: McTaggart pretende llegar a la irrealidad del tiempo en sentido metafísico (no confundir con la experiencia subjetiva del tiempo).

#### Ejemplo pedagógico trabajado
- Enunciado oral: "Ahora está lloviendo."  
  Debate: el hablante lo dice en presente, pero ya lo emitió; desde la perspectiva de la emisión el contenido migra al pasado. Esto ilustra la dificultad de fijar el "presente" y cómo la A‑series introduce propiedades cambiantes que McTaggart considera problemáticas.

#### Aclaración importante
No confundir la crítica a la A‑series (contradicción de propiedades tensionales) con una negación de la experiencia temporal o de los usos prácticos del tiempo. McTaggart apunta a una inconsistencia conceptual en la A‑series cuando se intenta darle un estatus ontológico robusto.

---

### 2. Reconstrucción del argumento (paráfrasis y formalización)
#### Paso 1 — Paráfrasis analítica
El procedimiento propuesto por el docente:
1. Redactar la tesis en lenguaje natural (p. ej. "El tiempo no es real").
2. Identificar premisas relevantes (conceptos A‑series, B‑series).
3. Expresar las premisas en forma condicional para clarificar la forma lógica.
4. Formalizar la estructura lógica y analizar su validez.

#### Paráfrasis del argumento de McTaggart (estructura básica)
1. Si el tiempo fuera real, entonces los cambios serían reales. (T → C)
2. Si los cambios fueran reales, entonces los eventos tendrían inflexiones temporales A (propiedades pasado/ presente/ futuro). (C → A)
3. La atribución de propiedades A conduce a una contradicción (A → ⊥).  
Por cadena condicional: T → ⊥.  
Por reducción: ¬T (el tiempo no es real).

#### Comentario sobre la forma lógica
- El argumento tiene forma condicional encadenada y finaliza con una reducción al absurdo: suponer lo que se quiere negar y mostrar que conduce a contradicción.
- La cuestión filosófica posterior es si las premisas (p. ej. que A implica contradicción) son aceptables; si alguna premisa es falsa se salva la tesis contraria.

---

### 3. Validez: noción modelo‑teórica (transmisión de verdad)
#### Definición intuitiva (clase)
Un argumento es válido (modelo‑teóricamente) cuando no existe ninguna función de evaluación (valuación) que haga verdaderas todas las premisas y falsa la conclusión. Dicho de otro modo: no hay contra‑modelo en el que las premisas sean todas 1 y la conclusión 0.

Se explicó mediante valores {1,0} (verdadero/falso) y la idea de recorrer posibles asignaciones para hallar un contra‑modelo que muestre invalidez.

#### Procedimiento contrapositivo (prueba de validez)
- Suponga que la forma es inválida: entonces existe una evaluación que asigna 1 a todas las premisas y 0 a la conclusión.  
- Extendiendo esa evaluación a los subcomponentes (recursividad) uno busca una contradicción interna.  
- Si asumir la invalidez conduce a contradicción, entonces la forma es válida (contradicción implica que no puede existir tal evaluación).

#### Observaciones sobre la condicional material
- Un condicional material A → B es falso solo en el caso A verdadero y B falso. Si A es falso, A → B es verdadero (lo que explica por qué condicionales verdaderos pueden parecer "vacíos" si el antecedente es falso).
- Por eso, cuando se busca contradicción para un condicional, hay que escoger una valuación que haga el antecedente verdadero y el consecuente falso.

#### Ejemplo: máquina picadora de carne (analogía)
Validez = máquina que garantiza que si alimentás con "carne buena" (premisas verdaderas) no salga "carne mala" (conclusión falsa). Una máquina defectuosa (forma inválida) permitiría transformar carne buena en carne mala.

---

### 4. Prueba (noción sintáctica) y relación con teoría de modelos
#### Idea central
- Prueba (demostración) = secuencia finita de fórmulas donde cada paso se obtiene por reglas de inferencia a partir de supuestos/ axiomas previos. Es la noción de consecuencia sintáctica: Γ ⊢ φ.
- Consecución semántica = Γ ⊨ φ (todo modelo que satisface Γ satisface φ).
- Lógica matemática tiene dos ramas: teoría de modelos (semántica) y teoría de la prueba (sintaxis). Ambas se usan y se relacionan (p. ej. resultados de corretitud y completitud en ciertos sistemas).

#### Relevancia práctica en la clase
- Para decidir validez en ejemplos filosóficos (McTaggart o argumentos cotidianos) se usa la noción modelo‑teórica: construir contra‑modelos o mostrar imposibilidad de tales valuaciones.
- Para justificar reglas en sistemas formales usamos la noción de prueba; el docente anticipó cálculo de deducción natural como herramienta práctica en el curso.

---

## Distinciones fundamentales
- A‑series / B‑series (tenso vs tenseless).
- Verdad (atributo de proposiciones) / Validez (propiedad formal de argumentos).
- Forma / Materia: la validez depende de la forma lógica, no del contenido particular de las proposiciones.
- Sintaxis (pruebas, reglas de inferencia, ⊢) / Semántica (modelos, valuaciones, ⊨).
- Condicional material (valor) / Condición suficiente/ necesaria (uso conceptual).
- Contexto filosófico vs. contexto lógico: una contradicción puede ser problemática en lógica clásica, pero contextualmente tolerable en otras prácticas (p. ej. sueños, interpretaciones cuánticas) — distinguir ámbito de aplicación.

---

## Ejemplos centrales de la clase

1) McTaggart (reconstrucción)
- Enunciado: Si el tiempo fuera real → cambios reales; cambios reales → eventos con A‑propiedades; A‑propiedades → contradicción; por tanto ¬(tiempo real).
- Concepto ilustrado: uso de condicionales encadenados y reductio ad absurdum como estrategia justificatoria.

2) Enunciado cotidiano (índice temporal)
- "Ahora está lloviendo."  
- Concepto ilustrado: la ambigüedad entre emisión (acto de decir) y contenido proposicional respecto al tiempo; cómo las expresiones tensionales se comportan en A‑series.

3) Condicional teológico (ejemplo de forma inválida)
- P1: Si Dios existe, entonces la creación es perfecta.  
- P2: La creación es perfecta (experiencia mística).  
- Conclusión (secuente esperable): Dios existe.  
- Análisis: forma inválida (afirmación del consecuente); aceptar las premisas no obliga a aceptar la conclusión (necesidad de una forma válida o de premisas que justifiquen la inferencia).

4) Escepticismo perceptual (esbozo)
- Premisa: Es posible que nuestras creencias perceptuales sean falsas.
- Conclusión: Nunca podemos estar seguros de que alguna creencia perceptual sea verdadera.
- Concepto ilustrado: cómo la posibilidad de error conduce a inquietud epistemológica; forma de razonamiento ligado a la condición de posibilidad en modelos semánticos.

---

## Aspectos técnicos (símbolos y procedimientos)

- Valor de verdad: 1 (verdadero), 0 (falso).
- Condicional material (A → B): falso sólo si A = 1 y B = 0.
- Validez (modelo‑teórica): Γ ⊨ φ iff no existe valuación v tal que (∀ψ ∈ Γ) v(ψ) = 1 y v(φ) = 0.
- Consecuencia sintáctica: Γ ⊢ φ (existe una demostración finita de φ a partir de Γ aplicando las reglas del sistema).
- Contra‑modelo: valuación que demuestra la invalidez de una forma.
- Método para probar validez semántica: intentar construir una valuación que haga verdaderas las premisas y falsa la conclusión; si es imposible (porque conduce a contradicción), la forma es válida.
- Dos nociones de consecuencia lógica (mencionadas): símbolo semántico (⊨) y símbolo sintáctico (⊢) — ambos representan la noción pero desde perspectivas distintas (modelo vs prueba).

---

## Alcance filosófico
- McTaggart propone una conclusión metafísica radical: la irrealidad del tiempo, basada en una argumentación lógica sobre la coherencia conceptual de las series A y B.
- El resultado lógico (validez del argumento) no decide la verdad de las premisas. Para refutar McTaggart hay que atacar alguna premisa (por ejemplo, mostrar que la A‑series no conduce a contradicción o que la B‑series puede explicar el cambio).
- La lógica actúa como herramienta normativa: regula qué inferencias son correctas en la discusión, pero no impone contenidos metafísicos. La elección del marco lógico (clásico u otro) y las presuposiciones ontológicas influyen en la discusión metafísica.
- Se discutió cómo contextos diferentes (sueños, mecánica cuántica, prácticas lingüísticas) pueden justificar sistemas lógicos no clásicos; esto no invalida la utilidad de la lógica clásica en contextos donde se exige coherencia y no contradicción.

---

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| A‑series / B‑series; irrealidad del tiempo | J. M. E. McTaggart (texto clásico sobre A‑series y B‑series) |
| Teoría de modelos / Prueba | referencias generales a la literatura de teoría de modelos y teoría de la prueba (no se citaron textos precisos) |

---

## Qué conviene saber después de esta clase (checklist)
- [ ] Poder explicar la diferencia entre A‑series y B‑series y por qué McTaggart considera la A‑series problemática.
- [ ] Parafrasear en lenguaje natural un argumento filosófico largo (identificar tesis y premisas).
- [ ] Formalizar la estructura lógica básica de un argumento mediante condicionales encadenados.
- [ ] Aplicar la noción modelo‑teórica de validez: construir contra‑modelos y evaluar preservación de verdad.
- [ ] Entender la distinción entre ⊨ (consecuencia semántica) y ⊢ (consecuencia sintáctica).
- [ ] Reconocer formas lógicamente inválidas (ej.: afirmación del consecuente) en ejemplos informales.
- [ ] Utilizar la estrategia de reducción al absurdo para evaluar una tesis y saber qué exige la refutación efectiva (atacar premisas).
- [ ] Conocer la semántica del condicional material y el papel del contra‑ejemplo.

---

## Errores frecuentes
1. Confundir validez con verdad: que las premisas sean verdaderas no implica que la forma sea válida, y viceversa.
2. Creer que aceptar premisas justificadas empíricamente obliga a aceptar cualquier conclusión aparentemente relacionada (no distinguir forma de inferencia).
3. Interpretar la A‑series como inmediatamente incoherente sin reconstruir rigurosamente las premisas que llevan a la contradicción.
4. Olvidar que un condicional puede ser verdadero por antecedente falso (lo que hace que algunas inferencias parezcan justificadas pero no lo son).
5. Tratar una contradicción como siempre «útil» para refutar una teoría sin verificar las suposiciones del marco semántico (contextos no clásicos).
6. Confundir objeto del discurso (tiempo metafísico) con la experiencia subjetiva del tiempo.

---

## Preguntas de autoevaluación
1. Defina con sus palabras la A‑series y la B‑series. ¿Qué problema le asigna McTaggart a cada una?
2. Reformule en tres premisas la versión parafraseada del argumento de McTaggart que conduce a la conclusión ¬(tiempo real).
3. ¿Qué significa que un argumento sea válido en la noción modelo‑teórica? Dé un criterio formal.
4. Construya un contra‑modelo que muestre que la forma "Si P entonces Q; Q; por tanto P" es inválida.
5. Explique por qué un condicional puede ser verdadero aun cuando su antecedente sea falso.
6. ¿Cuál es la diferencia entre demostrar que una forma es válida y demostrar que una premisa es falsa?
7. ¿Qué requiere demostrar quien quiera refutar la conclusión de McTaggart manteniendo la corrección formal de la argumentación?
8. ¿Cómo se relacionan las nociones ⊨ y ⊢? Razone sin usar teoremas fuera de la clase.
9. Explique la analogía de la «máquina picadora de carne» para la validez lógica.
10. En términos simples: ¿qué es una prueba (demostración) en lógica?

---

## Síntesis final
La clase articula dos planos complementarios: una discusión filosófica concreta (la crítica de McTaggart sobre la realidad del tiempo) y las herramientas lógicas para analizar argumentos (paráfrasis, formalización, noción modelo‑teórica de validez y noción de prueba). McTaggart distingue la A‑series (propiedades tensionales: pasado/presente/futuro) y la B‑series (orden antes/después). Sostiene que la A‑series es necesaria para explicar el cambio pero que, al atribuir temporalidades cambiantes a los mismos eventos, conduce a una contradicción. La B‑series, aunque consistente, no capta la dinámica del cambio, por lo que la conclusión moral de McTaggart es que el tiempo, entendido metafísicamente, no existe. El docente muestra cómo reconstruir ese argumento en pasos: identificar tesis y premisas, reescribirlas como condicionales encadenados y trasladarlas a una forma en la que una reducción al absurdo demuestra validez formal (si las premisas son aceptadas). Sin embargo, la validez formal (ausencia de contra‑modelos) no garantiza la verdad de la conclusión: quien rechaza el resultado debe atacar alguna premisa —por ejemplo, negando que la A‑series implique contradicción— y ofrecer un argumento alternativo. En el camino se aclaran nociones técnicas básicas: condicional material y su tabla de verdad, contra‑ejemplo, modelo y valuación, y la diferencia entre consecuencia semántica (⊨) y consecuencia sintáctica (⊢). Finalmente, la clase insiste en una distinción metodológica importante: la lógica ofrece reglas formales y criterios de corrección, pero la discusión metafísica exige evaluar la plausibilidad de premisas que son, en última instancia, tesis independientes susceptibles de justificación filosófica o empírica.

---

## Glosario
| Término | Definición breve |
|---|---|
| A‑series | Ordenación temporal por pasado/presente/futuro; propiedades tensionales que cambian con el tiempo. |
| B‑series | Ordenación temporal por relaciones de anterioridad/posterioridad (antes/después); estática respecto a «ahora». |
| Validez (modelo‑teórica) | Propiedad de un argumento tal que no existe valuación que haga verdaderas todas sus premisas y falsa la conclusión. |
| Prueba (demostración) | Secuencia finita de fórmulas obtenidas por reglas de inferencia; noción sintáctica de consecuencia. |
| Reductio ad absurdum | Estrategia que consiste en suponer una tesis y derivar una contradicción; entonces se niega la tesis. |
| Condicional material | Conectivo lógico A → B; falso sólo si A = verdadero y B = falso. |
| Contra‑modelo | Valuación que demuestra la invalidez de un argumento mostrando premisas verdaderas y conclusión falsa. |
| Consecuencia semántica (⊨) | Relación entre premisas y conclusión definida por modelos: Γ ⊨ φ cuando todo modelo que satisface Γ satisface φ. |
| Consecuencia sintáctica (⊢) | Relación derivativa: Γ ⊢ φ si hay una demostración formal de φ a partir de Γ. |
| Valuación | Asignación de valores de verdad (0/1) a proposiciones atómicas y extensión recursiva a fórmulas. |
