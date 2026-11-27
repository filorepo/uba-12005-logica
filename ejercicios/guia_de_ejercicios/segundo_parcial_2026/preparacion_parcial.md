# Práctica para el parcial

## 1. La ruta de trabajo

El objetivo es poder escribir una respuesta completa y justificar sus decisiones: traducir un argumento, evaluar o construir un modelo y obtener una conclusión mediante reglas. Usá esta entrada para repasar el procedimiento y después resolvé los simulacros en papel. Si te trabás, registrá el paso exacto, consultá su explicación y volvé a intentarlo con otra variante.

| Tarea | Una respuesta terminada contiene | Control antes de entregar |
| --- | --- | --- |
| Formalizar | Dominio, un diccionario común, premisas y conclusión separadas | ¿Conservé quién hace qué a quién, las negaciones y el alcance? |
| Evaluar en un modelo dado | Valor 0 o 1 y justificación por las cláusulas de las conectivas y cuantificadores | ¿Mostré un testigo, un contraejemplo o todos los casos, según corresponda? |
| Construir un modelo | Dominio no vacío, interpretación de todos los símbolos usados y verificación conjunta | ¿La primera fórmula es V y la segunda F en el mismo modelo? |
| Deducir | Líneas numeradas, reglas, referencias y descarga de supuestos | ¿La conclusión depende sólo de las premisas y cumple las restricciones de parámetros? |

**Cómo usar el material.** Primero resolvé el [simulacro A](simulacros_practica.md#simulacro-a) sin consultar las soluciones. Corregí con el [solucionario separado](soluciones_simulacros.md); estudiá sólo los procedimientos que fallaron y luego hacé el [simulacro B](simulacros_practica.md#simulacro-b). Resolver una variante sin ayuda da más información sobre lo que podés hacer que reconocer una respuesta recién leída. Si consultás, anotá qué consultaste: esa práctica sigue siendo útil.

## 2. Formalización: una respuesta modelo

**Enunciado.** Todo filósofo italiano leyó a Platón o a Aristóteles. Por lo tanto, algún filósofo italiano leyó a Aristóteles, puesto que Bruno es un filósofo italiano que no leyó a Platón.

**Primero, la estructura.** P1: todo filósofo italiano leyó a Platón o a Aristóteles. P2: Bruno es filósofo italiano y no leyó a Platón. C: algún filósofo italiano leyó a Aristóteles. «Por lo tanto» anuncia la conclusión; «puesto que» introduce una razón a su favor aunque aparezca después. No se decide por la ubicación en el párrafo.

**Dominio:** personas. **Diccionario:** Fx: x es filósofo; Ix: x es italiano; Lxy: x leyó a y; p: Platón; a: Aristóteles; b: Bruno. En este enunciado, «leer a» se entiende como leer la obra del autor nombrado. La misma interpretación vale en todo el argumento.

| Parte | Fórmula |
| --- | --- |
| P1 | ∀x((Fx∧Ix)→(Lxp∨Lxa)) |
| P2 | (Fb∧Ib)∧¬Lbp |
| C | ∃x((Fx∧Ix)∧Lxa) |

**Por qué.** «Filósofo italiano» exige dos propiedades del mismo individuo; no una propiedad en x y otra en y. En P1, el condicional restringe la exigencia a quienes cumplen ambas. En C, la conjunción exige un testigo que sea filósofo, italiano y lector de Aristóteles. La disyunción se interpreta como inclusiva. La consigna pide formalizar: no hace falta agregar una deducción si no la solicita.

### Relaciones binarias, ternarias y funciones

Si Txyz significa «x recomienda y a z», los lugares son recomendador, objeto recomendado y destinatario. Con b: Bruno, l: este libro y a: Ana, **Tbla** dice «Bruno recomienda este libro a Ana»; Tbal dice otra cosa. El dominio debe incluir personas y libros. Escribí el orden en palabras antes de formalizar.

Un predicado binario o ternario produce una afirmación: Rxy o Txyz. Una función individual produce un término que designa un objeto: si f(x) es el maestro de x, f(a) designa al maestro de Ana y Pf(a) afirma que tiene P. No introduzcas funciones por el mero hecho de que una relación tenga varios lugares.

### Cuatro decisiones que conviene poder explicar

| Expresión | Forma | Error que evita |
| --- | --- | --- |
| Todo P es Q | ∀x(Px→Qx) | No afirma que todos los objetos sean P |
| Algún P es Q | ∃x(Px∧Qx) | Exige las dos propiedades en un mismo testigo |
| No todo P es Q | ∃x(Px∧¬Qx) | Exige una excepción; no afirma que ningún P sea Q |
| Sólo los P son Q | ∀x(Qx→Px) | P es requisito para Q; no inviertas el condicional |

**Control del orden de cuantificadores.** ∀x∃yRxy permite elegir un y diferente para cada x. ∃y∀xRxy exige un único y que sirva para todos. Con D={1,2} y R={(1,1),(2,2)}, la primera es V y la segunda F. Dos existenciales tampoco exigen objetos distintos: la diferencia se expresa con desigualdad cuando el lenguaje y la consigna la incluyen.

## 3. Semántica: evaluar un modelo dado

**Enunciado.** En M, con D={1,2}, I(P)={1} e I(Q)={1}, evaluá A=∀x(Px→Qx) y B=∃x(Px∧¬Qx).

| Objeto d | P(d) | Q(d) | P(d)→Q(d) | P(d)∧¬Q(d) |
| --- | --- | --- | --- | --- |
| d=1 | 1 | 1 | 1 | 0 |
| d=2 | 0 | 0 | 1 | 0 |

**Respuesta que se puede entregar.** Vₘ(A)=1: para 1 el condicional vale 1→1, y para 2 vale 0→0; ambos valen 1, por lo que la cláusula de ∀ da 1. Vₘ(B)=0: 1 no satisface ¬Qx y 2 no satisface Px; ningún objeto hace verdadera la conjunción, por lo que la cláusula de ∃ da 0. P(d) y Q(d) en la tabla significan evaluar la matriz asignando d a x; no suponen que los números sean constantes del lenguaje.

| Qué querés justificar | Evidencia suficiente |
| --- | --- |
| ∀xA verdadera | A se cumple para todos los objetos del dominio |
| ∀xA falsa | Un objeto del dominio hace falsa A |
| ∃xA verdadera | Un objeto del dominio hace verdadera A |
| ∃xA falsa | A falla para todos los objetos del dominio |

**El condicional sólo falla con antecedente V y consecuente F.** Un antecedente falso hace verdadero el condicional, no toda fórmula que lo contenga. Si evaluás ∀x(Px→Qx), basta encontrar un P que no sea Q para refutarlo. Si no hay ningún P, esa universal es verdadera, pero de ahí no sale ∃xPx. Un dominio no vacío puede tener una extensión P vacía.

**Relaciones.** Para Rxy buscá el par ordenado (valor de x, valor de y) en I(R). Para ∀x∃yRxy, recorré cada fila de la relación y encontrá una pareja; para ∃y∀xRxy, buscá una columna que funcione para todas las filas. Evaluá todos los objetos, incluso los que no tengan un nombre en el enunciado.

## 4. Semántica: construir y verificar un solo modelo

**Enunciado.** Construí M donde A=∀x(¬Px→Rx) sea V y B=∃x(Px∧¬Rx) sea F. Aquí R es unario: Rx expresa una propiedad, no una relación binaria.

1. A verdadera exige que cada objeto que no sea P sea R.
2. B falsa exige que no exista ningún P que no sea R: todos los P también deben ser R.
3. Las dos exigencias juntas obligan a que todo el dominio sea R. Podemos elegir un dominio de un objeto y P vacío.

**Modelo único:** D={1}, I(P)=∅, I(R)={1}. **Verificación:** para 1, ¬P vale 1 y R vale 1, por lo que ¬P→R vale 1. Así Vₘ(A)=1. En B, P vale 0 y ¬R vale 0; su conjunción vale 0 para el único objeto. Así Vₘ(B)=0. El modelo especifica todos los símbolos presentes; aquí no hay constantes.

### La posición de la negación cambia el problema

Compará con A′=∀x(Px→¬Rx) y B′=∃x(¬Px∧Rx). El modelo anterior ya no sirve: A′ es V, pero B′ también es V porque 1 no es P y sí es R. Para que A′ sea V y B′ F, sirve **D={1}, I(P)={1}, I(R)=∅**: 1→1 es verdadero y 0∧0 es falso. En esta segunda pareja, ambas condiciones juntas obligan a que R sea vacío.

**Antes de calcular:** copiá la fórmula, encerrá la subfórmula afectada por cada ¬ y fijá la aridad. «Mover la negación» no es una transformación equivalente. Tampoco cambies I(P) o I(R) entre la primera y la segunda comprobación. Un modelo V y otro F sirven para probar contingencia; una consigna conjunta exige un único modelo.

## 5. Deducción: dos recorridos básicos

### Prueba corta sin supuestos auxiliares

**Enunciado:** ∀x(Px→Qx), Pa ⊢ ∃xQx.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | Pa | premisa | — |
| 3 | Pa→Qa | E∀ 1 | — |
| 4 | Qa | E→ 2,3 | — |
| 5 | ∃xQx | I∃ 4 | — |

La universal permite hablar de a; el condicional y Pa dan Qa; esa instancia basta para afirmar una existencia. No abriste ningún supuesto. Que a aparezca en la premisa Pa impide generalizar Qa a ∀xQx, pero no impide I∃.

### Prueba con eliminación del existencial

**Enunciado:** ∀x(Px→Qx), ∃xPx ⊢ ∃xQx.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∃xPx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 3,4 | 3 |
| 6 | ∃xQx | I∃ 5 | 3 |
| 7 | Pc→∃xQx | I→ 3-6 | — |
| 8 | ∃xQx | E∃ 2,7 | — |

**La diferencia decisiva:** aquí no conocemos Pa. Abrimos Pc como hipótesis temporal, con c auxiliar que no aparece en las premisas ni en la matriz original Px. En 6 la conclusión todavía depende de 3. **I→ descarga 3 en la línea 7** y conserva el condicional. **E∃ usa 2 y 7 en la línea 8** para concluir ∃xQx. c no aparece en la conclusión ni en otros supuestos abiertos. No se puede sacar Qc fuera del subargumento como si se hubiera probado sin condiciones.

E∀ también podría aplicarse antes de abrir Pc: que c aparezca en una línea derivada universalmente no la convierte en un nombre con propiedades particulares. Lo que importa para la restricción son las premisas, la matriz de la existencia, la conclusión y los supuestos externos pertinentes. Ésta es la presentación con cierre condicional empleada en la guía.

### Por qué están prohibidos dos atajos

**Pa no autoriza ∀xPx.** Con D={1,2}, I(a)=1 e I(P)={1}, Pa es V y ∀xPx es F. Para I∀ el parámetro debe ser arbitrario: no puede aparecer en las hipótesis abiertas de las que depende el paso que generalizás.

**∃xPx no autoriza Pa.** Con D={1,2}, I(a)=2 e I(P)={1}, la existencia es V y Pa es F. E∃ permite razonar bajo un supuesto con un parámetro nuevo; no identificar al testigo con una persona ya nombrada. Estas restricciones impiden pasar de una premisa verdadera a una conclusión que podría ser falsa.

## 6. Qué revisar y cuándo ampliar la práctica

**Control final:** copiá exactamente las negaciones; mantené el diccionario y el orden de argumentos; distinguí los objetos del dominio de sus nombres; verificá ambas fórmulas en el mismo modelo; citá las líneas de cada regla; cerrá todos los supuestos auxiliares antes de terminar. Una conclusión verdadera en un ejemplo no demuestra validez.

Después de la corrección, escribí una frase por error: «hice X; falló porque Y; la próxima vez compruebo Z». Rehacé ese ejercicio sin mirar y probá una variante. No cuentes como resolución independiente una respuesta reconstruida inmediatamente después de leer su clave. Practicá también explicar en voz alta por qué elegiste → o ∧, qué prueba el testigo y por qué el parámetro no puede salir.

Si estos recorridos ya salen, ampliá a negación, I∀, cuantificadores anidados, clasificación y satisfacibilidad en el banco completo. Son contenidos de respaldo: esta selección prioriza tareas, no excluye temas del programa ni predice una consigna. En el examen, leé primero las reglas de elección y puntajes; empezá por lo que podés justificar completo y reservá una revisión final. No supongas que resolver alternativas extra agrega puntos si la consigna no lo indica.
