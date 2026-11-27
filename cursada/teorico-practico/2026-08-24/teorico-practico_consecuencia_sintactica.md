# Lógica — teórico-práctico (clase)
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-08-24 |
| Tipo | teorico-práctico |
| Docente | Castro Albano, Javier |
| Tema principal | Consecuencia lógica: semántica vs. sintaxis; reglas de inferencia básicas (conjunción, disyunción, condicional); derivaciones (deducción natural) |
| Bibliografía mencionada | Gamut — Introducción a la lógica §§4.1 y 4.3.1–4.3.5 (consecuencia sintáctica / deducción natural) |
| Link a la ficha | — |

## Objetivos de la clase
- Precisar la noción de consecuencia lógica y la relación entre validez y preservación de la verdad.
- Diferenciar el enfoque semántico (evaluaciones, tablas de verdad) del sintáctico (reglas, derivaciones).
- Introducir reglas básicas de la deducción natural: introducción y eliminación de la conjunción; introducción de la disyunción; eliminación del condicional (modus ponens).
- Practicar la construcción de derivaciones formales (secuencias justificadas) y comprender sus límites frente a los métodos semánticos algorítmicos.
- Conectar la discusión técnica con el interés filosófico por la racionalidad (ej.: Sócrates / Critón).

## Mapa conceptual
| Tema | Relación | Nota |
|---|---:|---|
| Razonamiento / razones | Práctica: dar y pedir razones | Contexto filosófico (Platón, Aristóteles, sofística) |
| Forma / materia del razonamiento | Distinción aristotélica | La lógica formal estudia la forma (constantes lógicas) |
| Consecuencia semántica | Basada en evaluaciones / preservación de verdad | Tablas de verdad; decidibilidad proposicional |
| Consecuencia sintáctica | Basada en reglas y derivaciones | Derivación = secuencia de fórmulas justificadas |
| Reglas de introducción/eliminación | Instrumento de la sintaxis | ∧-Intro/Elim, ∨-Intro, →-Elim (modus ponens) |
| Lenguaje natural ↔ formalización | Interpretación necesaria | Traducción requiere elección de premisas (riesgo de error) |
| Alcance computacional | Decidible en proposicional; no en predicados | Importancia para matemática y automatización |

---

## Desarrollo

### 1. El valor de las razones (contexto filosófico)
#### Idea central
- No toda persuasión es una buena razón. La lógica formal trata de identificar patrones de razonamiento fiables que preservan la verdad, y también de distinguirlos de razonamientos sofísticos que parecen correctos pero no lo son.
- La práctica de dar y pedir razones forma parte de la racionalidad: la lógica formal aborda sólo una fracción (la forma del razonamiento); hay un componente adicional sobre la legitimidad de las premisas.

#### Ejemplo ilustrativo (mencionado en clase)
- Fragmento del Critón (Platón): Sócrates se niega a escapar aun cuando se le ofrece la vida, argumentando que no actuará contra las razones que a la reflexión le parecen mejores. Esto muestra la idea de actuar conforme a la “mejor razón” disponible y el valor epistemológico/práctico de razonar correctamente.

#### Aclaración importante
- El buen razonamiento (válido) no garantiza la verdad de la conclusión salvo que las premisas sean verdaderas. La validez preserva la verdad (si input verdaderas → output verdadera), pero no crea verdad por sí misma.

---

### 2. Forma y materia del razonamiento
#### Definición o idea central
- Materia: el contenido particular (tipo de predicados, hechos científicos, etc.).
- Forma: la estructura lógica que conecta premisas y conclusión; capturada por constantes lógicas (¬, ∧, ∨, →, etc.) y notación formal (P, Q, R).

#### Consecuencia del punto
- Al abstraer el contenido reemplazamos los enunciados por letras proposicionales para estudiar la forma general del argumento. Esa abstracción hace que la teoría se aplique en múltiples dominios.

---

### 3. Consecuencia lógica: semántica vs sintáctica
#### Definición — enfoque semántico
- Consecuencia semántica (⊨): Un conjunto Γ de premisas semánticamente implica a la fórmula A (Γ ⊨ A) si y sólo si todas las evaluaciones (asignaciones de valores de verdad que hacen verdaderas todas las premisas de Γ) también hacen verdadera a A.
- Equivalentes semánticos: fórmulas que tienen el mismo valor en todas las evaluaciones.

Principales nociones semánticas:
- Tautología: verdadera en todas las evaluaciones.
- Contradicción: falsa en todas las evaluaciones.
- Contingencia: verdadera en algunas evaluaciones y falsa en otras.
- Decidibilidad (proposicional): mediante tablas de verdad se puede decidir si Γ ⊨ A (algoritmo de fuerza bruta).

#### Definición — enfoque sintáctico
- Consecuencia sintáctica (⊢): A es consecuencia sintáctica de Γ (Γ ⊢ A) si existe una derivación formal que parte de Γ y termina en A, justificando cada paso por reglas de inferencia.
- Derivación: secuencia finita de fórmulas numeradas donde cada línea es o una premisa o se obtiene por regla a partir de líneas anteriores; la última línea es la conclusión demostrada.

#### Relación entre ambos
- Son nociones distintas pero (en la lógica clásica proposicional) coinciden: Γ ⊢ A iff Γ ⊨ A (completitud y corrección, idea mencionada en clase). Sin embargo:
  - La semántica (tablas) ofrece un método de decisión algorítmico en la proposicional.
  - La sintaxis (sistemas de reglas) no ofrece en general un algoritmo para encontrar derivaciones: no hay un método general para probar que no existe derivación (no hay algo equivalente a “contraprobar” en sintaxis sin más).

Nota: la clase remarcó la importancia práctica de tener ambos enfoques: semántico para decidir en proposicional, sintáctico para construir demostraciones y para pasar a lógicas más ricas (predicados), donde la decidibilidad desaparece.

---

### 4. Evaluaciones y tablas de verdad (breve repaso)
- Evaluación: función que asigna 1/0 a cada fórmula atómica respetando las cláusulas de las conectivas.
- Tabla de verdad compuesta: listar todas las evaluaciones posibles y calcular valores de fórmulas complejas; útil para:
  - comprobar equivalencia lógica,
  - clasificar tautologías/contradicciones/contingencias,
  - verificar consecuencia semántica (buscar fila donde premisas verdaderas y conclusión falsa).

Límite práctico: el número de filas crece exponencialmente con el número de variables.

---

### 5. Derivaciones y reglas (deducción natural — enfoque sintáctico)
#### Idea central
- En lugar de razonar mediante todas las evaluaciones, en la sintaxis razonamos aplicando reglas que introducen o eliminan conectivas. Cada regla justifica la aparición de una fórmula en la derivación.

#### Tipos de reglas
- Reglas de introducción: permiten formar una fórmula compuesta a partir de fórmulas más simples (ej.: ∧-intro).
- Reglas de eliminación: permiten extraer componentes de una fórmula compuesta (ej.: ∧-elim).

#### Reglas vistas en clase (forma resumen)
- ∧-Eliminación (∧E): de φ ∧ ψ inferir φ (o inferir ψ).
- ∧-Introducción (∧I): de φ y ψ inferir φ ∧ ψ.
- ∨-Introducción (∨I): de φ inferir φ ∨ χ (cualquier χ).
- →-Eliminación (Modus Ponens, →E): de φ y φ → ψ inferir ψ.

Estas reglas describen el comportamiento de las conectivas en el sistema clásico usado en la materia.

#### Forma de justificar una derivación
Cada línea: fórmula — justificación (p. ej. “premisa” o “∧E línea m”, “∧I líneas i,j”, “→E líneas r,s”).

---

### 6. Ejemplos de derivaciones trabajadas en clase
1) Uso de ∧-Elim y ∧-Intro (estructura)
- Objetivo: mostrar que de P ∧ Q se puede derivar Q ∧ P.
- Derivación esquemática:
  1. P ∧ Q (premisa)
  2. P (∧E, 1)
  3. Q (∧E, 1)
  4. Q ∧ P (∧I, 3;2)
- Observaciones: hay muchas derivaciones correctas (orden de pasos no único); cada paso exige una justificación explícita.

2) Distribución parcial (ejemplo comentado)
- Pretensión: derivar (P ∧ (Q ∧ R)) ⇒ ((P ∧ Q) ∧ R) (o mostrar conexión sintáctica entre fórmulas con paréntesis distintos).
- Estrategia: ir deshaciendo las conjunciones por partes (∧E repetidas) y luego reconstruir (∧I).

3) Ejemplo con modus ponens y conjunción
- Premisas: P ∧ Q ; Q → R
- Meta: derivar P ∧ R
- Derivación:
  1. P ∧ Q (premisa)
  2. Q → R (premisa)
  3. Q (∧E, 1)
  4. R (→E, 2;3)  — modus ponens
  5. P (∧E, 1)
  6. P ∧ R (∧I, 5;4)

Semánticamente la tabla de verdad muestra que no existe evaluación que haga verdaderas las premisas y falsa la conclusión; sintácticamente hemos construido la prueba.

---

### 7. Parentesis, formación y binariedad de conectivas
- Gramática: las conectivas binarias (∧, ∨, →, ↔) forman fórmulas mediante aridad 2; paréntesis internos no pueden eliminarse en general porque determinan estructura y alcance.
- En la práctica se pueden omitir paréntesis exteriores por convención, pero no los interiores sin riesgo de ambigüedad.
- Las reglas operan paso a paso sobre la estructura binaria: para extraer componentes de conjunciones anidadas hay que aplicar ∧E iterativamente.

---

### 8. Alcance computacional y motivación por usar la sintaxis
- Lógica proposicional: decidible (tablas de verdad / algoritmo de decisión).
- Lógica de predicados (primer orden): no existe método de decisión general (insolubilidad/indecidibilidad en sentido general). Por eso:
  - La parte sintáctica (derivaciones y reglas) es indispensable: construir pruebas requiere creatividad, no sólo “fuerza bruta”.
  - La sintaxis es el instrumento para razonar en lenguajes más ricos donde la semántica no ofrece un algoritmo eficaz.
- Observación filosófica: la razón humana no es plenamente mecanizable en los lenguajes lógicos más expresivos; la búsqueda de pruebas implica creatividad y técnicas de construcción.

---

## Distinciones fundamentales
- Verdad / Validez
  - Verdad: propiedad de una proposición en una evaluación (o en el mundo si se interpreta).
  - Validez (razonamiento): preservación de la verdad; un argumento es válido si no existe evaluación que haga verdaderas las premisas y falsa la conclusión.

- Forma / Materia
  - Forma: estructura lógica (lo que la lógica formal estudia).
  - Materia: contenido específico (ciencias, sentido común).

- Sintaxis / Semántica
  - Sintaxis: reglas, derivaciones, justificaciones (⊢).
  - Semántica: evaluaciones, tablas de verdad, preservación de valor (⊨).

- Lenguaje natural / Lenguaje formal
  - Traducción del lenguaje natural requiere interpretación; la formalización es una elección que puede introducir errores.

- Lenguaje objeto / metalenguaje
  - Observación de clase: se pueden usar distintos idiomas para hablar del sistema; la distinción es práctica en análisis y traducción.

---

## Ejemplos centrales de la clase (2–5)
1. Fragmento del Critón (Platón)
   - Qué ilustra: el valor de razonar y actuar conforme a la mejor razón disponible; distinción práctica entre aceptar premisas y actuar por autoridad o miedo.
   - Uso pedagógico: motivación histórica y filosófica de la búsqueda de razones.

2. Consecuencia semántica con tablas
   - Enunciado: Γ ⊨ A ⇔ no hay evaluación que haga verdaderas todas las premisas de Γ y falsa A.
   - Qué ilustra: definición formal de validez desde la perspectiva semántica; método de decisión con tablas.

3. Derivación con ∧-E y ∧-I (P∧Q ⊢ Q∧P)
   - Enunciado: muestra uso de reglas de introducción y eliminación para transformar fórmulas.
   - Error frecuente: olvidar justificar cada paso; suponer que “salta” sin regla.

4. Modus ponens aplicado (P∧Q, Q→R ⊢ P∧R)
   - Qué ilustra: combinación de ∧-E y →-E; conexión entre semántica (tablas) y sintaxis (derivación).

---

## Aspectos técnicos
Símbolos y reglas (resumen para uso en derivaciones)
- Notación proposicional: P, Q, R...
- Conectivas: ¬ (negación), ∧ (conjunción), ∨ (disyunción), → (condicional), ↔ (bicondicional).
- Reglas (forma habitual en deducción natural):
  - ∧-Elim: de φ ∧ ψ inferir φ. (y simétricamente ψ)
  - ∧-Intro: de φ, ψ inferir φ ∧ ψ.
  - ∨-Intro: de φ inferir φ ∨ χ (χ arbitraria).
  - →-Elim (Modus Ponens): de φ, φ → ψ inferir ψ.
- Estructura de derivación:
  - Líneas numeradas: cada línea contiene fórmula + justificación (premisa o aplicación de regla con referencia a líneas previas).
  - La derivación debe terminar con la conclusión buscada.

Ejemplo (derivación completa, esquema):
1. P ∧ Q    (Premisa)  
2. Q → R    (Premisa)  
3. Q        (∧E, 1)  
4. R        (→E, 2;3)  
5. P        (∧E, 1)  
6. P ∧ R    (∧I, 5;4)

---

## Alcance filosófico (énfasis de la clase)
- La lógica formal ofrece herramientas para identificar patrones de inferencia fiables; no garantiza la verdad de las conclusiones sin premisas verdaderas.
- La distinción semántica/sintáctica es tanto técnica como filosófica: visión semántica = preservación de verdad; sintaxis = reglas que permiten construir y verificar pruebas.
- La práctica racional humana implica decidir premisas y justificar su aceptación — eso queda fuera de la mera lógica formal y es tarea de otras disciplinas (epistemología, filosofía de la ciencia).
- La imposibilidad de mecanizar completamente la razón (en lógicas más ricas) explica la persistencia de la creatividad en la construcción de pruebas matemáticas y filosóficas.

---

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Consecuencia sintáctica / deducción natural | Gamut — Introducción a la lógica §§4.1 y 4.3.1–4.3.5 |

Nota de edición: en la transcripción se menciona a un lógico polaco llamado "Mertansky" en relación al formalismo de los años 1930; el nombre aparece tal cual en la grabación, y se deja así por fidelidad al material hablado.

---

## Qué conviene saber después de esta clase (checklist)
- [ ] Explicar con tus palabras la diferencia entre consecuencia semántica (⊨) y sintáctica (⊢).
- [ ] Construir derivaciones sencillas usando ∧-Intro/Elim, ∨-Intro y →-Elim (modus ponens).
- [ ] Verificar con tablas de verdad la validez de argumentos proposicionales simples.
- [ ] Traducir argumentos del lenguaje natural al lenguaje proposicional (identificar premisas y conclusión).
- [ ] Reconocer cuándo la formalización es una interpretación y cuáles son los riesgos de mala traducción.
- [ ] Comprender por qué la decidibilidad de la proposicional no se extiende a la lógica de predicados.
- [ ] Practicar justificar cada línea de una derivación (referencias a reglas/lineas).
- [ ] Diferenciar verdad de conclusión y validez de argumento en ejemplos concretos.

---

## Errores frecuentes (anticipados por la clase)
1. Confundir la verdad de la conclusión con la validez del razonamiento (un argumento válido puede tener conclusión falsa si premisas falsas).
2. Omitir justificaciones en derivaciones o aplicar reglas sin referenciar líneas anteriores.
3. Creer que la formalización del lenguaje natural es única o “neutral” (la elección de premisas y representación es una interpretación).
4. Pensar que la técnica de tablas de verdad es práctica para fórmulas con muchas variables (crecimiento exponencial).
5. Interpretar la disyunción como exclusiva cuando en lógica proposicional usualmente es inclusiva.
6. Suponer que la existencia de un método sintáctico equivaldría siempre a un procedimiento de decisión (no es así en lógicas más expresivas).

---

## Preguntas de autoevaluación
1. ¿Cuál es la diferencia formal entre Γ ⊨ A y Γ ⊢ A?
2. Construye una derivación que muestre P ∧ Q ⊢ Q ∧ P; justifica cada paso.
3. ¿Por qué la interpretación (traducción) del lenguaje natural al formal puede afectar la validez de un argumento?
4. ¿Qué garantiza la validez de un argumento? ¿Qué no garantiza?
5. ¿Cómo se comprueba semánticamente que Γ ⊨ A usando tablas de verdad?
6. Da un ejemplo de cómo ∨-Intro puede aplicarse y explica por qué es una regla segura.
7. ¿Qué limitaciones tiene la semántica algorítmica en lenguajes más ricos (predicados)?
8. Explica en qué consiste modus ponens y da un contraejemplo (si existe) de su aplicación incorrecta.
9. ¿Qué papel juegan las reglas de introducción y eliminación para definir el significado “en uso” de una conectiva?
10. ¿Por qué puede haber infinitas derivaciones correctas que prueban la misma consecuencia sintáctica?

---

## Síntesis final
La clase articula el lugar de la lógica formal en la práctica racional: la lógica formal estudia la forma de los razonamientos —las estructuras que preservan la verdad— y ofrece herramientas tanto semánticas (evaluaciones, tablas de verdad) como sintácticas (reglas y derivaciones) para analizar la validez. La semántica define consecuencia lógica en términos de preservación de verdad (no existe evaluación que haga verdaderas todas las premisas y falsa la conclusión) y en la proposicional permite un procedimiento de decisión (tablas de verdad). La sintaxis, en cambio, da una manera de construir pruebas mediante reglas de introducción y eliminación que justifican cada paso; es el método operativo para demostrar que una fórmula deriva de otras. La clase trabajó reglas básicas (conjunción, disyunción, modus ponens) y mostró ejemplos de derivaciones, mostrando además las limitaciones prácticas de cada enfoque: las tablas crecen exponencialmente y pierden viabilidad en lenguajes ricos; la búsqueda de derivaciones no está en general algorítmizada y exige creatividad. Filosóficamente, la distinción entre forma y materia recuerda el aporte clásico (Aristóteles): la lógica formal es una herramienta poderosa pero parcial dentro de la empresa más amplia de justificar creencias y fundamentar la racionalidad. Finalmente, se destacó la necesidad de distinguir siempre la formalización (interpretación) del lenguaje natural —tarea con riesgo de error— y la importancia de justificar explícitamente cada paso en una derivación para controlar la corrección de nuestros razonamientos.

---

## Glosario
| Término | Definición breve |
|---|---|
| Evaluación | Función que asigna valores de verdad a fórmulas atómicas y, por extensión, a fórmulas compuestas respetando las cláusulas de las conectivas. |
| Consecuencia semántica (⊨) | Relación: Γ ⊨ A si toda evaluación que hace verdaderas las premisas en Γ hace verdadera a A. |
| Consecuencia sintáctica (⊢) | Relación: Γ ⊢ A si existe una derivación formal que, a partir de Γ, produce A mediante reglas de inferencia. |
| Derivación | Secuencia de fórmulas justificadas línea por línea; la última es la conclusión derivada. |
| ∧-Intro | Regla de introducción de la conjunción: de φ y ψ inferir φ ∧ ψ. |
| ∧-Elim | Regla de eliminación de la conjunción: de φ ∧ ψ inferir φ (o ψ). |
| ∨-Intro | Regla de introducción de la disyunción: de φ inferir φ ∨ χ. |
| →-Elim (modus ponens) | De φ y φ → ψ inferir ψ. |
| Tautología | Fórmula verdadera en todas las evaluaciones. |
| Contingencia | Fórmula verdadera en algunas evaluaciones y falsa en otras. |
| Decidibilidad | Existencia de un procedimiento efectivo (algoritmo) que determina cierta propiedad (p. ej. validez en proposicional). |

--- 

Fin del apunte.
