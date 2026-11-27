## Banco del documento original · 24 consignas

### b01 | B01 · ¿Qué es un argumento válido? / Defina validez. | Consigna conservada del documento base

Un argumento es válido cuando es imposible que sus premisas sean verdaderas y su conclusión falsa. Semánticamente: todo modelo o valuación que hace verdaderas todas las premisas hace verdadera también la conclusión. Por eso, un argumento inválido es aquel para el cual existe al menos un contraejemplo : una interpretación que hace verdaderas las premisas y falsa la conclusión.

**Referencia desarrollada:** p. @fundamentos.

### b02 | B02 · Defina consecuencia lógica o consecuencia semántica. Γ ⊨ φ | Consigna conservada del documento base

Γ ⊨ φ significa que φ es consecuencia lógica o semántica de Γ : no existe una interpretación apropiada en la cual todas las fórmulas de Γ sean verdaderas y φ sea falsa. Equivalentemente, todo modelo de Γ es también modelo de φ .

En lógica proposicional puede expresarse mediante valuaciones: para toda valuación V , si V(γ)=1 para todas las premisas γ ∈ Γ , entonces V(φ)=1 .

**Referencia desarrollada:** p. @consecuencia.

### b03 | B03 · Defina consecuencia sintáctica / derivabilidad. Γ ⊢ φ | Consigna conservada del documento base

Γ ⊢ φ significa que φ es derivable sintácticamente a partir de las fórmulas de Γ : existe una derivación finita de φ a partir de esas premisas utilizando las reglas del sistema de deducción natural.

**Referencia desarrollada:** p. @deduccion.

### b04 | B04 · ¿Qué es una valuación? | Consigna conservada del documento base

Una valuación es una función que asigna valores de verdad a las fórmulas de un lenguaje proposicional respetando las condiciones semánticas de las conectivas. Parte de una asignación de 1 (verdadero) o 0 (falso) a las letras proposicionales y determina recursivamente el valor de verdad de las fórmulas compuestas.

**Referencia desarrollada:** p. @semantica.

### b05 | B05 · Defina tautología. | Consigna conservada del documento base

Una fórmula φ es una tautología si es verdadera bajo toda valuación:

V(φ)=1 para toda valuación V .

Equivalentemente: ⊨ φ .

**Referencia desarrollada:** p. @c2t1.

### b06 | B06 · Defina contradicción. | Consigna conservada del documento base

Una fórmula φ es una contradicción si es falsa bajo toda valuación:

V(φ)=0 para toda valuación V .

Equivalentemente, su negación ¬φ es una tautología.

**Referencia desarrollada:** p. @c2t1.

### b07 | B07 · Defina contingencia. | Consigna conservada del documento base

Una fórmula φ es contingente si no es ni tautología ni contradicción; es decir, existe al menos una valuación que la hace verdadera y al menos una valuación que la hace falsa.

**Referencia desarrollada:** p. @c2t1.

### b08 | B08 · Defina equivalencia lógica. | Consigna conservada del documento base

Dos fórmulas φ y ψ son lógicamente equivalentes si reciben el mismo valor de verdad bajo toda valuación:

para toda V , V(φ)=V(ψ) .

Equivalentemente:

⊨ (φ ↔ ψ) .

**Referencia desarrollada:** p. @c2t1.

### b09 | B09 · ¿Qué es una fórmula bien formada (FBF)? Dé su definición recursiva/inductiva. | Consigna conservada del documento base

Las fórmulas de un lenguaje proposicional L se definen inductivamente:

1. Toda letra proposicional de L es una fórmula.

2. Si φ es una fórmula, entonces ¬φ es una fórmula.

3. Si φ y ψ son fórmulas, entonces (φ ∧ ψ) , (φ ∨ ψ) , (φ → ψ) y (φ ↔ ψ) son fórmulas.

4. Sólo las expresiones obtenidas mediante las cláusulas anteriores en un número finito de pasos son fórmulas.

La cuarta cláusula es esencial: impide que cualquier otra cadena de símbolos sea considerada fórmula.

**Referencia desarrollada:** p. @sintaxis.

### b10 | B10 · ¿Qué es una derivación? | Consigna conservada del documento base

Una derivación es una secuencia finita de fórmulas en la que cada fórmula está justificada como supuesto/premisa o se obtiene de fórmulas anteriores mediante alguna regla de inferencia permitida por el sistema. Si existe una derivación de φ a partir de Γ , escribimos Γ ⊢ φ .

**Referencia desarrollada:** p. @deduccion.

### b11 | B11 · ¿Qué es una prueba/demostración? | Consigna conservada del documento base

Una demostración de un teorema es una derivación cuya conclusión no depende de premisas no descargadas: ⊢φ. Puede introducir supuestos temporales, siempre que se cierren legítimamente. En usos más amplios, “demostración” también puede designar una prueba desde hipótesis; lo decisivo es indicar las dependencias finales.

**Referencia desarrollada:** p. @deduccion.

### b12 | B12 · ¿Qué es un teorema? | Consigna conservada del documento base

Una fórmula φ es un teorema de un sistema deductivo si existe una derivación de φ sin premisas:

⊢ φ .

Por tanto, “ser teorema” es una noción sintáctica .

**Referencia desarrollada:** p. @deduccion.

### b13 | B13 · ¿Qué relación existe entre teorema y tautología? | Consigna conservada del documento base

En lógica proposicional clásica, gracias a corrección y completitud , coinciden:

⊢ φ si y sólo si ⊨ φ .

Es decir:

• si φ es un teorema, entonces es una tautología ( corrección );

• si φ es una tautología, entonces es un teorema ( completitud ).

La diferencia conceptual sigue siendo importante: teorema es una noción sintáctica ( ⊢ ); tautología es una noción semántica ( ⊨ ).

**Referencia desarrollada:** p. @correccion.

### b14 | B14 · ¿Qué diferencia hay entre ⊨ y ⊢ ? | Consigna conservada del documento base

⊨ pertenece al plano semántico : Γ ⊨ φ significa que no existe un modelo/valuación que haga verdaderas todas las premisas y falsa la conclusión.

⊢ pertenece al plano sintáctico : Γ ⊢ φ significa que existe una derivación formal de φ a partir de Γ usando las reglas del sistema.

En un sistema correcto y completo:

Γ ⊢ φ si y sólo si Γ ⊨ φ .

**Referencia desarrollada:** p. @correccion.

### b15 | B15 · ¿Por qué utilizar lenguajes formales? | Consigna conservada del documento base

Porque permiten representar de manera precisa la forma lógica de los argumentos, eliminando ambigüedades relevantes del lenguaje natural y haciendo posible definir rigurosamente la sintaxis, la semántica y las reglas de inferencia. Esto permite estudiar la validez atendiendo a la estructura del argumento y no al contenido particular de sus oraciones.

**Referencia desarrollada:** p. @lenguaje.

### b16 | B16 · ¿Qué es la forma lógica? | Consigna conservada del documento base

La forma lógica es la estructura de una oración o argumento que resulta relevante para su comportamiento lógico. Al sustituir expresiones no lógicas por variables y conservar las constantes lógicas, podemos exhibir el esquema que diferentes argumentos tienen en común.

**Referencia desarrollada:** p. @fundamentos.

### b17 | B17 · ¿Qué significa que las conectivas sean veritativo-funcionales? | Consigna conservada del documento base

Significa que el valor de verdad de una fórmula compuesta queda completamente determinado por los valores de verdad de sus componentes inmediatos y por la conectiva utilizada. Por ejemplo, para determinar V(φ ∧ ψ) sólo necesitamos conocer V(φ) y V(ψ) y aplicar la tabla de verdad de ∧ .

**Referencia desarrollada:** p. @conectivas.

### b18 | B18 · Explique la diferencia entre sintaxis y semántica. | Consigna conservada del documento base

La sintaxis estudia la estructura formal de las expresiones: qué cadenas de símbolos son fórmulas y qué transformaciones o derivaciones están permitidas. No necesita considerar qué significan las fórmulas ni si son verdaderas.

La semántica estudia su interpretación y condiciones de verdad: valuaciones, modelos, verdad en un modelo y consecuencia lógica.

En símbolos:

• sintaxis → ⊢

• semántica → ⊨

**Referencia desarrollada:** p. @lenguaje.

### b19 | B19 · Explique teoría de la prueba vs. teoría de modelos. | Consigna conservada del documento base

La teoría de la prueba estudia el aspecto sintáctico de la lógica: sistemas deductivos, reglas de inferencia, derivaciones y demostraciones.

La teoría de modelos estudia el aspecto semántico: interpretaciones/modelos, verdad en un modelo y consecuencia semántica.

Los teoremas de corrección y completitud conectan ambos enfoques.

**Referencia desarrollada:** p. @correccion.

### b20 | B20 · ¿Qué es una definición recursiva/inductiva? | Consigna conservada del documento base

Es una definición que especifica una clase de objetos a partir de:

1. casos básicos , que pertenecen directamente a la clase;

2. cláusulas inductivas , que indican cómo construir nuevos objetos a partir de otros ya construidos;

3. una cláusula de cierre , según la cual sólo pertenecen a la clase los objetos obtenidos mediante las cláusulas anteriores en un número finito de pasos.

La definición de fórmula proposicional es el ejemplo central de Gamut.

**Referencia desarrollada:** p. @sintaxis.

### b21 | B21 · ¿Qué es una función? ¿Qué son dominio y rango de una función? | Consigna conservada del documento base

Una función asigna a cada argumento de cierto tipo un único valor o imagen.

El dominio es el conjunto de argumentos a los que se aplica la función.

El rango es el conjunto de valores posibles considerados como valores de la función (siguiendo aquí la terminología empleada por Gamut).

Una valuación es un caso particular de función.

**Referencia desarrollada:** p. @funciones.

### b22 | B22 · ¿Cómo se define recursivamente una valuación? | Consigna conservada del documento base

Primero se asigna a cada letra proposicional un valor 0 o 1 . Luego el valor de las fórmulas compuestas queda determinado recursivamente:

• V(¬φ)=1 sii V(φ)=0 .

• V(φ ∧ ψ)=1 sii V(φ)=1 y V(ψ)=1 .

• V(φ ∨ ψ)=1 sii al menos una entre φ y ψ vale 1 .

• V(φ → ψ)=0 sii V(φ)=1 y V(ψ)=0 ; en los demás casos vale 1 .

• V(φ ↔ ψ)=1 sii V(φ)=V(ψ) .

Así, una asignación a las fórmulas atómicas determina el valor de todas las fórmulas compuestas.

**Referencia desarrollada:** p. @semantica.

### b23 | B23 · ¿Qué relación hay entre validez de un argumento y consecuencia lógica? | Consigna conservada del documento base

Son dos maneras estrechamente relacionadas de expresar la misma condición semántica. Un argumento con premisas Γ y conclusión φ es válido precisamente cuando:

Γ ⊨ φ .

Es decir, cuando φ es consecuencia lógica de las premisas.

**Referencia desarrollada:** p. @consecuencia.

### b24 | B24 · ¿Qué significa que no exista una valuación que haga verdaderas las premisas y falsa la conclusión? | Consigna conservada del documento base

Significa que no existe contraejemplo para el argumento. Por definición, eso implica que el argumento es válido y que su conclusión es consecuencia semántica de sus premisas:

Γ ⊨ φ .

**Referencia desarrollada:** p. @consecuencia.