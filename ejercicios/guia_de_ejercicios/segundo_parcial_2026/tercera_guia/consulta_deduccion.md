# Cheatsheet DN: reglas, supuestos y estrategia

## DN-A. Elegir el próximo paso

**Escribí primero premisas y meta.** Leé hacia adelante para extraer datos de las premisas, y hacia atrás para reconocer cómo se obtiene la meta. Las reglas de eliminación aprovechan lo que tenés; las de introducción construyen lo que buscás.

| Si la meta es… | Plan de trabajo |
| --- | --- |
| A∧B | Obtené A y B por separado; cerrá con I∧ |
| A→B | Abrí supuesto A, obtené B, descargá ese supuesto con I→ |
| A→(B→C) | Abrí A y después B; obtené C; cerrá primero B→C y luego A→(B→C) |
| ∀xA | Elegí c arbitraria y fresca; obtené A[c/x] sin depender de datos particulares sobre c; terminá con I∀ |
| ∃xA | Buscá una instancia A[t/x]; terminá con I∃. Si la instancia viene de un ∃ premisa, aún falta cerrar E∃ |
| ¬A | Abrí A; obtené ⊥; descargá con I¬ |
| A sin estructura útil | Buscá una premisa que permita obtenerla. En lógica clásica podés suponer ¬A, llegar a ⊥, obtener ¬¬A y aplicar DN |

| Si entre los datos tenés… | Qué permite |
| --- | --- |
| A∧B | Extraer A o B por E∧ |
| A→B y A | Obtener B por E→ |
| ∀xA | Instanciar A con el individuo útil mediante E∀ |
| ∃xA | Abrir A[c/x] como supuesto auxiliar con c fresca; obtener una conclusión que ya no nombre c; descargar y usar E∃ |
| A∨B | Dos casos: desde A llegar a C y desde B llegar a C; concluir C por E∨ |
| A y ¬A | Obtener ⊥ por E¬ |

**Si te trabás:** subrayá el signo principal de cada dato; instanciá universales con la misma constante que aparece en el dato con el que deben combinarse; desarmá conjunciones. Volvé a mirar la meta. No abras supuestos sin saber qué regla los va a descargar. Nunca obtengas A desde A→B y B: eso sería afirmar el consecuente.

## DN-B. Reglas proposicionales disponibles

| Regla | Datos requeridos | Resultado y condición |
| --- | --- | --- |
| E∧ | A∧B | A, o B |
| I∧ | A; B | A∧B |
| E→ | A→B; A | B |
| I→ | Subprueba iniciada con supuesto A y terminada en B | A→B; descarga el supuesto A |
| I∨ | A | A∨B, o B∨A |
| E∨ | A∨B; A→C; B→C | C; las dos ramas deben concluir lo mismo |
| E¬ | A; ¬A | ⊥ |
| I¬ | Subprueba desde supuesto A hasta ⊥ | ¬A; descarga A |
| EFSQ | ⊥ | Cualquier fórmula C |
| DN | ¬¬A | A; regla clásica de doble negación |
| Rep | A disponible | Repetir A dentro de una subprueba accesible |

**Bicondicional:** cuando se permite como abreviatura, A↔B desarrolla (A→B)∧(B→A). No rotules una transformación compleja como “obvio”: usá las reglas de la consigna o explicitá la abreviatura. Las pruebas del banco evitan necesitar reglas primitivas adicionales de ↔.

**Disponibilidad:** podés usar premisas y líneas del nivel actual o de supuestos que siguen abiertos. Después de cerrar una subprueba no podés citar sus líneas internas sueltas. Sí podés usar la fórmula obtenida al descargarla. En las tablas, “Abiertos” enumera los números de los supuestos aún activos; “—” significa ninguno. No enumera las premisas permanentes.

## DN-C. Las cuatro reglas de cuantificadores

A[c/x] significa: sustituir por c las apariciones libres de x en A. Por ejemplo, de ∀x(Px→Rxa) se obtiene Pc→Rca; la constante a queda igual. De ∀x∀yRxy, E∀ primero da ∀yRcy y otra E∀ da Rcd. No saques los dos cuantificadores en una sola aplicación si se pide una regla por línea.

| Regla | Entrada | Salida | Restricción decisiva |
| --- | --- | --- | --- |
| E∀ | ∀xA | A[t/x] | Sustitución correcta; t libre para x, sin captura |
| I∃ | A[t/x] | ∃xA | La instancia debe coincidir exactamente; no exige un nombre nuevo |
| I∀ | A[c/x] | ∀xA | c representa un individuo arbitrario; no aparece en premisas, supuestos abiertos ni conclusión universal en el esquema usado aquí |
| E∃ | ∃xA; A[c/x]→C | C | c auxiliar fresca: no aparece en premisas externas, otros supuestos abiertos, ∃xA ni C |

**Procedimiento seguro para I∀:** reservá una letra nueva c. No supongas Pc como dato particular para luego generalizarlo. Si necesitás probar ∀x(Px→Qx), suponé Pc, obtené Qc, cerrá Pc→Qc y **recién entonces** generalizá. Mientras Pc esté abierto, c no es arbitraria respecto de los supuestos.

**Procedimiento seguro para E∃:** reservá c distinta de las constantes dadas y de otros testigos auxiliares. Suponé A[c/x]; dentro obtené la meta C sin c; cerrá A[c/x]→C con I→; aplicá E∃ a la premisa existencial y al condicional. Un nombre nuevo no significa un objeto distinto: sirve para no atribuir al testigo propiedades injustificadas.

**Atención al formato de la cátedra:** aquí E∃ se escribe con la línea intermedia I→, como en la prueba manuscrita. Algunas presentaciones de cajas omiten ese condicional y citan directamente la subprueba. No mezcles ambos formatos: en este cuadernillo, la última E∃ cita dos líneas, la existencial y el condicional ya cerrado.

## DN-D. Molde central de E∃, explicado

Meta: de ∀x(Px→Qx) y ∃xPx, obtener ∃xQx. La premisa existencial garantiza un P, pero no dice que un individuo ya nombrado lo sea. Por eso abrimos un supuesto auxiliar Pc. El universal vale para ese mismo c; obtenemos Qc, después una existencia sin c, y recién entonces podemos cerrar.

| Línea | Fórmula | Regla | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | Premisa | — |
| 2 | ∃xPx | Premisa | — |
| 3 | Pc | Supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 3,4 | 3 |
| 6 | ∃xQx | I∃ 5 | 3 |
| 7 | Pc→∃xQx | I→ 3-6 | — |
| 8 | ∃xQx | E∃ 2,7 | — |

**Por qué se repite la meta:** en la línea 6 depende del supuesto 3; en la línea 8 ya no. Frenar en 6 deja la prueba incompleta. La conclusión de E∃ no puede ser Qc, porque el nombre auxiliar escaparía. Si la meta tiene otro nombre a dado por el ejercicio, C puede mencionarlo; el que no debe aparecer es el auxiliar c.

## DN-E. Fallos que conviene detectar antes de entregar

| Paso sospechoso | Reparación |
| --- | --- |
| ∃xPx, luego Pa como una premisa nueva | Abrí Pc como supuesto auxiliar fresco y cerrá E∃ |
| Pa, luego ∀xPx | No se puede generalizar una propiedad particular; necesitás arbitrariedad |
| ∃xPx y ∃xQx, luego Pc∧Qc | Las existencias pueden tener testigos distintos; usá c y d en subpruebas separadas |
| ∀x(Px→Qx), luego Qc sin Pc | E∀ sólo da Pc→Qc; falta obtener el antecedente |
| Cerrar A→B y luego volver a citar A del supuesto | Usá el condicional descargado; A ya no está disponible fuera |
| De Rcc pasar a ∀x∀yRxy | Generaliza ilegítimamente dos lugares independientes; Rcc sólo respalda la instancia de ∃xRxx, no relaciones entre todos |
| Cambiar letras sólo en parte de una matriz | Sustituí uniformemente las apariciones libres de la variable elegida |

**Control final:** última fórmula igual a la meta; referencias anteriores y accesibles; un renglón por regla; todos los auxiliares descargados; c no escapó de E∃; I∀ no depende de un supuesto sobre c. La tabla de valores de un modelo no reemplaza una prueba por DN.
