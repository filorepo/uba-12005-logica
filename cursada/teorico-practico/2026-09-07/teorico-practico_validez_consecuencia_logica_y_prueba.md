# Lógica — Clase teórico-práctica

## Datos de la clase

| Campo | Información |
|---|---|
| Fecha | 2026-09-07 |
| Tipo | teórico-práctico |
| Docente | No identificado con certeza: al inicio se anuncia un reemplazo de Javier, docente previsto para este horario. |
| Tema principal | Validez, estrategia para resolver ejercicios, relación entre teoría de modelos y teoría de la prueba, e introducción a lógicas minimal, intuicionista y clásica |
| Bibliografía mencionada | Gamut, *Introducción a la lógica*, especialmente §4.3.5 al comparar los sistemas de negación. |
| Link a la ficha | No identificado |

## Objetivos de la clase

- Comprender que el concepto central del curso es la **validez** de los argumentos.
- Repasar los dos enfoques trabajados hasta ahora: **teoría de modelos** y **teoría de la prueba**.
- Desarrollar una **estrategia** para resolver ejercicios de evaluación semántica y de deducción natural.
- Reforzar la importancia de la **formalización** como paso previo a cualquier juicio sobre un argumento.
- Distinguir entre **verdad de los enunciados** y **validez del razonamiento**.
- Introducir la idea de que existen distintos sistemas lógicos: **lógica minimal, intuicionista y clásica**.

## Mapa conceptual

| Tema | Relación | Nota |
|---|---|---|
| Argumento en lenguaje natural | se transforma en | formalización o estructura lógica |
| Estructura lógica | permite juzgar | validez o invalidez |
| Validez | puede estudiarse desde | teoría de modelos |
| Validez | puede estudiarse desde | teoría de la prueba |
| Teoría de modelos | usa | funciones de evaluación |
| Teoría de la prueba | usa | reglas de inferencia |
| Conectivas | reciben tratamiento en | ambos enfoques |
| Formalización | abstrae | el contenido temático |
| Deducción natural | requiere | estrategia y práctica |
| Lógica minimal | se amplía a | lógica intuicionista |
| Lógica intuicionista | se amplía a | lógica clásica |

## Desarrollo

### 1. El problema general del curso: cómo razonar

La clase comienza con una observación metodológica: no alcanza con conocer las reglas del juego; hace falta **estrategia**. El docente compara los ejercicios de lógica con el ajedrez. Saber cómo se mueven las piezas no basta para ganar una partida; del mismo modo, conocer las reglas formales no basta para resolver bien ejercicios de lógica.

La invitación es a trabajar estratégicamente tanto en:

- ejercicios de **deducción natural**;
- ejercicios de evaluación semántica mediante **funciones de verdad**.

La estrategia se aprende practicando. Del mismo modo en que no se aprende a jugar al ajedrez sin jugar, tampoco se aprende a resolver ejercicios lógicos sin hacer ejercicios.

#### Idea central

En lógica no basta con memorizar reglas: hay que saber **qué objetivo se persigue** y **cómo conviene avanzar** para alcanzarlo.

#### Aclaración importante

El objetivo depende del tipo de ejercicio:

- en teoría de modelos, hay que determinar si existe o no un **contramodelo**;
- en teoría de la prueba, hay que construir una **prueba finita** a partir de premisas.

---

### 2. Qué es lo que se viene haciendo en el curso: la validez como concepto central

Según el repaso del docente, el curso consiste en analizar argumentos del lenguaje natural y juzgar una propiedad específica: su **validez**.

#### Definición o idea central

El concepto central trabajado hasta ahora es el de **validez**.

La clase insiste en que ese concepto fue abordado desde dos perspectivas:

1. **perspectiva modelo-teórica**;
2. **perspectiva de teoría de la prueba**.

#### 2.1. Perspectiva modelo-teórica

La noción semántica correspondiente es la de **consecuencia lógica**. Para definirla se apela a las **funciones de evaluación**.

El docente recuerda que las conectivas lógicas se entienden aquí como funciones veritativo-funcionales:

- **negación**: invierte el valor de verdad;
- **conjunción**: da 1 solo cuando ambos componentes valen 1;
- **disyunción**: da 0 solo cuando ambos componentes valen 0;
- **condicional**: da 0 solo cuando el antecedente vale 1 y el consecuente 0;
- **bicondicional**: da 1 cuando ambos valores coinciden.

La consecuencia lógica se definió a partir de la **ausencia** de una función de evaluación que haga verdaderas todas las premisas y falsa la conclusión.

#### Definición reconstruida

Un argumento es válido cuando **no existe** una función de evaluación que asigne:

- 1 a todas las premisas;
- 0 a la conclusión.

#### 2.2. Perspectiva de teoría de la prueba

En este segundo enfoque ya no se trata de combinar valores semánticos, sino de construir **pruebas finitas** aplicando reglas de inferencia a partir de premisas hasta obtener la conclusión.

El contraste señalado por el docente es el siguiente:

- de un lado, se **evalúan conectivas**;
- del otro, se **transforman fórmulas mediante reglas**.

#### Idea central

Ambos enfoques apuntan al mismo fenómeno: la validez. Pero lo hacen por caminos distintos:

| Enfoque | Recurso principal |
|---|---|
| Teoría de modelos | funciones de evaluación |
| Teoría de la prueba | reglas de inferencia |

---

### 3. La forma lógica y la irrelevancia del contenido

Un punto reiterado varias veces es que la validez depende de la **estructura** del argumento, no del tema del que habla.

Las variables proposicionales abstraen el contenido y permiten representar aquello que es relevante para la evaluación lógica: la **forma**.

#### Definición o idea central

La propiedad de ser consecuencia lógica es una propiedad de la **estructura** del argumento.

#### Aclaración importante

No sirve apelar a intuiciones sobre el tema tratado. Que el argumento hable de Dios, de fútbol, de metafísica o de matemática no modifica por sí mismo su validez.

El procedimiento correcto frente a un texto argumentativo es:

1. reconocer premisas y conclusión;
2. formalizar;
3. elegir un enfoque de evaluación;
4. probar validez o encontrar contramodelo.

---

### 4. Ejemplo central: el argumento sobre la omnipotencia divina

El docente trabaja extensamente un argumento formulado en lenguaje natural:

> Si Dios es omnipotente, puede hacerlo todo.  
> Puede crear una piedra tan pesada que él mismo no la puede levantar.  
> Eso significa que hay algo que no puede hacer.  
> Por lo tanto, Dios no es omnipotente.

La discusión inicial busca impedir una respuesta meramente intuitiva del tipo “es válido” o “es inválido” sin formalización previa.

#### 4.1. Primer paso: identificar la estructura

Se insiste en que lo primero no es opinar, sino **formalizar**.

Una reconstrucción posible del argumento es:

- $P$: Dios es omnipotente.
- $Q$: Dios puede hacerlo todo.
- $R$: Dios puede crear una piedra tan pesada que no la puede levantar.

La estructura trabajada en clase fue, esencialmente:

1. $P \to Q$
2. $R$
3. $R \to \neg Q$
4. $\therefore \neg P$

El docente señala que puede haber decisiones interpretativas alternativas en la formalización, pero sostiene que esa reconstrucción conserva el papel lógico relevante del argumento.

#### Aclaración importante

Una estudiante pregunta por qué en una de las premisas aparece un condicional si en el texto no figura explícitamente “si... entonces...”. La respuesta es que la formalización no depende de marcas superficiales del lenguaje natural: expresiones como “eso significa que...” pueden cumplir la función lógica de un condicional.

---

### 5. Cómo evaluar el argumento desde la teoría de modelos

Una vez obtenida la forma, el siguiente paso es elegir enfoque. El docente comienza por el **modelo-teórico**.

#### 5.1. Estrategia general

Para probar que el argumento es válido, se **supone su invalidez**. Eso significa suponer que existe un contramodelo: una valuación en la que todas las premisas sean verdaderas y la conclusión falsa.

En este caso, se asume:

- $P \to Q = 1$
- $R = 1$
- $R \to \neg Q = 1$
- $\neg P = 0$

De $\neg P = 0$ se sigue que:

- $P = 1$

Como $P \to Q = 1$ y $P = 1$, se deduce:

- $Q = 1$

Como $R \to \neg Q = 1$ y $R = 1$, se deduce:

- $\neg Q = 1$

Pero si $\neg Q = 1$, entonces:

- $Q = 0$

Se obtiene así que $Q$ debería valer a la vez 1 y 0, lo cual es imposible.

#### Conclusión del análisis

La suposición de invalidez conduce a contradicción. Por lo tanto:

- no existe contramodelo;
- el argumento es **válido**.

#### Aclaración importante

El docente recalca que esto no demuestra nada acerca del contenido teológico del argumento. Lo que demuestra es únicamente que **si las premisas fueran aceptadas**, la conclusión se seguiría de ellas.

---

### 6. Estrategia en la búsqueda de contramodelos

La clase enfatiza que no toda forma debe tratarse del mismo modo. Hay que elegir estratégicamente por dónde empezar.

#### Idea central

No conviene comenzar por una fórmula cuyo valor verdadero deja muchas opciones abiertas. Conviene empezar por aquellas asignaciones que ya determinan más fuertemente el resto.

En el ejemplo anterior, partir de $\neg P = 0$ es una buena jugada porque determina inmediatamente que $P = 1$, y eso restringe los valores posibles en otras fórmulas.

#### Pregunta planteada en clase

> **Pregunta planteada en clase:** si para probar validez se supone la invalidez, ¿por qué no alcanza con asumir que la conclusión es verdadera?

Respuesta reconstruida: porque un argumento inválido puede tener una conclusión verdadera. La validez no depende de que la conclusión resulte verdadera de hecho, sino de la imposibilidad de que las premisas sean verdaderas y la conclusión falsa.

---

### 7. Verdad no es validez

Para reforzar este punto, el docente introduce una forma claramente inválida:

$
\begin{gathered}
A \\
\therefore A \land B
\end{gathered}
$

Se consulta a la clase si es válida o inválida, y luego se insiste en que no hay que responder intuitivamente sino aplicar el criterio correcto.

#### Análisis trabajado

Para que la forma sea inválida, debe haber una valuación tal que:

- $A = 1$
- $A \land B = 0$

Eso es posible si:

- $A = 1$
- $B = 0$

Luego existe contramodelo y el argumento es **inválido**.

#### Aclaración importante

Esta parte de la clase apunta a desmontar una confusión frecuente: creer que, si se reemplazan $A$ y $B$ por enunciados verdaderos, entonces el argumento es válido. El docente insiste en que **partir de verdades y llegar a verdades no prueba nada** sobre validez.

Razonar bien no es:

- partir de enunciados verdaderos;
- concluir otro enunciado verdadero.

Razonar bien es usar una estructura que **impida** pasar de premisas verdaderas a conclusión falsa.

---

### 8. La lógica como herramienta para trabajar textos filosóficos

Una parte importante de la clase conecta la lógica con el trabajo filosófico ordinario.

#### Idea central

Frente a un texto filosófico, la lógica funciona como **herramienta analítica**:

1. se reconstruye el argumento en lenguaje natural;
2. se formaliza;
3. se determina si el argumento es válido o inválido;
4. si es válido pero se rechaza la conclusión, se discute alguna premisa;
5. si es inválido, el problema ya está en la estructura argumentativa.

#### Ejemplo de aplicación filosófica

Si un autor presenta un argumento válido y la conclusión resulta inaceptable, el trabajo filosófico ya no consiste en decir “el argumento está mal” sin más, sino en:

- cuestionar una premisa;
- discutir la reconstrucción;
- proponer un contraargumento.

Esto vale para la filosofía moderna, medieval o antigua: reconstruir correctamente un argumento es parte del trabajo interpretativo.

---

### 9. El segundo enfoque: deducción natural

Después del análisis semántico del argumento sobre la omnipotencia, la clase pasa a la **teoría de la prueba**.

El objetivo ahora es transformar el conjunto finito de premisas en una secuencia finita de fórmulas cuya última línea sea la conclusión.

#### 9.1. Estrategia en deducción natural

El docente vuelve a insistir en la palabra **estrategia**. Para decidir qué hacer, conviene mirar primero la **conectiva principal de la conclusión**.

Como en el ejemplo la conclusión es $\neg P$, una estrategia natural es intentar una **introducción de la negación**:

- se supone $P$;
- se deriva una contradicción;
- se concluye $\neg P$.

#### Prueba reconstruida

A partir de las premisas:

1. $P \to Q$
2. $R$
3. $R \to \neg Q$

se puede construir la siguiente prueba:

4. $P$  [supuesto]  
5. $Q$  (1, 4; eliminación del condicional)  
6. $\neg Q$  (2, 3; eliminación del condicional)  
7. $\bot$  (5, 6; contradicción)  
8. $\neg P$  (4–7; introducción de la negación)

El docente menciona además el uso posible de doble negación en una variante de la prueba, pero el núcleo del procedimiento consiste en abrir un supuesto, llegar a contradicción y cerrar el supuesto.

#### Aclaración importante

Puede haber más de un camino correcto. No hay una única prueba posible.

---

### 10. Reglas, estrategia y práctica en deducción natural

El docente compara el aprendizaje de la deducción natural con aprender a andar en bicicleta: se aprende **haciéndolo**.

#### Dificultad frecuente

> **Dificultad frecuente:** no saber qué supuesto conviene abrir al comenzar una prueba.

Respuesta reconstruida: eso depende de la conectiva principal de la conclusión y de la estrategia del caso. No siempre conviene suponer la negación de la conclusión; a veces puede haber pruebas directas, a veces pruebas indirectas. La experiencia se adquiere practicando.

#### Idea central

No encontrar una prueba no demuestra todavía que no exista. Puede significar:

- que la prueba existe pero no fue encontrada;
- o que el argumento es inválido.

Para resolver esa indeterminación, puede recurrirse al otro enfoque: buscar un **contramodelo**.

---

### 11. Reglas de inferencia y significado de las conectivas

Hacia el final de la clase aparece una reflexión más filosófica sobre el significado. El docente distingue dos maneras de entenderlo.

#### 11.1. Significado representacional

Entender un enunciado como “la puerta está cerrada” es comprender sus **condiciones de verdad**: saber en qué estados de cosas es verdadero y en cuáles es falso.

Esto corresponde al enfoque modelo-teórico.

#### 11.2. Significado inferencial o de uso

Hay otra manera de entender el significado: saber **cómo se usa** una expresión en un discurso racional. En el caso de las conectivas, ese uso queda fijado por las **reglas de introducción y eliminación**.

Esto corresponde al enfoque de teoría de la prueba.

#### Idea central

Las reglas de inferencia no describen estados del mundo: fijan permisos de transformación dentro de una práctica racional.

---

### 12. Reglas trabajadas en clase

El docente repasa e introduce reglas para conjunción, condicional, disyunción y negación, poniendo especial atención en la idea de que algunas reglas no requieren supuestos y otras sí.

#### 12.1. Conjunción

- **Introducción de la conjunción**: de $\alpha$ y $\beta$, inferir $\alpha \land \beta$.
- **Eliminación de la conjunción**: de $\alpha \land \beta$, inferir $\alpha$ o inferir $\beta$.

Estas reglas no abren supuestos.

#### 12.2. Condicional

- **Eliminación del condicional**: de $\alpha \to \beta$ y $\alpha$, inferir $\beta$.  
  El docente identifica esta regla con el **modus ponens**.
- **Introducción del condicional**: si suponiendo $\alpha$ se puede derivar $\beta$, entonces puede inferirse $\alpha \to \beta$ cerrando el supuesto.

Aquí ya aparece la idea de “abrir” y luego “cancelar” un supuesto.

#### 12.3. Disyunción

- **Introducción de la disyunción**: de $\alpha$, inferir $\alpha \lor \beta$.
- **Eliminación de la disyunción**: de $\alpha \lor \beta$, junto con una derivación de $\gamma$ desde $\alpha$ y otra derivación de $\gamma$ desde $\beta$, inferir $\gamma$.

El docente remarca que esta eliminación es más costosa estratégicamente, porque obliga a abrir dos supuestos y obtener la misma conclusión en ambos casos.

#### 12.4. Negación

Se empieza a presentar un sistema por capas:

- una lógica **minimal**, con introducción de la negación y obtención de contradicción a partir de una fórmula y su negación;
- una lógica **intuicionista**, que agrega la regla de explosión;
- una lógica **clásica**, que agrega además la eliminación de doble negación.

Se distinguen dos pasos que no deben confundirse:

- obtener $\bot$ a partir de $\alpha$ y $\neg\alpha$: no equivale todavía a poder concluir cualquier fórmula;
- principio de explosión (EFSQ): de $\bot$ inferir una fórmula arbitraria; esta regla **no pertenece a la lógica minimal** y se incorpora en la intuicionista.

> **Precisión de edición:** el audio alterna las reglas del pizarrón y no permite distinguir con nitidez todos los cambios de sistema. Esta separación se contrastó con [Gamut, §4.3.5](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-4), mencionado en ese tramo: minimal + EFSQ = intuicionista; intuicionista + eliminación de doble negación = clásica. No debe atribuirse explosión al sistema minimal.

#### Aclaración importante

El docente subraya que en este punto del desarrollo no todas las reglas valen en todos los sistemas. En particular, la **eliminación de doble negación** caracteriza un paso hacia la lógica clásica y no debe darse por supuesta en sistemas más débiles.

---

### 13. Supuestos como “créditos”: una metáfora estratégica

Una de las imágenes más recordadas de la clase es la comparación entre abrir supuestos y endeudarse.

#### Idea central

Abrir un supuesto es como sacar un crédito: después hay que pagarlo. Por eso no conviene abrir supuestos indiscriminadamente.

- En la **introducción del condicional**, el “crédito” se paga derivando el consecuente desde el antecedente supuesto.
- En la **eliminación de la disyunción**, se “paga” derivando una misma conclusión desde cada disyunto.

La conclusión metodológica es clara: abrir la menor cantidad de supuestos posible, y solo cuando haya una estrategia razonable para cancelarlos.

---

### 14. Lógicas minimal, intuicionista y clásica

La clase termina ampliando la perspectiva del curso: no existe solo el sistema clásico.

#### Estructura general presentada

| Sistema | Rasgo destacado |
|---|---|
| Lógica minimal | no permite inferir una fórmula arbitraria de una contradicción |
| Lógica intuicionista | agrega EFSQ: de contradicción se sigue cualquier fórmula |
| Lógica clásica | agrega eliminación de doble negación |

#### Alcance de la comparación

Cada sistema acepta cierto conjunto de argumentos válidos. La lógica clásica acepta todo lo que acepta la intuicionista, y esta acepta todo lo que acepta la minimal, pero no necesariamente al revés.

#### Proyección filosófica

Esto abre preguntas de filosofía de la lógica:

- ¿hay una única lógica correcta?
- ¿hay varias lógicas correctas según el contexto?
- ¿ninguna merece el privilegio de ser “la” lógica correcta?

El docente nombra tres posiciones:

- **monismo lógico**: hay una sola lógica correcta;
- **pluralismo lógico**: hay más de una;
- **nihilismo lógico**: no hay ninguna lógica correcta.

---

## Distinciones fundamentales

| Distinción | Caracterización |
|---|---|
| Verdad / validez | La verdad es propiedad de enunciados; la validez es propiedad de argumentos o formas de inferencia. |
| Contenido / estructura | El contenido temático puede variar; la validez depende de la estructura lógica. |
| Lenguaje natural / lenguaje formal | El primero presenta ambigüedades y variaciones retóricas; el segundo explicita la forma lógica relevante. |
| Teoría de modelos / teoría de la prueba | Una estudia funciones de evaluación; la otra, pruebas finitas mediante reglas. |
| Significado representacional / significado inferencial | Un enfoque entiende significado por condiciones de verdad; el otro, por reglas de uso. |
| Premisas verdaderas y conclusión verdadera / argumento válido | Que premisas y conclusión sean verdaderas no basta para que el argumento sea válido. |
| Probar / refutar por contramodelo | Un enfoque construye prueba; el otro muestra inexistencia o existencia de contramodelo. |
| Lógica clásica / lógicas no clásicas | La clásica acepta principios como doble negación y explosión; otras lógicas pueden restringirlos. |

## Ejemplos centrales de la clase

### 1. Argumento sobre la omnipotencia divina

1. **Enunciado:** si Dios es omnipotente, puede hacerlo todo; puede crear una piedra tan pesada que no la puede levantar; eso implica que hay algo que no puede hacer; luego, Dios no es omnipotente.
2. **Concepto que ilustra:** la validez depende de la forma lógica, no del tema.
3. **Análisis del docente:** el argumento debe formalizarse y luego evaluarse. Al suponer un contramodelo, se llega a una contradicción entre $Q$ y $\neg Q$. Por eso la forma es válida.
4. **Error frecuente:** opinar intuitivamente sobre Dios o sobre la plausibilidad de las premisas en lugar de analizar la estructura.

### 2. Forma inválida: de $A$ a $A \land B$

1. **Enunciado:** $A$, por lo tanto $A \land B$.
2. **Concepto que ilustra:** existencia de contramodelo.
3. **Análisis del docente:** basta una valuación con $A = 1$ y $B = 0$. Así la premisa es verdadera y la conclusión falsa.
4. **Error frecuente:** creer que si se reemplazan $A$ y $B$ por enunciados de hecho verdaderos, eso vuelve válido al argumento.

### 3. Ejemplo natural para mostrar invalidez

1. **Enunciado:** “El pizarrón es blanco; por lo tanto, el pizarrón es blanco y esta es una clase de metafísica”.
2. **Concepto que ilustra:** un contraejemplo en lenguaje natural puede mostrar la invalidez de una forma.
3. **Análisis del docente:** si la primera parte es verdadera pero la segunda conjunción es falsa, queda exhibido un contramodelo de la forma.
4. **Error frecuente:** pensar que el sonido persuasivo o la verdad parcial del contenido basta para la validez.

### 4. Introducción de disyunción

1. **Enunciado:** de “la nieve es blanca” inferir “la nieve es blanca o el campo es azul”.
2. **Concepto que ilustra:** regla de introducción de la disyunción.
3. **Análisis del docente:** si se tiene una afirmación, se puede introducir una disyunción con cualquier otro disyunto.
4. **Error frecuente:** creer que la conclusión deductiva no puede contener nada que no aparezca ya explícitamente en las premisas.

## Aspectos técnicos

### Funciones de evaluación recordadas

| Conectiva | Condición destacada en clase |
|---|---|
| $\neg A$ | invierte el valor de verdad de $A$ |
| $A \land B$ | vale 1 solo si ambos valen 1 |
| $A \lor B$ | vale 0 solo si ambos valen 0 |
| $A \to B$ | vale 0 solo si $A = 1$ y $B = 0$ |
| $A \leftrightarrow B$ | vale 1 si ambos coinciden |

### Criterio semántico de validez

```text
Un argumento es válido sii no existe una función de evaluación
que haga verdaderas todas sus premisas y falsa su conclusión.
```

### Forma del argumento trabajado

```text
1. P → Q
2. R
3. R → ¬Q
∴ ¬P
```

### Esquema del análisis semántico

```text
Supongo invalidez:
1. P → Q = 1
2. R = 1
3. R → ¬Q = 1
4. ¬P = 0

De 4: P = 1
De 1 y P = 1: Q = 1
De 2 y 3: ¬Q = 1
Luego Q = 0

Contradicción: Q = 1 y Q = 0
No existe contramodelo
Luego el argumento es válido
```

### Esquema de prueba por deducción natural

```text
1. P → Q          Premisa
2. R              Premisa
3. R → ¬Q         Premisa
4. P              Supuesto
5. Q              1,4  E→
6. ¬Q             2,3  E→
7. ⊥              5,6
8. ¬P             4-7  I¬
```

### Reglas mencionadas

#### Conjunción

```text
α, β
∴ α ∧ β
```

```text
α ∧ β
∴ α
```

```text
α ∧ β
∴ β
```

#### Condicional

```text
α → β, α
∴ β
```

```text
[α]
...
β
∴ α → β
```

#### Disyunción

```text
α
∴ α ∨ β
```

```text
α ∨ β
[α]
...
γ
[β]
...
γ
∴ γ
```

#### Negación y contradicción

```text
α, ¬α
∴ ⊥
```

```text
⊥
∴ β
```

Nota de edición: el primer esquema obtiene una contradicción y vale en la lógica minimal; el segundo es EFSQ y se añade en la intuicionista. Ambos valen en la clásica. La distinción se verificó en Gamut, §4.3.5, para despejar la ambigüedad del audio; no confundir obtener $\bot$ con poder eliminarlo para concluir cualquier fórmula.

## Alcance filosófico

La clase subraya que la lógica no es solo una técnica de cálculo, sino una herramienta para analizar racionalmente argumentos filosóficos. Su función es mostrar cuándo una conclusión está realmente justificada por las premisas.

También se enfatiza que:

- la validez no garantiza la verdad material de la conclusión;
- un argumento válido puede tener premisas falsas;
- la lógica sirve para distinguir la corrección inferencial de la aceptabilidad del contenido.

Hacia el final se abre una cuestión de filosofía de la lógica: si hay una única lógica correcta o varias. La comparación entre lógica minimal, intuicionista y clásica permite ver que diferentes sistemas pueden aceptar distintos conjuntos de inferencias válidas. Esto lleva a discutir:

- monismo lógico;
- pluralismo lógico;
- nihilismo lógico.

La clase, de todos modos, trabaja dentro del marco de la **lógica clásica**, aunque mostrando que ese marco no agota todas las posibilidades teóricas.

## Relación con la bibliografía

| Tema de la clase | Texto o sección mencionada |
|---|---|
| Repaso general del curso | No identificado |
| Estrategias de resolución | No identificado |
| Lógica clásica, minimal e intuicionista | [Gamut, §4.3.5](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-4), mencionado al explicar por qué se presentan las reglas por etapas |
| Deducción natural y funciones de evaluación | No identificado |

## Qué conviene saber después de esta clase

- [ ] Reconocer que la validez es una propiedad de la estructura del argumento.
- [ ] Distinguir entre verdad de enunciados y validez de razonamientos.
- [ ] Formalizar un argumento sencillo del lenguaje natural.
- [ ] Buscar estratégicamente un contramodelo o mostrar que no puede existir.
- [ ] Aplicar el criterio semántico de validez mediante funciones de evaluación.
- [ ] Iniciar una prueba en deducción natural atendiendo a la conectiva principal de la conclusión.
- [ ] Usar correctamente reglas básicas de conjunción, condicional y disyunción.
- [ ] Entender por qué no basta con que premisas y conclusión sean verdaderas.
- [ ] Explicar la relación general entre teoría de modelos y teoría de la prueba.
- [ ] Distinguir, al menos de manera introductoria, lógica minimal, intuicionista y clásica.

## Errores frecuentes

- Confundir la verdad de una conclusión con la validez del argumento.
- Creer que un argumento es válido solo porque sus premisas y su conclusión son verdaderas.
- Intentar juzgar un argumento sin formalizarlo antes.
- Pensar que solo hay condicionales cuando aparece explícitamente “si... entonces...”.
- Abrir supuestos en deducción natural sin una estrategia clara para cancelarlos.
- Suponer que no encontrar una prueba equivale automáticamente a haber demostrado invalidez.
- Confundir una reconstrucción filosófica del argumento con una simple repetición del texto original.

## Preguntas de autoevaluación

1. ¿Qué significa decir que la validez depende de la estructura lógica y no del contenido?
2. ¿Cómo se define la validez desde el punto de vista modelo-teórico?
3. ¿Qué es un contramodelo?
4. ¿Por qué no basta con mostrar un caso donde premisas y conclusión son verdaderas?
5. ¿Qué estrategia conviene usar al comenzar una evaluación semántica por reducción al absurdo?
6. ¿Cómo se decide, en deducción natural, qué regla puede convenir aplicar primero?
7. ¿Qué diferencia hay entre introducir y eliminar una conjunción?
8. ¿Por qué la eliminación de la disyunción exige más trabajo estratégico?
9. ¿Qué agrega la lógica clásica respecto de sistemas más débiles?
10. ¿Qué relación hay entre reconstrucción argumentativa y trabajo filosófico sobre un texto?

## Síntesis final

La clase estuvo dedicada a un repaso articulado de todo lo trabajado hasta ahora en el curso y a mostrar cómo ese material debe usarse estratégicamente en la resolución de ejercicios y en el análisis filosófico de argumentos. El eje central fue la noción de **validez**, presentada como la propiedad fundamental que se estudia en lógica. El docente recordó que esta puede ser abordada desde dos perspectivas complementarias: la **teoría de modelos**, que utiliza funciones de evaluación para determinar si existe o no un contramodelo, y la **teoría de la prueba**, que busca construir una derivación finita de la conclusión a partir de las premisas mediante reglas de inferencia.

Se insistió en que la validez depende de la **forma lógica** del argumento y no de su tema. Por eso, ante cualquier argumento en lenguaje natural, el primer paso no es opinar ni discutir el contenido, sino **formalizar**: identificar premisas, conclusión y conectivas relevantes. Esta idea se trabajó extensamente con el argumento sobre la omnipotencia divina. Una vez formalizado, el argumento fue evaluado por el método semántico suponiendo su invalidez y mostrando que esa hipótesis conduce a una contradicción. Luego se reconstruyó también una prueba en deducción natural.

Un segundo gran eje fue la diferencia entre **verdad** y **validez**. La clase mostró, con ejemplos simples, que partir de premisas verdaderas y llegar a una conclusión verdadera no prueba nada acerca de la validez. Lo que importa es si la estructura del argumento impide o no que premisas verdaderas conduzcan a una conclusión falsa.

Finalmente, la clase amplió el marco del curso al introducir una comparación entre **lógica minimal, intuicionista y clásica**, asociándola a discusiones de filosofía de la lógica sobre si existe una única lógica correcta o varias. El resultado fue una clase de repaso, integración y apertura conceptual: lo ya visto se reorganizó como un conjunto de herramientas para leer, reconstruir y evaluar argumentos filosóficos con rigor.

## Glosario

| Término | Definición breve |
|---|---|
| Validez | Propiedad de un argumento por la cual no puede tener premisas verdaderas y conclusión falsa. |
| Contramodelo | Función de evaluación que hace verdaderas todas las premisas y falsa la conclusión. |
| Función de evaluación | Asignación de valores de verdad según las reglas de las conectivas. |
| Forma lógica | Estructura abstracta del argumento, independiente de su contenido temático. |
| Formalización | Traducción de un argumento del lenguaje natural a un lenguaje lógico más preciso. |
| Teoría de modelos | Enfoque semántico que estudia la consecuencia lógica por medio de valuaciones. |
| Teoría de la prueba | Enfoque sintáctico que estudia la consecuencia lógica por medio de derivaciones. |
| Deducción natural | Sistema de prueba basado en reglas de introducción y eliminación de conectivas. |
| Conectiva principal | Conectiva de mayor alcance en una fórmula. |
| Introducción | Regla que permite incorporar una conectiva en una derivación. |
| Eliminación | Regla que permite extraer consecuencias de una fórmula con cierta conectiva. |
| Supuesto | Hipótesis provisional que se abre en una prueba y luego debe cancelarse. |
| Contradicción | Situación en la que una fórmula y su negación resultan conjuntamente afirmadas. |
| Doble negación | Operación lógica sobre una fórmula negada dos veces; su eliminación caracteriza a la lógica clásica. |
| Lógica minimal | Sistema más débil de los mencionados en la clase. |
| Lógica intuicionista | Sistema intermedio, más fuerte que la minimal y más débil que la clásica. |
| Lógica clásica | Sistema aceptado en el curso, que incluye principios como eliminación de doble negación. |
| Monismo lógico | Posición según la cual hay una única lógica correcta. |
| Pluralismo lógico | Posición según la cual hay más de una lógica correcta. |
| Nihilismo lógico | Posición según la cual no hay ninguna lógica correcta. |
