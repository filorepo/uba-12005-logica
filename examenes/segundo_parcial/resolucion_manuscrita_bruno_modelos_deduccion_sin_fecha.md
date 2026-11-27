# Segundo parcial: resolución manuscrita de formalización, modelos y deducción

Fecha: No consignada. Comisión: No consignada. Autoría: No consignada. Fuente: dos fotografías de respuestas manuscritas, en el orden proporcionado. Transcripción manual cotejada; se conservan la notación y el diccionario del manuscrito.

## Página 1: respuesta manuscrita 1

Dominio: Personas.

Diccionario:

- a: Aquino.
- m: Maquiavelo.
- g: Giordano Bruno.
- Fx: x es un filósofo italiano.
- Lxy: x leyó a y.

Premisas indicadas con asterisco:

- ∀x(Fx→(Lxa∨Lxm))
- Fg∧¬Lgm

Debajo de la línea horizontal:

∃x(Fx∧Lxa)

## Página 1: respuesta manuscrita 2(b)

[Marca manuscrita en el margen: lectura dudosa: F.]

M=⟨D,I⟩. D={1}. I(a)=1. I(P)={1}. I(R)=∅.

### Primera fórmula manuscrita

∀x(Px→¬Rx)

1. Vₘ(Pa)=1, porque I(a)∈I(P).
2. Vₘ(Ra)=0, porque I(a)∉I(R).
3. Vₘ(¬Ra)=1, por def. ¬, paso 2.
4. Vₘ(Pa→¬Ra)=1, por def. →, pasos 1,3. [El signo de la conectiva está sobrescrito.]
5. Vₘ(∀x(Px→¬Rx))=1, por def. ∀, paso 4.

### Segunda fórmula manuscrita

[Marca curva manuscrita en el margen: lectura dudosa: C.]

∃x(¬Px∧Rx)

1. Vₘ(Pa)=1, porque I(a)∈I(P).
2. Vₘ(¬Pa)=0, por def. ¬, paso 1.
3. Vₘ(Ra)=0, porque I(a)∉I(R).
4. Vₘ(¬Pa∧Ra)=0, por def. ∧, pasos 2,3.
5. Vₘ(∃x(¬Px∧Rx))=0, por def. ∃, paso 4.

## Página 2: respuesta manuscrita 3(b)

∀x(Px→Qx), ∃xPx ⊢ ∃xQx

| Línea | Fórmula | Justificación manuscrita |
| --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa |
| 2 | ∃xPx | Premisa |
| 3 | Pa→Qa | E∀ 1 |
| 4 | Pa | Sup. |
| 5 | Qa | E→ 3,4 |
| 6 | ∃xQx | I∃ 5 |
| 7 | Pa→∃xQx | I→ 4-6 |
| 8 | ∃xQx | E∃ 2,7 |

Una llave manuscrita delimita las líneas 4–6.
