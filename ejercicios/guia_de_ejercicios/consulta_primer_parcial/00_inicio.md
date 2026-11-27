## Consulta rápida · empezar aquí
### portada | Guía resuelta · primer parcial | Guía de Lógica I · consignas de las páginas 3–16

**Cómo resolver, cómo justificar y cómo escribir la respuesta.** Solucionario de consulta para los 29 grupos de ejercicios anteriores a Lógica de Predicados. Incluye los incisos opcionales, las dos direcciones de cada `⊣⊢` y práctica equivalente para las actividades aleatorias de TAUT.

**Uso en el parcial.** Identificá la técnica en el mapa siguiente. Cada ejercicio incluye la consigna original, sus datos y restricciones, el procedimiento, las herramientas y el formato de respuesta. Los enunciados completos acompañan a sus soluciones: no hace falta llevar la guía original. Las referencias «Guía» indican páginas del PDF original; el índice remite a las páginas de **este** documento.

**Convenciones.** `1` = verdadero; `0` = falso. `p,q,r…` son letras proposicionales; `A,B,C` y `ϕ,ψ,χ` representan fórmulas cualesquiera. `Γ` representa un conjunto de premisas. «V»/«F» en un juicio metateórico significa verdadero/falso; «T»/«C»/«K» significa tautología/contingencia/contradicción. Las fórmulas del diccionario conservan su significado dentro de cada inciso; el diccionario se reinicia en el siguiente.

**Fuente y alcance.** Elaboración de estudio, no solucionario oficial. Se cotejaron las consignas y la clave incluida en la guía, pp. 27–60. Cuando la clave adopta una interpretación discutible o contiene una errata, se distingue expresamente de la respuesta corregida. Los ejercicios aleatorios no tienen una clave fija: se incluyen ejemplos propios resueltos, identificados como tales.

### mapa | Reconocer la consigna y elegir el método | Ruta de resolución antes de calcular

| Si te piden… | Hacé esto, en este orden |
|---|---|
| Reconocer un argumento | Separá afirmaciones → buscá qué tesis se defiende y con qué razones → P1…Pn / C. No evalúes primero su verdad. |
| Formalizar castellano | Diccionario → partes completas → alcance de negaciones → conectiva principal → fórmula → retraducción. |
| Fbf y árbol | Gramática estricta → conectiva externa → componentes inmediatos → repetí hasta las letras. Un error sintáctico impide el árbol. |
| Tabla y clasificación | `2ⁿ` filas → subfórmulas desde adentro → columna principal → T, K o C. |
| Validez con tabla | Calculá premisas y C en la misma tabla → marcá filas con todas las premisas 1 → buscá C=0. |
| Valuación dada | Usá los valores fijados → calculá partes internas → aplicá cláusulas → informá el valor final, sin generalizarlo. |
| Prueba semántica | Tomá una valuación **arbitraria** que satisfaga las premisas → forzá valores hasta C=1. Si no puede haberla, decilo. |
| Refutar metateorema | Elegí fórmulas concretas → verificá todas las hipótesis → mostrales una conclusión falsa. |
| Deducción natural | Anotá premisas y meta → elegí regla final por conectiva principal → abrí sólo los supuestos necesarios → justificá cada línea → descargá. |
| Restricción de reglas | Escribí primero cuáles están prohibidas → reemplazá cualquier atajo por reglas permitidas → auditá cada referencia. |

### notacion | Leer ⊨ y ⊢, también con un lado vacío | Diferencias que cambian la tarea

| Escritura | Significado exacto |
|---|---|
| `Γ ⊨ A` | Toda valuación que hace verdaderas **todas** las premisas hace verdadera A. |
| `⊨ A` | Sin premisas: A es verdadera en toda valuación; es tautológica. |
| `A ⊨` | **Convención explícita de la guía, nota 18:** A es una contradicción; ninguna valuación la hace verdadera. |
| `Γ ⊨` | Extensión de la misma convención: Γ no tiene una valuación que haga verdaderas todas sus fórmulas. |
| `Γ ⊭ A` | Existe una valuación con todas las premisas 1 y A=0. Darla completa. |
| `⊭ A` | A no es tautológica. Puede ser contingente **o** contradictoria. |
| `Γ ⊢ A` | Hay una derivación de A desde Γ en el sistema indicado. |
| `⊢ A` | Hay una demostración sin premisas y sin supuestos abiertos: A es un teorema. |
| `A ⊣⊢ B` | Se piden **dos** pruebas: A⊢B y B⊢A. No alcanza una. |

**Vacío no significa una fórmula omitida.** En `⊨ A` no hay que inventar premisas. En `A ⊨` no hay que inventar una conclusión: se prueba insatisfacibilidad. Si ambos lados estuvieran vacíos bajo la convención de secuentes, `∅ ⊨` sería falso: toda valuación satisface vacíamente el conjunto vacío. La guía no plantea este último caso.

**Cuatro distinciones.** `→` es una conectiva dentro de una fórmula; `⊨` relaciona premisas y conclusión en el metalenguaje. `⊥` es absurdo, no el espacio vacío. No poder obtener una prueba no acredita `⊬`. En lógica clásica proposicional correcta y completa, `Γ⊨A` y `Γ⊢A` coinciden; aun así, la consigna puede exigir un **método** y una tabla no reemplaza una deducción.

### respuesta | Qué tiene que quedar escrito en la entrega | Moldes completos de respuesta

| Tipo | Forma de respuesta |
|---|---|
| Formalización | «Diccionario: p: …; q: … . Fórmula: …». Para argumentos, premisas sobre una barra y conclusión debajo. Si hay ambigüedad: «Bajo la lectura…». |
| Fbf | «Es fbf por las cláusulas…» + árbol de todas las subfórmulas. O «No es fbf: en … se viola…». No arreglar la expresión y luego decir que era fbf. |
| Tautología / contradicción | Tabla completa + «La columna principal contiene sólo 1 / sólo 0, por lo tanto…». |
| Contingencia | Tabla + una fila verdadera y una falsa, identificadas por los valores de todas sus letras. |
| Invalidez | «No se cumple Γ⊨C. Contraejemplo: V(p)=…, V(q)=…; V(P1)=…=V(Pn)=1 y V(C)=0». |
| Validez | Tabla sin filas de contraejemplo, o prueba para valuación arbitraria si eso se pidió. Precisar si las premisas son insatisfacibles. |
| Metateorema V | Prueba con fórmulas y valuación arbitrarias. En un «sii», dos direcciones. No bastan p y q elegidas a conveniencia. |
| Metateorema F | Sustitución de las metavariables + verificación de las hipótesis + refutación de la conclusión. |
| Deducción | Línea, fórmula, regla y referencias; barras de alcance; supuestos descargados; última línea idéntica a la meta. |

**Control final de 30 segundos.** ¿Respondí con el método pedido? ¿Conservé negaciones y paréntesis? ¿Definí todas las letras? ¿Mi contraejemplo hace verdaderas **todas** las premisas? ¿Mi prueba usa una línea de un bloque cerrado? ¿Distinguí «alguna valuación» de «toda valuación»? ¿Si decía «únicamente reglas básicas», expandí MT, SD y De Morgan?

### traduccion | Diccionario operativo del castellano | Tabla de consulta transversal

| Expresión | Estructura proposicional |
|---|---|
| no A; no es cierto que A; es falso que A | `¬A` |
| A y B; A pero B; A aunque B; tanto A como B | `A∧B` |
| ni A ni B; ninguna de las dos | `¬A∧¬B`, equivalente a `¬(A∨B)` |
| no ambos A y B | `¬(A∧B)`: admite uno, o ninguno |
| A o B | `A∨B`, inclusiva salvo exclusión explícita |
| o A o B, pero no ambos | `(A∨B)∧¬(A∧B)` |
| si A, B; B si A; A basta para B | `A→B` |
| A sólo si B; sólo si B, A | `A→B`: B es lo **necesario** |
| A es suficiente para B | `A→B` |
| A es necesario para B | `B→A` |
| A si y sólo si B; A es necesario y suficiente para B | `A↔B` |
| A a menos que B; a no ser que B, A | Lectura inclusiva usual: `¬B→A` ≡ `A∨B`. La clave de 1.2.2.4 usa una lectura más fuerte; ver su ficha. |
| A o B… C o D respectivamente | Emparejar: `(A→C)∧(B→D)`, según la oración completa. |

**No son equivalencias automáticas.** «Porque», «por tanto» y «puesto que» pueden señalar funciones argumentales: no se traducen mecánicamente como →. «Cree que», «sabe que», «es necesario que», «causa que» y el condicional contrafáctico no son en general veritativo-funcionales. «Y» entre nombres puede integrar una relación indivisible: «son novios» no dice que cada uno sea novio de alguien distinto.

**Prueba de “sólo si”.** En «Apruebo sólo si estudio», descartá exactamente el caso **apruebo y no estudio**. Es `A→E`; no promete aprobar por estudiar. Que el requisito esté escrito primero no invierte la flecha.
