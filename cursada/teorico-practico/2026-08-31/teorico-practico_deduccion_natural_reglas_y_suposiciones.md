# Lógica — teórico-práctico
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-08-31 |
| Tipo | teórico-práctico |
| Docente | Castro Albano, Javier |
| Tema principal | Consecuencia lógica: distinción semántica vs. sintáctica; deducción natural (introducción y eliminación de conectivos: →, ∨, ¬); sistemas: lógica minimal, intuicionista y clásica |
| Bibliografía mencionada | Gamut, Introducción a la lógica, §§4.1 y 4.3.1–4.3.5 |
| Link a la ficha | (no provisto) |

## Objetivos de la clase
- Aclarar la noción de consecuencia lógica desde dos perspectivas: semántica (preservación de la verdad / tablas de verdad) y sintáctica (derivación en deducción natural).
- Revisar y practicar las reglas básicas de deducción natural: introducción y eliminación de →, ∨ y reglas de negación (con el símbolo de contradicción ⊥).
- Explicar el papel de los supuestos auxiliares (derivaciones subsidiarias) y la regla de descarga (→-introduction).
- Mostrar cómo pequeñas variaciones en las reglas de la negación generan distintos sistemas lógicos: minimal, intuicionista y clásica.
- Señalar límites del método semántico (tablas de verdad) y su alcance en lógica proposicional frente a lógica de predicados.

## Mapa conceptual
| Tema | Relación | Nota |
|---|---:|---|
| Consecuencia semántica | ↔ Consecuencia sintáctica | Dos aclaraciones distintas de la misma noción; al final coinciden (teorema de completitud) |
| Preservación de la verdad | fundamento semántico | Evaluaciones / asignaciones de valor de verdad; tablas de verdad como representación gráfica |
| Deducción natural | herramienta sintáctica | Reglas de introducción y eliminación; supuestos auxiliares |
| Introducción del condicional (→I) | descarga de supuesto | Genera condicionales a través de derivación subsidiaria |
| Eliminación del condicional (→E / MP) | aplicación | Si se tiene A y A→B, se obtiene B |
| Disyunción (∨) | introducción / eliminación | ∨I simple; ∨E requiere casos (dos condicionales) |
| Negación y ⊥ | reglas que configuran sistemas | ¬I, ¬E, ⊥ (contradicción), ⊥E (ex falso) |
| Sistemas lógicos | jerarquía | minimal ⊂ intuicionista ⊂ clásica (agregando reglas de negación) |
| Método semántico | decisión efectiva en proposicional | Tablas de verdad finitas; no se generaliza a predicados |

## Desarrollo

### 1. Consecuencia lógica: semántica vs sintaxis
#### Definición/idea central
- Consecuencia semántica: Γ ⊨ φ significa que en toda evaluación (asignación de valores de verdad) donde todas las fórmulas de Γ son verdaderas, φ también lo es — preservación de la verdad.
- Consecuencia sintáctica: Γ ⊢ φ significa que existe una derivación (prueba) en un sistema deductivo que, a partir de Γ, termina en φ usando reglas de inferencia (deducción natural).

El objetivo es mostrar ambas clarificaciones y cómo se relacionan: la semántica usa evaluaciones y tablas; la sintaxis usa reglas de introducción y eliminación. En lógica proposicional ambas coinciden (teorema de completitud/adecuación), lo cual explica por qué los dos enfoques son equivalentes en este lenguaje.

#### Nota pedagógica
- Evitar nociones filosóficas más cargadas ("posibilidades") para definir consecuencia: la idea operativa es preservación de la verdad mediante evaluaciones finitas en proposicional.

### 2. Deducción natural: estructura general
- Una derivación es una secuencia de fórmulas; cada línea está justificada por ser premisa, por una regla de inferencia aplicada a líneas previas o por ser un supuesto auxiliar (subprueba).
- Reglas básicas agrupadas en pares: reglas de introducción (cómo introducir un conectivo) y reglas de eliminación (cómo explotar un conectivo).
- La deducción natural modela la práctica matemática cotidiana: introducir supuestos para derivar condicionales, probar casos, etc.

#### Importancia de los supuestos auxiliares
- Un supuesto auxiliar se introduce para construir una subprueba. Solo puede ser «descargado» (cerrado) mediante la regla correspondiente (p. ej. →I).
- Cuando se descarga un supuesto, las fórmulas derivadas dentro de ese subproceso ya no son utilizables fuera de él (restricción de alcance).

### 3. Reglas para el condicional (→)
#### → Eliminación (Modus Ponens, →E)
Es la regla básica para «usar» un condicional:
- Si en la derivación figura A→B y además A, entonces se puede inferir B.
Forma:
1. A→B
2. A
---
3. B (por →E)

Esta regla es la versión sintáctica de la cláusula semántica del condicional en la tabla de verdad.

#### → Introducción (→I) — derivación subsidiaria
- Procedimiento: introducir un supuesto A; bajo ese supuesto derivar B; entonces cerrar el supuesto y afirmar A→B.
Es la regla que exige supuestos auxiliares y su descarga; formalmente:
1. [A] (supuesto)
...
n. B
---
n+1. A→B (por →I, descargando el supuesto A)

Ejemplo trabajado en clase:
- Probar la tautología P→P.
  - Supongamos P [1].
  - Desde P obtenemos P (repetición / reiteración).
  - Cerrar supuesto → obtener P→P por →I.

Nota: el condicional probado no afirma que A sea verdadero; afirma sólo la relación condicional.

### 4. Conjunción (∧) — repaso rápido
- Introducción (∧I): si se tiene A y se tiene B, se puede inferir A∧B.
- Eliminación (∧E): de A∧B se obtiene A; de A∧B se obtiene B.
Técnica: para construir una conjunción conviene probar cada miembro por separado y luego aplicar ∧I.

### 5. Disyunción (∨): introducción y eliminación / prueba por casos
#### ∨ Introducción (∨I)
- Sencilla: si en alguna línea se tiene A, se puede inferir A∨B; análogamente si se tiene B se puede inferir A∨B.
No se requiere probar ambos disyuntos: la disyunción inclusiva es verdadera si al menos uno es verdadero.

#### ∨ Eliminación (∨E) — prueba por casos
- Si se tiene A∨B, y además se puede derivar C suponiendo A, y también derivar C suponiendo B, entonces se puede inferir C.
Esquema:
1. A∨B
2. [A] ... derive C
m. C (cerrando supuesto A)
m+1. [B] ... derive C
k. C (cerrando supuesto B)
---
k+1. C (por ∨E)

En la formulación del libro (Gamut) para aplicar ∨E uno suele necesitar dos condicionales (o bien derivaciones subsidiarias) que cubren cada caso; en la práctica se monta una subprueba por cada disyunto.

Ejemplo informal del docente:
- "Si ganan los republicanos → recortan apoyo; si ganan los demócratas → recortan apoyo; dado que o republicanos o demócratas ganan, entonces en cualquier caso se recortará apoyo" — ejemplifica la estructura de proof-by-cases.

### 6. Tablas de verdad y alcance del método semántico
- En lógica proposicional el número de valuaciones es finito (2^n para n proposicionales), por eso las tablas de verdad son un método de decisión efectivo.
- En lógica de predicados (lenguaje más expresivo) este método deja de funcionar: ya no hay listado finito de evaluaciones a considerar → la decidibilidad desaparece en general.

### 7. Negación, ⊥ y las reglas que generan distintos sistemas
#### Introducción del símbolo de contradicción ⊥
- Se introduce un símbolo atómico ⊥ para representar una contradicción (fórmula siempre falsa, valor 0 en la tabla semántica).
- Servirá como objetivo en las reducciones a absurdo.

#### Reglas principales (sintéticas)
- ¬E (eliminación de negación / contradicción desde A y ¬A):
  - Si en la derivación aparecen A y ¬A, se puede inferir ⊥.
- ¬I (introducción de negación — reducción al absurdo):
  - Si suponiendo A se deriva ⊥, entonces se puede inferir ¬A (descarga del supuesto).
- ⊥E (ex falso quodlibet / explosion): desde ⊥ se puede inferir cualquier fórmula C.

Estas reglas, junto con las demás del sistema, definen distintos comportamientos de la negación y, por tanto, diferentes lógicas:

#### Sistemas según reglas de negación
- Lógica minimal: incluye las dos reglas básicas relacionadas con ¬ (¬I y ¬E en la forma mínima descrita) pero no necesariamente la regla ex falso (⊥E). Es muy débil respecto de la negación.
- Lógica intuicionista: suma una regla más (por ejemplo, la versión habitual de ⊥E) pero no admite la equivalencia entre ¬¬A y A en general; no acepta doble negación como regla en general.
- Lógica clásica: incluye la regla adicional que permite recuperar la doble negación (¬¬A ⇒ A) o la ley del tercio excluido en su forma sintáctica; con ella la negación adquiere la fuerza clásica y la explosión hace que una contradicción implique cualquier fórmula.

Observaciones filosóficas en clase:
- Agregar o quitar reglas de negación cambia radicalmente el sistema: de minimal a intuicionista a clásica.
- La regla ex falso (explosión) es la que hace a la lógica "explosiva": si aparece una contradicción todo se sigue (trivialización).
- Las lógicas no clásicas (paraconsistentes, por ejemplo) rehúyen la explosión: admiten contradicciones sin que de ellas se derive cualquier disparate; útiles para modelar sistemas de creencias humanos que contienen inconsistencias localizadas.

#### Doble negación
- En lógica clásica: ¬¬A ⊢ A (aceptada).
- En lógica intuicionista: no válida en general; ¬¬A no equivale a A.

### 8. Reglas auxiliares y práctica de pruebas
- Regla de reiteración / repetición: cualquier fórmula probada puede reusarse posteriormente (con las restricciones de alcance respecto de supuestos descargados).
- Anidamiento de supuestos: si se introducen supuestos anidados, se deben cerrar en orden inverso (stack discipline).
- Estrategias de prueba:
  - Para demostrar un condicional: suponer antecedente y derivar consecuente.
  - Para una conjunción: probar primero los componentes y luego aplicar ∧I.
  - Para una disyunción: suele bastar probar alguno de sus disyuntos; para eliminar una disyunción conviene plantear subpruebas para cada caso (∨E).

## Distinciones fundamentales
- Semántica / Sintaxis:
  - Semántica: evaluaciones, tablas de verdad, preservación de la verdad (⊨).
  - Sintaxis: reglas de inferencia, derivaciones formales en deducción natural (⊢).
- Verdad / Validez:
  - Verdad: propiedad de fórmulas en una evaluación (o modelo).
  - Validez (de un argumento): preservación de verdad de premisas a conclusión (ninguna evaluación con premisas todas verdaderas y conclusión falsa).
- Forma / Materia:
  - Forma: estructura lógica independiente del contenido.
  - Materia: contenido proposicional particular.
- Lenguaje natural / Lenguaje formal: cuidado con ambigüedades y alcance de conectivos.
- Preservación de la verdad: criterio semántico de consecuencia lógica.

## Ejemplos centrales de la clase

1) Probar P→P (tautología) en deducción natural
- Enunciado: demostrar que P→P es derivable sin premisas.
- Concepto que ilustra: →I, uso de supuesto auxiliar y descarga.
- Análisis:
  1. [P] (supuesto)
  2. P (reiteración)
  3. P→P (por →I, cerrando el supuesto)
- Error frecuente: creer que la derivación afirma la verdad de P; en realidad afirma que si P entonces P.

2) Uso de →E (Modus Ponens)
- Enunciado: a partir de A→B y A derivar B.
- Concepto: eliminación del condicional.
- Análisis formal:
  1. A→B
  2. A
  3. B (→E)

3) Introducción de disyunción (∨I)
- Enunciado: a partir de A inferir A∨B.
- Concepto: disyunción inclusiva; no hace falta probar ambos disyuntos.
- Análisis:
  1. A
  2. A∨B (∨I)

4) Eliminación de disyunción / prueba por casos (∨E)
- Enunciado: con A∨B, si de A se deriva C y de B se deriva C, entonces inferir C.
- Concepto: inferencia por casos.
- Análisis estructural con subpruebas por cada disyunto; cierre de supuestos y aplicación de ∨E.

5) Reducción al absurdo para introducir negación (¬I)
- Enunciado: si suponiendo A se deriva ⊥, entonces inferir ¬A.
- Concepto: relación entre negación y contradicción; uso de ⊥ como objetivo dentro de subprueba.

## Aspectos técnicos
- Notación empleada: →, ∧, ∨, ¬, ⊥.
- Reglas esquemáticas principales (en deducción natural, presentación compacta):
  - ∧I: de A, B inferir A∧B.
  - ∧E: de A∧B inferir A (y B).
  - ∨I: de A inferir A∨B (y simétricamente).
  - ∨E: de A∨B, [A]⇒C, [B]⇒C inferir C.
  - →I: [A] ... B ⇒ inferir A→B (descargando A).
  - →E: de A→B y A inferir B.
  - ¬I: [A] ... ⊥ ⇒ inferir ¬A.
  - ¬E: de ¬A y A inferir ⊥.
  - ⊥E (ex falso): de ⊥ inferir C (en sistemas que aceptan explosión).
  - Reiteración: si A ha sido derivado y sigue vigente, puede volver a usarse (con cuidado de alcance).
- Alcance / ámbito de supuestos: las fórmulas derivadas dentro de un supuesto no pueden utilizarse fuera al cerrarlo.

## Alcance filosófico
- La elección de reglas (particularmente las de la negación) tiene consecuencias filosóficas: admitir o negar la explosión, la doble negación o el tercio excluido implica compromisos sobre cómo tratamos contradicciones, pruebas por reducción al absurdo, y la interpretación de la negación.
- Lógica clásica: fuerte, útil para matemáticas; pero hace que cualquier contradicción trivialice el sistema (explosión).
- Lógicas no clásicas (intuicionista, minimal, paraconsistentes): pierden alguna regla clásica y por eso permiten análisis distintos (p. ej. rechazan que ¬¬A ⇒ A o rechazan ex falso).
- Aplicación: modelado de creencias humanas inconsistentes; teoría matemática según fines (constructivismo vs clásico).

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Reglas de introducción y eliminación; deducción natural | Gamut, Introducción a la lógica, §4.1 |
| Reglas de negación y distinción de sistemas (minimal/intuicionista/clásica) | Gamut, Introducción a la lógica, §§4.3.1–4.3.5 |

## Qué conviene saber después de esta clase
- [ ] Formular semánticamente la noción de consecuencia lógica (Γ ⊨ φ) mediante evaluaciones.
- [ ] Construir derivaciones sencillas en deducción natural (⊢): aplicar →I, →E, ∧I, ∧E, ∨I, ∨E.
- [ ] Entender y usar correctamente supuestos auxiliares y la regla de descarga (→I).
- [ ] Diferenciar cuándo usar tablas de verdad y cuándo una derivación sintáctica.
- [ ] Explicar la diferencia entre lógica minimal, intuicionista y clásica en términos de reglas de negación.
- [ ] Aplicar la regla ¬I (reducción al absurdo) y reconocer sus consecuencias.
- [ ] Construir una prueba por casos (∨E) con subpruebas válidas.
- [ ] Reconocer límites de decidibilidad: proposicional sí; predicativa no (en general).
- [ ] Evitar usar fórmulas derivadas dentro de subpruebas después de cerrarlas.

## Errores frecuentes
- Confundir la verdad de la conclusión (en un caso concreto) con la validez del razonamiento (preservación de la verdad para todas las evaluaciones).
- Usar fórmulas obtenidas dentro de un supuesto después de haber cerrado (descargado) ese supuesto.
- Creer que para introducir una disyunción es necesario probar ambos disyuntos.
- Pensar que probar A→B implica aceptar A como verdadero.
- Asumir que ¬¬A y A son equivalentes sin tener en cuenta el sistema lógico (no válido en intuicionista).
- Olvidar la regla de alcance/alcances para supuestos anidados (no cerrar en orden apropiado).
- Suponer que las tablas de verdad son aplicables en todos los lenguajes (no en lógica de predicados con cuantificadores).

## Preguntas de autoevaluación
1. Defina semánticamente Γ ⊨ φ y explíquelo con un ejemplo sencillo.
2. En deducción natural, ¿cómo se prueba A→B? Escriba el esquema de la prueba.
3. Dado A∨B, explique la regla ∨E y construya un ejemplo concreto.
4. ¿Qué significa descargar un supuesto? ¿Qué reglas pueden descargar supuestos?
5. ¿Por qué las tablas de verdad son un método de decisión en proposicional pero no en predicados?
6. Explique la diferencia entre lógica intuicionista y lógica clásica respecto de la doble negación.
7. ¿Qué es ⊥ y cuál es el papel de ⊥E (ex falso)? ¿Qué implicaciones tiene aceptar ⊥E?
8. Construya una derivación de P→(Q→P).
9. ¿Por qué no se puede usar fuera de su subprueba una fórmula derivada dentro de un supuesto luego de descargarlo?
10. ¿Qué cambios conceptuales resultan de quitar la regla de explosión (⊥E)?

## Síntesis final
La clase cierra la etapa básica de lógica proposicional mostrando cómo las dos aclaraciones principales de la consecuencia lógica —semántica y sintáctica— operan y se complementan. La lectura semántica entiende la consecuencia como preservación de la verdad frente a evaluaciones; esto se modela mediante tablas de verdad en un lenguaje proposicional, lo que da un procedimiento de decisión efectivo gracias a la finitud de las valuaciones. La lectura sintáctica, en cambio, reconstruye la noción de consecuencia como existencia de una derivación en un sistema deductivo (deducción natural): secuencias de fórmulas justificadas por reglas de introducción y eliminación. El docente enfatiza la práctica de la deducción natural: el uso y descarga de supuestos auxiliares (→I), el modo de operar de →E (modus ponens), la simplicidad de ∨I y la complejidad relativa de ∨E (prueba por casos), y la disciplina del alcance de supuestos anidados. Se introduce ⊥ como símbolo de contradicción y las reglas de negación (¬I, ¬E, ⊥E) para mostrar cómo, por variaciones mínimas en las reglas de negación, se obtienen distintos sistemas lógicos (minimal, intuicionista, clásica). La aceptación o rechazo de reglas como la explosión o la doble negación no es un mero tecnicismo: lleva a diferentes herramientas conceptuales para tratar contradicciones y a distintas aplicaciones filosóficas (p. ej. modelado de creencias inconsistentes). Finalmente, se subraya la necesidad de práctica: la deducción natural se aprende construyendo pruebas, experimentando con ordenamientos distintos de reglas y comprendiendo por qué ciertas estrategias (suponer para probar un condicional, dividir una prueba en subcasos, etc.) son sistemáticas y eficaces.

## Glosario
| Término | Definición breve |
|---|---|
| Consecuencia semántica (⊨) | Preservación de verdad: toda evaluación que hace verdaderas las premisas hace verdadera la conclusión. |
| Consecuencia sintáctica (⊢) | Existencia de una derivación formal en un sistema deductivo que va de premisas a conclusión. |
| Deducción natural | Sistema sintáctico de reglas de introducción y eliminación para los conectivos lógicos. |
| Supuesto auxiliar / derivación subsidiaria | Supuesto temporal introducido para construir una subprueba; debe descargarse (p. ej. por →I). |
| →I (introducción del condicional) | Regla: suponer antecedente y derivar consecuente; al cerrar, se infiere el condicional. |
| →E (eliminación del condicional) | Modus ponens: de A y A→B inferir B. |
| ∨I, ∨E | Introducción y eliminación de disyunción; ∨E es proof-by-cases. |
| ¬I, ¬E | Reglas de introducción y eliminación de la negación; ¬I suele ser reducción al absurdo. |
| ⊥ (contradicción) | Símbolo que representa una fórmula siempre falsa; objetivo en pruebas por reducción al absurdo. |
| ⊥E (ex falso) | Regla explosiva: desde ⊥ se deriva cualquier fórmula (aceptada en lógicas clásicas e intuicionistas). |
| Lógica minimal | Sistema con reglas mínimas de negación; muy débil respecto de la negación clásica. |
| Lógica intuicionista | Sistema que rechaza en general la doble negación → A; no tiene todas las reglas clásicas. |
| Lógica clásica | Sistema que incluye, entre otras, doble negación y explosión; más fuerte expresivamente en este lenguaje. |
