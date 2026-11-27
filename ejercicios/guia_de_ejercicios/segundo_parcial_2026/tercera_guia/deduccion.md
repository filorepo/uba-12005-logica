# Deducción natural: 24 pruebas completas

**Cómo consultar:** DN01–DN09: instanciar y generalizar; DN10–DN12: trabajar con supuestos; DN13–DN20: eliminar existenciales; DN21–DN24: negaciones y casos. Cada tabla muestra reglas, referencias y supuestos todavía abiertos. Elegí el molde por la forma, no por las letras.

## DN01. Repaso fácil: reunir dos universales

**Consigna:** ∀xAx∧∀xBx ⊢ ∀x(Ax∧Bx)

**Plan y reglas necesarias:** Extraé los dos universales por E∧; instancialos con la misma c arbitraria mediante E∀; reuní sus resultados con I∧ y generalizá con I∀. No hace falta suponer nada.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xAx∧∀xBx | Premisa | — |
| 2 | ∀xAx | E∧ 1 | — |
| 3 | ∀xBx | E∧ 1 | — |
| 4 | Ac | E∀ 2 | — |
| 5 | Bc | E∀ 3 | — |
| 6 | Ac∧Bc | I∧ 4,5 | — |
| 7 | ∀x(Ax∧Bx) | I∀ 6 | — |

**Control de cierre:** c no aparece en la premisa ni hay supuestos abiertos. Usar Ac y Bd no daría la instancia de Ax∧Bx: hay que hablar del mismo individuo.

## DN02. Separar una conjunción universal

**Consigna:** ∀x(Px∧Qx) ⊢ ∀xPx∧∀xQx

**Plan y reglas necesarias:** Instanciá el universal con c por E∀. Sacá cada conjunción con E∧, generalizá cada propiedad con I∀ y uní los universales mediante I∧.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px∧Qx) | Premisa | — |
| 2 | Pc∧Qc | E∀ 1 | — |
| 3 | Pc | E∧ 2 | — |
| 4 | Qc | E∧ 2 | — |
| 5 | ∀xPx | I∀ 3 | — |
| 6 | ∀xQx | I∀ 4 | — |
| 7 | ∀xPx∧∀xQx | I∧ 5,6 | — |

**Control de cierre:** La regla final es I∧ porque el signo principal de la meta es ∧. La constante c es arbitraria en ambas generalizaciones.

## DN03. Universal y dato de un individuo

**Consigna:** ∀x(Px→Qx), Pa ⊢ Qa

**Plan y reglas necesarias:** El dato particular usa a; instanciá el universal con esa misma a mediante E∀. Después E→ combina el antecedente Pa con Pa→Qa.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa | — |
| 2 | Pa | Premisa | — |
| 3 | Pa→Qa | E∀ 1 | — |
| 4 | Qa | E→ 2,3 | — |

**Control de cierre:** No necesitás un nombre nuevo para E∀. Aquí a ya está dado; no podrías generalizar Qa a ∀xQx desde estas premisas.

## DN04. Construir una existencia desde un nombre

**Consigna:** Pa, Qa ⊢ ∃x(Px∧Qx)

**Plan y reglas necesarias:** Reuní las dos propiedades del mismo a con I∧. La instancia Pa∧Qa habilita I∃: existe alguien con ambas.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | Pa | Premisa | — |
| 2 | Qa | Premisa | — |
| 3 | Pa∧Qa | I∧ 1,2 | — |
| 4 | ∃x(Px∧Qx) | I∃ 3 | — |

**Control de cierre:** I∃ permite usar una constante dada. No necesita cerrar supuestos cuando la instancia proviene de premisas permanentes.

## DN05. Relación con un lugar fijo

**Consigna:** ∀xRxa ⊢ Rba

**Plan y reglas necesarias:** E∀ reemplaza la variable x por b. La constante a que ya estaba en la matriz queda fija en el segundo lugar.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xRxa | Premisa | — |
| 2 | Rba | E∀ 1 | — |

**Control de cierre:** Rab sería otra fórmula: cambia el orden de argumentos. La sustitución no reemplaza todas las letras minúsculas.

## DN06. Dos universales, dos instanciaciones

**Consigna:** ∀x∀yRxy ⊢ Rab

**Plan y reglas necesarias:** Quitá primero ∀x usando a; queda ∀yRay. Después quitá ∀y usando b. Cada línea elimina un cuantificador.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x∀yRxy | Premisa | — |
| 2 | ∀yRay | E∀ 1 | — |
| 3 | Rab | E∀ 2 | — |

**Control de cierre:** No uses c arbitraria si la meta exige nombres concretos a y b. E∀ permite precisamente esas instancias.

## DN07. Renombrar una variable ligada mediante reglas

**Consigna:** ∀xPx ⊢ ∀yPy

**Plan y reglas necesarias:** Instanciá con c arbitraria por E∀ y volvé a generalizar usando la variable y por I∀.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xPx | Premisa | — |
| 2 | Pc | E∀ 1 | — |
| 3 | ∀yPy | I∀ 2 | — |

**Control de cierre:** La letra de una variable ligada no fija un individuo. c no aparece en premisas ni en la conclusión.

## DN08. Proyectar una propiedad universal

**Consigna:** ∀x(Px∧Qx) ⊢ ∀xPx

**Plan y reglas necesarias:** Obtené Pc∧Qc por E∀, extraé Pc por E∧ y generalizá con I∀ porque c no tiene propiedades particulares asumidas.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px∧Qx) | Premisa | — |
| 2 | Pc∧Qc | E∀ 1 | — |
| 3 | Pc | E∧ 2 | — |
| 4 | ∀xPx | I∀ 3 | — |

**Control de cierre:** No elimines ∧ directamente sobre ∀x(Px∧Qx): la conectiva principal de la premisa es ∀; primero hay que instanciar.

## DN09. Aplicar una regla a todos

**Consigna:** ∀x(Px→Qx), ∀xPx ⊢ ∀xQx

**Plan y reglas necesarias:** Usá c arbitraria en ambos universales; E→ obtiene Qc y después I∀ permite generalizar.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa | — |
| 2 | ∀xPx | Premisa | — |
| 3 | Pc→Qc | E∀ 1 | — |
| 4 | Pc | E∀ 2 | — |
| 5 | Qc | E→ 3,4 | — |
| 6 | ∀xQx | I∀ 5 | — |

**Control de cierre:** Pc proviene de un universal, no de un supuesto particular abierto. Por eso c conserva arbitrariedad.

## DN10. Meta condicional: abrir y cerrar

**Consigna:** ∀x(Px→Qx) ⊢ Pa→Qa

**Plan y reglas necesarias:** Para construir Pa→Qa, abrí Pa como supuesto; instanciá la premisa con a, obtené Qa por E→ y descargá Pa con I→.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa | — |
| 2 | Pa | Supuesto | 2 |
| 3 | Pa→Qa | E∀ 1 | 2 |
| 4 | Qa | E→ 2,3 | 2 |
| 5 | Pa→Qa | I→ 2-4 | — |

**Control de cierre:** Esta meta también sale por E∀ directamente; la versión larga muestra la apertura y descarga que se necesita en casos anidados. No confundir la línea 2 con una premisa permanente.

## DN11. Moby Dick: dos supuestos anidados

**Consigna:** ∀x(Bx→Mx) ⊢ Bd→(∀x(Mx→Vx)→Vd)

**Plan y reglas necesarias:** Abrí Bd y luego ∀x(Mx→Vx), en el orden de los antecedentes de la meta. E∀ da Bd→Md y Md→Vd; dos E→ dan Vd. Cerrá primero el supuesto interior, luego el exterior.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Bx→Mx) | Premisa | — |
| 2 | Bd | Supuesto | 2 |
| 3 | ∀x(Mx→Vx) | Supuesto | 2,3 |
| 4 | Bd→Md | E∀ 1 | 2,3 |
| 5 | Md | E→ 2,4 | 2,3 |
| 6 | Md→Vd | E∀ 3 | 2,3 |
| 7 | Vd | E→ 5,6 | 2,3 |
| 8 | ∀x(Mx→Vx)→Vd | I→ 3-7 | 2 |
| 9 | Bd→(∀x(Mx→Vx)→Vd) | I→ 2-8 | — |

**Control de cierre:** La línea 8 sigue dependiendo de Bd. Recién la 9 queda sin supuestos. Los universales dentro de una conclusión no se copian como premisas del ejercicio.

## DN12. Encadenar reglas y generalizar al final

**Consigna:** ∀x(Px→Qx), ∀x(Qx→Rx) ⊢ ∀x(Px→Rx)

**Plan y reglas necesarias:** Elegí c fresca; suponé Pc para obtener Rc mediante los dos condicionales instanciados. Cerrá Pc→Rc con I→ antes de I∀.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa | — |
| 2 | ∀x(Qx→Rx) | Premisa | — |
| 3 | Pc | Supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Qc→Rc | E∀ 2 | 3 |
| 6 | Qc | E→ 3,4 | 3 |
| 7 | Rc | E→ 5,6 | 3 |
| 8 | Pc→Rc | I→ 3-7 | — |
| 9 | ∀x(Px→Rx) | I∀ 8 | — |

**Control de cierre:** I∀ se aplica a Pc→Rc, no a Rc mientras Pc esté supuesto. El cierre hace desaparecer la dependencia particular de c.

## DN13. Repaso difícil: trasladar una existencia

**Consigna:** ∀x(Ax→Bx), ∃xAx ⊢ ∃xBx

**Plan y reglas necesarias:** Abrí Ac con c fresca como testigo auxiliar de la existencia. E∀ y E→ producen Bc. I∃ permite formular la meta sin c. Cerrá el supuesto por I→ y terminá E∃.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Ax→Bx) | Premisa | — |
| 2 | ∃xAx | Premisa | — |
| 3 | Ac | Supuesto | 3 |
| 4 | Ac→Bc | E∀ 1 | 3 |
| 5 | Bc | E→ 3,4 | 3 |
| 6 | ∃xBx | I∃ 5 | 3 |
| 7 | Ac→∃xBx | I→ 3-6 | — |
| 8 | ∃xBx | E∃ 2,7 | — |

**Control de cierre:** La existencia en 6 depende de Ac; la de 8 no. La c auxiliar no aparece en las premisas originales ni en ∃xBx. Este es el molde central para el difícil.

## DN14. Animales: conservar una propiedad

**Consigna:** ∃x(Ax∧Ex), ∀x(Ex→¬Sx) ⊢ ∃x(Ax∧¬Sx)

**Plan y reglas necesarias:** Suponé Ac∧Ec con c fresca. Conservá Ac, usá Ec con la regla instanciada para obtener ¬Sc y reconstruí Ac∧¬Sc. I∃, I→ y E∃ cierran la prueba.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Ax∧Ex) | Premisa | — |
| 2 | ∀x(Ex→¬Sx) | Premisa | — |
| 3 | Ac∧Ec | Supuesto | 3 |
| 4 | Ac | E∧ 3 | 3 |
| 5 | Ec | E∧ 3 | 3 |
| 6 | Ec→¬Sc | E∀ 2 | 3 |
| 7 | ¬Sc | E→ 5,6 | 3 |
| 8 | Ac∧¬Sc | I∧ 4,7 | 3 |
| 9 | ∃x(Ax∧¬Sx) | I∃ 8 | 3 |
| 10 | (Ac∧Ec)→∃x(Ax∧¬Sx) | I→ 3-9 | — |
| 11 | ∃x(Ax∧¬Sx) | E∃ 1,10 | — |

**Control de cierre:** No pierdas “animal”: ∃x¬Sx sería una conclusión más débil que la pedida. La negación sale por E→, sin necesitar una prueba por absurdo.

## DN15. Existencia de una conjunción a una propiedad

**Consigna:** ∃x(Px∧Qx) ⊢ ∃xPx

**Plan y reglas necesarias:** Abrí Pc∧Qc con c nueva; E∧ extrae Pc, I∃ obtiene ∃xPx y el cierre I→ seguido de E∃ elimina la dependencia del auxiliar.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∧Qx) | Premisa | — |
| 2 | Pc∧Qc | Supuesto | 2 |
| 3 | Pc | E∧ 2 | 2 |
| 4 | ∃xPx | I∃ 3 | 2 |
| 5 | (Pc∧Qc)→∃xPx | I→ 2-4 | — |
| 6 | ∃xPx | E∃ 1,5 | — |

**Control de cierre:** No escribas Pc por E∃ directamente. El existencial sólo habilita el uso del testigo dentro de una subprueba controlada.

## DN16. Existencial con relación y una constante dada

**Consigna:** ∃xRxa, ∀x(Rxa→Px) ⊢ ∃xPx

**Plan y reglas necesarias:** a queda fija como destino. Elegí c nueva para el individuo que se relaciona con a; suponé Rca. Instanciá la regla con c y obtené Pc; luego I∃ y cierre E∃.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xRxa | Premisa | — |
| 2 | ∀x(Rxa→Px) | Premisa | — |
| 3 | Rca | Supuesto | 3 |
| 4 | Rca→Pc | E∀ 2 | 3 |
| 5 | Pc | E→ 3,4 | 3 |
| 6 | ∃xPx | I∃ 5 | 3 |
| 7 | Rca→∃xPx | I→ 3-6 | — |
| 8 | ∃xPx | E∃ 1,7 | — |

**Control de cierre:** c no reemplaza a: sólo reemplaza x. Suponer Raa identificaría sin permiso al testigo con el destino nombrado.

## DN17. Dos pasos entre existencia y meta

**Consigna:** ∃xPx, ∀x(Px→Qx), ∀x(Qx→Rx) ⊢ ∃xRx

**Plan y reglas necesarias:** Dentro del supuesto Pc, recorré P→Q→R con dos E→. Después generalizá existencialmente Rc y cerrá la subprueba.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx | Premisa | — |
| 2 | ∀x(Px→Qx) | Premisa | — |
| 3 | ∀x(Qx→Rx) | Premisa | — |
| 4 | Pc | Supuesto | 4 |
| 5 | Pc→Qc | E∀ 2 | 4 |
| 6 | Qc→Rc | E∀ 3 | 4 |
| 7 | Qc | E→ 4,5 | 4 |
| 8 | Rc | E→ 6,7 | 4 |
| 9 | ∃xRx | I∃ 8 | 4 |
| 10 | Pc→∃xRx | I→ 4-9 | — |
| 11 | ∃xRx | E∃ 1,10 | — |

**Control de cierre:** Las dos reglas se instancian con la misma c: la cadena sigue al mismo testigo. No cierres E∃ antes de obtener una meta sin c.

## DN18. Reordenar propiedades del testigo

**Consigna:** ∃x(Px∧Qx) ⊢ ∃x(Qx∧Px)

**Plan y reglas necesarias:** Suponé Pc∧Qc, separá las propiedades con E∧ y reunilas en el orden nuevo con I∧. Luego I∃ y cierre E∃.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∧Qx) | Premisa | — |
| 2 | Pc∧Qc | Supuesto | 2 |
| 3 | Pc | E∧ 2 | 2 |
| 4 | Qc | E∧ 2 | 2 |
| 5 | Qc∧Pc | I∧ 4,3 | 2 |
| 6 | ∃x(Qx∧Px) | I∃ 5 | 2 |
| 7 | (Pc∧Qc)→∃x(Qx∧Px) | I→ 2-6 | — |
| 8 | ∃x(Qx∧Px) | E∃ 1,7 | — |

**Control de cierre:** La conmutación de ∧ se demuestra con reglas; no hace falta agregar una regla de equivalencia no autorizada.

## DN19. Dos existencias: auxiliares distintos

**Consigna:** ∃xPx, ∃yQy ⊢ ∃x∃y(Px∧Qy)

**Plan y reglas necesarias:** Abrí Pc para la primera existencia y Qd para la segunda, con nombres frescos distintos. I∧ da Pc∧Qd; introducí primero ∃y y luego ∃x. Cerrá E∃ de la segunda y después de la primera.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx | Premisa | — |
| 2 | ∃yQy | Premisa | — |
| 3 | Pc | Supuesto | 3 |
| 4 | Qd | Supuesto | 3,4 |
| 5 | Pc∧Qd | I∧ 3,4 | 3,4 |
| 6 | ∃y(Pc∧Qy) | I∃ 5 | 3,4 |
| 7 | ∃x∃y(Px∧Qy) | I∃ 6 | 3,4 |
| 8 | Qd→∃x∃y(Px∧Qy) | I→ 4-7 | 3 |
| 9 | ∃x∃y(Px∧Qy) | E∃ 2,8 | 3 |
| 10 | Pc→∃x∃y(Px∧Qy) | I→ 3-9 | — |
| 11 | ∃x∃y(Px∧Qy) | E∃ 1,10 | — |

**Control de cierre:** Los nombres auxiliares distintos no afirman que los objetos sean distintos. Impiden tratarlos injustificadamente como el mismo. No se puede reemplazar la meta por ∃x(Px∧Qx).

## DN20. Intercambiar dos existenciales con una relación

**Consigna:** ∃x∃yRxy ⊢ ∃y∃xRxy

**Plan y reglas necesarias:** El primer testigo c deja ∃yRcy. Abrí el segundo con d: Rcd. Introducí ∃x para obtener ∃xRxd, después ∃y. Descargá de adentro hacia afuera.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x∃yRxy | Premisa | — |
| 2 | ∃yRcy | Supuesto | 2 |
| 3 | Rcd | Supuesto | 2,3 |
| 4 | ∃xRxd | I∃ 3 | 2,3 |
| 5 | ∃y∃xRxy | I∃ 4 | 2,3 |
| 6 | Rcd→∃y∃xRxy | I→ 3-5 | 2 |
| 7 | ∃y∃xRxy | E∃ 2,6 | 2 |
| 8 | ∃yRcy→∃y∃xRxy | I→ 2-7 | — |
| 9 | ∃y∃xRxy | E∃ 1,8 | — |

**Control de cierre:** La primera descarga usa d fresca respecto del supuesto exterior; la segunda descarga usa c. En ambos casos la conclusión final no contiene al auxiliar que se elimina.

## DN21. Negación de un universal desde una existencia

**Consigna:** ∃xPx ⊢ ¬∀x¬Px

**Plan y reglas necesarias:** Para obtener una negación, suponé ∀x¬Px. Dentro abrí Pc como testigo auxiliar de ∃xPx; E∀ produce ¬Pc y E¬ da ⊥. Cerrá E∃ para obtener ⊥ sin depender de Pc y finalmente I¬.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx | Premisa | — |
| 2 | ∀x¬Px | Supuesto | 2 |
| 3 | Pc | Supuesto | 2,3 |
| 4 | ¬Pc | E∀ 2 | 2,3 |
| 5 | ⊥ | E¬ 3,4 | 2,3 |
| 6 | Pc→⊥ | I→ 3-5 | 2 |
| 7 | ⊥ | E∃ 1,6 | 2 |
| 8 | ¬∀x¬Px | I¬ 2-7 | — |

**Control de cierre:** No descargues el supuesto exterior mientras el testigo auxiliar todavía esté abierto. E∃ también puede concluir ⊥, porque ⊥ no contiene c.

## DN22. Contraposición dentro de un universal

**Consigna:** ∀x(Px→Qx) ⊢ ∀x(¬Qx→¬Px)

**Plan y reglas necesarias:** Elegí c arbitraria. Suponé ¬Qc y luego Pc; de la regla obtenés Qc y contradicción. Cerrá ¬Pc con I¬, después ¬Qc→¬Pc con I→ y al final I∀.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa | — |
| 2 | ¬Qc | Supuesto | 2 |
| 3 | Pc | Supuesto | 2,3 |
| 4 | Pc→Qc | E∀ 1 | 2,3 |
| 5 | Qc | E→ 3,4 | 2,3 |
| 6 | ⊥ | E¬ 2,5 | 2,3 |
| 7 | ¬Pc | I¬ 3-6 | 2 |
| 8 | ¬Qc→¬Pc | I→ 2-7 | — |
| 9 | ∀x(¬Qx→¬Px) | I∀ 8 | — |

**Control de cierre:** No apliques I∀ mientras ¬Qc siga abierto. La prueba muestra una negación útil; no requiere memorizar la contraposición como regla adicional.

## DN23. Dos casos proposicionales bajo un universal

**Consigna:** ∀x(Px∨Qx), ∀x(Px→Rx), ∀x(Qx→Rx) ⊢ ∀xRx

**Plan y reglas necesarias:** Para c arbitraria, E∀ da una disyunción y los dos condicionales con el mismo consecuente Rc. E∨ concluye Rc y luego I∀ generaliza. Aquí los condicionales ya están disponibles: no hace falta volver a demostrarlos con supuestos.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px∨Qx) | Premisa | — |
| 2 | ∀x(Px→Rx) | Premisa | — |
| 3 | ∀x(Qx→Rx) | Premisa | — |
| 4 | Pc∨Qc | E∀ 1 | — |
| 5 | Pc→Rc | E∀ 2 | — |
| 6 | Qc→Rc | E∀ 3 | — |
| 7 | Rc | E∨ 4,5,6 | — |
| 8 | ∀xRx | I∀ 7 | — |

**Control de cierre:** E∨ no permite elegir a capricho Pc o Qc. Usa ambos caminos al mismo Rc. c no aparece en las premisas originales.

## DN24. Existencial con disyunción: mismo cierre externo

**Consigna:** ∃x(Px∨Qx), ∀x(Px→Rx), ∀x(Qx→Rx) ⊢ ∃xRx

**Plan y reglas necesarias:** Suponé Pc∨Qc con c fresca. E∀ obtiene las dos rutas a Rc y E∨ permite concluirlo. I∃ quita c de la meta; I→ y E∃ cierran la dependencia del testigo.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∨Qx) | Premisa | — |
| 2 | ∀x(Px→Rx) | Premisa | — |
| 3 | ∀x(Qx→Rx) | Premisa | — |
| 4 | Pc∨Qc | Supuesto | 4 |
| 5 | Pc→Rc | E∀ 2 | 4 |
| 6 | Qc→Rc | E∀ 3 | 4 |
| 7 | Rc | E∨ 4,5,6 | 4 |
| 8 | ∃xRx | I∃ 7 | 4 |
| 9 | (Pc∨Qc)→∃xRx | I→ 4-8 | — |
| 10 | ∃xRx | E∃ 1,9 | — |

**Control de cierre:** No supongas sólo Pc: la premisa garantiza P o Q. La eliminación de la disyunción maneja esa alternativa; la de ∃ cierra el testigo. La meta de la línea 8 aún tiene un supuesto abierto.
