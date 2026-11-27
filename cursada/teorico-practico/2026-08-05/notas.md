# Notas — teórico-práctico 2026-08-05

Clase: teórico-práctico · Castro Albano · primer TP del cuatrimestre  
Apunte desgrabado: TBD  
Lecture: TBD  
Ficha de clase: TBD  

Fuente de esta guía: resumen docente (campus, 5/08/2026).  
Estas notas **no** reemplazan el apunte: ordenan lo visto.

---

## Material

| Recurso | Link |
| --- | --- |
| Gamut (PDF) | [`bibliografia/teorico/gamut_introduccion_a_la_logica.pdf`](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf) |
| Resumen cap. 1 | [`resumenes/…/gamut_cap01.md`](../../../resumenes/gamut_introduccion_a_la_logica/gamut_cap01.md) |
| Resumen §§2.1–2.3 | [`resumenes/…/gamut_cap02_2_1_2_3.md`](../../../resumenes/gamut_introduccion_a_la_logica/gamut_cap02_2_1_2_3.md) |
| Videos campus | sección correspondiente (campus) |

Próximo TP: lun 10/08 — semántica proposicional (Gamut §§2.4–2.5). Desde esa semana: TP los lunes, teóricos los miércoles.

---

## Qué vimos (mapa)

### 1. Conceptos centrales (Gamut cap. 1)

| Concepto | Idea mínima a retener |
| --- | --- |
| Razonamiento | Paso de premisas a conclusión; la lógica estudia su *forma*, no el tema |
| Forma lógica | Esqueleto que queda al abstraer el contenido no lógico |
| Constante lógica | Vocabulario que fija la forma (en proposicional: conectivas; luego cuantificadores, etc.) |
| Validez deductiva | Si las premisas son verdaderas, la conclusión **no puede** ser falsa (garantía formal) |

**Por qué lenguajes artificiales.** El lenguaje natural es ambiguo y rico; el artificial fija vocabulario + gramática para estudiar validez con precisión.  
**Sistemas de lógica.** Hay más de un sistema (clásica, no clásicas, etc.): la cursada arranca con la **proposicional clásica**.

### 2. Lenguaje de la lógica proposicional clásica (Gamut §§2.1–2.3)

| Bloque | Contenido |
| --- | --- |
| Vocabulario | Letras proposicionales + conectivas (¬, ∧, ∨, →, ↔) + paréntesis |
| Gramática / fbf | Definición inductiva de **fórmula bien formada** (qué cadenas son fórmulas) |
| Formalización | “Traducción” lenguaje natural → fórmulas (cuidar alcance y ambigüedad) |
| Semántica intro | Tablas de verdad **bivalentes** (V/F) como comportamiento de las conectivas |

Ejemplo mínimo de formalización:

- “Si llueve, entonces la calle está mojada” → \(p \to q\)
- “No es cierto que llueva y haga frío” → \(\neg(p \land q)\) (≠ \(\neg p \land q\))

### 3. Para ejercitar (puente a prácticos)

- Reconocer constantes vs contenido.
- Decidir si una cadena es fbf.
- Formalizar oraciones cortas y chequear paréntesis/alcance.
- Completar tablas de verdad de fórmulas simples (¬, ∧, ∨, →).

Videos del campus: repasar cap. 1 + §§2.1–2.3 antes del práctico.
