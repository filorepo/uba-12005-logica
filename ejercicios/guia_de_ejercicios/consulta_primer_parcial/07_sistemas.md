## Sistemas deductivos · guía p. 16
### e146 | 1.4.6 · Equivalencia de sistemas y tonk | Guía p. 16 · herramientas y plan

**Procedimiento.** Identificar las reglas del sistema de partida y la extensión → probar que la extensión recupera lo que falta → probar que el sistema de comparación admite todo lo agregado. No demostrar sólo que comparten un teorema.

| Sistema | Reglas sobre ¬ y ⊥ |
|---|---|
| Minimal | I¬: de [A…⊥], ¬A; E¬: de A y ¬A, ⊥. No EFSQ ni eliminación DN. |
| Intuicionista | Minimal + EFSQ: de ⊥, cualquier A. |
| Clásico | Intuicionista + DN: de ¬¬A, A. |

**Reglas comunes necesarias.** Rep reitera una línea accesible; I→ descarga [A…B] y produce A→B; I∨ pasa de A a A∨B o B∨A; E∨ obtiene C de A∨B, A→C y B→C. Todas las referencias deben estar accesibles. La introducción de doble negación es demostrable incluso en minimal: con A, suponer ¬A, obtener ⊥ y cerrar ¬¬A.

**Axioma y esquema.** Un axioma puede escribirse sin premisas. El esquema A∨¬A permite sustituir **cualquier fórmula** por A; no se restringe a letras. Equivalencia aquí significa que los sistemas derivan las mismas conclusiones desde las mismas premisas.

**Qué debe mostrar a.** Intuicionista + tercero excluido recupera DN; clásica ya prueba todas las instancias de tercero excluido. **Qué debe mostrar b.** Minimal + tonk permite demostrar ⊥ sin premisas. Derivar ⊥ desde una premisa arbitraria, sin descargarla, no basta para mostrar inconsistencia del sistema.

### e146a | 1.4.6 a · Recuperar doble negación | Primera inclusión: intuicionista + A∨¬A

**Plan.** A partir de ¬¬ϕ, usar ϕ∨¬ϕ como axioma. En la rama ϕ, reiterar; en la rama ¬ϕ, obtener ⊥ y usar EFSQ. Unificar por E∨. No usar DN: se está demostrando que es derivable.

```text
1 ϕ∨¬ϕ  axioma
2 ¬¬ϕ  premisa
3 │ ϕ  supuesto
4 │ ϕ  Rep 3
5 ϕ→ϕ  I→ 3-4
6 │ ¬ϕ  supuesto
7 │ ⊥  E¬ 2,6
8 │ ϕ  EFSQ 7
9 ¬ϕ→ϕ  I→ 6-8
10 ϕ  E∨ 1,5,9
```

**Conclusión de esta dirección.** La única regla adicional que necesita el sistema clásico, ¬¬ϕ/ϕ, puede reemplazarse por esta derivación en cualquier contexto. Por ello toda derivación clásica puede reproducirse en la extensión intuicionista. La aparición de EFSQ es legítima en intuicionista, pero este argumento no se traslada sin cambios a minimal.

### e146av | 1.4.6 a · Probar tercero excluido | Segunda inclusión: clásica admite el axioma agregado

**Plan.** Negar ϕ∨¬ϕ. Si se supone ϕ, se obtiene inmediatamente la disyunción y ⊥; eso da ¬ϕ. Desde ¬ϕ se obtiene otra vez la disyunción y ⊥. Cerrar con doble negación y DN.

```text
1 │ ¬(ϕ∨¬ϕ)  supuesto
2 │ │ ϕ  supuesto
3 │ │ ϕ∨¬ϕ  I∨ 2
4 │ │ ⊥  E¬ 1,3
5 │ ¬ϕ  I¬ 2-4
6 │ ϕ∨¬ϕ  I∨ 5
7 │ ⊥  E¬ 1,6
8 ¬¬(ϕ∨¬ϕ)  I¬ 1-7
9 ϕ∨¬ϕ  DN 8
```

**Conclusión conjunta.** Las reglas intuicionistas son reglas clásicas y cada instancia del axioma agregado tiene esta prueba clásica. Junto con la derivación de DN de la dirección anterior, esto acredita ambas inclusiones y la equivalencia. No se hizo una tabla para sustituir ninguna de las pruebas.

### e146b | 1.4.6 b · Por qué tonk trivializa | Minimal + Itonk y Etonk

**Reglas añadidas.** Itonk: de A obtener A tonk B, sin restricción sobre B. Etonk: de A tonk B obtener B. Encadenadas permiten pasar de cualquier A a cualquier B.

**Prueba sin premisas.** Primero demostrar un teorema minimal; usarlo para introducir tonk con ⊥ a la derecha. No usar explosión ni doble negación.

```text
1 │ ϕ  supuesto
2 │ ϕ  Rep 1
3 ϕ→ϕ  I→ 1-2
4 (ϕ→ϕ) tonk ⊥  Itonk 3
5 ⊥  Etonk 4
```

**Resultado.** Se demostró ⊥ sin premisas: el sistema es inconsistente. Más aún, reemplazando ⊥ por cualquier B en 4–5 se demuestra B; es trivial. En particular pueden demostrarse p y ¬p. El problema no es una regla de explosión que la minimal ya tuviera: el paso arbitrario fue introducido por las dos reglas de tonk.

**Control de la fuente.** La clave de p. 59 dice «Rep 2» en su línea 2; eso sería una referencia a la propia línea. Debe decir **Rep 1**.

### e147 | 1.4.7 · “Incompletos”: respecto de qué | Guía p. 16 · respuesta metateórica precisa

**Procedimiento.** Nombrar la semántica respecto de la que se compara → definir completitud → dar una validez de esa semántica no derivable en el sistema → explicar qué regla falta. No inferir no derivabilidad del fracaso de una búsqueda personal.

**Definiciones.** Corrección: si Γ⊢A, entonces Γ⊨A. Completitud: si Γ⊨A, entonces Γ⊢A. Aquí ⊨ se interpreta con las **valuaciones clásicas bivalentes**. No se está diciendo que estos sistemas sean incompletos respecto de sus semánticas propias.

**Respuesta.** Minimal e intuicionista son incompletos respecto de la semántica clásica: hay tautologías clásicas que no demuestran y consecuencias clásicas que no derivan. En intuicionista no se demuestra `¬¬p→p` ni `p∨¬p`; la clásica los demuestra mediante eliminación de doble negación. Minimal tampoco los demuestra y además carece de explosión: no demuestra `⊥→p` ni, en general, `¬p→(p→q)`, que sí son teoremas intuicionistas.

**Comprobación del lado clásico.** En p=1, ¬¬p→p vale 1→1; en p=0, vale 0→0: es T. p∨¬p vale 1 siempre. ⊥→p vale 1 por antecedente falso. En ¬p→(p→q), si ¬p=0 el exterior vale 1; si ¬p=1, p=0 y p→q=1.

**Reglas que hacen la diferencia.** Minimal tiene I¬ y E¬; intuicionista agrega EFSQ; clásica agrega eliminación de DN. La introducción A/¬¬A ya es minimal. No afirmar que intuicionista rechace toda doble negación o que admita contradicciones por carecer de tercero excluido.

### e147b | 1.4.7 · Justificar no derivabilidad | Apoyo metateórico para una respuesta desarrollada

**Por qué una tabla clásica no demuestra no derivabilidad.** Justamente las fórmulas en cuestión son clásicamente válidas. Para mostrar que no se derivan en un sistema más débil, se usa una interpretación que preserve sus reglas pero no la fórmula.

**Ejemplo intuicionista.** Dos estados de información `w₀≤w₁`. p no está afirmada en w₀ y sí en w₁. Lo afirmado se conserva al avanzar; ⊥ no se afirma en ningún estado. A∧B exige ambos ahora; A∨B, alguno ahora; A→B exige que en todo estado posterior donde A esté afirmada, B también lo esté. ¬A se interpreta como A→⊥.

En w₀ no está afirmada p. Tampoco ¬p: en w₁ aparece p y no ⊥. No está afirmada ¬p en w₁ tampoco. Por eso en w₀ sí se cumple ¬¬p (no hay estado posterior que afirme ¬p y deje de afirmar ⊥), pero no p. Así falla ¬¬p→p; también falla p∨¬p. Las reglas intuicionistas preservan esta interpretación, por lo que no pueden probar esas fórmulas como teoremas.

**Ejemplo minimal.** Su semántica permite un estado que afirme ⊥ sin afirmar p. En un único estado así, ⊥→p falla: su antecedente está afirmado y su consecuente no. Las reglas minimales lo preservan; EFSQ no. Por ello ⊥→p no es teorema minimal. Esto es un contramodelo para la semántica apropiada, no una valuación clásica donde ⊥ pudiera valer 1.

**Forma de cierre.** «No son completos respecto de las tablas clásicas; esto no impide su completitud respecto de una semántica intuicionista o minimal adecuada». El modelo aporta una razón de no derivabilidad; «no pude encontrar una prueba» no la aporta.
