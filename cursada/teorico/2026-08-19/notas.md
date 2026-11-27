# Notas — teórico 2026-08-19

Clase: teórico · Barrio · validez como propiedad de la **forma**  
Apunte: [`teorico_validez_estructural.md`](teorico_validez_estructural.md)  
Crudo: [`teorico_validez_estructural.txt`](teorico_validez_estructural.txt)  
Lecture: TBD  
Ficha de clase: TBD

Suplemento corto: **no** reemplaza el apunte.

---

## De qué se trató

Validez lógica como propiedad de la **estructura** del argumento, no del contenido. Definiciones recursivas (WFF y evaluaciones), condicional material vs. condicional del lenguaje natural, y un puente breve a computabilidad (decidible en proposicional; indecidible en lenguajes más ricos).

---

## Ideas en two-liners

| Idea | Two-liner |
| --- | --- |
| Validez | No hay evaluación que haga verdaderas las premisas y falsa la conclusión. Es de la **forma**, no del caso. |
| Validez ≠ verdad | Un argumento válido puede tener premisas falsas; uno inválido puede tener conclusión verdadera. |
| Procedimiento | Formalizar → abstraer forma → buscar contraejemplo (premisa 1, conclusión 0). Si no hay, es válido. |
| WFF | Conjunto definido recursivamente: átomos + reglas de las conectivas + cláusula de cierre. |
| Evaluación | Función recursiva WFF → {0,1} que respeta las tablas de las conectivas. |
| → material | Falso **sólo** si antecedente 1 y consecuente 0. No es causa ni “si científico”. |
| Recursividad | Infinitos objetos con reglas finitas (naturales, gramática, fórmulas). |
| Decidibilidad | LP: validez decidible. Lenguajes más ricos (p. ej. LPO): puede no haber algoritmo. |

---

## Links

| Recurso | Link |
| --- | --- |
| Apunte | [`teorico_validez_estructural.md`](teorico_validez_estructural.md) |
| Crudo Whisper | [`teorico_validez_estructural.txt`](teorico_validez_estructural.txt) |
| Gamut (PDF + MD) | [PDF](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf) · [MD](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-1) |
| Resumen Gamut cap. 1 | [`gamut_cap01.md`](../../../resumenes/gamut_introduccion_a_la_logica/gamut_cap01.md) |
| Videos cátedra (validez / forma) | [Validez y verdad](https://www.youtube.com/watch?v=jq1J7fPw1ho) · [Validez y forma lógica](https://www.youtube.com/watch?v=QmH5pcUOQlE) |

---

## Notas adicionales

- No confundir circularidad pedagógica (“la pizarra es blanca, luego es blanca”) con tautología formal.
- Tesis Church–Turing y problema de la parada: mención de alcance, no desarrollo técnico.
