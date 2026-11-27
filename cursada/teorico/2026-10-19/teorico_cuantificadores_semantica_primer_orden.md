# Lógica — teórico (clase no identificada)
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | 2026-10-19 |
| Tipo | teorico |
| Docente | No identificado |
| Tema principal | Cuantificadores: reglas de inferencia y semántica (teoría de modelos) |
| Bibliografía mencionada | No identificado |
| Link a la ficha | No identificado |

## Objetivos de la clase
- Entender la motivación para introducir cuantificadores en el lenguaje lógico y comparar su expresividad con la lógica proposicional.
- Analizar las reglas de inferencia para $\exists$ y $\forall$, con énfasis en las restricciones (parámetros frescos, arbitrariedad).
- Introducir la semántica de primer orden: estructuras $M=(D,I)$, interpretaciones de constantes, predicados y relaciones, y definición de verdad en un modelo.
- Diferenciar modelos por sustitución y modelos por asignación y explicar por qué la segunda es más general.
- Vincular estas ideas con nociones de satisfacibilidad, validez, conteo infinito, cardinalidades (Cantor) y límites de la expresividad computacional (Church–Turing).

## Mapa conceptual
| Tema | Relación | Nota |
|---|---|---|
| Cuantificadores ($\forall$, $\exists$) | Extienden la lógica proposicional | Permiten hablar de dominios finitos e infinitos |
| Reglas de inferencia | Sintaxis/prueba | Introducción y eliminación de $\forall$ y $\exists$ con condiciones de frescura |
| Modelo/estructura $M=(D,I)$ | Semántica | Interpreta constantes, predicados y relaciones como objetos y subconjuntos de $D$ |
| Modelos por sustitución vs por asignación | Alternativas semánticas | Sustitución usa nombres; asignación usa funciones que mapean variables a elementos de $D$ |
| Cardinalidad y Cantor | Límite ontológico/epistemológico | Hay más objetos que nombres; conjuntos no numerables; no hay dominio universal |
| Computabilidad (recursividad, Church–Turing) | Implicación práctica | Capacidad expresiva y límites para formalizar algoritmos y funciones |

## Desarrollo
### 1. Cuantificadores: motivación y uso
#### Definición o idea central
La lógica proposicional no permite cuantificar sobre objetos del mundo (por ejemplo, "todos los teoremas" o "alguno de los enunciados que dice el Papa"). Los cuantificadores introducen la posibilidad de afirmar propiedades sobre todos o algunos elementos de un dominio, incluso cuando ese dominio es infinito o desconocido en extensión.

#### Ejemplo trabajado en clase
Ejemplo intuitivo: "Todo lo que dice el Papa es verdadero." No necesitamos listar las enunciaciones del Papa; con un cuantificador podemos hacer la aserción general que cuantifica sobre las enunciaciones relevantes (o sobre los enunciados que satisfacen cierta condición). Otro ejemplo: "Todos los teoremas de cierta teoría son verdaderos" — hay, en general, infinitos teoremas, por lo que no es reducible a una conjunción finita.

#### Aclaración importante
La introducción de cuantificadores permite hablar de objetos no nombrados y de dominios infinitos; por eso la lógica de primer orden no es reducible a la lógica proposicional mediante conjunciones o disyunciones infinitarias en general.

### 2. Reglas sintácticas: introducción y eliminación de cuantificadores
#### Idea central
Se presentaron las cuatro reglas básicas: $\exists$-introducción, $\exists$-eliminación, $\forall$-introducción y $\forall$-eliminación, con especial atención a las condiciones de aplicación de $\exists$-eliminación y $\forall$-introducción.

#### Restricciones para $\exists$-eliminación y $\forall$-introducción
La regla de $\exists$-eliminación (también llamada eliminación del existencial) funciona introduciendo un parámetro nuevo (un término $a$) que representa un individuo supuesto que satisface $\varphi$; se deriva una conclusión $\psi$ en un subprueba dependiente de la suposición $\varphi(a)$ y luego se descarga la suposición para concluir $\psi$, pero con la condición de que el parámetro elegido no ocurra en premisas no dischargadas, ni en la conclusión a generalizar como universal, ni en las hipótesis del derivación que se quiere conservar. Similarmente, para aplicar $\forall$-introducción y pasar de un caso particular $\varphi(a)$ a $\forall x\,\varphi(x)$, $a$ debe ser arbitrario (no puede ser un término que figure en las premisas ni derivado por elección dependiente de una suposición que no ha sido cancelada).

#### Ejemplo pedagógico (triángulo / Pitágoras)
Se utilizó la metáfora de probar el teorema de Pitágoras: probarlo sobre un triángulo dibujado en la pizarra no equivale a probarlo para cualquier triángulo; la prueba general exige un "triángulo arbitrario" — esto demuestra la necesidad de usar parámetros arbitrarios cuando se quiere universalizar.

#### Aclaración formal breve
Intuición de por qué no se puede pasar de $\exists x\,\varphi(x)$ a $\forall x\,\varphi(x)$: de que exista algún individuo con la propiedad no se sigue que todos la tengan; la inferencia sólo sería lícita si se introduce primero un parámetro arbitrario y se demuestra $\varphi$ sin depender de características particulares del individuo elegido.

### 3. Semántica: estructuras, interpretación y verdad en un modelo
#### Definición o idea central
Una estructura o modelo de primer orden es un par $M=(D,I)$ donde $D$ es un dominio no vacío (conjunto de objetos) e $I$ es una función de interpretación que asigna a cada constante un elemento de $D$, a cada predicado monádico una extensión (subconjunto de $D$) y a cada predicado n-ario un conjunto de n-uplas ordenadas de $D$.

#### Formalización de verdad para cuantificadores (por asignación)
Con una función de asignación $s$ que mapea variables a elementos de $D$, definimos:
- $M,s\models \exists x\,\varphi$ iff existe $d\in D$ tal que $M,s[x\mapsto d]\models\varphi$.
- $M,s\models \forall x\,\varphi$ iff para todo $d\in D$ se tiene $M,s[x\mapsto d]\models\varphi$.

Estas condiciones contrastan con la presentación didáctica por sustitución, donde se supone que cada objeto del dominio tiene un nombre; la semántica por asignación es más general y necesaria cuando el dominio es grande o no hay nombres suficientes.

#### Interpretación de predicados y relaciones
- Un predicado monádico $P$ se interpreta como un subconjunto $I(P)\subseteq D$.
- Un predicado binario $R$ se interpreta como $I(R)\subseteq D\times D$ (con orden en las tuplas).
- Las constantes se interpretan como elementos de $D$: $I(c)\in D$.

#### Ejemplo de modelo/contramodelo
Se mostró cómo elegir un dominio que incluya al decano (constante $a$ interpretada por Ricardo) y otros individuos; una fórmula puede ser verdadera en un modelo y falsa en otro; para refutar la validez de un argumento hace falta construir un modelo que haga verdaderas todas las premisas y falsa la conclusión (contramodelo de argumento), no basta con mostrar un modelo que solo haga falsa la conclusión.

### 4. Substitucionalidad vs asignación; infinitud y nombrabilidad
#### Idea central
Modelos por sustitución suponen que hay nombres para todos los objetos del dominio (útil didácticamente en mundos finitos), mientras que los modelos por asignación usan funciones que mapean variables a elementos del dominio, lo cual es necesario cuando el dominio es infinito o cuando no hay nombres para todos los objetos.

#### Consecuencias prácticas
No siempre podemos reducir la semántica a sustituciones porque hay más objetos que nombres (argumento con cardinalidades). Esto conecta con Cantor y con límites en la capacidad de un lenguaje de nombrar todos los objetos.

### 5. Cardinalidad, Cantor y computabilidad (implicaciones)
#### Idea central
Se discutió la noción de infinitos numerables (enumerables) frente a infinitos no numerables (p. ej. reales entre 0 y 1), la demostración diagonal de Cantor como motivo por el cual hay más objetos que nombres y por qué no existe un "dominio universal" que contenga a todos los objetos sin incurrir en paradojas. Se vinculó esto con la teoría de funciones recursivas y Church–Turing: hay funciones (y problemas) no computables, lo que limita la formalización total mediante algoritmos.

#### Aclaración importante
Estas cuestiones muestran límites tanto para la semántica como para la computación: aunque el lenguaje formal permite cuantificar sobre vastos dominios, no todo conjunto de objetos puede ser "nombrado" o enumerado por una gramática finita; esto tiene efectos sobre qué modelos y qué verdades podemos representar explícitamente.

## Distinciones fundamentales
- verdad en un modelo / validez lógica (verdad en todos los modelos);
- forma (estructura lógica: reglas, sintaxis) / materia (contenido, predicados sobre un dominio);
- sintaxis (reglas de inferencia, derivaciones) / semántica (modelos, satisfacibilidad);
- lenguaje natural / lenguaje formal (precisión y posibilidad de cuantificar en dominios);
- lenguaje objeto / metalenguaje (cuando se habla de la lógica misma);
- razonamiento deductivo / no deductivo (énfasis: aquí se trabaja en lógica deductiva);
- modelos por sustitución / modelos por asignación.

## Ejemplos centrales de la clase
1) Enunciado: "Todo lo que dice el Papa es verdadero."  
   Concepto que ilustra: necesidad de cuantificadores para referir propiedades sobre colecciones posiblemente desconocidas o infinitas.  
   Análisis del docente: se puede formalizar con un universal que cuantifica sobre las afirmaciones relevantes; no es reducible a una conjunción finita.  
   Error frecuente: confundir la cuantificación sobre enunciados con cuantificación sobre individuos sin distinguir el dominio adecuado.

2) Enunciado: Prueba del teorema de Pitágoras para un triángulo arbitrario.  
   Concepto que ilustra: la condición de arbitrariedad necesaria para pasar del caso particular a uno universal (regla de $\forall$-introducción).  
   Análisis del docente: probarlo solo para el triángulo de la pizarra no basta; hay que argumentar sobre un triángulo genérico.

3) Enunciado: "Alguien aprobó el parcial." y razonar consecuencias.  
   Concepto que ilustra: uso de $\exists$-eliminación con un parámetro fresco y las limitaciones para generalizar.  
   Análisis del docente: al introducir un parámetro $a$ que representa 'alguien' no se puede usar $a$ si figura en premisas previas o para obtener un $\forall$ inapropiado.

4) Enunciado: Dominio con el decano y alumnos; fórmula conjuntiva que falla si el decano no es alumno.  
   Concepto que ilustra: construcción de modelos/contramodelos y la distinción entre satisfacibilidad y validez lógica.  
   Análisis del docente: para refutar la validez de un argumento se requiere un modelo que haga verdaderas todas las premisas y falsa la conclusión.

## Aspectos técnicos
- Notación: $\forall x\,\varphi(x)$, $\exists x\,\varphi(x)$; constantes $a,b,c$, variables $x,y,z$, predicados $P,Q,R$.  
- Estructura: $M=(D,I)$ donde $D\neq\varnothing$ y $I$ interpreta constantes y predicados.  
- Semántica formal (por asignación $s$):  
  $M,s\models P(t)$ según $I(P)$ y la interpretación de $t$.  
  $M,s\models \exists x\,\varphi$ iff $\exists d\in D:\ M,s[x\mapsto d]\models\varphi$.  
  $M,s\models \forall x\,\varphi$ iff $\forall d\in D:\ M,s[x\mapsto d]\models\varphi$.  
- Reglas sintácticas (esquema informal):  
  - $\exists$-Intro: de $\varphi(t)$ inferir $\exists x\,\varphi(x)$.  
  - $\exists$-Elim: de $\exists x\,\varphi(x)$, suponer $\varphi(a)$ con $a$ nuevo, derivar $\psi$, y concluir $\psi$ (si $a$ no aparece en $\psi$ ni en premisas no dischargadas).  
  - $\forall$-Elim: de $\forall x\,\varphi(x)$ inferir $\varphi(t)$.  
  - $\forall$-Intro: de $\varphi(a)$ concluir $\forall x\,\varphi(x)$ si $a$ es arbitrario y no figura en premisas ni en dependencias.  
- Condición de frescura: el término/constante introducida en una subprueba no debe ocurrir en premisas ni en la conclusión pretendida, para garantizar arbitrariedad.

## Alcance filosófico
La introducción de cuantificadores transforma el alcance ontológico y epistemológico de la lógica: permite formalizar afirmaciones sobre dominios infinitos y sobre objetos no nombrados, pero a la vez impone límites conceptuales (no todo lo que existe puede ser nombrado o enumerado). La semántica por asignación sostiene una concepción más ontológica (se cuantifica sobre objetos del dominio), mientras que la semántica por sustitución enfatiza un punto de vista lingüístico limitado. Cantor y la teoría de conjuntos muestran que no existe un dominio universal que contenga "todo", lo que tiene consecuencias metafísicas si se pretendiera formalizar afirmaciones sobre "todo lo que hay". Desde la perspectiva computacional, la relación con las funciones recursivas y el teorema de Church–Turing indica que hay límites a la computación y a la formalización algorítmica de todas las funciones o enunciados posibles.

## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| Introducción de cuantificadores y teoría de modelos | No identificado |
| Cardinalidad y Cantor, funciones recursivas | No identificado |

## Qué conviene saber después de esta clase
- [ ] Saber formalizar en primer orden enunciados que cuantifican sobre objetos y relaciones.  
- [ ] Dominar la aplicación de $\forall$-eliminación y $\exists$-introducción.  
- [ ] Comprender y aplicar la condición de frescura en $\exists$-eliminación y $\forall$-introducción.  
- [ ] Construir modelos básicos $M=(D,I)$ y evaluar fórmulas en ellos.  
- [ ] Distinguir satisfacibilidad de validez lógica (verdad en algún modelo vs en todos los modelos).  
- [ ] Entender la diferencia entre semántica por sustitución y por asignación.  
- [ ] Conocer la idea básica del argumento diagonal de Cantor y su implicación para nombrabilidad.  
- [ ] Relacionar la expresividad del lenguaje con nociones de computabilidad (funciones recursivas).  
- [ ] Practicar ejercicios de contramodelos para refutar argumentos.

## Errores frecuentes
- Confundir que $\exists x\,\varphi(x)$ permite deducir $\forall x\,\varphi(x)$.  
- Utilizar un parámetro elegido en $\exists$-eliminación que ya aparece en premisas o en la conclusión que se intenta obtener.  
- Tomar un ejemplo particular (triángulo en la pizarra) como prueba universal sin justificar arbitrariedad.  
- Creer que verdad en un modelo único implica validez lógica.  
- Confundir semántica por sustitución (nombres para todo) con semántica general por asignación.

## Preguntas de autoevaluación
1. ¿Por qué la lógica proposicional no basta para expresar "todos los teoremas" de una teoría?  
2. Indique formalmente la condición semántica que hace verdadera a $\forall x\,\varphi(x)$ en una estructura $M=(D,I)$.  
3. Explique la regla de $\exists$-eliminación y por qué exige un término fresco.  
4. ¿Qué diferencia hay entre una fórmula satisfacible y una fórmula lógicamente válida?  
5. ¿Qué limita la posibilidad de nombrar todos los objetos de un dominio usando constantes?  
6. ¿En qué sentido la semántica por sustitución es una simplificación y cuándo falla?  
7. Relacione la noción de función recursiva con la expresividad del lenguaje de primer orden.  
8. Explique con un ejemplo cómo construir un contramodelo para un argumento inválido.

## Síntesis final
La clase desarrolló, de manera integrada, la motivación tanto sintáctica como semántica para introducir cuantificadores en la lógica de primer orden y las consecuencias técnicas y filosóficas de esa extensión. En lo sintáctico se enfatizó que las reglas de inferencia para $\exists$ y $\forall$ no son simétricas y requieren condiciones de aplicación estrictas: la eliminación del existencial exige introducir un parámetro nuevo y manejarlo dentro de una subprueba para evitar generalizaciones indebidas; la introducción del universal exige que el término particular sea arbitrario y no dependa de supuestos o premisas en las que figure. La pedagogía hizo hincapié en ejemplos intuitivos —el Papa, los teoremas infinitos, la prueba del teorema de Pitágoras sobre un triángulo arbitario— para ilustrar la diferencia entre probar casos particulares y probar propiedades universales. En lo semántico se presentó la noción de estructura $M=(D,I)$, la interpretación de constantes y predicados como elementos y subconjuntos del dominio, y la definición de verdad para cuantificadores mediante funciones de asignación; esto contrastó con la semántica por sustitución, útil didácticamente en mundos finitos pero insuficiente en general. La discusión se amplió hacia cuestiones de infinitud y nombrabilidad: Cantor muestra que hay colecciones más grandes que los naturales, lo que implica que no hay suficientes nombres para todos los objetos y que no existe un dominio universal sin problemas. Finalmente, se vinculó la expresividad lógica con la teoría de la computación (funciones recursivas y Church–Turing): aunque el lenguaje de primer orden puede formalizar aritmética y relaciones, existen límites computacionales y semánticos que condicionan qué puede representarse o calcularse mediante algoritmos. En conjunto, la clase articuló reglas de inferencia, su justificación semántica y las consecuencias conceptuales para la lógica, la matemática y la computación.

## Glosario
| Término | Definición breve |
|---|---|
| dominio ($D$) | Conjunto no vacío de objetos sobre los que cuantificamos en un modelo. |
| estructura / modelo ($M=(D,I)$) | Par formado por dominio $D$ y función de interpretación $I$. |
| interpretación ($I$) | Función que asigna elementos a constantes y subconjuntos a predicados. |
| asignación ($s$) | Función que mapea variables a elementos de $D$ para evaluar fórmulas. |
| satisfacible | Fórmula verdadera en al menos un modelo. |
| válida / tautología lógica | Fórmula verdadera en todos los modelos posibles. |
| parámetro fresco | Término o constante introducida que no aparece en premisas ni en la conclusión objetivo. |
| semántica por sustitución | enfoque que interpreta cuantificadores mediante reemplazo por constantes/nombres. |
| semántica por asignación | enfoque que usa funciones que asignan elementos del dominio a variables. |
| cardinalidad | Medida del "tamaño" de un conjunto (ej.: numerable, no numerable). |
