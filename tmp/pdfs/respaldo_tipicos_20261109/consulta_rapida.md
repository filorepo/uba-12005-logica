# Consulta rápida de procedimientos

## Formalización: cómo pasar del enunciado a la fórmula

| Si el enunciado dice… | Escribí primero… | Revisá después… |
| --- | --- | --- |
| Todo A es B | ∀x(Ax → Bx) | Universal restringido con → |
| Algún A es B | ∃x(Ax ∧ Bx) | Existencial con ∧ y mismo testigo |
| Ningún A es B | ¬∃x(Ax ∧ Bx) | No prohíbe que existan A o B por separado |
| No todo A es B | ∃x(Ax ∧ ¬Bx) | Afirma una excepción; no dice “ninguno” |
| Sólo los A son B | ∀x(Bx → Ax) | B obliga a A, no al revés |
| Cada A se relaciona con algún B | ∀x(Ax → ∃y(By ∧ Rxy)) | El testigo y puede variar con x |
| Un B se relaciona con todos los A | ∃y(By ∧ ∀x(Ax → Ryx)) | y queda fijo; el orden de R depende del diccionario |

1. **Decidí de qué personas o cosas habla la oración.** Ése será el dominio. Si aparece el nombre de una ciudad, el dominio tiene que incluir ciudades.
2. **Definí las letras antes de combinarlas.** Si Rxy significa “x admira a y”, dejá claro quién admira y quién es admirado. La cantidad de lugares se llama aridad.
3. **Identificá la afirmación principal.** Preguntá si se habla de todos, se afirma que existe alguien, se niega una afirmación o se plantea una condición. Esa respuesta orienta el primer cuantificador o conectiva.
4. **Completá lo que se afirma de cada individuo y volvé a leer la fórmula en castellano.** Los pronombres “él”, “lo” o “su” pueden referirse a un individuo ya mencionado. Conservá esa referencia: cambiar de variable puede cambiar de quién hablás.

## Deducción: las cuatro reglas y sus condiciones de aplicación

| Situación | Regla y paso | Condición que debe cumplirse |
| --- | --- | --- |
| Tenés ∀xA(x) | E∀: obtener A(c) | Sustituir todas las x libres de la matriz |
| Tenés A(c) | I∃: obtener ∃xA(x) | La instancia debe ser exactamente A(c) |
| Querés ∀xA(x) | Obtener A(c) con c arbitraria; I∀ | c no debe aparecer en premisas ni supuestos abiertos de los que dependa el resultado |
| Tenés ∃xA(x) | Suponer A(c) con c nueva; obtener C; cerrar A(c)→C; E∃ | c no debe escapar a C ni figurar en las hipótesis externas relevantes |

**Si la meta es A→B:** suponé A, obtené B y cerrá I→. **Si es ¬A:** suponé A, obtené contradicción y cerrá I¬. **Si tenés A∨B:** buscá A→C y B→C; recién entonces E∨ da C. **Si llegás a ⊥:** EFSQ permite cualquier fórmula, cuando el sistema lo autoriza. **Si tenés ¬¬A:** DN da A en clásica.

**Cómo leer una demostración:** “Abiertos: 3,5” significa que siguen vigentes los supuestos de las líneas 3 y 5. Cerrá primero 5, después 3. Una línea interior de un bloque ya cerrado no es accesible. Compará las premisas y la meta de la tabla con las tuyas antes de copiar una estrategia.

## Modelos: cómo determinar y justificar el valor de verdad

| Quiero decidir… | Operación sobre el dominio o matriz |
| --- | --- |
| ∀xA verdadero | Probar A para cada objeto |
| ∀xA falso | Encontrar un objeto que falle |
| ∃xA verdadero | Encontrar un objeto que sirva |
| ∃xA falso | Descartar todos los objetos |
| ∀x∃yRxy | Cada fila tiene al menos una flecha |
| ∃x∀yRxy | Hay una fila completa |
| ∀y∃xRxy | Cada columna recibe al menos una flecha |
| ∃y∀xRxy | Hay una columna completa |
| A→B falso | A verdadero y B falso |
| Γ ⊭ C | Todas las premisas verdaderas y C falsa en el mismo modelo |

Modelos sencillos para empezar: relación vacía para negar existencias; relación completa para satisfacer todos los pares; diagonal {(1,1),(2,2)} para “cada uno tiene alguien” sin un testigo común

$$
\begin{aligned}
I(P) &= \lbrace 1\rbrace  \\
I(Q) &= \lbrace 2\rbrace 
\end{aligned}
$$

para dos existencias sin intersección. Son puntos de partida: comprobá todas las condiciones antes de usarlos.

## Cuándo la comparación con un ejemplo falla

No transfieras una solución si cambió una negación, el orden de argumentos, el alcance de un cuantificador o la exigencia de que un objeto sea el mismo. ∀xPx→∃xPx usa dominio no vacío. De ∃xPx no sale ∀xPx. De dos existenciales no sale que compartan testigo. Un modelo donde una fórmula es verdadera no la vuelve lógicamente válida.

