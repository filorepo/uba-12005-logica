# Deducción natural: usar las cuatro reglas de cuantificadores

## Elegir la regla y cuidar la constante

E∀ permite pasar de un universal a una instancia; I∃ pasa de una instancia a una existencia. Las restricciones aparecen al generalizar con I∀ y al eliminar un existencial con E∃. Las premisas permanecen disponibles durante toda la prueba. La columna “Abiertos” enumera sólo los supuestos auxiliares todavía activos.


### DN01 · Reunir dos universales

**Enunciado:** Pruebe el razonamiento mediante deducción natural.

$$
\forall x\,Ax\land \forall x\,Bx \vdash  \forall x\,(Ax\land Bx)
$$

**Cómo decidir los pasos:** La meta es universal. Tomá una constante a que no aparezca en las premisas y obtené Aa∧Ba sin abrir ningún supuesto sobre a. La premisa es una conjunción: primero separá sus dos universales, luego instanciá ambos con la misma constante.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xAx∧∀xBx | premisa | — |
| 2 | ∀xAx | E∧ 1 | — |
| 3 | ∀xBx | E∧ 1 | — |
| 4 | Aa | E∀ 2 | — |
| 5 | Ba | E∀ 3 | — |
| 6 | Aa∧Ba | I∧ 4,5 | — |
| 7 | ∀x(Ax∧Bx) | I∀ 6 | — |

1. Las líneas 2 y 3 separan información ya afirmada: no son supuestos nuevos.
2. En 4 y 5 elegís el mismo a; por eso podés reunir Aa y Ba en 6. Usar Aa y Bb no daría la conjunción sobre un mismo objeto.
3. I∀ es lícita en 7 porque a no aparece en la premisa ni en supuestos auxiliares abiertos. Aa∧Ba se obtuvo de leyes generales, sin atribuirle a a una propiedad especial.


### DN02 · Eliminar una existencia mediante un condicional

**Enunciado:** Pruebe el razonamiento mediante deducción natural.

$$
\forall x\,(Ax\to Bx), \exists x\,Ax \vdash  \exists x\,Bx
$$

**Qué se sabe:** hay algún A, pero no se conoce su identidad. La universal dice qué ocurre con cualquier A. Trabajá temporalmente con Aa y obtené una conclusión que ya no nombre a ese individuo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Ax→Bx) | premisa | — |
| 2 | ∃xAx | premisa | — |
| 3 | Aa→Ba | E∀ 1 | — |
| 4 | Aa | supuesto | 4 |
| 5 | Ba | E→ 3,4 | 4 |
| 6 | ∃xBx | I∃ 5 | 4 |
| 7 | Aa→∃xBx | I→ 4-6 | — |
| 8 | ∃xBx | E∃ 2,7 | — |

**Por qué funciona cada etapa**

1. **Línea 3:** E∀ permite sustituir x por a en Ax→Bx. Así se obtiene Aa→Ba. No se afirmó Aa: la línea sigue siendo un condicional.
2. **Línea 4:** Aa se abre como supuesto auxiliar. No se obtiene de ∃xAx por instanciación directa. Es el comienzo del razonamiento “si este individuo cualquiera fuera A…”.
3. **Líneas 5–6:** combiná el supuesto Aa con el condicional para obtener Ba; luego I∃ permite concluir ∃xBx. Esta línea todavía depende del supuesto 4.
4. **Línea 7:** I→ descarga el supuesto 4. La línea 6 deja de estar disponible por sí sola fuera del subargumento; lo que conservás es Aa→∃xBx.
5. **Línea 8:** E∃ combina la existencia de algún A, línea 2, con el hecho de que desde un A arbitrario se llega a ∃xBx, línea 7. Ahora la conclusión ya no depende del supuesto 4.

**La regla E∃ usada en esta prueba**

$$
\frac{\exists x\,\varphi(x)\qquad \varphi(a)\to\psi}{\psi}
$$

La constante auxiliar a no debe aparecer en las premisas ni en otros supuestos que permanezcan abiertos; tampoco debe estar ya en la matriz φ(x) ni aparecer en la conclusión ψ. En este ejercicio φ(x) es Ax y ψ es ∃xBx: se cumplen las condiciones.

**¿Por qué se puede usar a en la línea 3 antes de abrir el supuesto?** La restricción no prohíbe que a aparezca en una línea derivada por E∀. Aa→Ba proviene de una ley universal y no aporta información particular sobre quién es a. La constante sigue siendo arbitraria respecto de las premisas. Por eso la prueba de ocho líneas es correcta; también sería válido abrir Aa antes de obtener Aa→Ba.

**¿Por qué no terminar en la línea 6?** Porque allí sigue abierto Aa. Esa línea demuestra qué se sigue de ese supuesto, no todavía qué se sigue sólo de las premisas. Las líneas 7 y 8 realizan los dos pasos que faltan en el formato de esta cátedra.

**¿Por qué no concluir Ba con E∃?** Ba todavía contiene a y violaría la condición de independencia. Por ejemplo, en el siguiente modelo las premisas son verdaderas pero Ba es falsa.

$$
\begin{aligned}D &= \lbrace 1, 2\rbrace\\[3pt]
I(a) &= 2\\[3pt]
I(A) &= \lbrace 1\rbrace\\[3pt]
I(B) &= \lbrace 1\rbrace\end{aligned}
$$

 El existencial asegura algún B; no asegura que un individuo nombrado de antemano sea B.

**¿Por qué no aplicar I∀ a Ba en la línea 5?** Porque el supuesto Aa sigue abierto y contiene a. Ese objeto fue considerado como A, no como un individuo cualquiera sin condiciones. La conclusión ∀xBx no está justificada: en el mismo modelo, el objeto 2 no es B.

**Diferencia con la presentación en una sola caja:** algunos sistemas escriben E∃ citando directamente la existencia y el subargumento 4–6. Aquí el cierre se escribe explícitamente en dos pasos: I→ produce la línea 7 y E∃ usa 2 y 7. Son presentaciones distintas del mismo razonamiento; para estos ejercicios se conserva la forma de ocho líneas.

**Control de las cuatro reglas en esta prueba:** E∀ se aplica en 3; I∃ en 6; E∃ en 8. I∀ no hace falta. No es obligatorio usar las cuatro reglas en toda demostración.
