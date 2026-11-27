# Simulacro integrador y autocorrección

Este simulacro agrega dependencias entre testigos, razonamiento por casos y construcción de modelos. No reproduce un examen oficial ni predice sus consignas. Reservá aproximadamente 75–90 minutos de práctica, primero sin soluciones. Si usás la consulta de métodos, anotá en qué punto la necesitaste. Las claves comienzan después de todas las consignas.

## C1. Formalización y alcance

**Método:** [M06](metodos.md#m06) y [M07](metodos.md#m07). Elegí quién varía y conservá la referencia de los pronombres.

Dominio: personas. Ex: estudiante; Tx: tutor; Cxy: x consulta a y; Ayx: y ayuda a x.

1. Cada estudiante consulta a algún tutor que lo ayuda.
2. Hay un tutor que ayuda a todos los estudiantes que lo consultan.
3. Ningún estudiante consulta a todos los tutores.
4. Sólo los tutores ayudan a estudiantes.

Indicá cuáles fórmulas afirman por sí mismas que existe un tutor. Explicá qué pasa con 1 y 3 si hay estudiantes pero no tutores.

## C2. Dos testigos y una disyunción

**Método:** [M09](metodos.md#m09) y [M10](metodos.md#m10). Primero obtené R para el testigo de la disyunción; después combinalo con el testigo S.

Demostrá ∃x(Px∨Qx), ∃xSx, ∀x(Px→Rx), ∀x(Qx→Rx) ⊢ ∃x∃y(Rx∧Sy). Escribí regla, referencias y supuestos abiertos. Explicá por qué no se sigue ∃x(Rx∧Sx).

## C3. Construcción de un modelo y refutación

**Método:** [M11](metodos.md#m11), [M12](metodos.md#m12) y [M13](metodos.md#m13). Traducí cada condición en restricciones sobre flechas.

Construí un modelo de {∀x∃yRxy, ∀x¬Rxx, ∃xPx, ∀x(Px→∀y(Rxy→¬Py))}. Intentá primero con dos objetos. Verificá las cuatro premisas por separado. En ese mismo modelo evaluá ∃y∀xRxy. Si es falsa, indicá exactamente qué argumento queda refutado. ¿Tu relación es transitiva?

## C4. Sintaxis y diagnóstico de errores

**Método:** [M02](metodos.md#m02), [M03](metodos.md#m03) y [M08](metodos.md#m08).

a) Analizá ∀x(Px→∃yRxy)∧∃xSxy: signo principal, alcances y variables libres. Calculá [c/y] de toda la fórmula.

b) Alguien afirma: «De ∃xPx supongo Pc y obtengo ∀xPx por I∀; después cierro el testigo, así que el paso se vuelve válido». Identificá el primer error y explicá por qué el cierre posterior no lo arregla.

## Claves: abrir después del intento

### C1. Traducciones y casos límite

1. ∀x(Ex→∃y(Ty∧(Cxy∧Ayx))). El mismo tutor y es consultado y ayuda al estudiante x.
2. ∃y(Ty∧∀x((Ex∧Cxy)→Ayx)). Se fija un tutor; sólo se exige ayuda a los estudiantes que lo consultan.
3. ¬∃x(Ex∧∀y(Ty→Cxy)). Es la negación de que exista un estudiante que consulte a todos los tutores.
4. ∀y∀x((Ex∧Ayx)→Ty). Ser tutor es condición necesaria para ayudar a un estudiante.

La fórmula 2 exige un tutor por sí sola. La 1 lo exige si existen estudiantes; puede ser verdadera sin estudiantes ni tutores. Si hay estudiantes y ningún tutor, 1 es falsa porque cada estudiante carece del testigo exigido. 3 también es falsa: cada estudiante satisface vacuamente «consulta a todos los tutores». La 4 no asegura por sí misma que nadie ayude ni que existan tutores.

### C2. Prueba completa

**Método:** [M09](metodos.md#m09) y [M10](metodos.md#m10). Los dos condicionales de casos salen directamente de las universales; no hacen falta bloques adicionales para construirlos.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px ∨ Qx) | premisa | — |
| 2 | ∃xSx | premisa | — |
| 3 | ∀x(Px → Rx) | premisa | — |
| 4 | ∀x(Qx → Rx) | premisa | — |
| 5 | Pc ∨ Qc | supuesto | 5 |
| 6 | Pc → Rc | E∀ 3 | 5 |
| 7 | Qc → Rc | E∀ 4 | 5 |
| 8 | Rc | E∨ 5,6,7 | 5 |
| 9 | Sd | supuesto | 5,9 |
| 10 | Rc ∧ Sd | I∧ 8,9 | 5,9 |
| 11 | ∃y(Rc ∧ Sy) | I∃ 10 | 5,9 |
| 12 | ∃x∃y(Rx ∧ Sy) | I∃ 11 | 5,9 |
| 13 | Sd → ∃x∃y(Rx ∧ Sy) | I→ 9-12 | 5 |
| 14 | ∃x∃y(Rx ∧ Sy) | E∃ 2,13 | 5 |
| 15 | (Pc ∨ Qc) → ∃x∃y(Rx ∧ Sy) | I→ 5-14 | — |
| 16 | ∃x∃y(Rx ∧ Sy) | E∃ 1,15 | — |

Los nombres c y d desaparecen de la conclusión. Para refutar la existencia de un testigo común, elegí D={1,2}, I(P)={1}, I(Q)=∅, I(R)={1}, I(S)={2}. Las cuatro premisas son V, pero ningún objeto cumple R y S. Por eso ∃x(Rx∧Sx) es F. R es unario en este ejercicio; la R binaria del ejercicio siguiente pertenece a otro diccionario.

### C3. Modelo y comprobación

$$
\begin{aligned}
D&=\{1,2\}\\
I(P)&=\{1\}\\
I(R)&=\{(1,2),(2,1)\}
\end{aligned}
$$

Cada objeto tiene una salida: de 1 a 2 y de 2 a 1. No hay lazos, así que ∀x¬Rxx es V. 1 es testigo de ∃xPx. Para la cuarta premisa, el único P es 1 y su único destino es 2, que no es P; para x=2, el antecedente Px es F. Las cuatro premisas son V.

∃y∀xRxy es F: para y=1 falla x=1; para y=2 falla x=2. Este modelo refuta la consecuencia que tiene **las cuatro fórmulas dadas como premisas** y ∃y∀xRxy como conclusión; también refuta la consecuencia con sólo ∀x∃yRxy como premisa. La relación no es transitiva: 1→2→1 exigiría 1→1.

### C4. Sintaxis y primer paso inválido

El signo principal es ∧. El alcance de ∀x es Px→∃yRxy; el primer ∃y alcanza Rxy; el último ∃x alcanza Sxy. Las x están ligadas en ambas ramas por cuantificadores diferentes. La y de Rxy está ligada, pero la y de Sxy está libre. La fórmula es abierta. [c/y] produce ∀x(Px→∃yRxy)∧∃xSxc: sólo cambia la y libre de la derecha.

En b), el primer paso inválido es I∀ mientras Pc sigue abierto. El nombre c identifica un testigo con P; no se obtuvo P para un individuo arbitrario. Descargar después el supuesto no valida una regla que se aplicó sin sus condiciones. D={1,2}, I(P)={1} confirma la invalidez de la supuesta consecuencia.

## Autocorrección por decisiones

No conviertas esta tabla en una nota oficial. Usala para localizar qué practicar de nuevo. Una respuesta distinta de la clave puede estar bien si preserva el significado o cumple las reglas y las condiciones.

| Parte | Comprobación indispensable | Si falla, volvé a… |
| --- | --- | --- |
| C1 | Diccionario estable, mismo tutor en 1, dirección de «sólo», casos vacíos | M06–M07; rehacer una traducción y un caso límite |
| C2 | Dos testigos sin identificarlos, E∨ con misma conclusión, cierres accesibles | M09–M10; reconstruir la prueba sin copiar |
| C3 | Cuatro premisas V en un único modelo, conclusión F, contraejemplo de transitividad | M11–M13; volver a evaluar cada fórmula |
| C4 | y libre sólo a la derecha; sustitución local; restricción de I∀ | M02–M03 y M08; marcar apariciones antes de operar |

Para comprobar transferencia, cambiá el orden de una relación, una negación o el alcance de un cuantificador y resolvé de nuevo. Identificar la clave después de leerla no es lo mismo que producir una solución. Conservá el registro de qué partes resolviste sin ayuda y cuáles requieren otro intento.
