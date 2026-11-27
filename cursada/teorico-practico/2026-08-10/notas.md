# Notas — teórico-práctico 2026-08-10

Clase: teórico-práctico · Castro Albano · semántica proposicional  
Apunte desgrabado: TBD  
Lecture: TBD  
Ficha de clase: TBD  

Fuente de esta guía: resumen docente (campus, 10/08/2026).  
Estas notas **no** reemplazan el apunte: ordenan lo visto.

---

## Material

| Recurso | Link |
| --- | --- |
| Gamut (PDF) | [`bibliografia/teorico/gamut_introduccion_a_la_logica.pdf`](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf) |
| Resumen §§2.4–2.5 | [`resumenes/…/gamut_cap02_2_4_2_5.md`](../../../resumenes/gamut_introduccion_a_la_logica/gamut_cap02_2_4_2_5.md) |
| Videos campus | sección correspondiente (campus) |

**Siguiente TP (lun 24/08, no el 17/08 feriado):** enfoque **sintáctico** de la consecuencia (Gamut §§4.1 y 4.3.1–4.3.5) · [apunte](../2026-08-24/teorico-practico_consecuencia_sintactica.md) · [notas](../2026-08-24/notas.md).

---

## Qué vimos (mapa)

### 1. Semántica proposicional (Gamut §§2.4–2.5)

| Idea | Definición operativa |
| --- | --- |
| Tabla de verdad compuesta | Extiende las tablas de las conectivas a fórmulas complejas (columnas por subfórmulas) |
| **Valuación** | Función que asigna V/F a **todas** las fórmulas respetando las cláusulas de ¬, ∧, ∨, →, ↔ |
| Tautología | Verdadera bajo **toda** valuación |
| Contradicción | Falsa bajo **toda** valuación |
| Contingencia | Verdadera en algunas valuaciones y falsa en otras |
| Equivalencia lógica | Dos fórmulas reciben el **mismo** valor bajo toda valuación |

Intuición: la valuación “congela” un mundo proposicional completo; las tablas compuestas enumeran esos mundos cuando hay pocas letras.

### 2. Validez, implicación y consecuencia (puente a §4.2.1)

Hablamos de la conexión entre **validez**, **implicación** y **consecuencia lógica**, y de una caracterización **semántica** de la consecuencia a partir de valuaciones:

> **Consecuencia semántica** (Gamut, def. 3 de §4.2.1, vía valuación):  
> \(\Gamma \models \varphi\) sii no hay valuación que haga verdaderas todas las fórmulas de \(\Gamma\) y falsa a \(\varphi\).

Eso da el lado semántico del concepto de consecuencia (el 24/08 entra el lado **sintáctico** / pruebas: [apunte](../2026-08-24/teorico-practico_consecuencia_sintactica.md)).

### 3. Checklist rápido

- ¿Sé construir la tabla de una fórmula con 2–3 letras?
- ¿Puedo clasificar: tautología / contradicción / contingencia?
- ¿Puedo chequear equivalencia lógica por tablas?
- ¿Puedo decir qué significa \(\Gamma \models \varphi\) sin confundirlo con “suena plausible”?

Videos del campus: §§2.4–2.5 (+ def. semántica de consecuencia en §4.2.1).
