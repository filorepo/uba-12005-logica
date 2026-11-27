



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">1</strong></p>



# **Gamut Comentarios de estudio**

Introducción a la lógica

19 comentarios completos, en el orden del documento. Compilación del 17 de septiembre de 2026.

## **Contenido**

- 1. 1.1 [Argumentos,](#page-1-0) argumentos válidos y esquemas de argumento
- 2. 1.2 Lógica y [significado](#page-10-0)
- 3. 1.3 [Constantes](#page-19-0) lógicas y sistemas lógicos
- 4. 1.4 Lógica y [lingüística](#page-22-0) antes del siglo XX
- 5. 1.5.1 Forma lógica versus forma [gramátical](#page-26-0)
- 6. 1.5.2 Filosofía del lenguaje [ordinario](#page-29-0)
- 7. 1.5.3 [Lingüística](#page-31-0) y filosofía
- 8. 1.6 [Lenguajes](#page-33-0) formales
- 9. 2.1 Conectivas [veritativo-funcionales](#page-38-0)
- 10. 2.2 [Conectivas](#page-41-0) y tablas de verdad
- 11. 2.3 [Fórmulas](#page-50-0)
- 12. 2.4 [Funciones](#page-62-0)
- 13. 2.5 La semántica de la lógica [proposicional](#page-69-0)
- 14. 2.6 [Funciones](#page-84-0) de verdad
- 15. 2.7 Conectivas coordinantes y [subordinantes](#page-97-0)
- 16. 4.1 [Argumentos](#page-111-0) y esquemas de argumento
- 17. 4.2.1 Validez [semántica](#page-121-0)
- 18. 4.3 [Deducción](#page-136-0) Natural: un enfoque sintáctico de la inferencia
- 19. 4.4 Corrección y [completitud](#page-163-0)



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">2</strong></p>



#### <span id="page-1-0"></span>1.1 Argumentos, argumentos válidos y esquemas de argumento

# **1.1 Argumentos, argumentos válidos y esquemas de argumento — Resumen didáctico**

## **1. ¿Qué estudia la lógica?**

La lógica puede entenderse como la **ciencia del razonamiento**. En particular, estudia los **argumentos** y trata de determinar:

**¿Qué hace que un argumento sea válido?**

La idea central del capítulo es que la validez no depende del tema del que hablamos, sino fundamentalmente de la **forma del razonamiento**.

## **2. ¿Qué es un argumento?**

Un **argumento** es una secuencia de oraciones dividida en:

**Premisas:** las razones o puntos de partida. **Conclusión:** aquello que se pretende obtener a partir de las premisas.

Por ejemplo:

Juan vendrá o María vendrá. Juan no vendrá. **Por lo tanto, María vendrá.**

Tenemos:

| Función    | Oración                    |
|------------|----------------------------|
| Premisa 1  | Juan vendrá o María vendrá |
| Premisa 2  | Juan no vendrá             |
| Conclusión | María vendrá               |

# **3. ¿Qué significa que un argumento sea válido?**

Esta es la idea **más importante** de la sección:

Un argumento es **válido** cuando **no puede ocurrir que todas sus premisas sean verdaderas y su conclusión sea falsa**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">3</strong></p>



**Si todas las premisas fueran verdaderas, entonces necesariamente la conclusión tendría que ser verdadera.**

Por ejemplo:

- 1. Juan viene o María viene.
- 2. Juan no viene.
- 3. ∴ María viene.

Supongamos que 1 y 2 son verdaderas. Si Juan no viene, pero es verdad que al menos uno de los dos viene, entonces necesariamente tiene que venir María.

Por eso el argumento es válido.

### **Regla mental fundamental**

Cuando tengas que pensar en **validez**, preguntate:

**¿Podrían ser verdaderas todas las premisas y, al mismo tiempo, falsa la conclusión?**

**Sí** → argumento **inválido**. **No** → argumento **válido**.

Esta idea va a reaparecer constantemente en lógica.

# **4. Validez ≠ verdad**

Es fundamental separar dos conceptos:

**Verdad/falsedad** → propiedad de las **oraciones**. **Validez/invalidez** → propiedad de los **argumentos**.

Por eso no debemos decir:

❌ "Este argumento es verdadero."

![](.assets/gamut_comentarios/_page_2_Picture_15.jpeg)

Sino:

![](.assets/gamut_comentarios/_page_2_Picture_17.jpeg)

✅ "Este argumento es válido."

Y tampoco:

![](.assets/gamut_comentarios/_page_2_Picture_20.jpeg)

❌ "Esta premisa es válida."

Sino:

![](.assets/gamut_comentarios/_page_2_Picture_23.jpeg)



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">4</strong></p>



## **5. Un argumento puede ser válido aunque sus premisas sean falsas**

El texto da este ejemplo:

- 1. Todos los peces son mamíferos.
- 2. Moby Dick es un pez.
- 3. ∴ Moby Dick es un mamífero.

Las premisas son falsas en el mundo real.

Pero el argumento es **válido**.

¿Por qué?

Porque **si imagináramos que las premisas fueran verdaderas**, entonces la conclusión tendría necesariamente que ser verdadera.

Su estructura es:

Todos los P son Q. a es P. ∴ a es Q.

No existe una situación en la cual ambas premisas sean verdaderas y la conclusión sea falsa.

# **6. Premisas y conclusión verdaderas tampoco garantizan validez**

El caso inverso también es importante.

Consideremos:

- 1. Todos los caballos son mamíferos.
- 2. Todos los caballos son vertebrados.
- 3. ∴ Todos los mamíferos son vertebrados.

En nuestro mundo las tres oraciones son verdaderas.

Pero el argumento es **inválido**.

¿Por qué?

Porque la conclusión no se sigue necesariamente de las premisas.

Las premisas sólo hablan de los **caballos**. No proporcionan información suficiente acerca de **todos los mamíferos**.

Podríamos imaginar un mundo donde:

todos los caballos sean mamíferos; todos los caballos sean vertebrados; pero exista algún otro mamífero que no sea vertebrado.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">5</strong></p>



Premisa 1 = V Premisa 2 = V Conclusión = F

Por lo tanto, encontramos una situación con:

**todas las premisas verdaderas + conclusión falsa**

Y eso basta para demostrar que el argumento es inválido.

# **7. Entonces, ¿de qué depende la validez?**

Principalmente de la **forma lógica** del argumento.

Consideremos nuevamente:

Juan viene o María viene. Juan no viene. ∴ María viene.

Ahora cambiemos Juan por Pedro:

Pedro viene o María viene. Pedro no viene. ∴ María viene.

Sigue siendo válido.

Incluso podemos cambiar completamente el contenido:

Llueve o hace frío. No llueve. ∴ Hace frío.

También es válido.

Esto muestra que "Juan", "María", "fiesta", "lluvia", etc., no son responsables de la validez.

Lo importante es la estructura:

A o B No A ∴ B

# **8. Esquemas de argumento**

Un **esquema de argumento** representa la estructura común de muchos argumentos concretos.

Por ejemplo:

A o B No A ∴ B



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">6</strong></p>



Podemos sustituirlas:

A = Llueve B = Hace frío

y obtenemos:

Llueve o hace frío. No llueve. ∴ Hace frío.

O:

A = Juan estudia B = Juan trabaja

obtenemos:

Juan estudia o Juan trabaja. Juan no estudia. ∴ Juan trabaja.

Como **cualquier sustitución** de A y B conserva la validez, tenemos un **esquema de argumento válido**.

## **9. No todas las palabras tienen la misma importancia lógica**

El texto muestra que podemos cambiar:

Juan → Pedro fiesta → reunión María → Ana

y la validez se conserva.

Pero no podemos cambiar arbitrariamente expresiones como:

**o no si... entonces todos algunos ninguno**

Estas expresiones determinan la **estructura lógica**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">7</strong></p>



A o B No A ∴ B

Pero si reemplazamos o por si, obtenemos algo como:

A si B No A ∴ B

y esa estructura ya no garantiza la conclusión.

Por lo tanto, la forma lógica no es simplemente la disposición gráfica de las oraciones: también importa el **significado lógico de las expresiones** que las conectan.

# **10. Dos tipos de estructuras que aparecen en el texto**

El capítulo anticipa dos grandes áreas.

## **Lógica proposicional**

Estudia estructuras formadas mediante oraciones y conectivas como:

no o y si... entonces

Ejemplo:

A o B No A ∴ B

Más adelante esto se formalizará aproximadamente como:

### **Lógica de predicados**

También podemos estudiar estructuras que involucran expresiones como:

todos algunos ninguno propiedades individuos

*A* ∨ *B* ¬*A* ∴ *<sup>B</sup>*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">8</strong></p>



Todos los P son Q. a es P. ∴ a es Q.

Ejemplo concreto:

Todos los perros son animales. Fido es un perro. ∴ Fido es un animal.

Aquí la validez depende, entre otras cosas, del significado lógico de **"todos"**.

# **11. ¿Por qué estudiar esquemas y no solamente argumentos concretos?**

Porque los esquemas permiten **abstraer el contenido irrelevante**.

En lugar de estudiar individualmente:

Juan viene o María viene. Juan no viene. ∴ María viene.

y después:

Llueve o hace frío. No llueve. ∴ Hace frío.

y después miles de ejemplos similares, estudiamos directamente:

A o B No A ∴ B

Si demostramos que este esquema es válido, hemos explicado simultáneamente la validez de **todos los argumentos que poseen esa forma**.

Ese es uno de los objetivos fundamentales de la lógica formal.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">9</strong></p>



## **12. Mapa conceptual de la sección**

![](.assets/gamut_comentarios/_page_8_Diagram_1.jpeg)

La validez, además:

NO depende de │ ├── que las premisas sean de hecho verdaderas ├── que la conclusión sea de hecho verdadera └── el tema concreto del argumento SÍ depende de │ └── su FORMA LÓGICA │ ▼ ESQUEMA DE ARGUMENTO

## **La idea que conviene memorizar**

Si tuvieras que quedarte con **una sola oración** de toda esta sección, sería:

**Un argumento es válido si es imposible que todas sus premisas sean verdaderas y su conclusión sea falsa.**

Y con una segunda:

**La validez depende de la forma lógica del argumento, no de que sus premisas sean efectivamente verdaderas.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">10</strong></p>



Estas dos ideas son la base de prácticamente todo lo que viene después: consecuencia lógica, tablas de verdad, esquemas válidos y, posteriormente, deducción natural.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">11</strong></p>



# <span id="page-10-0"></span>**1.2 Lógica y significado — Resumen didáctico**

## **1. La idea central: la lógica también estudia significado**

En la sección anterior vimos que la **validez** de un argumento depende de su **forma lógica**.

Ahora aparece una idea nueva:

La forma lógica depende, en buena medida, del **significado de ciertas expresiones**.

Por ejemplo, consideremos:

De ahí podemos inferir:

y también:

Esto es válido precisamente por lo que significa **"y"**.

Por ejemplo:

Juan estudia **y** trabaja. ∴ Juan estudia.

Entender el significado lógico de **"y"** implica saber que si A y B es verdadera, entonces A tiene que ser verdadera.

Por eso, cuando la lógica estudia qué inferencias permite una expresión, está estudiando **una parte de su significado**.

# **2. Significado y consecuencia lógica**

El concepto central que conecta lógica y significado es el de **consecuencia lógica**.

Decimos que:

Una oración **B es consecuencia lógica de A** cuando no puede ser verdadera A y falsa B.

Por ejemplo:

*A* ∧ *B*

*A*

*B*

*A* ∧ *B*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">12</strong></p>



El símbolo:

se lee:

**"es consecuencia lógica de"**

Así:

significa:

A es consecuencia lógica de A ∧ B.

Es decir, toda situación en la que A ∧ B sea verdadera será también una situación en la que A sea verdadera.

# **3. La verdad permite definir la consecuencia lógica**

El texto anticipa algo que después será muy importante:

La consecuencia lógica puede definirse mediante la noción de **verdad**.

La idea es:

cuando **no existe ninguna situación** en la cual todas las premisas de sean verdaderas y sea falsa. Por ejemplo: Γ *φ*

porque no podemos encontrar una valuación donde simultáneamente:

y

Esto conecta directamente con las **tablas de verdad** que estás viendo después en lógica proposicional.

*A* ∧ *B* ⊨ *A*

⊨

*A* ∧ *B* ⊨ *A*

Γ ⊨ *φ*

*p* ∨ *q*, ¬*p* ⊨ *q*

*p* ∨ *q* = *V*

¬*p* = *V*

*q* = *F*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">13</strong></p>



# **4. La lógica no estudia cualquier aspecto del significado**

Esto es importante.

Cuando la lógica estudia:

Juan estudia y María trabaja.

no le interesa especialmente qué significan:

Juan María estudiar trabajar

Le interesa fundamentalmente la estructura:

Es decir, abstrae el contenido concreto y estudia cómo funcionan ciertas expresiones lógicas.

Por ejemplo:

| Expresión      | Función aproximada |
|----------------|--------------------|
| y              | conjunción         |
| o              | disyunción         |
| no             | negación           |
| si... entonces | condicional        |
| todos          | cuantificación     |
| algunos        | cuantificación     |

Por eso la lógica puede estudiar estructuras generales independientemente del tema del que hablan las oraciones.

# **5. Sintaxis y semántica**

Esta sección introduce indirectamente una distinción fundamental.

### **Sintaxis**

Estudia **cómo están construidas** las expresiones.

Por ejemplo:

*A* ∧ *B*

*p* ∧ *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">14</strong></p>



Estudia **qué significan** esas expresiones y bajo qué condiciones son verdaderas.

Por ejemplo, semánticamente:

es verdadera **si y sólo si**:

y

Por eso el texto dice que:

la lógica proporciona **interpretaciones semánticas de operaciones sintácticas**.

En términos simples:

**La sintaxis nos dice cómo construir una expresión; la semántica nos dice cómo interpretar esa construcción.**

## **6. El principio de composicionalidad**

Esta es probablemente la idea teórica **más importante de la sección**.

El texto introduce el:

### **Principio de composicionalidad del significado**

Tradicionalmente asociado a Gottlob Frege.

La idea es:

**El significado de una expresión compleja depende del significado de sus partes y de la manera en que esas partes están combinadas.**

Por ejemplo:

Para determinar su significado necesitamos:

- 1. el significado de ;
- 2. el significado de ;
- 3. el significado de ;
- 4. saber cómo están combinados. *p q* ∧

*p* ∧ *q*

*p* = *V*

*q* = *V*

*p* ∧ *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">15</strong></p>



Juan estudia **y** María trabaja.

se construye a partir de:

Juan estudia + María trabaja + y

La oración completa no tiene un significado completamente independiente: su significado se construye **composicionalmente** a partir de esos elementos.

# **7. ¿Por qué esto es importante?**

Porque permite estudiar sistemáticamente oraciones muy complejas.

Por ejemplo:

No necesitamos memorizar el significado de toda esta fórmula como una unidad.

Podemos construirlo progresivamente:

p q \ / p ∧ q r │ ¬r s \ / ¬r ∨ s ↓ (p ∧ q) → (¬r ∨ s)

Cada operación toma expresiones más simples y construye una expresión más compleja cuyo significado depende de ellas.

Esto explica también por qué en lógica se trabaja tanto con **árboles constructivos** y **subfórmulas**.

#### **8. La lógica puede extenderse más allá de "y" , "o" , "no"**

La lógica no tiene por qué limitarse a las conectivas básicas.

También puede estudiar otras expresiones.

(*p* ∧ *q*) → (¬*r* ∨ *s*)



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">16</strong></p>



Juan **siempre** estudia.

Juan estudió **antes de** cenar.

#### **Expresiones modales**

Expresiones relacionadas con:

necesidad; posibilidad.

Por ejemplo:

Es **posible** que llueva.

Es **necesario** que ocurra X.

Esto dará lugar a sistemas como la **lógica modal** y la **lógica temporal**.

# **9. Oraciones declarativas y no declarativas**

Tradicionalmente, la lógica se concentra en **oraciones declarativas**.

Son aquellas que pueden ser:

Por ejemplo:

Buenos Aires está en Argentina.

Es verdadera.

Buenos Aires está en Japón.

Es falsa.

Pero una pregunta como:

¿Buenos Aires está en Argentina?

no parece ser ni verdadera ni falsa.

Por eso las preguntas tradicionalmente quedaron fuera del estudio lógico clásico.

*V* o *F*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">17</strong></p>



No existe una razón de principio para que la lógica estudie solamente oraciones declarativas.

También podemos investigar relaciones semánticas entre preguntas.

Por ejemplo:

¿Juan y María están caminando?

y:

¿Juan está caminando?

Existe una relación entre ambas preguntas comparable, en cierto sentido, con la relación entre:

Juan y María están caminando.

y:

Juan está caminando.

Por lo tanto, las herramientas semánticas de la lógica pueden extenderse también a **expresiones no declarativas**.

# **11. Lógica y lingüística**

Todo esto explica por qué existe una relación muy estrecha entre:

La lógica ayuda a la lingüística a explicar formalmente:

qué significan ciertas expresiones; cómo se combinan sus significados; qué relaciones existen entre los significados de diferentes oraciones; cómo el significado de una oración compleja surge del significado de sus componentes.

Por eso la lógica no es solamente una herramienta para determinar si un argumento es válido.

También proporciona una **teoría formal del significado**.

# **12. Semántica vs. metalógica**

Finalmente, el libro aclara cuál será su enfoque.

Se concentrará principalmente en la:

Loˊgica⟷Semaˊntica⟷Lingu¨ˊıstica



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">18</strong></p>



Cómo se interpretan las expresiones y qué relaciones de significado existen entre ellas.

En cambio, prestará menos atención a la:

## **Metalógica**

La **metalógica** estudia matemáticamente los propios sistemas lógicos.

Es decir, en vez de usar un sistema lógico para analizar argumentos, toma **al propio sistema lógico como objeto de estudio**.

Más adelante aparecen cuestiones metalógicas como completitud, consistencia, decidibilidad, etc.

# **Mapa conceptual**

LÓGICA │ ├── estudia VALIDEZ │ │ ↓ │ CONSECUENCIA LÓGICA │ │ Premisas ⊨ Conclusión │ └── para hacerlo debe estudiar │ ↓ SIGNIFICADO │ ├── conectivas │ ├── y │ ├── o │ ├── no │ └── si... entonces │ ├── cuantificadores │ ├── todos │ ├── algunos │ └── ninguno │ └── cómo se combinan significados │ ↓ PRINCIPIO DE COMPOSICIONALIDAD

## **Lo esencial para memorizar**

**1. Lógica y significado están relacionados:** la validez de muchos argumentos depende del significado de expresiones como **"y"**, **"o"**, **"no"** y **"todos"**.

### **2. Consecuencia lógica:**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">19</strong></p>



#### **3. Sintaxis vs. semántica:**

**Sintaxis = cómo se construyen las expresiones. Semántica = cómo se interpretan/significan.**

#### **4. Principio de composicionalidad:**

**El significado de una expresión compleja se construye a partir del significado de sus partes y de cómo están combinadas.**

Este último principio va a ser especialmente importante cuando entren de lleno en lógica proposicional: explica por qué podemos calcular el valor de verdad de una fórmula compleja paso a paso a partir de los valores de verdad de sus subfórmulas.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">20</strong></p>



# <span id="page-19-0"></span>**1.3 Constantes lógicas y sistemas lógicos — Resumen**

## **1. No existe una única lógica**

No hay un sistema lógico que estudie **todos los argumentos posibles**. Existen distintos **sistemas lógicos**, cada uno interesado en determinados tipos de expresiones y argumentos.

Por ejemplo:

|        | Sistema       | Qué          | estudia      | principalmente          |
|--------|---------------|--------------|--------------|-------------------------|
| Lógica | proposicional | y , o , no   | , si...      | entonces , si y sólo si |
| Lógica | de predicados | lo anterior  | +            | todos , algunos         |
| Lógica | modal         |              | posiblemente | , necesariamente        |
| Lógica | temporal      | siempre      | , alguna     | vez , será , fue        |
| Lógica | epistémica    | conocimiento | y            | creencia                |
| Lógica | deóntica      | obligación   | y            | permiso                 |

## **2. ¿Qué son las constantes lógicas?**

Las **constantes lógicas** son las expresiones cuyo significado permanece fijo dentro de un sistema y que determinan la **estructura lógica** de los argumentos.

Por ejemplo:

Juan estudia **o** trabaja. Juan **no** estudia. Por lo tanto, trabaja.

Su estructura es:

La validez depende de **"o"** y **"no"**, no de Juan, estudia o trabaja.

Por eso hay que distinguir:

**Constantes lógicas:** y, o, no, si... entonces, todos, etc. **Contenido descriptivo:** perro, mamífero, fiesta, avión, etc.

La lógica se interesa principalmente por la **estructura**, no por el contenido concreto.

*p* ∨ *q*

¬*p*

∴ *<sup>q</sup>*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">21</strong></p>



## **3. Lógica proposicional y lógica de predicados**

La **lógica proposicional** utiliza como constantes:

no y o si... entonces si y sólo si

Por ejemplo:

La **lógica de predicados** agrega expresiones cuantificadoras como:

todos algunos

Esto permite analizar estructuras como:

Todos los P son Q. a es P. Por lo tanto, a es Q.

## **4. Un sistema lógico también depende de la interpretación**

Dos sistemas pueden utilizar las **mismas constantes** pero interpretarlas de manera diferente.

Por ejemplo:

lógica proposicional **clásica**; lógica proposicional **intuicionista**.

Por eso:

**Sistema lógico = constantes lógicas + interpretación de esas constantes.**

## **5. Otros sistemas lógicos**

La lógica puede incorporar nuevas expresiones como constantes:

**Modal:** posibilidad y necesidad. **Temporal:** pasado, futuro, siempre, nunca. **Epistémica:** saber y creer. **Deóntica:** obligación y permiso.

El conjunto de posibles constantes lógicas es, por lo tanto, **abierto**.

*p* → *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">22</strong></p>



Pero no cualquier palabra sirve: una constante lógica debe tener un papel **estructural** en los argumentos. Si estudiáramos solamente términos como perro, rojo o avión, estaríamos describiendo el mundo más que estudiando formas de razonamiento.

## **Lo esencial**

**Una constante lógica es una expresión que contribuye a determinar la validez por la forma del argumento, no por su contenido particular.**

Y la idea central de toda la sección:

**Cada sistema lógico se caracteriza por las constantes lógicas que utiliza y por la interpretación que les da.**

Esto explica por qué existen distintas lógicas: **proposicional, de predicados, modal, temporal, epistémica, deóntica, etc.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">23</strong></p>



# <span id="page-22-0"></span>**1.4 Lógica y lingüística antes del siglo XX — Resumen**

## **1. Aristóteles y el nacimiento de la lógica**

La lógica como disciplina sistemática comienza con **Aristóteles**, quien desarrolló la **lógica silogística**.

Un **silogismo** es una inferencia formada por dos premisas y una conclusión. Por ejemplo:

Todos los hombres son mortales. Sócrates es hombre. Por lo tanto, Sócrates es mortal.

La lógica aristotélica se concentraba especialmente en expresiones cuantificadoras como **"todo"** y **"alguno"**, y en estructuras del tipo:

Todo A es B.

Sin embargo, su sistema tenía una limitación importante: sólo podía manejar adecuadamente formas relativamente simples de cuantificación.

## **2. Los estoicos y las conectivas**

Los **estoicos** desarrollaron sistemáticamente otro tipo de razonamiento: aquel cuya validez depende de conectivas como **"si... entonces"**.

Un ejemplo fundamental es el **Modus Ponens**:

Si A, entonces B. A. Por lo tanto, B.

También estudiaron cuestiones semánticas como la **verdad** y paradojas como la del mentiroso:

"Esta oración es falsa."

Si es verdadera, entonces es falsa; pero si es falsa, entonces parece ser verdadera.

Muchos siglos después, **Tarski** relacionaría este problema con la necesidad de distinguir entre **lenguaje objeto** y **metalenguaje**.

## **3. Lógica y gramática en la Antigüedad**

Aristóteles también fue importante para el desarrollo de la lingüística. Aparecen en su obra distinciones que luego serán fundamentales para la gramática, especialmente:

sujeto / predicado; nombres; verbos;



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">24</strong></p>



Posteriormente, **Dionisio de Tracia** desarrolló una clasificación gramatical sorprendentemente cercana a la actual: sustantivo, verbo, pronombre, preposición, adverbio, conjunción, etc.

## **4. La lógica medieval**

Durante la Edad Media se desarrollaron teorías muy sofisticadas sobre el lenguaje y el significado.

Una distinción especialmente importante que heredamos de los escolásticos es:

### **Uso**

Amsterdam es una ciudad.

Amsterdam se usa para referirse a la **ciudad**.

## **Mención**

*Amsterdam* tiene nueve letras.

Aquí hablamos de la **palabra** "Amsterdam".

Esta es la distinción moderna entre **uso y mención**.

Los medievales también estudiaron problemas de **cuantificación múltiple**, por ejemplo la diferencia entre:

Alguien es visto por todos.

y

Todos ven a alguien.

No significan lo mismo. El segundo no implica que exista **una única persona** vista por todos.

## **5. Leibniz: convertir el razonamiento en cálculo**

Un gran antecedente de la lógica moderna fue **Leibniz**.

Su proyecto consistía en crear un **lenguaje simbólico universal**, libre de las ambigüedades del lenguaje natural, que permitiera resolver razonamientos mediante cálculos.

Su famosa idea era:

Ante una discusión, en lugar de seguir debatiendo, podríamos decir **"calculemus"**: calculemos.

Aunque su proyecto completo era demasiado ambicioso, anticipó dos características centrales de la lógica moderna:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">25</strong></p>



**lenguaje simbólico + cálculo formal de la validez.**

## **6. Frege y el nacimiento de la lógica moderna**

El gran salto ocurre con **Gottlob Frege**, especialmente con su *Begriffsschrift* de **1879**.

Frege supera varias limitaciones de la lógica aristotélica y desarrolla las bases de la **lógica de predicados moderna**.

Una innovación importante consiste en reconocer no sólo propiedades:

Juan es alto.

sino también **relaciones**:

Juan ama a María.

Aquí tenemos dos individuos relacionados:

Juan — ama — María.

Esto permite representar estructuras mucho más complejas que los antiguos esquemas sujeto-predicado.

## **7. Frege y la composicionalidad**

Otra idea fundamental de Frege es que una oración compleja debe construirse **paso a paso**.

Por ejemplo:

Todos miran a alguien.

puede pensarse a partir de:

Juan mira a José.

Luego:

Juan mira a alguien.

Y finalmente:

Todos miran a alguien.

Esto permite que la **semántica siga paralelamente a la sintaxis**: interpretamos primero las partes simples y luego construimos sistemáticamente el significado de la expresión compleja.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">26</strong></p>



**El significado de una expresión compleja se construye a partir del significado de sus componentes y de cómo están combinados.**

## **Esquema histórico**

ARISTÓTELES ↓ Silogismos y cuantificadores "todo", "alguno" ↓ ESTOICOS ↓ Conectivas "si... entonces" ↓ EDAD MEDIA ↓ Semántica + uso/mención + problemas de cuantificación ↓ LEIBNIZ ↓ Ideal de un lenguaje simbólico y razonamiento como cálculo ↓ FREGE (1879) ↓ Lógica de predicados moderna + cuantificación múltiple + relaciones + composicionalidad

## **Lo esencial**

La historia que presenta el texto puede entenderse como una progresiva ampliación de lo que la lógica puede analizar:

**Aristóteles** sistematiza los silogismos → los **estoicos** desarrollan la lógica de las conectivas → los **medievales** profundizan en semántica y cuantificación → **Leibniz** imagina el razonamiento como cálculo simbólico → **Frege** construye las bases de la lógica moderna.

El punto decisivo es **Frege**: su lógica de predicados permite integrar conectivas, propiedades, relaciones y múltiples cuantificadores dentro de un único sistema formal.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">27</strong></p>



# <span id="page-26-0"></span>**1.5.1 Forma lógica vs. forma gramatical — Resumen**

## **1. La tesis de Russell: el lenguaje puede engañarnos**

A comienzos del siglo XX, **Bertrand Russell** desarrolla una idea fundamental:

**La forma gramatical visible de una oración no siempre coincide con su verdadera forma lógica.**

El lenguaje natural puede hacernos creer que dos oraciones tienen la misma estructura cuando, lógicamente, funcionan de manera diferente.

Por eso, una tarea del análisis lógico y filosófico consiste en descubrir la **forma lógica subyacente** detrás de la forma gramatical superficial.

## **2. El problema de las cosas que "no existen"**

Un ejemplo clásico es:

#### **Pegaso no existe.**

Podría razonarse:

"Si digo que Pegaso no existe, estoy hablando de Pegaso. Entonces parece que tiene que haber alguna cosa llamada Pegaso para poder afirmar que no existe."

Esto es lo que el texto llama **"la barba de Platón"**.

Russell considera que el problema surge porque nos dejamos engañar por la gramática. No necesitamos aceptar que existe una extraña entidad llamada "Pegaso que no existe".

Algo similar ocurre con:

**El actual rey de Francia no existe.**

Gramaticalmente, parece que el actual rey de Francia funciona como un nombre. Pero Russell sostiene que su **forma lógica** realmente afirma o niega que exista un individuo que satisfaga determinada descripción.

Así evita comprometernos con la existencia de objetos inexistentes.

## **3. Forma superficial vs. forma lógica**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">28</strong></p>



**Forma gramatical o superficial:** cómo aparece construida la oración en el lenguaje natural. **Forma lógica:** la estructura que realmente determina su significado y las inferencias que permite.

Por eso:

**Dos oraciones gramaticalmente parecidas pueden tener estructuras lógicas muy diferentes.**

Esta idea tendrá enorme influencia sobre la **filosofía analítica** y el **positivismo lógico**.

## **4. El positivismo lógico**

El **positivismo lógico**, desarrollado especialmente durante la década de 1920, fue un movimiento empirista y fuertemente crítico de la metafísica.

Sostenía que la filosofía debía ayudar a distinguir las afirmaciones con sentido de aquellas que sólo **parecen** tenerlo.

Utilizó principalmente dos estrategias:

## **Criterio de verificabilidad**

Una proposición tendría sentido sólo si existe alguna forma de **verificarla empíricamente**.

El criterio terminó siendo abandonado porque también dejaba afuera muchas afirmaciones científicas legítimas.

## **Incorrección gramatical**

**Carnap** sostuvo que algunas afirmaciones aparentemente correctas son en realidad **pseudoafirmaciones**.

Ejemplo:

#### **César es un número primo.**

La oración parece gramaticalmente correcta, pero combina categorías incompatibles:

César → persona. ser primo → propiedad de números.

El texto señala que actualmente sería más natural considerar esto un **problema semántico**, no meramente sintáctico.

## **5. Carnap y el problema de la metafísica**

Carnap aplicó este análisis a expresiones metafísicas, criticando especialmente formulaciones de **Heidegger** acerca de "la nada".

Su idea era que el lenguaje natural permite construir expresiones que parecen significativas debido a su forma gramatical, aunque su estructura lógica o semántica sea problemática.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">29</strong></p>



**lenguajes artificiales formalmente rigurosos**, donde este tipo de confusiones no pudiera producirse.

La lógica era la herramienta fundamental para construirlos.

## **6. Consecuencia histórica**

Esta desconfianza hacia el lenguaje natural hizo que durante un período muchos lógicos se concentraran más en **lenguajes formales artificiales** que en analizar el lenguaje cotidiano.

Una excepción importante fue **Hans Reichenbach**, quien en 1947 volvió a aplicar herramientas de la lógica al análisis del lenguaje natural, especialmente a fenómenos como los **tiempos verbales y los adverbios**.

## **Lo esencial**

La idea principal de toda la sección es:

**La estructura gramatical visible de una oración puede ocultar su verdadera estructura lógica.**

Russell convierte esta idea en una herramienta de análisis filosófico. Posteriormente, el **positivismo lógico**, especialmente con Carnap, la utiliza para criticar ciertas afirmaciones metafísicas y defender la construcción de lenguajes formales más precisos.

En síntesis:

**Lenguaje natural → puede ser engañoso → análisis lógico → revela la estructura subyacente → permite determinar mejor qué inferencias están justificadas.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">30</strong></p>



# <span id="page-29-0"></span>**1.5.2 Filosofía del lenguaje ordinario — Resumen**

## **1. Wittgenstein: la filosofía como clarificación**

El primer Ludwig Wittgenstein retoma la idea de Russell:

**La forma gramatical aparente de una oración puede no coincidir con su verdadera forma lógica.**

Esto puede generar **pseudoproblemas filosóficos**: problemas que parecen profundos pero que en realidad nacen de confusiones producidas por el lenguaje.

Por eso Wittgenstein concibe la filosofía como una actividad en buena medida **terapéutica**: debe aclarar nuestros conceptos y deshacer confusiones lingüísticas.

## **2. Del lenguaje como problema al lenguaje como herramienta**

Gilbert Ryle comparte la idea de que ciertas formas lingüísticas pueden inducir errores, pero se diferencia del **positivismo lógico**:

Los positivistas querían reemplazar el lenguaje natural por **lenguajes artificiales más precisos**. Los filósofos del lenguaje ordinario prefieren **estudiar cuidadosamente el propio lenguaje natural**.

Esto produce un cambio importante:

El lenguaje natural no es solamente una fuente de errores; también contiene **distinciones conceptuales filosóficamente valiosas**.

Así surge el **análisis conceptual**: para entender qué es, por ejemplo, el **conocimiento**, podemos estudiar cómo usamos palabras como *conocer* y *conocimiento*.

## **3. Russell vs. Strawson**

P. F. Strawson critica el análisis de Russell de las **descripciones definidas**.

Consideremos:

**El actual rey de Francia es calvo.**

Para **Russell**, la oración implica que existe un actual rey de Francia. Como no existe, la oración resulta **falsa**.

Para **Strawson**, en cambio, la oración **presupone** que existe un rey de Francia. Como esa presuposición falla, la oración no sería propiamente **verdadera ni falsa**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">31</strong></p>



**Presuposición:** información que una oración da por sentada en lugar de afirmarla directamente.

## **4. Austin y el lenguaje ordinario**

J. L. Austin lleva todavía más lejos la valoración del lenguaje cotidiano.

Su idea es que las distinciones presentes en nuestro vocabulario son el resultado de siglos de experiencia humana. Por eso estudiarlas puede revelar diferencias conceptuales importantes.

El **diccionario**, por ejemplo, puede convertirse en una herramienta filosófica: no porque contenga las respuestas a los problemas filosóficos, sino porque muestra cómo distinguimos y relacionamos conceptos.

Su posición puede resumirse con su famosa idea:

El lenguaje ordinario **no es la última palabra, pero sí la primera**.

Es decir, podemos corregirlo y perfeccionarlo, pero primero conviene comprender cuidadosamente cómo funciona.

## **Lo esencial**

Durante esta etapa cambia profundamente la valoración del lenguaje natural:

**Russell / positivismo lógico:** lenguaje natural → puede engañar → necesitamos revelar su forma lógica.

**Filosofía del lenguaje ordinario:** lenguaje natural → también contiene distinciones conceptuales valiosas → debemos estudiarlo cuidadosamente.

Así, la filosofía pasa de intentar principalmente **corregir el lenguaje** a utilizar su análisis como una herramienta para **comprender nuestros conceptos**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">32</strong></p>



# <span id="page-31-0"></span>**1.5.3 Lingüística y filosofía — Resumen**

## **1. Dos disciplinas inicialmente separadas**

Durante buena parte del siglo XX, **lingüística, filosofía y lógica se desarrollaron casi independientemente**.

La filosofía analítica prácticamente ignoró a la lingüística estructural. Incluso Noam Chomsky inicialmente sostenía que la lógica podía ser útil para estudiar formalmente las gramáticas, pero no era necesaria para la descripción lingüística propiamente dicha.

## **2. El cambio: la gramática generativa**

La situación cambia con el desarrollo de la **gramática generativo-transformacional** de Chomsky.

Una distinción particularmente importante fue:

**Estructura superficial:** la forma observable de la oración. **Estructura profunda:** una estructura subyacente relacionada con su interpretación.

Esto parecía tener un paralelismo directo con la distinción filosófica que vimos anteriormente:

**forma gramatical ↔ forma lógica**

Durante los años 60 incluso se propuso identificar la **estructura profunda** con la **forma lógica**, aunque posteriormente ambas volvieron a distinguirse.

## **3. ¿Lingüística o filosofía?**

La gramática generativa produjo descripciones mucho más sistemáticas del lenguaje. Esto generó cierta tensión con la **filosofía del lenguaje ordinario**.

Pero finalmente se mantuvo una distinción:

**Lingüística:** estudia empíricamente cómo funcionan los lenguajes.

**Filosofía:** busca clarificar conceptos.

El filósofo puede utilizar los descubrimientos de los lingüistas, pero eso no convierte a la filosofía en una rama de la lingüística.

## **4. La lógica vuelve al lenguaje natural**

Anteriormente, autores como **Tarski** dudaban de que pudiera darse una descripción lógica rigurosa del lenguaje natural porque parecía demasiado complejo.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">33</strong></p>



La gramática generativa mostró que era posible desarrollar una **sintaxis formal y precisa** del lenguaje natural.

Esto abrió la posibilidad de aplicar también una **semántica formal**.

Autores como **Davidson** y especialmente **Montague** impulsaron esta idea. Montague sostuvo algo particularmente importante:

No existe una diferencia fundamental entre los lenguajes naturales y los lenguajes formales de los lógicos: ambos pueden analizarse mediante teorías matemáticamente precisas.

De aquí surge la llamada **gramática de Montague**.

## **5. Influencia en ambas direcciones**

La influencia terminó siendo recíproca.

La lingüística comenzó a incorporar conceptos provenientes de la lógica y la filosofía, como:

**predicado y argumento**; **proposición**; **alcance de los cuantificadores**; **presuposición**; **abstracción lambda**; **actos de habla**.

A su vez, la lógica comenzó a utilizarse para construir teorías formales del significado del lenguaje natural.

## **Lo esencial**

La evolución que describe esta sección puede resumirse así:

**Primera mitad del siglo XX:** Lógica / filosofía ← separadas → lingüística

**Desde Chomsky:** Lingüística desarrolla modelos formales rigurosos.

**Desde los años 60-70:** Lógica + filosofía + lingüística comienzan a converger.

El resultado es el desarrollo de la **semántica formal**: utilizar herramientas de la lógica para explicar rigurosamente cómo se construye e interpreta el significado en el lenguaje natural.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">34</strong></p>



# <span id="page-33-0"></span>**1.6 Lenguajes formales — Resumen didáctico**

## **1. ¿Qué es un lenguaje formal?**

La lógica moderna trabaja principalmente con **lenguajes formales**: lenguajes construidos artificialmente con símbolos y reglas precisas.

Por ejemplo, una oración del lenguaje natural como:

Si Juan estudia y duerme bien, entonces aprueba.

puede representarse como:

**(p** ∧ **q) → r**

Así eliminamos el contenido concreto —Juan, estudiar, dormir— y conservamos la **estructura lógica**.

## **2. ¿Por qué usamos lenguajes formales?**

El texto da **tres razones principales**.

## **1. Para estudiar esquemas de argumentos**

La lógica busca abstraerse de los argumentos particulares.

Por ejemplo:

Juan estudia o trabaja. Juan no estudia. Por lo tanto, Juan trabaja.

puede representarse como:

#### **p** ∨ **q ¬p** <sup>∴</sup> **q**

Esto permite estudiar la **forma del razonamiento**, independientemente de su contenido.

## **2. Para eliminar ambigüedades**

El lenguaje natural puede ser ambiguo:

Las mujeres y los hombres ancianos tienen prioridad.

¿Significa que son ancianos solamente los hombres, o también las mujeres?

Los lenguajes formales utilizan recursos como **paréntesis** y reglas precisas para hacer explícita la estructura y evitar estas ambigüedades.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">35</strong></p>



#### **¿Qué expresiones pertenecen al lenguaje?**

En un lenguaje formal esto puede definirse mediante reglas precisas. Por eso podemos determinar mecánicamente si algo es o no una **fórmula bien formada**.

# **3. ¿Cómo se define un lenguaje formal?**

Un lenguaje formal tiene dos elementos fundamentales:

## **Vocabulario + Sintaxis**

## **Vocabulario**

Determina los símbolos básicos disponibles:

| Tipo               | Ejemplos     | Función                        |
|--------------------|--------------|--------------------------------|
| Constantes lógicas | ¬, ∧ , ∨ , → | Tienen significado lógico fijo |
| Variables lógicas  | p, q, r      | Representan oraciones simples  |
| Signos auxiliares  | (, )         | Organizan la estructura        |

Por ejemplo:

**(p** ∧ **q) → r**

contiene:

p, q, r → variables; ∧, → → constantes lógicas; (, ) → signos auxiliares.

## **Sintaxis**

La **sintaxis** establece cómo pueden combinarse esos símbolos.

Por ejemplo:

**p** ∧ **q**

puede utilizarse para construir:

**(p** ∧ **q) → r**

Pero algo como:

**→ p )** ∧ **q**

no es una fórmula correctamente formada.

En resumen:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">36</strong></p>



## **4. Principio de composicionalidad**

Las fórmulas complejas se construyen **paso a paso** a partir de expresiones más simples.

Por ejemplo:

**(p** ∧ **q) → ¬r**

se construye así:

p + q ↓ p ∧ q r ↓ ¬r

Finalmente:

(p ∧ q) → ¬r

Esto se relaciona con el **principio de composicionalidad**:

El significado de una expresión compleja depende del significado de sus partes y de cómo están combinadas.

## **5. Lenguaje objeto y metalenguaje**

Esta es una distinción fundamental.

## **Lenguaje objeto**

Es **el lenguaje que estamos estudiando**.

Por ejemplo, si estudiamos lógica proposicional, expresiones como:

**p** ∧ **q**

**p → ¬q**

pertenecen al lenguaje objeto.

## **Metalenguaje**

Es **el lenguaje que usamos para hablar acerca del lenguaje objeto**.

Por ejemplo:

"La fórmula p → q contiene un condicional."

La fórmula pertenece al **lenguaje objeto**, mientras que el español que utilizamos para describirla funciona como **metalenguaje**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">37</strong></p>



METALENGUAJE ↓ "p → q es una fórmula condicional" ↓ p → q ↑ LENGUAJE OBJETO

Importante: no tienen que ser necesariamente dos idiomas diferentes. La distinción depende de la **función** que cumple cada lenguaje.

## **6. Relación con uso y mención**

Esto se conecta con una distinción que ya apareció anteriormente.

### **Uso**

Amsterdam es una ciudad.

Amsterdam se usa para referirse a **la ciudad**.

## **Mención**

"Amsterdam" tiene nueve letras.

Ahora hablamos de **la palabra** Amsterdam.

De manera similar, podemos **usar** una expresión lógica dentro de un razonamiento o podemos **mencionarla** para hablar acerca de ella.

Por eso las distinciones están relacionadas:

**uso / mención** ↔ **lenguaje objeto / metalenguaje**

## **7. Metavariables**

También podemos incorporar al metalenguaje símbolos llamados **metavariables**.

Las metavariables sirven para hablar de **fórmulas arbitrarias** del lenguaje objeto.

Por ejemplo, en vez de formular una regla solamente para:

#### **p** ∧ **q**

podemos querer hablar de cualquier fórmula de la forma:

#### **A** <sup>∧</sup> **B**

Aquí A y B pueden funcionar como metavariables: no designan necesariamente dos proposiciones atómicas concretas, sino **fórmulas cualesquiera**.

Esta distinción será importante más adelante cuando aparezcan reglas generales de construcción y deducción.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">38</strong></p>



## **Lo esencial**

Un **lenguaje formal** es un lenguaje artificial definido con precisión para representar estructuras lógicas sin las ambigüedades del lenguaje natural.

Hay cuatro ideas que conviene retener:

- 1. **Vocabulario:** establece qué símbolos existen.
- 2. **Sintaxis:** establece cómo pueden combinarse.
- 3. **Lenguaje objeto:** es el lenguaje formal que estamos estudiando.
- 4. **Metalenguaje:** es el lenguaje que usamos para hablar acerca de ese lenguaje.

Y la idea general:

**El lenguaje natural expresa los razonamientos; el lenguaje formal permite abstraer su estructura y estudiarla con precisión.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">39</strong></p>



# <span id="page-38-0"></span>**2.1 Conectivas veritativo-funcionales — Resumen didáctico**

## **1. Lógica proposicional**

La **lógica proposicional** es uno de los sistemas lógicos más básicos. Trabaja principalmente con:

**conectivas**, que unen dos oraciones; **negación**, que opera sobre una sola oración.

Por ejemplo:

**p** ∧ **q** → conecta p y q. **¬p** → niega p.

Además, sólo considera **oraciones declarativas**, es decir, oraciones que pueden ser **verdaderas o falsas**.

## **2. Valores de verdad**

A cada oración se le asigna un **valor de verdad**:

**1 = verdadero 0 = falso**

Por ejemplo, si:

p = "Buenos Aires está en Argentina"

entonces:

#### **p = 1**

porque la oración es verdadera.

## **3. ¿Qué significa "veritativo-funcional"?**

Una conectiva es **veritativo-funcional** cuando el valor de verdad de la oración compuesta depende **exclusivamente de los valores de verdad de sus componentes**.

El texto compara **"y"** con **"porque"**.

### **Caso de "y"**

Juan se golpeó la cabeza **y** está llorando.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">40</strong></p>



Juan se golpeó la cabeza = V Juan está llorando = V

Entonces necesariamente:

Juan se golpeó la cabeza **y** está llorando = V

No necesitamos ninguna otra información.

#### Por eso **"y" es veritativo-funcional**.

Su comportamiento puede determinarse completamente así:

| p | q | p ∧ q |
|---|---|-------|
| V | V | V     |
| V | F | F     |
| F | V | F     |
| F | F | F     |

## **4. "Porque" no es veritativo-funcional**

Consideremos:

Juan está llorando **porque** se golpeó la cabeza.

Aunque sepamos que:

Juan está llorando = V Juan se golpeó la cabeza = V

**no sabemos todavía si la oración completa es verdadera**.

Tal vez Juan esté llorando porque María no lo ama.

Es decir:

Juan llora = V Juan se golpeó = V

NO alcanza para determinar:

"Juan llora porque se golpeó"

Necesitamos conocer además la **relación causal** entre ambos hechos.

Por eso:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">41</strong></p>



## **5. Relación con la composicionalidad**

Esto se conecta con el **principio de composicionalidad** visto anteriormente.

En lógica proposicional simplificamos el significado de una oración a su **valor de verdad**.

Por lo tanto, queremos poder calcular el valor de verdad de una oración compleja a partir de los valores de verdad de sus partes.

Por ejemplo:

**(p** ∧ **q)** ∨ **r**

podemos resolverla paso a paso:

p q \ / p ∧ q \ ∨ / r

Si conocemos los valores de p, q y r, podemos calcular el valor de toda la fórmula.

Esto será justamente la base de las **tablas de verdad**.

## **Lo esencial**

La definición que conviene memorizar es:

**Una conectiva es veritativo-funcional cuando el valor de verdad de la oración compuesta depende únicamente de los valores de verdad de las oraciones que la componen.**

Por ejemplo:

**"y" → sí es veritativo-funcional.**

**"porque" → no es veritativo-funcional**, porque además necesitamos conocer la relación causal entre las oraciones.

Esta propiedad es la que permite construir **tablas de verdad**: conociendo los valores de las partes, podemos calcular mecánicamente el valor de la fórmula completa.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">42</strong></p>



#### <span id="page-41-0"></span>2.2 Conectivas y tablas de verdad

# **2.2 Conectivas y tablas de verdad — Resumen didáctico**

Esta sección presenta las **cinco conectivas fundamentales de la lógica proposicional** y explica exactamente cómo funciona cada una mediante **tablas de verdad**.

## **1. Letras proposicionales y fórmulas**

Las letras:

**p, q, r, ...**

representan **proposiciones simples**.

Por ejemplo:

p = "Juan estudia" q = "Juan aprueba"

A estas letras también se las llama **fórmulas atómicas**, porque todavía no contienen conectivas.

Podemos combinarlas para formar **fórmulas compuestas**:

¬p p ∧ q p ∨ q p → q p ↔ q

En cambio, símbolos como **φ** y **ψ** se utilizan como **metavariables**: pueden representar fórmulas cualesquiera, simples o complejas.

Por ejemplo, φ podría representar tanto p como (p ∧ q) → r.

# **2. Las cinco conectivas**

| Símbolo Nombre                 | Lectura          |
|--------------------------------|------------------|
| ¬ Negación                     | no p             |
| ∧ Conjunción                   | p y q            |
| ∨ Disyunción                   | p o q            |
| → Condicional / implicación    | si p, entonces q |
| ↔ Bicondicional / equivalencia | p si y sólo si q |



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">43</strong></p>



**p** ∧ **q**

# **3. Conjunción:** <sup>∧</sup>

La conjunción representa aproximadamente **"y"**:

**p** ∧ **q**

Es verdadera **solamente cuando ambas partes son verdaderas**.

| p | q | p ∧ q |
|---|---|-------|
| V | V | V     |
| V | F | F     |
| F | V | F     |
| F | F | F     |

Una manera fácil de recordarla:

<sup>∧</sup> **es exigente: quiere que todo sea verdadero.**

Por ejemplo:

Juan estudia **y** trabaja.

Sólo es verdadera si Juan efectivamente estudia **y además** trabaja.

## **Pero "y" y** ∧ **no son exactamente iguales**

El lenguaje natural transmite información adicional.

Comparemos:

Ana se quitó las medias **y** se metió en la cama.

Ana se metió en la cama **y** se quitó las medias.

Lógicamente contienen los mismos dos hechos y tienen las mismas condiciones de verdad. Pero en el lenguaje cotidiano parece sugerirse un **orden temporal diferente**.

La lógica proposicional ignora esa información adicional y conserva solamente las **condiciones de verdad**.

# **4. Negación: ¬**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">44</strong></p>



| p | ¬p |
|---|----|
| V | F  |
| F | V  |

Por ejemplo:

p:

Juan está en su casa.

¬p:

Juan no está en su casa.

Regla fácil:

**¬ cambia V por F y F por V.**

# **5. Disyunción:** <sup>∨</sup>

La disyunción representa **"o"**.

| p | q | p ∨ q |
|---|---|-------|
| V | V | V     |
| V | F | V     |
| F | V | V     |
| F | F | F     |

Por lo tanto:

**p** ∨ **q es falsa únicamente cuando ambas son falsas.**

Una forma fácil de recordarlo:

<sup>∨</sup> **es permisiva: alcanza con que haya al menos una verdadera.**

### **La "o" es inclusiva**

En lógica, normalmente usamos la **disyunción inclusiva**:

p o q **o ambas**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">45</strong></p>



Para ingresar necesitás pasaporte o DNI.

Si tenés ambos, igualmente cumplís la condición.

## **6. "O" inclusiva vs. exclusiva**

Existe también la **disyunción exclusiva**:

**o p o q, pero no ambas.**

Se puede representar con ⊕.

| p | q | p ⊕ q |
|---|---|-------|
| V | V | F     |
| V | F | V     |
| F | V | V     |
| F | F | F     |

La diferencia fundamental aparece arriba:

**Inclusiva:**

V ∨ V = **V**

**Exclusiva:**

V ⊕ V = **F**

En este libro, salvo que se indique lo contrario:

**"o" siempre significa disyunción inclusiva.**

## **7. Condicional: →**

Esta suele ser la conectiva que más cuesta al principio.

**p → q**

se lee:

**Si p, entonces q.**

p se llama **antecedente** y q **consecuente**.

Su tabla es:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">46</strong></p>



| p | q | p → q |
|---|---|-------|
| V | V | V     |
| V | F | F     |
| F | V | V     |
| F | F | V     |

La regla fundamental para memorizar es:

**Un condicional es falso únicamente cuando el antecedente es verdadero y el consecuente es falso.**

Es decir, el único caso problemático es:

**V → F = F**

## **8. ¿Por qué F → F y F → V son verdaderas?**

Esta es la parte menos intuitiva.

Supongamos:

Si un número es mayor que 5, entonces es mayor que 3.

Tomemos distintos números.

Con 6:

Si 6 > 5, entonces 6 > 3.

Tenemos:

**V → V = V**

Perfecto.

Ahora 4:

Si 4 > 5, entonces 4 > 3.

Tenemos:

**F → V**

La afirmación original no fue violada: nunca decía qué tenía que pasar con números que **no fueran mayores que 5**.

Finalmente, 2:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">47</strong></p>



**F → F**

Tampoco encontramos una violación.

La **única manera de refutar**:

Si p, entonces q

es encontrar un caso donde:

**p ocurre pero q no ocurre.**

Es decir:

**V → F**

Por eso ése es el único caso falso.

#### **9. "Si" , "sólo si" , "necesario" y "suficiente"**

Esto será muy importante para formalizar argumentos.

**"q si p"**

significa:

**p → q**

Ejemplo:

Juan llora **si** se golpea.

Se formaliza:

**se golpea → llora**

#### **"p sólo si q"**

también significa:

**p → q**

Ejemplo:

Juan sale **sólo si** termina de trabajar.

Significa:

**sale → termina**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">48</strong></p>



significa:

**p → q**

Si p alcanza para garantizar q, entonces:

**p → q**

#### **"q es necesario para p"**

también significa:

**p → q**

Por eso conviene memorizar:

**Suficiente → va a la izquierda del → Necesario → va a la derecha del →**

## **10. Bicondicional: ↔**

Finalmente:

**p ↔ q**

se lee:

**p si y sólo si q.**

Su tabla es:

| p | q | p ↔ q |
|---|---|-------|
| V | V | V     |
| V | F | F     |
| F | V | F     |
| F | F | V     |

Es verdadera cuando ambas fórmulas tienen **el mismo valor de verdad**.

Por eso:

**↔ = iguales → verdadero; diferentes → falso.**

Además, puede entenderse como dos condicionales simultáneos:

**p → q**

y



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">49</strong></p>



p es suficiente para q **y** q es suficiente para p.

## **11. Los paréntesis son fundamentales**

Las conectivas pueden aplicarse no solamente a letras simples, sino también a fórmulas completas.

Por ejemplo:

**p** ∨ **(q** ∧ **r)**

Aquí la conectiva principal es ∨:

 ∨ / \ p ∧ / \ q r

En cambio:

**(p** ∨ **q)** ∧ **r**

tiene como conectiva principal ∧:

 ∧ / \ ∨ r / \ p q

Son fórmulas diferentes.

Por eso los **paréntesis eliminan ambigüedades** y nos dicen exactamente cómo fue construida una fórmula.

# **12. Tabla resumen para memorizar**

| Conectiva | ¿Cuándo es verdadera?        | Truco      |
|-----------|------------------------------|------------|
| ¬p        | cuando p es falsa            | invierte   |
| p ∧ q     | sólo si ambas son V          | exigente   |
| p ∨ q     | si al menos una es V         | permisiva  |
| p → q     | siempre excepto V → F        | una sola F |
| p ↔ q     | cuando tienen el mismo valor | iguales    |

La más importante para practicar especialmente es **→**, porque es la menos intuitiva. Las otras cuatro pueden recordarse casi mecánicamente:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">50</strong></p>



**¬ invierte.** ∧ **exige ambas.** ∨ **exige al menos una. → sólo falla V-F. ↔ exige valores iguales.**

Con estas cinco reglas ya tenés prácticamente todo lo necesario para empezar a **construir y resolver tablas de verdad**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">51</strong></p>



#### <span id="page-50-0"></span>2.3 Fórmulas

## **2.3 Fórmulas — Resumen didáctico**

Esta sección hace algo importante: pasa de hablar informalmente de fórmulas a definir **exactamente qué cuenta como una fórmula de lógica proposicional**, cómo se construye y cómo podemos analizar su estructura.

## **1. ¿Qué contiene el lenguaje de la lógica proposicional?**

El vocabulario contiene tres tipos de elementos.

### **Letras proposicionales**

Son:

**p, q, r, p**₁**, p**₂**, ...**

Representan proposiciones simples y constituyen el punto de partida para construir todas las demás fórmulas.

### **Conectivas**

Las cinco que ya vimos:

**¬,** ∧**,** ∨**, →, ↔**

### **Paréntesis**

Sirven para indicar exactamente **cómo está construida una fórmula** y evitar ambigüedades.

Por ejemplo:

**p** ∨ **(q** ∧ **r)**

no tiene la misma estructura que:

**(p** ∨ **q)** ∧ **r**

# **2. ¿Qué es una fórmula bien formada?**

El libro da una **definición inductiva**. Esta definición es central.

Podemos pensarla como una **receta para fabricar fórmulas**.

## **Regla 1 — Caso básico**

Toda letra proposicional es una fórmula:

**p**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">52</strong></p>



## **Regla 2 — Negación**

Si **φ** es una fórmula, entonces:

**¬φ**

también es una fórmula.

Por ejemplo, partimos de:

**p**

Como p es fórmula:

**¬p**

también lo es.

Y como ¬p es fórmula:

**¬¬p**

también lo es.

Y podemos continuar:

**¬¬¬p**

etc.

## **Regla 3 — Conectivas binarias**

Si **φ** y **ψ** son fórmulas, entonces también son fórmulas:

**(φ** ∧ **ψ)**

**(φ** ∨ **ψ)**

**(φ → ψ)**

**(φ ↔ ψ)**

Por ejemplo:

p es fórmula.

q es fórmula.

Entonces podemos construir:

**(p** ∧ **q)**

Y como (p ∧ q) ya es una fórmula y r también lo es, podemos construir:

**((p** ∧ **q) → r)**

## **Regla 4 — Nada más cuenta como fórmula**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">53</strong></p>



**Sólo son fórmulas las expresiones que pueden obtenerse mediante las reglas anteriores en un número finito de pasos.**

No podemos inventar otra forma de combinar símbolos.

Por ejemplo:

**p q**

no es fórmula porque ninguna regla nos permite pegar dos letras proposicionales directamente.

# **3. Pensarlo como un juego de construcción**

Una manera muy práctica de entenderlo es imaginar que empezamos únicamente con:

**p, q, r, ...**

Y tenemos cinco operaciones disponibles:

NEGAR: φ → ¬φ COMBINAR: φ + ψ → (φ ∧ ψ) φ + ψ → (φ ∨ ψ) φ + ψ → (φ → ψ) φ + ψ → (φ ↔ ψ)

Si una expresión puede construirse de esta manera, es una **fórmula bien formada**.

Si no podemos reconstruir cómo fue creada utilizando estas reglas, **no es una fórmula**.

# **4. Ejemplo paso a paso**

Consideremos:

**((¬p** ∧ **q) → r)**

¿Es una fórmula?

Sí. Podemos reconstruir su fabricación.

#### **Paso 1**

p, q y r son letras proposicionales:

**p**

**q**

**r**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">54</strong></p>



también es fórmula.

#### **Paso 3**

Como ¬p y q son fórmulas:

**(¬p** ∧ **q)**

es fórmula.

#### **Paso 4**

Como (¬p ∧ q) y r son fórmulas:

**((¬p** ∧ **q) → r)**

es fórmula.

Por lo tanto, queda demostrado que está bien formada.

## **5. Ejemplos de expresiones incorrectas**

#### **pq**

No es fórmula.

No existe ninguna regla que permita colocar p y q juntas sin conectiva.

#### **∧p¬q**

Tampoco.

La conjunción debe colocarse **entre** dos fórmulas:

**(p** ∧ **¬q)**

y no delante de ellas.

### **Paréntesis arbitrarios**

Tampoco podemos colocar paréntesis donde queramos.

Por ejemplo:

**¬(p)**

no pertenece estrictamente al lenguaje definido por el libro.

¿Por qué?

Porque los paréntesis aparecen cuando utilizamos una **conectiva binaria**.

Para negar p simplemente escribimos:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">55</strong></p>



Esta cuestión puede parecer excesivamente estricta, pero estamos definiendo un **lenguaje formal**: las expresiones válidas están determinadas exactamente por las reglas.

## **6. Los paréntesis indican la estructura**

Consideremos:

**p** ∨ **q** ∧ **r**

Sin paréntesis no sabemos cuál es la estructura.

Podría querer decir:

**p** ∨ **(q** ∧ **r)**

o:

**(p** ∨ **q)** ∧ **r**

Son fórmulas estructuralmente diferentes.

Por eso, en la definición estricta del lenguaje, las conectivas binarias introducen paréntesis.

Más adelante el libro permite eliminar algunos **paréntesis externos** por comodidad.

Por ejemplo:

**(p → q)**

puede escribirse simplemente:

**p → q**

porque quitar los paréntesis exteriores no genera ninguna ambigüedad.

## **7. Conectiva o signo principal**

Toda fórmula compuesta tiene una operación que fue realizada **en el último paso de su construcción**.

Esa conectiva es su **signo principal**.

Esto es muy importante para analizar fórmulas.

Por ejemplo:

**(p** ∧ **q) → ¬r**

La última operación realizada fue conectar:

**(p** ∧ **q)**

con:

**¬r**

mediante →.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">56</strong></p>



## **Otro ejemplo**

Tenemos:

**¬(p → q)**

¿Cuál es el signo principal?

No es →.

Primero construimos:

**p → q**

y después negamos **toda esa fórmula**:

**¬(p → q)**

Por lo tanto, el último paso fue aplicar ¬.

El signo principal es:

**¬**

y toda la fórmula es una **negación**.

# **8. Clasificar fórmulas**

Para clasificar una fórmula, no importa cuántas conectivas tenga dentro.

Importa únicamente su **signo principal**.

| Fórmula      | Signo principal Tipo |
|--------------|----------------------|
| p            | — Atómica            |
| ¬p           | ¬ Negación           |
| p → q        | → Implicación        |
| (p ∧ q) ∨ r  | ∨ Disyunción         |
| ¬(p → q)     | ¬ Negación           |
| (p ∨ q) ↔ ¬r | ↔ Equivalencia       |

Una pregunta útil es:

**¿Cuál fue la última operación que tuve que realizar para construir esta fórmula?**

Esa operación identifica el signo principal.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">57</strong></p>



# **9. Árbol constructivo**

Como las fórmulas se construyen paso a paso, podemos representar ese proceso mediante un **árbol constructivo**.

Por ejemplo:

**(¬p** ∧ **q) → r**

se construye así:

 (¬p ∧ q) → r / \ ¬p ∧ q r / \ ¬p q | p

Abajo están las fórmulas más simples.

Arriba está la fórmula completa.

Por eso podemos **leer el árbol desde abajo hacia arriba** como la historia de construcción de la fórmula:

**p → ¬p → (¬p** ∧ **q) → ((¬p** ∧ **q) → r)**

junto con las ramas correspondientes a q y r.

# **10. Cada fórmula tiene un único árbol constructivo**

Esto es importante.

Gracias a los paréntesis, una fórmula bien formada tiene una **estructura inequívoca**.

Por ejemplo:

**p** ∨ **(q** ∧ **r)**

tiene necesariamente esta estructura:

 ∨ / \ p ∧ / \ q r

Mientras que:

**(p** ∨ **q)** ∧ **r**

tiene:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">58</strong></p>



![](.assets/gamut_comentarios/_page_57_Diagram_0.jpeg)

Aunque contienen las mismas letras y conectivas, son fórmulas diferentes porque tienen **árboles constructivos diferentes**.

## **11. Subfórmulas**

Una **subfórmula** es cualquier fórmula que aparece dentro del árbol constructivo de otra fórmula.

Por ejemplo:

**¬(p** ∨ **q)**

tiene como subfórmulas:

p q p ∨ q ¬(p ∨ q)

Importante:

**La fórmula completa también cuenta como subfórmula de sí misma.**

## **Ejemplo más complejo**

Tomemos:

**(¬p** ∧ **q) → r**

Sus subfórmulas son:

p q r ¬p ¬p ∧ q (¬p ∧ q) → r

No cualquier pedazo de símbolos es una subfórmula.

Tiene que ser:

- 1. una parte de la fórmula original, y
- 2. una fórmula bien formada por sí misma.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">59</strong></p>



## **12. Definiciones inductivas**

Ahora aparece una idea más abstracta, pero muy importante.

La definición de fórmula es una **definición inductiva o recursiva**.

Tiene esta estructura:

#### **Base**

Sabemos directamente que ciertas cosas pertenecen al conjunto:

Las letras proposicionales son fórmulas.

### **Construcción**

A partir de cosas que ya sabemos que son fórmulas, podemos construir nuevas:

Si φ es fórmula → ¬φ es fórmula. Si φ y ψ son fórmulas → φ ∧ ψ, φ ∨ ψ, etc. son fórmulas.

#### **Cierre**

Nada que no pueda obtenerse de esa manera cuenta como fórmula.

Por eso no es realmente una definición circular.

Siempre podemos ir **desarmando una fórmula compleja en fórmulas más simples** hasta llegar finalmente a letras proposicionales.

# **13. La analogía de las ovejas**

El libro usa una analogía bastante útil.

Supongamos que definimos:

Una oveja es un hijo de dos ovejas.

Esto sería circular: para saber qué es una oveja ya necesitaríamos saber qué son las ovejas.

Pero podemos arreglarlo:

- 1. Adán y Eva son ovejas.
- 2. Todo descendiente de dos ovejas es una oveja.
- 3. Sólo ellas y sus descendientes son ovejas.

Ahora tenemos una definición inductiva.

Con las fórmulas ocurre exactamente lo mismo:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">60</strong></p>



OVEJAS FÓRMULAS

Adán y Eva p, q, r... ↓ ↓ caso básico caso básico ↓ ↓

descendientes fórmulas compuestas

↓ ↓

más descendientes fórmulas más complejas

En las fórmulas, nuestras "ovejas ancestrales" son las **letras proposicionales**.

## **14. Prueba por inducción sobre fórmulas**

Como las fórmulas están definidas inductivamente, podemos demostrar propiedades de **todas las fórmulas** utilizando la misma estructura.

Supongamos que queremos demostrar que todas las fórmulas tienen una propiedad **A**.

Tenemos que demostrar tres cosas:

### **Caso base**

Todas las letras proposicionales tienen A.

## **Negación**

Si φ tiene A, entonces:

**¬φ**

también tiene A.

## **Conectivas binarias**

Si φ y ψ tienen A, entonces también:

**φ** ∧ **ψ**

**φ** ∨ **ψ**

**φ → ψ**

**φ ↔ ψ**

tienen A.

Si demostramos esos tres puntos, demostramos la propiedad para **todas las fórmulas posibles**.

# **15. Ejemplo de inducción: cantidad de paréntesis**

El libro demuestra:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">61</strong></p>



p

Tiene:

#### **0 izquierdos = 0 derechos**

Se cumple.

### **Negación**

Si φ tiene la misma cantidad de ambos, entonces:

#### **¬φ**

también, porque ¬ no agrega paréntesis.

### **Conectiva binaria**

Si φ y ψ están equilibradas, al construir:

#### **(φ** ∧ **ψ)**

agregamos exactamente:

un ( un )

Por lo tanto, sigue habiendo la misma cantidad.

Lo mismo vale para ∨, → y ↔.

Así demostramos la propiedad para **todas las fórmulas**, no sólo para algunos ejemplos.

## **16. La idea central de toda la sección**

Hay una conexión muy importante entre cuatro conceptos:

DEFINICIÓN INDUCTIVA

 ↓ Cómo se construye una fórmula ↓ ÁRBOL CONSTRUCTIVO ↓ Muestra esa construcción ↓ SUBFÓRMULAS ↓ Son las fórmulas que aparecen en el árbol

Y de la definición inductiva obtenemos además:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">62</strong></p>



Definición inductiva ↓ permite ↓ PRUEBAS POR INDUCCIÓN ↓ demostrar propiedades de TODAS las fórmulas

## **Para estudiar**

- Lo fundamental de §2.3 que conviene dominar es:
- **1. Saber reconocer una fórmula bien formada.**
- **2. Encontrar el signo principal.**
- **3. Clasificar una fórmula como atómica, negación, conjunción, disyunción, implicación o equivalencia.**
- **4. Construir su árbol constructivo.**
- **5. Enumerar sus subfórmulas.**
- **6. Entender qué significa que la definición de fórmula sea inductiva.**
- **7. Entender la estructura básica de una prueba por inducción sobre fórmulas.**

Los primeros cinco puntos son los más mecánicos; los últimos dos explican **por qué matemáticamente podemos razonar sobre todas las fórmulas posibles sin tener que examinarlas una por una**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">63</strong></p>



## <span id="page-62-0"></span>**2.4 Funciones — Resumen didáctico**

Esta sección introduce el concepto matemático de **función** porque será necesario para definir formalmente las **valuaciones** de la lógica proposicional. La idea futura será: una valuación es una función que asigna valores de verdad a las fórmulas.

## **1. ¿Qué es una función?**

Una **función** es una regla que asigna a cada elemento de cierto conjunto **exactamente un valor**.

Por ejemplo:

#### **fecha de nacimiento de x**

Si introducimos una persona, obtenemos una fecha:

Winston Churchill → 30/11/1874 Juan → alguna fecha María → alguna fecha

Lo fundamental es:

Para cada argumento permitido, la función debe devolver **un único resultado**.

En notación:

#### **f(x) = y**

significa:

La función f, aplicada al argumento x, devuelve el valor y.

## **2. Argumento, dominio y rango**

Toda función tiene tres elementos importantes:

#### **Argumento**

Es el elemento al que aplicamos la función.

En:

#### **madre de Juan**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">64</strong></p>



Es el conjunto de elementos a los que podemos aplicar la función.

Por ejemplo:

madre de x

tiene como dominio las **personas**.

#### **Rango**

Es el conjunto al que pertenecen los posibles resultados.

En el ejemplo:

madre de x

el rango puede ser el conjunto de las **mujeres**.

Entonces:

FUNCIÓN: madre de x DOMINIO RANGO Personas Mujeres │ ▲ │ │ Juan ─────────────────► María

# **3. ¿Cuándo algo NO es una función?**

Hay dos condiciones fundamentales:

**Todo elemento del dominio debe tener un valor.**

y

**Cada elemento del dominio debe tener un único valor.**

## **Problema 1: falta un valor**

hermano mayor de x

No sirve como función sobre todas las personas porque algunas personas **no tienen hermano mayor**. Entonces, para algunos argumentos no habría resultado.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">65</strong></p>



progenitor de x

Tampoco funciona como función si el resultado debe ser una sola persona, porque una persona puede tener **más de un progenitor**.

La regla práctica es:

![](.assets/gamut_comentarios/_page_64_Diagram_4.jpeg)

## **4. Funciones de varios argumentos**

Una función no necesariamente recibe un solo argumento.

Por ejemplo:

suma de x e y

necesita **dos números**:

**suma(3, 5) = 8**

Una función que recibe dos argumentos se llama **binaria**.

Una que recibe tres es **ternaria**.

En general, si recibe n argumentos se denomina **n-aria**.

Esto nos interesa mucho en lógica porque las conectivas funcionan de manera similar:

¬ trabaja con **una** fórmula → unaria. ∧, ∨, →, ↔ trabajan con **dos** fórmulas → binarias.

# **5. Funciones aplicadas a otras funciones**

El resultado de una función puede convertirse en argumento de otra.

Por ejemplo:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">66</strong></p>



Juan ↓ madre de x ↓ María

Después:

María ↓ fecha de nacimiento de x ↓ una fecha

Es decir, las funciones pueden **componerse**, siempre que el resultado de una pueda utilizarse como argumento de la siguiente.

Esto se parece a cómo evaluaremos posteriormente fórmulas complejas paso a paso.

# **6. Notación de funciones**

Si una función f tiene:

dominio A rango B

se escribe:

**f: A → B**

y se lee:

**f es una función de A en B.**

Por ejemplo, una función que asignara a personas sus fechas de nacimiento tendría la forma:

**f: Personas → Fechas**

Y si:

**f(Juan) = 10/05/1980**

significa que el valor que f asigna a Juan es esa fecha.

# **7. Dominio y rango no son simétricos**

La función **debe asignar un valor a cada elemento del dominio**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">67</strong></p>



podría asignar a cada persona su ciudad de nacimiento.

Todas las personas del dominio deben recibir alguna ciudad.

Pero puede haber ciudades que no aparezcan como resultado para ninguna de las personas consideradas.

Por eso:

**Todo elemento del dominio debe tener imagen, pero no todo elemento del rango necesariamente debe ser imagen de algo.**

Cuando **todos** los elementos del rango aparecen efectivamente como resultado de algún elemento del dominio, el texto dice que la función es una función **sobre** ese rango.

# **8. El orden puede importar: conmutatividad**

Consideremos la suma:

**2 + 5 = 5 + 2**

El orden no cambia el resultado.

Por eso la suma es **conmutativa**.

En general, una función binaria es conmutativa cuando:

**f(x,y) = f(y,x)**

Pero la resta no lo es:

**3 - 1 = 2**

mientras que:

**1 - 3 = -2**

Por lo tanto:

**Conmutativa = puedo intercambiar los argumentos sin cambiar el resultado.**

Esto será útil después para entender ciertas propiedades de las conectivas.

Por ejemplo, veremos que p ∧ q y q ∧ p tienen el mismo valor de verdad.

# **9. Asociatividad**

Esta propiedad es diferente de la conmutatividad.

Una función es **asociativa** cuando no importa **cómo agrupamos** los argumentos.

Por ejemplo, la suma:

**(2 + 3) + 4 = 2 + (3 + 4)**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">68</strong></p>



Por eso la suma es asociativa.

La resta, en cambio, no:

**(4 - 2) - 2 = 0**

pero:

**4 - (2 - 2) = 4**

Por lo tanto:

**Asociativa = puedo cambiar los paréntesis sin cambiar el resultado.**

Conviene no confundir las dos propiedades:

| Propiedad   | Qué puedo cambiar        |
|-------------|--------------------------|
| Conmutativa | el orden                 |
| Asociativa  | la agrupación/paréntesis |

# **10. ¿Para qué estamos aprendiendo todo esto?**

Este es el punto realmente importante de la sección.

En lógica proposicional queremos definir una **valuación**.

Una valuación será una función que hace algo parecido a:

p ───→ V q ───→ F r ───→ V

Es decir, asigna **valores de verdad** a las proposiciones.

Después, las conectivas también podrán entenderse funcionalmente. Por ejemplo, la conjunción toma dos valores de verdad:

V, V → V V, F → F F, V → F F, F → F

En otras palabras, la tabla de verdad de ∧ puede entenderse como la descripción completa de una **función**.

Esta es la conexión entre esta sección y todo lo que venimos estudiando:

**Las tablas de verdad describen funciones sobre valores de verdad.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">69</strong></p>



## **Lo esencial para estudiar**

Una **función** asigna a cada argumento de su dominio **exactamente un valor**.

Conviene tener claros estos conceptos:

**argumento** → aquello a lo que aplicamos la función; **valor o imagen** → resultado; **dominio** → conjunto de argumentos posibles; **rango** → conjunto de resultados posibles; **función binaria** → recibe dos argumentos; **conmutativa** → cambiar el orden no cambia el resultado; **asociativa** → cambiar la agrupación no cambia el resultado.

Y, sobre todo, recordar **por qué aparece esta sección en un libro de lógica**:

**Una valuación es una función que asigna valores de verdad, y las conectivas veritativofuncionales también se comportan como funciones sobre valores de verdad.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">70</strong></p>



# <span id="page-69-0"></span>**2.5 La semántica de la lógica proposicional — Resumen didáctico**

Esta sección conecta todo lo anterior: **fórmulas + funciones + tablas de verdad**. La idea central es definir formalmente cómo una fórmula recibe un valor de verdad y, a partir de ahí, introducir tres conceptos fundamentales: **equivalencia lógica, tautología, contradicción y contingencia**.

## **1. ¿Qué es una valuación?**

En §2.4 vimos que una función asigna a cada elemento de su dominio **un único valor**.

Ahora usamos esa idea en lógica.

Una **valuación** V es una función que asigna valores de verdad a las fórmulas:

1 = verdadero 0 = falso

Por ejemplo:

V(p) = 1 V(q) = 0

significa:

Bajo la valuación V, p es verdadera y q es falsa.

Pero una valuación **no puede asignar valores arbitrariamente** a las fórmulas compuestas. Tiene que respetar las tablas de verdad de las conectivas.

Por ejemplo, sería imposible tener simultáneamente:

V(p) = 1 V(¬p) = 1

porque si p vale 1, necesariamente ¬p vale 0.

# **2. Las cinco reglas fundamentales de una valuación**

Una valuación debe respetar:

### **Negación**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">71</strong></p>



### **Conjunción**

φ ∧ ψ vale 1 **únicamente si ambas son verdaderas**.

| φ | ψ | φ ∧ ψ |
|---|---|-------|
| 1 | 1 | 1     |
| 1 | 0 | 0     |
| 0 | 1 | 0     |
| 0 | 0 | 0     |

## **Disyunción**

φ ∨ ψ vale 1 si **al menos una** es verdadera.

| φ | ψ | φ ∨ ψ |
|---|---|-------|
| 1 | 1 | 1     |
| 1 | 0 | 1     |
| 0 | 1 | 1     |
| 0 | 0 | 0     |

Recordá que ∨ es la **o inclusiva**.

## **Condicional**

φ → ψ vale 0 solamente cuando:

φ = 1 ψ = 0

En todos los demás casos vale 1.

| φ | ψ | φ → ψ |
|---|---|-------|
| 1 | 1 | 1     |
| 1 | 0 | 0     |
| 0 | 1 | 1     |



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">72</strong></p>



### **Bicondicional**

φ ↔ ψ vale 1 cuando ambas tienen **el mismo valor de verdad**.

| φ | ψ | φ ↔ ψ |
|---|---|-------|
| 1 | 1 | 1     |
| 1 | 0 | 0     |
| 0 | 1 | 0     |
| 0 | 0 | 1     |

# **3. Sólo necesitamos asignar valores a las letras proposicionales**

Este punto es fundamental.

Una valuación queda completamente determinada una vez que sabemos qué valores asigna a:

p, q, r...

No necesitamos decidir separadamente cuánto vale cada fórmula compleja.

Por ejemplo, supongamos:

V(p) = 1 V(q) = 1

Queremos calcular:

**¬(¬p** ∧ **¬q)**

Vamos desde adentro hacia afuera:

V(p) = 1

 ↓ V(¬p) = 0

V(q) = 1

 ↓ V(¬q) = 0

Luego:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">73</strong></p>



V(¬p ∧ ¬q) = V(0 ∧ 0) = 0

Finalmente:

V(¬(¬p ∧ ¬q)) = V(¬0) = 1

Esto se relaciona directamente con los **árboles constructivos** de §2.3: evaluamos la fórmula siguiendo su estructura.

## **4. Tablas de verdad compuestas**

Si queremos conocer el comportamiento de una fórmula **bajo todas las valuaciones posibles**, construimos su tabla de verdad.

Por ejemplo:

**¬(¬p** ∧ **¬q)**

| p | q | ¬p | ¬q | ¬p ∧ ¬q | ¬(¬p ∧ ¬q) |
|---|---|----|----|---------|------------|
| 1 | 1 | 0  | 0  | 0       | 1          |
| 1 | 0 | 0  | 1  | 0       | 1          |
| 0 | 1 | 1  | 0  | 0       | 1          |
| 0 | 0 | 1  | 1  | 1       | 0          |

Cada fila representa **una valuación posible** de p y q.

## **5. ¿Cuántas filas necesito?**

La regla es:

**2ⁿ filas**

donde n es la cantidad de letras proposicionales diferentes.

| Letras diferentes | Filas |
|-------------------|-------|
| 1                 | 2     |
| 2                 | 4     |
| 3                 | 8     |



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">74</strong></p>



Por ejemplo:

**(p** ∧ **q) → (r** ∨ **p)**

contiene tres letras diferentes:

p, q, r

Entonces necesitamos:

**2³ = 8 filas**

# **6. Equivalencia lógica**

Ahora aparece uno de los conceptos más importantes de la sección.

Dos fórmulas son **lógicamente equivalentes** cuando tienen exactamente el mismo valor de verdad **bajo todas las valuaciones posibles**.

Por ejemplo:

**¬(¬p** ∧ **¬q)**

y

**p** ∨ **q**

Comparemos:

| p | q | ¬(¬p ∧ ¬q) | p ∨ q |
|---|---|------------|-------|
| 1 | 1 | 1          | 1     |
| 1 | 0 | 1          | 1     |
| 0 | 1 | 1          | 1     |
| 0 | 0 | 0          | 0     |

Las columnas son idénticas.

Por lo tanto, son lógicamente equivalentes.

La idea es:

No importa qué valores tengan p y q: ambas fórmulas siempre terminan diciendo lo mismo desde el punto de vista de sus valores de verdad.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">75</strong></p>



## **7. Algunas equivalencias importantes**

#### **Doble negación**

**¬¬φ** es equivalente a **φ**.

Por eso podemos transformar:

**¬¬p**

en:

**p**

sin alterar su valor de verdad.

### **Leyes de De Morgan**

Son fundamentales:

**¬(φ** ∨ **ψ)** es equivalente a **¬φ** ∧ **¬ψ**

y:

**¬(φ** ∧ **ψ)** es equivalente a **¬φ** ∨ **¬ψ**

Una manera fácil de recordarlas:

Cuando una negación entra en un paréntesis, niega cada componente y cambia ∧ por ∨, o ∨ por ∧.

## **Conmutatividad**

El orden no importa para ∧ y ∨:

**φ** ∧ **ψ** es equivalente a **ψ** ∧ **φ**

**φ** ∨ **ψ** es equivalente a **ψ** ∨ **φ**

## **Asociatividad**

La agrupación tampoco importa para ∧ y ∨:

**(φ** ∧ **ψ)** ∧ **χ** es equivalente a **φ** ∧ **(ψ** ∧ **χ)**

y:

**(φ** ∨ **ψ)** ∨ **χ** es equivalente a **φ** ∨ **(ψ** ∨ **χ)**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">76</strong></p>



**φ** ∨ **ψ** ∨ **χ**

#### **Contraposición**

Otra equivalencia muy importante:

**φ → ψ**

es equivalente a:

**¬ψ → ¬φ**

Ejemplo:

Si llueve, la calle se moja.

es lógicamente equivalente a:

Si la calle no está mojada, entonces no llueve.

## **8. Reemplazo por fórmulas equivalentes**

Si dos fórmulas son equivalentes, podemos reemplazar una por la otra **dentro de una fórmula más grande** sin cambiar su significado lógico.

Por ejemplo, sabemos que:

**¬¬p** es equivalente a **p**.

Entonces:

**¬¬p → q**

es equivalente a:

**p → q**

Esta propiedad es muy importante porque permite **simplificar y transformar fórmulas** usando equivalencias conocidas.

## **9. Equivalencia lógica vs. bicondicional**

No hay que confundir:

**φ ↔ ψ**

con decir que:

**φ y ψ son lógicamente equivalentes.**

φ ↔ ψ es simplemente **otra fórmula** del lenguaje.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">77</strong></p>



tienen el mismo valor bajo toda valuación.

Pero existe una conexión fundamental:

φ y ψ son lógicamente equivalentes exactamente cuando φ ↔ ψ es siempre verdadera.

Por ejemplo:

**p** y **¬¬p**

son equivalentes.

Entonces:

**p ↔ ¬¬p**

siempre será verdadera.

Y esto nos lleva directamente al siguiente concepto.

## **10. Tautologías**

Una **tautología** es una fórmula que resulta verdadera **bajo todas las valuaciones posibles**.

Por ejemplo:

**p** ∨ **¬p**

La columna principal contiene:

1 1

No existe ninguna valuación que la vuelva falsa.

Por eso es una tautología.

Esto se escribe:

<sup>⊨</sup> **φ**

y significa:

φ es verdadera bajo toda valuación.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">78</strong></p>



## **11. ¿Qué significa el símbolo** <sup>⊨</sup>**?**

En este contexto:

<sup>⊨</sup> **φ**

significa:

φ es una tautología.

Es decir:

Para toda valuación V, tenemos V(φ) = 1.

Por ejemplo:

<sup>⊨</sup> **p** ∨ **¬p**

porque siempre es verdadera.

Importante: este ⊨ es un símbolo **semántico**. Estamos hablando de valores de verdad y valuaciones.

Más adelante conviene distinguirlo de:

⊢

que pertenece al ámbito de las **demostraciones o derivaciones formales**.

## **12. Cómo reconocer una tautología con tabla de verdad**

Muy mecánico:

- 1. Construís la tabla.
- 2. Mirás **solamente la columna de la fórmula principal**.

Si aparece:

es una:

#### **TAUTOLOGÍA**

Por ejemplo:

**p → p**

**p p → p**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">79</strong></p>



Tautología.

# **13. Contraejemplo**

Si una fórmula **no** es una tautología, basta encontrar **una sola valuación que la haga falsa**.

Esa valuación se llama **contraejemplo**.

Por ejemplo:

**(p → q) → (¬p → ¬q)**

No necesitamos necesariamente estudiar conceptualmente todos los casos para demostrar que no es tautología.

Si encontramos:

p = 0 q = 1

la fórmula resulta falsa.

Entonces esa valuación constituye un **contraejemplo**.

Esto da una regla práctica muy importante:

Para demostrar que algo es tautología, hay que cubrir **todas** las valuaciones.

Para demostrar que NO es tautología, alcanza **un solo contraejemplo**.

## **14. Contradicciones**

Una **contradicción** es exactamente lo contrario de una tautología.

Es una fórmula que resulta falsa **bajo todas las valuaciones**.

Ejemplo clásico:

**p** ∧ **¬p**

Nunca puede ser verdadera.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">80</strong></p>



## **15. Relación entre tautología y contradicción**

Si φ es una tautología:

**¬φ**

es una contradicción.

Por ejemplo:

**p** ∨ **¬p**

es tautología.

Entonces:

**¬(p** ∨ **¬p)**

es contradicción.

Y funciona también al revés:

Si φ es contradicción, entonces ¬φ es tautología.

Ejemplo:

**p** ∧ **¬p**

es contradicción.

Entonces:

**¬(p** ∧ **¬p)**

es tautología.

Esta última es la **ley de no contradicción**.

# **16. Contingencias**

Finalmente tenemos el tercer caso.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">81</strong></p>



| p | q | p → q |
|---|---|-------|
| 1 | 1 | 1     |
| 1 | 0 | 0     |
| 0 | 1 | 1     |
| 0 | 0 | 1     |

Tenemos tanto 1 como 0.

Por lo tanto:

**p → q es una contingencia.**

También son contingentes, por ejemplo:

**p**

**p** ∧ **q**

**p** ∨ **q**

# **17. El método mecánico para clasificar una fórmula**

Esto es especialmente útil para los ejercicios.

Construís la tabla de verdad y mirás **la columna principal**:

| Columna | principal | Clasificación |
|---------|-----------|---------------|
| Sólo    | 1         | Tautología    |
| Sólo    | 0         | Contradicción |
| Hay     | 1 y 0     | Contingencia  |

Así de mecánico.

Por ejemplo:

→ tautología.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">82</strong></p>



→ contingencia.

## **18. Relación entre los conceptos**

Podemos organizar prácticamente toda la sección así:

![](.assets/gamut_comentarios/_page_81_Diagram_5.jpeg)

Y por otro lado:

φ y ψ tienen exactamente los mismos valores en todas las filas │ ▼ EQUIVALENCIA LÓGICA │ ▼ φ ↔ ψ es tautología

Esta segunda conexión es particularmente importante.

# **19. Información y "mundos posibles"**

Al final, el texto propone otra manera interesante de interpretar las valuaciones.

Cada valuación puede imaginarse como una **situación posible o "mundo" posible**.

Por ejemplo:

V₁: p=1, q=1 V₂: p=1, q=0 V₃: p=0, q=1 V₄: p=0, q=0

Cada una representa una posibilidad distinta.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">83</strong></p>



Podemos eliminar el mundo:

p=0, q=0

porque allí p ∨ q sería falsa.

Nos quedan solamente tres posibilidades.

Si luego recibimos más información, podemos seguir descartando valuaciones.

Por eso el texto plantea una idea interesante:

**Obtener información consiste en reducir el conjunto de mundos compatibles con lo que sabemos.**

Cuanta más información tenemos, menos posibilidades quedan abiertas.

# **20. Lo fundamental de §2.5 para estudiar**

Si tuviera que reducir toda la sección a lo que necesitás dominar para resolver ejercicios, sería esto:

## **A. Valuación**

Asigna valores de verdad a las letras proposicionales y determina recursivamente el valor de las fórmulas complejas.

## **B. Cantidad de filas**

Con n letras proposicionales:

**2ⁿ filas.**

## **C. Equivalencia lógica**

Dos fórmulas son equivalentes cuando **sus columnas principales son idénticas**.

### **D. Tautología**

Columna principal:

1 1 1 1 ...

## **E. Contradicción**

Columna principal:

0 0 0 0 ...



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">84</strong></p>



al menos un 1 y al menos un 0

#### **G. Contraejemplo**

Para demostrar que una fórmula **no es tautología**, alcanza encontrar **una valuación que la haga falsa**.

#### **H. Equivalencias que conviene empezar a memorizar**

#### **Doble negación**

¬¬φ equivale a φ

#### **De Morgan**

¬(φ ∨ ψ) equivale a ¬φ ∧ ¬ψ

¬(φ ∧ ψ) equivale a ¬φ ∨ ¬ψ

#### **Contraposición**

φ → ψ equivale a ¬ψ → ¬φ

#### **Conmutatividad**

φ ∧ ψ equivale a ψ ∧ φ

φ ∨ ψ equivale a ψ ∨ φ

#### **Asociatividad**

(φ ∧ ψ) ∧ χ equivale a φ ∧ (ψ ∧ χ)

(φ ∨ ψ) ∨ χ equivale a φ ∨ (ψ ∨ χ)

Estas ideas son la base semántica de muchos de los ejercicios que después aparecen como **"determine mediante tablas de verdad"**, **"determine si es una tautología"**, **"encuentre un contraejemplo"** o **"demuestre que las fórmulas son lógicamente equivalentes"**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">85</strong></p>



## <span id="page-84-0"></span>**2.6 Funciones de verdad — Resumen didáctico**

Esta sección da un paso más respecto de §2.5. Allí vimos que una **valuación** asigna valores de verdad a las fórmulas. Ahora Gamut muestra que las propias conectivas ¬, ∧, ∨, →, ↔ pueden entenderse como **funciones matemáticas sobre valores de verdad**. A partir de eso aparece una idea central: la **completitud funcional**.

## **1. La idea fundamental: las conectivas son funciones**

Pensá en una función matemática común:

f(x) = x + 1

Le damos un valor y devuelve otro.

Las conectivas hacen algo parecido, pero reciben **valores de verdad** y devuelven **valores de verdad**. Por ejemplo, la negación:

¬

puede verse como una función:

f¬(1) = 0 f¬(0) = 1

Es decir:

Le das un valor de verdad y devuelve el contrario.

## **2. Funciones unarias y binarias**

La negación recibe **un solo argumento**, por eso es una función **unaria**:

f¬(x)

En cambio:

∧ ∨ → ↔



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">86</strong></p>



f∧(x,y) f∨(x,y) f→(x,y) f↔(x,y)

Por ejemplo:

f∧(1,1) = 1 f∧(1,0) = 0 f∧(0,1) = 0 f∧(0,0) = 0

Esto no es otra cosa que la tabla de verdad de ∧ expresada como una función.

# **3. Cada conectiva corresponde a una función de verdad**

## **Negación**

f¬(1) = 0 f¬(0) = 1

### **Conjunción**

f∧(1,1) = 1 f∧(1,0) = 0 f∧(0,1) = 0 f∧(0,0) = 0

### **Disyunción**

f∨(1,1) = 1 f∨(1,0) = 1 f∨(0,1) = 1 f∨(0,0) = 0

### **Condicional**

f→(1,1) = 1 f→(1,0) = 0 f→(0,1) = 1 f→(0,0) = 1

### **Bicondicional**

f↔(1,1) = 1 f↔(1,0) = 0 f↔(0,1) = 0 f↔(0,0) = 1



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">87</strong></p>



V(p ∧ q)

en realidad estamos haciendo:

f∧(V(p), V(q))

Si:

V(p) = 1 V(q) = 0

entonces:

V(p ∧ q) = f∧(1,0) = 0

# **4. ¿Por qué esto es importante?**

Porque permite separar dos cosas:

| SÍMBOLO LÓGICO | FUNCIÓN QUE INTERPRETA |
|----------------|------------------------|
| ¬ →            | f¬                     |
| ∧ →            | f∧                     |
| ∨ →            | f∨                     |
| → →            | f→                     |
| ↔ →            | f↔                     |

La conectiva ∧ es un símbolo del **lenguaje formal**.

La función f∧ pertenece a la **interpretación semántica** de ese símbolo.

Esto conecta con la distinción anterior entre **sintaxis y semántica**.

# **5. Podemos inventar otras conectivas**

No estamos obligados a usar solamente las cinco conectivas conocidas.

Podríamos inventar una conectiva ★ con esta tabla:

| p | q | p ★ q |
|---|---|-------|
| 1 | 1 | 0     |
| 1 | 0 | 1     |
| 0 | 1 | 1     |



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">88</strong></p>



Eso define perfectamente una nueva función de verdad:

f★(1,1) = 0 f★(1,0) = 1 f★(0,1) = 1 f★(0,0) = 0

Esta función devuelve verdadero cuando p y q tienen valores diferentes. Corresponde a la llamada **disyunción exclusiva**.

La idea importante es:

Cualquier tabla que asigne sistemáticamente 0 o 1 a las combinaciones posibles define una función de verdad.

# **6. ¿Cuántas funciones de verdad existen?**

Para una función **unaria** hay solamente cuatro posibilidades.

Como la entrada puede ser:

1 0

podemos obtener:

Estas cuatro funciones pueden representarse mediante:

f₁ → p ∨ ¬p siempre verdadera f₂ → p f₃ → ¬p f₄ → p ∧ ¬p siempre falsa

Es decir: **todas las funciones unarias posibles ya pueden expresarse con nuestras conectivas.**

# **7. ¿Y las funciones binarias?**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">89</strong></p>



f(x,y)

Hay cuatro combinaciones posibles:

1,1 1,0 0,1 0,0

Para cada una podemos elegir como resultado 1 o 0.

Por eso existen:

**2**⁴ **= 16 funciones binarias posibles.**

Entre esas 16 están:

∧ ∨ → ↔

pero también hay otras funciones posibles.

En general, para una función de verdad de n argumentos, hay:

**2^(2ⁿ)**

funciones de verdad posibles.

Por ejemplo:

| Argumentos | Filas de la tabla | Funciones posibles |
|------------|-------------------|--------------------|
| 1          | 2                 | 4                  |
| 2          | 4                 | 16                 |
| 3          | 8                 | 256                |

# **8. Completitud funcional**

Este es **el concepto central de §2.6**.

Gamut demuestra que no necesitamos inventar una conectiva distinta para cada función posible.

Con unas pocas conectivas podemos construir fórmulas que reproduzcan **cualquier tabla de verdad imaginable**.

Eso se llama:

#### **completitud funcional**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">90</strong></p>



Un conjunto de conectivas es **funcionalmente completo** cuando permite expresar **todas las funciones de verdad posibles**.

Por ejemplo:

{¬, ∧, ∨}

es funcionalmente completo.

# **9. ¿Cómo podemos expresar cualquier tabla?**

Gamut muestra un procedimiento bastante mecánico.

Supongamos que tenemos una función con tres variables:

| p | q | r | f |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 0 | 0 | 0 | 0 |

| p | q | r | f |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 0 | 1 | 0 |
| 0 | 0 | 0 | 0 |

Queremos fabricar una fórmula que sea verdadera **exactamente en las filas donde aparece 1**.

### **Paso 1: mirar sólo las filas con 1**

Son:

p q r -----

### **Paso 2: fabricar una conjunción para cada fila**

Para:

1 0 1



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">91</strong></p>



p verdadero q falso r verdadero

Entonces:

p ∧ ¬q ∧ r

Esta fórmula sólo es verdadera cuando:

p=1, q=0, r=1

Para:

0 1 1

construimos:

¬p ∧ q ∧ r

Para:

0 1 0

construimos:

¬p ∧ q ∧ ¬r

# **10. Paso final: unir las filas con ∨**

Queremos que nuestra fórmula sea verdadera cuando ocurra **cualquiera** de esas tres situaciones.

Entonces hacemos:

(p ∧ ¬q ∧ r) ∨ (¬p ∧ q ∧ r) ∨ (¬p ∧ q ∧ ¬r)

Y listo.

Esta fórmula tiene exactamente la tabla que buscábamos.

La receta general es:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">92</strong></p>



1. Buscar las filas donde el resultado es 1. 2. Por cada fila: valor 1 → variable sin negar valor 0 → variable negada 3. Unir las variables de cada fila con ∧. 4. Unir todas las filas obtenidas con ∨.

Este procedimiento es muy importante porque **demuestra constructivamente la completitud funcional**.

# **11. Ejemplo mucho más pequeño**

Supongamos:

| p | q | f |
|---|---|---|
| 1 | 1 | 0 |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 0 | 0 | 0 |

Filas con 1:

Primera:

p ∧ ¬q

Segunda:

¬p ∧ q

Las unimos:

(p ∧ ¬q) ∨ (¬p ∧ q)

Acabamos de construir una fórmula para la **disyunción exclusiva**.

# **12. No necesitamos ni siquiera las cinco conectivas**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">93</strong></p>



{¬, ∧, ∨}

es funcionalmente completo.

Pero por De Morgan:

p ∧ q

puede reemplazarse por:

¬(¬p ∨ ¬q)

Entonces realmente **no necesitamos ∧**.

Con solamente:

{¬, ∨}

podemos construir ∧, y por lo tanto podemos expresar cualquier función de verdad.

Así que:

**{¬, ∨} es funcionalmente completo.**

## **13. Otros conjuntos funcionalmente completos**

El texto propone mostrar también que son funcionalmente completos:

{¬, ∧}

y:

{¬, →}

La lógica proposicional, por lo tanto, podría construirse usando muchas menos conectivas primitivas.

Las otras podrían definirse a partir de ellas.

Por ejemplo, usando solamente ¬ y ∨:

p ∧ q

puede definirse como:

¬(¬p ∨ ¬q)



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">94</strong></p>



## **14. Incluso una sola conectiva puede alcanzar**

Gamut introduce la conectiva ↓, conocida como **daga de Quine** (NOR).

Su comportamiento esencial es:

p ↓ q = ¬(p ∨ q)

Es verdadera solamente cuando ambas son falsas.

Lo sorprendente es que:

Usando solamente ↓ repetidas veces se puede expresar cualquier función de verdad.

Por lo tanto:

{↓}

es funcionalmente completo.

Esto muestra algo conceptualmente interesante: **una sola conectiva adecuadamente elegida puede bastar para construir toda la lógica proposicional veritativo-funcional.**

# **15. Conmutatividad**

La interpretación mediante funciones también explica conceptos vistos anteriormente.

Por ejemplo:

p ∧ q

y:

q ∧ p

siempre tienen el mismo valor.

En términos de funciones:

f∧(x,y) = f∧(y,x)

Por eso ∧ es **conmutativa**.

También:

f∨(x,y) = f∨(y,x)

Así que ∨ también es conmutativa.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">95</strong></p>



1 → 0 = 0

pero:

0 → 1 = 1

Entonces:

p → q

no es equivalente en general a:

q → p

## **16. Asociatividad**

Una función es asociativa cuando no importa cómo agrupamos sus argumentos.

Por ejemplo:

(p ∧ q) ∧ r

es equivalente a:

p ∧ (q ∧ r)

Entonces podemos escribir simplemente:

p ∧ q ∧ r

Lo mismo sucede con ∨.

En términos de funciones:

f∧(x, f∧(y,z)) = f∧(f∧(x,y), z)

Esto explica formalmente por qué en secciones anteriores podíamos eliminar ciertos paréntesis.

# **17. Una advertencia importante sobre ↔**

El texto termina señalando una sutileza.

Aunque una conectiva sea asociativa, **no siempre debemos interpretar intuitivamente una cadena de conectivas como si expresara una relación entre todos sus miembros simultáneamente**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">96</strong></p>



p ↔ q ↔ r

no debe interpretarse automáticamente como:

"p, q y r tienen todos el mismo valor de verdad".

Formalmente estamos aplicando repetidamente una **función binaria**.

Este tipo de ejemplo muestra por qué es importante distinguir entre:

cómo funciona formalmente una conectiva; y cómo ciertas construcciones del lenguaje natural parecen funcionar intuitivamente.

# **18. Mapa conceptual de §2.6**

Podemos condensar toda la sección así:

CONECTIVAS │ ▼ pueden interpretarse como │ ▼ FUNCIONES DE VERDAD │ ├── unarias │ └── ¬ │ └── binarias ├── ∧ ├── ∨ ├── → └── ↔ │ ▼ cualquier tabla posible puede expresarse mediante fórmulas proposicionales │ ▼ COMPLETITUD FUNCIONAL

## **Lo esencial para recordar**

- **1. Una conectiva veritativo-funcional es interpretable como una función sobre valores de verdad.**
- **2. ¬ es unaria; ∧, ∨, → y ↔ son binarias.**
- **3. Una tabla de verdad puede verse simplemente como la definición de una función de verdad.**
- **4. Cualquier función de verdad puede expresarse mediante una fórmula proposicional.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">97</strong></p>



**5. Para construir una fórmula a partir de una tabla:**

filas con 1 ↓ una conjunción por fila ↓ 0 → variable negada 1 → variable normal ↓ unir todas las filas con ∨

#### **6. No necesitamos todas las conectivas.** Por ejemplo:

{¬, ∨} {¬, ∧} {¬, →}

son conjuntos funcionalmente completos.

Incluso existen conectivas individuales, como ↓, que por sí solas permiten expresar todas las funciones de verdad.

La idea más importante para entender §2.6 es, entonces: **las tablas de verdad no son sólo una técnica para calcular verdadero/falso; matemáticamente describen funciones, y las fórmulas de la lógica proposicional son capaces de representar cualquier función posible sobre valores de verdad.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">98</strong></p>



# <span id="page-97-0"></span>**2.7 Conectivas coordinantes y subordinantes — Resumen didáctico**

Esta sección es bastante más técnica que las anteriores. La idea principal, sin embargo, es sencilla: **Gamut muestra que la implicación → puede analizarse de una manera que se parece más a la estructura gramatical de "si... entonces..." del lenguaje natural, sin cambiar su significado lógico.** Además, usa este análisis para mostrar con más claridad el **principio de composicionalidad**.

## **1. El problema: la lógica trata igual a conectivas que gramaticalmente no funcionan igual**

Hasta ahora escribíamos:

**p** ∧ **q**

**p** ∨ **q**

**p → q**

y las tratábamos a todas como **conectivas binarias**: toman dos fórmulas y producen una nueva.

Esquemáticamente:

p q \ / ∧ | p ∧ q

y:

p q \ / → | p → q

Desde el punto de vista de la lógica proposicional tradicional, funcionan estructuralmente de manera similar.

Pero Gamut señala que **en el lenguaje natural hay una diferencia gramatical**.

# **2. Conectivas coordinantes**

Expresiones como:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">99</strong></p>



Juan estudia **o** María trabaja.

ponen las dos oraciones aproximadamente al mismo nivel.

Tenemos:

Juan estudia + María trabaja ↓ Juan estudia Y María trabaja

Ninguna oración está subordinada a la otra.

Por eso y y o son **coordinantes**.

Sus contrapartidas lógicas son:

∧

∨

# **3. "Si... entonces..." funciona de otra manera**

Consideremos:

**Si** Juan estudia, **entonces** aprueba.

Gramaticalmente podemos analizarla en dos pasos.

Primero tomamos:

Juan estudia.

y construimos:

**si Juan estudia...**

Todavía falta algo:

Si Juan estudia... ¿qué?

Después esa expresión se aplica a:

Juan aprueba.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">100</strong></p>



Si Juan estudia, entonces Juan aprueba.

Esquemáticamente:

p ↓ "si p, entonces..." ↓ se aplica a q ↓ "si p, entonces q"

Por eso Gamut propone considerar si... entonces... como una **conectiva subordinante**.

## **4. Dos maneras de analizar p → q**

La forma tradicional que veníamos utilizando es:

p q \ / → | p → q

→ recibe simultáneamente dos fórmulas.

Gamut propone alternativamente:

p ↓ "si p, entonces..." ↓ aplicamos eso a q ↓ p → q

La diferencia es importante sintácticamente:

## **Análisis tradicional**

→ funciona como una conectiva **binaria**:

**→(p,q)**

## **Análisis subordinante**

Primero → toma p:

**→(p)**

y eso produce algo equivalente a:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">101</strong></p>



**"si p, entonces..."**

Luego esa expresión toma q.

## **5. Una analogía con funciones**

Esto se entiende mucho mejor usando §2.4.

Una función binaria puede pensarse como:

**f(x,y)**

Pero también podemos imaginarla "por etapas":

x ↓ f(x) ↓ obtenemos una nueva función ↓ esa función recibe y ↓ resultado final

En vez de:

#### **f(x,y)**

tenemos conceptualmente:

#### **f(x)(y)**

Eso es exactamente lo que Gamut está haciendo con el condicional.

En vez de interpretar directamente:

**p → q**

como una función que recibe p y q, podemos interpretar:

"si p, entonces..."

como una función que está **esperando recibir el consecuente**.

# **6. Las cuatro categorías del nuevo lenguaje**

Con esta presentación alternativa aparecen cuatro categorías de expresiones.

| Categoría          | Ejemplo     |   |
|--------------------|-------------|---|
| Fórmulas           | p , q , p ∧ | q |
| Conectivas unarias | ¬           |   |



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">102</strong></p>



| Categoría                        | Ejemplo |
|----------------------------------|---------|
| Conectivas coordinantes binarias | ∧ , ∨   |
| Conectiva subordinante           | →       |

Lo novedoso es separar:

<sup>∧</sup>**,** <sup>∨</sup>

de:

**→**

porque reflejan estructuras diferentes del lenguaje natural.

# **7. La implicación puede fabricar una conectiva unaria**

Supongamos que tenemos:

**p**

Al combinar la conectiva subordinante con p obtenemos algo equivalente a:

**si p, entonces...**

Eso todavía no es una fórmula completa.

Es una especie de **conectiva unaria compuesta** que espera otra fórmula.

Por ejemplo:

p ↓ →(p) ↓ "si p, entonces..."

Ahora podemos aplicarla a q:

→(p) + q ↓ "si p, entonces q"

Y obtenemos finalmente algo equivalente al conocido:

**p → q**

# **8. Un ejemplo más complejo**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">103</strong></p>



En el análisis tradicional:

p q \ / ∧ | p ∧ q r \ / → | (p ∧ q) → r

En la versión subordinante, primero construimos:

**p** ∧ **q**

Después:

**si p** ∧ **q, entonces...**

Y finalmente aplicamos eso a r:

p ∧ q ↓ "si p ∧ q, entonces..." ↓ se aplica a r ↓ "si p ∧ q, entonces r"

El resultado semántico es exactamente el mismo.

# **9. ¿Para qué hacer semejante complicación?**

Porque permite que la estructura formal se parezca más a la **estructura gramatical del lenguaje natural**.

En el lenguaje natural:

#### p **y** q

funciona coordinando p y q.

Mientras que:

**si p**, entonces q

tiene una estructura de subordinación.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">104</strong></p>



# **10. El principio de composicionalidad**

La sección utiliza todo esto para volver a una idea que apareció varias veces en el capítulo 1:

**El significado de una expresión compuesta está determinado por el significado de sus componentes y por la manera en que esos componentes fueron combinados.**

Por ejemplo:

**p** ∧ **q**

se interpreta a partir de:

significado de p + significado de q + significado de ∧ ↓ significado de p ∧ q

Si trabajamos simplemente con valores de verdad:

I(p) = 1 I(q) = 0

y sabemos qué función representa ∧, entonces:

**I(p** ∧ **q) = f**∧**(1,0) = 0**

La interpretación de la fórmula completa surge **sistemáticamente de las interpretaciones de sus partes**.

Eso es composicionalidad.

# **11. La función de interpretación I**

Gamut introduce ahora una función general:

**I**

que significa aproximadamente:

**"la interpretación de..."**

Por ejemplo:

**I(p)**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">105</strong></p>



**I(¬) = f¬**

**I(**∧**) = f**<sup>∧</sup>

**I(**∨**) = f**<sup>∨</sup>

Es decir:

| expresión | interpretación        |
|-----------|-----------------------|
| ¬ →       | función de negación   |
| ∧ →       | función de conjunción |
| ∨ →       | función de disyunción |

Así, por ejemplo:

**I(p** ∧ **q)**

se calcula como:

**I(**∧**)(I(p), I(q))**

En castellano:

Tomá el valor de p, tomá el valor de q y aplicales la función correspondiente a ∧.

## **12. ¿Qué ocurre con la implicación subordinante?**

Acá aparece la parte más abstracta de la sección.

Si tratáramos → como siempre, tendríamos una función binaria:

**f→(x,y)**

Por ejemplo:

**f→(1,0) = 0**

Pero ahora queremos hacerlo **en dos pasos**.

Primero introducimos el antecedente.

Supongamos:

**p → q**

Primero miramos cuánto vale p.

Hay solamente dos posibilidades.

## **Caso A: el antecedente es verdadero**

Supongamos:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">106</strong></p>



¿De qué depende el resultado?

Miremos:

¡El resultado es exactamente igual a q!

Por eso, cuando el antecedente es verdadero, obtenemos la **función identidad**:

**fid**

definida como:

**fid(1) = 1**

**fid(0) = 0**

Es decir:

1 → q ↓ devuelve simplemente q

## **13. Caso B: el antecedente es falso**

Ahora:

**p = 0**

Tenemos:

**0 → q**

Miremos:

No importa cuánto valga q.

Siempre obtenemos:

**1**

Entonces necesitamos una función:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">107</strong></p>



**f1(0) = 1**

Es decir:

0 → q ↓ siempre devuelve 1

## **14. La idea completa del condicional**

Ahora podemos entender el análisis "por pasos".

Si el antecedente es:

## **Verdadero**

1 → ...

produce una función que dice:

"dame el consecuente y te devolveré su mismo valor".

Es decir:

**fid**

#### **Falso**

0 → ...

produce una función que dice:

"dame lo que quieras; devolveré verdadero".

Es decir:

**f1**

Por eso Gamut define una función g→:

g→(1) = fid g→(0) = f1

Este es probablemente el punto conceptualmente más difícil de la sección.

g→ **no devuelve directamente un valor de verdad**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">108</strong></p>



valor del antecedente ↓ g→ ↓ una función que espera el valor del consecuente ↓ valor final

# **15. Ejemplo completo**

Supongamos:

**p = 1**

**q = 0**

Queremos evaluar:

**p → q**

Primero:

p = 1 ↓ g→(1) ↓ fid

Entonces ahora aplicamos fid al valor de q:

q = 0 ↓ fid(0) ↓ 0

Por lo tanto:

**1 → 0 = 0**

Exactamente como en la tabla de verdad tradicional.

Ahora supongamos:

**p = 0**

**q = 0**

Primero:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">109</strong></p>



p = 0 ↓ g→(0) ↓ f1

Después:

q = 0 ↓ f1(0) ↓ 1

Entonces:

**0 → 0 = 1**

Otra vez obtenemos exactamente la tabla tradicional.

# **16. No cambia la lógica**

Esto es fundamental.

Gamut **no está proponiendo un nuevo significado para →**.

Está mostrando **otra manera de analizar exactamente el mismo significado**.

Ambos análisis producen:

| p | q | p → q |
|---|---|-------|
| 1 | 1 | 1     |
| 1 | 0 | 0     |
| 0 | 1 | 1     |
| 0 | 0 | 1     |

Por eso:

ANÁLISIS TRADICIONAL

(p,q) ↓ f→ ↓ resultado

y:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">110</strong></p>



ANÁLISIS SUBORDINANTE p ↓ g→ ↓ función ↓ se aplica a q ↓ resultado

terminan dando exactamente lo mismo.

# **17. ¿Qué quiere demostrar realmente Gamut?**

Hay dos conclusiones importantes.

## **Primera: sintaxis y semántica no son lo mismo**

Podemos cambiar **la manera sintáctica de construir una expresión** sin cambiar necesariamente su significado.

La implicación puede analizarse:

como una conectiva binaria coordinante; o "por pasos" como subordinante.

Y conservar exactamente las mismas condiciones de verdad.

### **Segunda: la composicionalidad queda más visible**

Cada expresión tiene su propia interpretación:

p → valor de verdad ¬ → función ∧ → función ∨ → función → → función que produce funciones

Y el significado de las expresiones complejas se construye sistemáticamente a partir de esas partes.

# **18. Qué conviene realmente estudiar de §2.7**

No le daría el mismo peso a toda la maquinaria técnica. Para entender la sección, lo esencial es esto:

- **1. ∧ y ∨ son coordinantes:** combinan dos fórmulas que están al mismo nivel.
- **2. El "si... entonces..." del lenguaje natural es subordinante:** primero construimos "si p..." y después lo aplicamos a q.
- **3. Por eso p → q puede analizarse en dos etapas sin modificar su tabla de verdad.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">111</strong></p>



**1 → q**

tiene el mismo valor que q.

#### **5. Si el antecedente es falso:**

**0 → q**

siempre vale 1.

Por eso:

antecedente = 1 → función identidad antecedente = 0 → función siempre verdadera

#### **6. Todo esto sirve para mostrar de manera especialmente clara el principio de composicionalidad:**

El significado de una expresión compleja se obtiene sistemáticamente del significado de sus partes y de la forma en que fueron combinadas.

En una frase: **§2.7 no cambia cómo resolvemos p → q; muestra que la misma implicación puede construirse e interpretarse de una manera más parecida al "si... entonces..." del lenguaje natural, y utiliza esto para hacer explícita la composicionalidad del significado.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">112</strong></p>



# <span id="page-111-0"></span>**4.1 Argumentos y esquemas de argumento — Resumen didáctico**

Hasta ahora el foco estaba puesto principalmente en **cuándo una fórmula es verdadera o falsa**. A partir del capítulo 4 cambia la pregunta:

**Si aceptamos ciertas oraciones como verdaderas, ¿qué otras oraciones estamos obligados lógicamente a aceptar?**

Ahí aparecen los conceptos de **premisa, conclusión, consecuencia lógica, validez y derivación**.

## **1. De verdad a inferencia**

Supongamos:

- 1. p → q
- 2. p
- 3. Por lo tanto, q

Las primeras dos fórmulas son las **premisas** y q es la **conclusión**.

La cuestión que ahora interesa no es simplemente si p, q o p → q son verdaderas.

La pregunta es:

**¿Puede ocurrir que las premisas sean verdaderas y la conclusión falsa?**

Si la respuesta es **no**, el argumento es válido.

# **2. Esquema de argumento**

Formalmente, un argumento se representa:

**φ**₁**, φ**₂**, ..., φ**ₙ **/ ψ**

donde:

φ₁, ..., φₙ = premisas ψ = conclusión / puede leerse como **"por lo tanto"**

Por ejemplo:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">113</strong></p>



Si p, entonces q. p. Por lo tanto, q.

Si la conclusión se sigue necesariamente de las premisas, decimos que:

ψ es una **consecuencia lógica** de φ₁, ..., φₙ.

# **3. Validez no significa que las premisas sean verdaderas**

Este punto sigue siendo fundamental.

Un argumento es válido cuando:

**Si sus premisas fueran todas verdaderas, entonces su conclusión necesariamente también sería verdadera.**

Por lo tanto, la validez estudia la **relación entre premisas y conclusión**, no si las premisas son efectivamente verdaderas en el mundo real.

El caso que tenemos que evitar es:

Si encontramos siquiera **un caso** así, tenemos un **contraejemplo** y el argumento es inválido.

## **4. La validez depende de las constantes lógicas**

Consideremos:

- 1. Gaspar es más grande que Juan.
- 2. Juan es más grande que Pedro.
- 3. Por lo tanto, Gaspar es más grande que Pedro.

Intuitivamente parece válido porque sabemos que **"más grande que" es transitivo**.

Pero al formalizar:

**Ggj, Gjp / Ggp**

la lógica de predicados no sabe por sí misma que G significa "ser más grande que".

G es simplemente una letra de predicado.

Por eso, formalmente, el argumento no resulta válido.

Para hacerlo válido debemos explicitar la transitividad como una premisa adicional:

#### <sup>∀</sup>**x**∀**y**∀**z((Gxy** ∧ **Gyz) → Gxz)**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">114</strong></p>



Ahora sí la información necesaria para la inferencia está explícitamente representada.

#### **Idea importante**

La lógica sólo puede utilizar aquello que está expresado formalmente.

No puede "adivinar" propiedades del significado de G.

## **5. Dos maneras de estudiar la validez**

Este es el punto central de §4.1.

Gamut presenta **dos enfoques diferentes**:

![](.assets/gamut_comentarios/_page_113_Diagram_8.jpeg)

Ambos intentan responder la misma pregunta:

**¿La conclusión se sigue necesariamente de las premisas?**

Pero lo hacen de maneras completamente distintas.

# **6. Enfoque semántico:** <sup>⊨</sup>

El enfoque semántico utiliza:

modelos; interpretaciones; valores de verdad.

La idea es:

Un argumento es semánticamente válido cuando **no existe ningún modelo** en el cual todas sus premisas sean verdaderas y su conclusión sea falsa.

Se representa mediante el símbolo:

⊨



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">115</strong></p>



**p → q, p** ⊨ **q**

se lee:

"q es consecuencia lógica de p → q y p."

o:

"p → q y p implican semánticamente q."

## **7. ¿Cómo pensar** <sup>⊨</sup>**?**

Una forma muy útil es:

#### **Premisas** ⊨ **Conclusión**

significa:

**En todo modelo en el que las premisas son verdaderas, la conclusión también es verdadera.**

Por lo tanto, para demostrar que:

**φ**₁**, ..., φ**ₙ <sup>⊨</sup> **ψ**

debemos descartar la posibilidad:

**φ**₁ **= V, ..., φ**ₙ **= V y ψ = F**

# **8. Ejemplo proposicional**

Consideremos:

**p → q, p** ⊨ **q**

Buscamos una fila donde:

p → q = V p = V q = F

Hacemos la tabla:

| p | q | p → q |
|---|---|-------|
| V | V | V     |
| V | F | F     |
| F | V | V     |
| F | F | V     |



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">116</strong></p>



y:

**q = F**

es:

Pero allí la otra premisa p → q es falsa.

Por lo tanto, **no existe una fila donde todas las premisas sean verdaderas y la conclusión falsa**.

Entonces:

**p → q, p** ⊨ **q**

El argumento es semánticamente válido.

# **9. Para demostrar invalidez alcanza un contraejemplo**

Consideremos:

**p → q, q / p**

¿Es válido?

Buscamos:

premisas = V conclusión = F

Tenemos:

Aquí:

p → q = V q = V p = F

Encontramos exactamente lo que buscábamos.

Por lo tanto:

**p → q, q** ⊭ **p**

El argumento es inválido.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">117</strong></p>



**Para demostrar invalidez, alcanza encontrar un modelo o valuación donde todas las premisas sean verdaderas y la conclusión falsa.**

## **10. ¿Qué ocurre cuando no hay premisas?**

Podemos tener:

<sup>⊨</sup> **ψ**

Esto significa que ψ se sigue **sin necesitar ninguna premisa**.

En lógica proposicional significa simplemente que ψ es una **tautología**.

Por ejemplo:

<sup>⊨</sup> **p** ∨ **¬p**

porque p ∨ ¬p es verdadera bajo toda valuación.

Esto conecta directamente el capítulo 4 con lo que viste en §2.5.

## **11. Enfoque sintáctico:** <sup>⊢</sup>

Ahora aparece una segunda manera completamente diferente de demostrar que una conclusión se sigue de ciertas premisas.

En lugar de considerar **todos los modelos posibles**, utilizamos **reglas de inferencia**.

Por ejemplo:

- 1. p → q Premisa
- 2. p Premisa
- 3. q E→, 1,2

Construimos una **derivación**.

Esto se representa:

**p → q, p** ⊢ **q**

El símbolo:

⊢

se lee aproximadamente:

"q es derivable a partir de p → q y p."

Este es el enfoque **sintáctico**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">118</strong></p>



| Símbolo Enfoque | Pregunta                                                            |
|-----------------|---------------------------------------------------------------------|
| ⊨ Semántico     | ¿En todo modelo donde las premisas son V, la conclusión es V?       |
| ⊢ Sintáctico    | ¿Puedo construir una derivación de la conclusión usando las reglas? |

Podés recordarlo así:

⊨ → SEMÁNTICA modelos verdad valuaciones ⊢ → SINTAXIS reglas pasos demostraciones deducción natural

Por ejemplo:

**p → q, p** ⊨ **q**

dice que no existe un caso semántico donde las premisas sean verdaderas y q falsa.

Mientras que:

**p → q, p** ⊢ **q**

dice que podemos **demostrar formalmente** q a partir de esas premisas.

# **13. Deducción natural**

El método sintáctico que utilizará Gamut es la **deducción natural**.

La idea es tener una cantidad finita de reglas muy simples, como:

I∧ — introducción de la conjunción E∧ — eliminación de la conjunción I∨ — introducción de la disyunción E∨ — eliminación de la disyunción I→ — introducción del condicional E→ — eliminación del condicional etc.

Luego combinamos esos pequeños pasos para construir una **derivación**.

Por ejemplo:

**p** ∧ **q** ⊢ **q**

se demuestra:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">119</strong></p>



1. p ∧ q Premisa 2. q E∧ 1

La línea 2 se obtiene legítimamente de la línea 1 mediante una regla del sistema.

# **14. Entonces, ¿qué es una derivación?**

Una **derivación** es una cadena de fórmulas donde cada nuevo paso está justificado por:

una premisa; un supuesto permitido; o una regla de inferencia aplicada a líneas anteriores.

Por ejemplo:

1. p ∧ q Premisa 2. p E∧ 1 3. p ∨ r I∨ 2

Entonces hemos demostrado:

**p** ∧ **q** ⊢ **p** ∨ **r**

Esta es precisamente la clase de ejercicios de deducción natural que venís resolviendo.

## **15. Dos caminos para llegar al mismo lugar**

Tenemos entonces:

![](.assets/gamut_comentarios/_page_118_Diagram_12.jpeg)

Conceptualmente son métodos muy distintos.

Pero Gamut adelanta un resultado fundamental:

**Para la lógica que estamos estudiando, ambos métodos terminan identificando exactamente las mismas inferencias como válidas.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">120</strong></p>



# **16. Consecuencia lógica y significado**

La sección termina conectando todo esto con el **significado**.

Si:

**φ** ⊨ **ψ**

significa que aceptar φ nos obliga lógicamente a aceptar ψ.

Pero supongamos que ocurre en ambas direcciones:

**φ** ⊨ **ψ**

y:

**ψ** ⊨ **φ**

Entonces ambas fórmulas tienen el mismo comportamiento semántico.

Eso significa que son **lógicamente equivalentes**.

Podemos escribir la idea como:

φ implica ψ + ψ implica φ ↓ φ y ψ son equivalentes

Esto conecta nuevamente con §2.5.

# **17. Principio de extensionalidad**

De aquí aparece otra idea: si dos fórmulas son lógicamente equivalentes, pueden sustituirse una por otra sin cambiar el **significado extensional** de la expresión.

Por ejemplo, sabemos que:

**¬¬p**

y:

**p**

son equivalentes.

Entonces, en contextos extensionales, podemos reemplazar una por la otra preservando el valor de verdad.

A esto el texto lo denomina **principio de extensionalidad**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">121</strong></p>



![](.assets/gamut_comentarios/_page_120_Diagram_0.jpeg)

## **Lo fundamental para estudiar**

Quedate especialmente con estas cinco ideas:

- **1. Un argumento tiene premisas y conclusión.**
- **2. Es válido si es imposible que todas las premisas sean verdaderas y la conclusión falsa.**
- **3.** ⊨ **pertenece al enfoque semántico:**

**φ**₁**, ..., φ**ₙ <sup>⊨</sup> **ψ**

= en todo modelo donde las premisas son verdaderas, ψ también lo es.

**4.** ⊢ **pertenece al enfoque sintáctico:**

**φ**₁**, ..., φ**ₙ <sup>⊢</sup> **ψ**

= existe una derivación de ψ a partir de esas premisas.

**5. La gran conexión que va a desarrollar el capítulo es:**

SEMÁNTICA SINTAXIS φ₁,...,φₙ ⊨ ψ ↔ φ₁,...,φₙ ⊢ ψ modelos / verdad derivaciones / reglas

Es decir: **dos métodos radicalmente distintos —uno basado en verdad y modelos y otro basado en manipulación formal mediante reglas— terminan capturando la misma noción de consecuencia lógica.**

Ese contraste entre ⊨ **y** ⊢ es probablemente la idea más importante que tenés que llevarte de esta sección, porque estructura prácticamente todo el capítulo 4.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">122</strong></p>



## <span id="page-121-0"></span>**4.2 Relaciones de inferencia semánticas**

## **4.2.1 Validez semántica**

Esta sección desarrolla con más precisión algo que ya apareció en §4.1: qué significa exactamente escribir

**φ**₁**, ..., φ**ₙ <sup>⊨</sup> **ψ**

La idea central es muy sencilla:

**La conclusión es consecuencia semántica de las premisas cuando no existe ningún caso posible en el que todas las premisas sean verdaderas y la conclusión sea falsa.**

## **1. ¿Qué significa** <sup>⊨</sup>**?**

Tenemos un esquema:

**φ**₁**, φ**₂**, ..., φ**ₙ **/ ψ**

donde:

φ₁, ..., φₙ son las **premisas**; ψ es la **conclusión**.

Escribimos:

**φ**₁**, ..., φ**ₙ <sup>⊨</sup> **ψ**

cuando, siempre que todas las premisas sean verdaderas, la conclusión también tiene que ser verdadera.

La forma más práctica de recordarlo es:

**Válido = imposible tener premisas V y conclusión F.**

Es decir, buscamos el patrón prohibido:

Si aparece al menos una vez → **inválido**.

Si nunca aparece → **válido**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">123</strong></p>



significa:

Para **toda valuación** V, si todas las premisas valen 1, entonces ψ también vale 1.

Como tenemos una cantidad finita de letras proposicionales, podemos comprobarlo mediante una **tabla de verdad**.

Por ejemplo:

**p** ∧ **q** ⊨ **p**

La única situación que nos interesa especialmente es aquella donde la premisa es verdadera:

| p | q | p ∧ q | p |
|---|---|-------|---|
| V | V | V     | V |
| V | F | F     | V |
| F | V | F     | F |
| F | F | F     | F |

Cuando p ∧ q es verdadera, p también lo es.

Por lo tanto:

**p** ∧ **q** ⊨ **p**

## **3. Para probar invalidez: encontrar un contraejemplo**

Ahora:

**p** ∨ **q / p**

¿Es válido?

Buscamos:

**premisa = V conclusión = F**

Tomemos:

**p = F q = V**

Entonces:

**p** ∨ **q = V**

pero:

**p = F**

Encontramos el patrón prohibido:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">124</strong></p>



Por lo tanto:

**p** ∨ **q** ⊭ **p**

La valuación:

**V(p) = 0, V(q) = 1**

es un **contraejemplo**.

## **Regla fundamental**

Para demostrar que un argumento es inválido, no necesito revisar todos los casos: **me alcanza con encontrar uno** donde las premisas sean verdaderas y la conclusión falsa.

## **4. Ejemplo del libro: argumento válido**

El texto analiza:

**p → (q** ∧ **r), q → ¬r / ¬p**

Queremos determinar si:

**p → (q** ∧ **r), q → ¬r** ⊨ **¬p**

En una tabla completa habría 8 valuaciones porque tenemos p, q y r.

Pero no necesitamos analizar detenidamente todas.

Sólo buscamos las filas donde:

**p → (q** ∧ **r) = V**

y:

**q → ¬r = V**

Cuando ambas premisas son verdaderas, el libro comprueba que:

**¬p = V**

en todos esos casos.

Entonces no existe contraejemplo.

Por lo tanto:

**p → (q** ∧ **r), q → ¬r** ⊨ **¬p**

# **5. Ejemplo del libro: argumento inválido**

**¬p → (q** ∧ **¬r), ¬q → ¬r / p**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">125</strong></p>



**¬p → (q** ∧ **¬r), ¬q → ¬r** ⊨ **p**

El libro encuentra la valuación:

**p = F q = V r = F**

Con ella:

**¬p → (q** ∧ **¬r) = V**

**¬q → ¬r = V**

pero:

**p = F**

Es exactamente:

Premisa 1 = V Premisa 2 = V Conclusión = F

Entonces tenemos un **contraejemplo**.

Por lo tanto:

**¬p → (q** ∧ **¬r), ¬q → ¬r** ⊭ **p**

## **6. Método mecánico para los ejercicios**

Para los ejercicios de este tipo podés aplicar siempre el mismo procedimiento:

#### **Paso 1 — Separar premisas y conclusión**

Por ejemplo:

**p, q → p / q**

Premisas:

p

q → p

Conclusión:

q

#### **Paso 2 — Buscar premisas verdaderas**

Queremos:

**p = V**

y:

**q → p = V**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">126</strong></p>



Como la conclusión es q, ponemos:

**q = F**

Ahora:

p = V q → p = F → V = V q = F

Tenemos:

p = V ← premisa q → p = V ← premisa q = F ← conclusión

Contraejemplo encontrado.

Entonces:

**p, q → p** ⊭ **q**

Es inválido.

Este método muchas veces permite resolver los ejercicios **sin construir toda la tabla de verdad**.

# **7. ¿Qué cambia en lógica de predicados?**

La definición conceptual es exactamente la misma:

**Buscamos si puede existir un modelo donde todas las premisas sean verdaderas y la conclusión falsa.**

Pero ahora no tenemos simples valuaciones de p, q, r.

Tenemos **modelos** con:

dominio; individuos; predicados; relaciones; constantes; etc.

Por eso un contraejemplo en lógica de predicados recibe también el nombre de **contramodelo**.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">127</strong></p>



Hay algún mentiroso. Por lo tanto, todos son mentirosos.

Obviamente queremos mostrar que es inválido.

Necesitamos construir un mundo donde:

<sup>∃</sup>**xLx = V**

pero:

<sup>∀</sup>**xLx = F**

Tomemos un dominio muy pequeño:

**D = {1, 2}**

y hagamos que solamente 1 sea L:

**L = {1}**

Entonces:

1 es L → V 2 es L → F

Por lo tanto:

<sup>∃</sup>**xLx = V**

porque existe al menos un L.

Pero:

<sup>∀</sup>**xLx = F**

porque no todos son L.

Entonces:

<sup>∃</sup>**xLx** <sup>⊭</sup> <sup>∀</sup>**xLx**

Construimos un **contramodelo**.

# **9. Ejemplo válido: ∀xSx / Sa**

Ahora:

<sup>∀</sup>**xSx / Sa**

En lenguaje natural podría ser:

Todos son mortales. Por lo tanto, Sócrates es mortal.

Si:

<sup>∀</sup>**xSx = V**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">128</strong></p>



Entonces necesariamente:

**Sa = V**

No podemos construir un modelo donde:

<sup>∀</sup>**xSx = V**

y:

**Sa = F**

Por eso:

<sup>∀</sup>**xSx** ⊨ **Sa**

# **10. Un ejemplo muy importante con cuantificadores**

El libro compara dos estructuras que parecen similares.

Primero:

<sup>∀</sup>**x**∃**y Axy**

significa:

**Para todo x, existe algún y tal que x se relaciona con y.**

Por ejemplo:

Todos aman a alguien.

Pero:

<sup>∃</sup>**y**∀**x Axy**

significa:

**Existe un mismo y tal que todos los x se relacionan con él.**

Por ejemplo:

Hay alguien a quien todos aman.

No significan lo mismo.

Podría ocurrir:

Ana ama a Beatriz. Beatriz ama a Ana.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">129</strong></p>



Todos aman a alguien.

es verdadero.

Pero:

Existe alguien a quien todos aman.

es falso.

Por eso:

<sup>∀</sup>**x**∃**y Axy** <sup>⊭</sup> <sup>∃</sup>**y**∀**x Axy**

# **11. Pero la dirección inversa sí funciona**

Ahora supongamos:

<sup>∃</sup>**y**∀**x Axy**

Hay **una persona determinada** a quien todos aman.

Entonces obviamente cada persona ama a alguien: justamente a esa persona.

Por eso:

<sup>∃</sup>**y**∀**x Axy** <sup>⊨</sup> <sup>∀</sup>**x**∃**y Axy**

Esta diferencia es muy importante:

∀x∃y Axy ⊭ ∃y∀x Axy

∃y∀x Axy ⊨ ∀x∃y Axy

El **orden de los cuantificadores importa**.

## **12. Otro caso importante: existencia**

El texto analiza:

<sup>∀</sup>**x(Hx → Mx) /** ∃**x(Hx** ∧ **Mx)**

En lenguaje natural:

Todos los hombres son mortales. Por lo tanto, algunos hombres son mortales.

Parece razonable, pero **formalmente es inválido**.

¿Por qué?

Porque podría no haber ningún hombre.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">130</strong></p>



**H =** ∅

No hay ningún H.

Entonces:

<sup>∀</sup>**x(Hx → Mx)**

es verdadera, porque no existe ningún H que viole la condición.

Pero:

<sup>∃</sup>**x(Hx** ∧ **Mx)**

es falsa porque no existe ningún H.

Por tanto:

<sup>∀</sup>**x(Hx → Mx)** <sup>⊭</sup> <sup>∃</sup>**x(Hx** ∧ **Mx)**

#### **Lección importante**

En lógica de predicados moderna, decir **"Todos los A son B" no implica que existan A**.

Por ejemplo:

Todos los unicornios son cuadrúpedos.

no permite concluir:

Existen unicornios cuadrúpedos.

# **13. Si agregamos existencia, se vuelve válido**

Si agregamos:

#### <sup>∃</sup>**xHx**

entonces tenemos:

<sup>∀</sup>**x(Hx → Mx),** ∃**xHx** <sup>⊨</sup> <sup>∃</sup>**x(Hx** ∧ **Mx)**

Porque:

- 1. ∃xHx nos garantiza que existe algún H.
- 2. ∀x(Hx → Mx) nos dice que todo H es M.
- 3. Por lo tanto, ese individuo es H ∧ M.
- 4. Entonces existe algún H ∧ M.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">131</strong></p>



# **14. Diferencia crucial entre proposicional y predicados**

En lógica proposicional, si tenemos n letras proposicionales, sabemos exactamente cuántas valuaciones debemos considerar:

**2ⁿ**

Por ejemplo:

1 letra → 2 filas 2 letras → 4 filas 3 letras → 8 filas 4 letras → 16 filas

Por eso las tablas de verdad constituyen un **procedimiento de decisión**: tarde o temprano terminamos.

En lógica de predicados la situación es diferente.

Los modelos pueden tener dominios:

de 1 elemento; de 2; de 3; ... o infinitos.

Por eso no podemos simplemente hacer una enorme "tabla de todos los modelos".

El texto adelanta aquí el **Teorema de Church**: no existe un procedimiento general que, para cualquier argumento de lógica de predicados, siempre determine en una cantidad finita de pasos si es válido o inválido.

## **4.2.2 Principio de extensionalidad**

Esta parte es bastante más abstracta, pero la idea de fondo es sencilla.

## **15. Inferencia y condicional**

El Teorema 1 establece la relación entre:

**φ** ⊨ **ψ**

y:

<sup>⊨</sup> **φ → ψ**

Es decir:

**Decir que ψ es consecuencia lógica de φ equivale a decir que φ → ψ es universalmente válida.**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">132</strong></p>



<sup>⊨</sup> **(p** ∧ **q) → p**

La segunda fórmula es una tautología.

## **16. Varias premisas pueden convertirse en un condicional**

También podemos transformar:

**φ**₁**, φ**₂**, ..., φ**ₙ <sup>⊨</sup> **ψ**

en una única fórmula:

<sup>⊨</sup> **(φ**<sup>₁</sup> <sup>∧</sup> **φ**<sup>₂</sup> <sup>∧</sup> **...** ∧ **φ**ₙ**) → ψ**

Por ejemplo:

**p → q, p** ⊨ **q**

equivale a:

<sup>⊨</sup> **((p → q)** ∧ **p) → q**

Así podemos transformar una pregunta acerca de la **validez de un argumento** en una pregunta acerca de la **validez universal de una fórmula**.

## **17. Inferencia mutua = equivalencia**

El Teorema 3 conecta tres ideas:

#### **Primera forma**

**φ** ⊨ **ψ**

y:

**ψ** ⊨ **φ**

### **Segunda forma**

φ y ψ son equivalentes.

#### **Tercera forma**

<sup>⊨</sup> **φ ↔ ψ**

Las tres dicen esencialmente lo mismo.

Por ejemplo:

**¬¬p** ⊨ **p**

y:

**p** ⊨ **¬¬p**

**p 𠪪p**



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">133</strong></p>



<sup>⊨</sup> **p ↔ ¬¬p**

# **18. Principio de extensionalidad**

Ahora llegamos a la idea central de §4.2.2:

**Si dos expresiones son equivalentes, podemos sustituir una por la otra dentro de una expresión mayor sin cambiar su valor de verdad.**

Supongamos:

**φ ≡ ψ**

y tenemos una fórmula:

**χ**

que contiene φ.

Si reemplazamos esa aparición de φ por ψ, obtenemos otra fórmula con el mismo valor de verdad. Ejemplo sencillo:

Sabemos:

**¬¬p ≡ p**

Entonces podemos reemplazar:

**q** ∧ **¬¬p**

por:

**q** ∧ **p**

sin modificar su significado extensional.

Esto se apoya directamente en el **principio de composicionalidad** que vimos al principio del libro.

# **19. ¿Por qué funciona?**

Porque si:

#### **φ y ψ tienen siempre el mismo valor de verdad**

y una fórmula compleja depende del valor de verdad de sus componentes, entonces da igual cuál de las dos coloquemos.

Esquemáticamente:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">134</strong></p>



φ ≡ ψ ↓ χ contiene φ ↓ sustituimos χ contiene ψ ↓ la fórmula completa conserva su valor de verdad

Eso es el núcleo del **principio de extensionalidad**.

## **20. Postulados de significación**

El texto vuelve finalmente a un problema que apareció en §4.1.

Tenemos:

Gaspar es más grande que Pedro.

y:

Pedro es más pequeño que Gaspar.

Formalmente podríamos representar:

**Gxy** = x es más grande que y

**Pxy** = x es más pequeño que y

Pero la lógica pura no sabe que:

x es más grande que y

equivale a:

y es más pequeño que x.

Tenemos que agregar esa información:

<sup>∀</sup>**x**∀**y(Gxy ↔ Pyx)**

A esto el libro lo llama **postulado de significación**.

Le estamos diciendo explícitamente al sistema:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">135</strong></p>



Otro ejemplo:

**Sx** = x es soltero **Hx** = x es hombre **Cx** = x está casado

Podemos introducir:

<sup>∀</sup>**x(Sx ↔ (Hx** ∧ **¬Cx))**

Esto expresa formalmente la relación de significado:

"soltero" = "hombre no casado".

Los postulados de significación permiten incorporar al sistema **información semántica que la lógica por sí sola no conoce**.

# **21. Lo fundamental de toda la sección**

Podemos condensar §4.2 en este mapa:

![](.assets/gamut_comentarios/_page_134_Diagram_9.jpeg)

Y además aparecen tres conexiones fundamentales:

1. CONSECUENCIA φ ⊨ ψ equivale a ⊨ φ → ψ



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">136</strong></p>



2. EQUIVALENCIA φ ⊨ ψ ψ ⊨ φ equivale a ⊨ φ ↔ ψ

3. EXTENSIONALIDAD φ ≡ ψ ↓ puedo sustituir φ por ψ dentro de fórmulas mayores sin cambiar su significado extensional

Para los ejercicios, la herramienta práctica más importante de esta sección es todavía más simple:

**Si te preguntan si un argumento es inválido, intentá construir premisas verdaderas + conclusión falsa. Si lo conseguís, ya terminaste: encontraste el contraejemplo.**

Y en lógica de predicados la misma estrategia se transforma en: **construí el dominio y las interpretaciones más pequeñas y simples posibles que hagan V todas las premisas y F la conclusión**. Esa técnica es exactamente la que necesitás para resolver el Ejercicio 2 de esta sección.



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">137</strong></p>



#### <span id="page-136-0"></span>4.3 Deducción Natural: un enfoque sintáctico de la inferencia

Sí. Esta sección conviene explicarla **mucho más desde la mecánica de resolución** que desde las definiciones abstractas del libro. La clave es entender qué significa cada regla y, sobre todo, **cómo mirar una fórmula y decidir qué hacer**. El texto introduce progresivamente ∧, →, ∨, ¬ y luego los cuantificadores.

# **4.3 Deducción Natural — explicación didáctica**

## **1. ¿Qué estamos haciendo ahora?**

Hasta §4.2 veníamos trabajando desde el punto de vista **semántico**.

Por ejemplo:

significa:

No existe ninguna valuación en la que p y p → q sean verdaderas pero q sea falsa.

Eso se estudia mediante **valores de verdad, tablas, modelos y contraejemplos**.

Ahora cambiamos completamente de perspectiva.

En **deducción natural** queremos construir una **prueba paso a paso**:

El símbolo importante ahora es:

y se lee:

"q es derivable a partir de p y p → q."

La diferencia fundamental es:

| Semántica                    | Sintaxis                                                         |
|------------------------------|------------------------------------------------------------------|
| valores de verdad            | reglas                                                           |
| tablas/modelos               | derivaciones                                                     |
| ¿pueden las premisas ser V y | la conclusión F? ¿puedo construir la conclusión mediante reglas? |
| ⊨                            | ⊢                                                                |

En esta sección prácticamente dejamos de preguntarnos si algo es verdadero o falso.

*<sup>p</sup>*, *<sup>p</sup>* → *<sup>q</sup>* ⊨ *<sup>q</sup>*

*p*, *p* → *q* ⊢ *q*

⊢



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">138</strong></p>



**Tengo estas fórmulas. ¿Qué reglas puedo aplicar para llegar a la fórmula que me piden?**

# **2. Una derivación es como una secuencia de movimientos legales**

Supongamos que nos piden:

Nos están diciendo:

**Te doy:**

**Tenés que llegar a:**

La derivación es:

1. p Supuesto 2. q Supuesto 3. p ∧ q I∧ 1,2

Cada línea tiene:

- 1. un número;
- 2. una fórmula;
- 3. una justificación.

No podemos escribir cualquier cosa que sabemos que es lógicamente correcta.

Cada nuevo paso tiene que estar autorizado por una **regla**.

Pensalo casi como un lenguaje de programación: cada operación tiene condiciones precisas de aplicación.

# **3. La idea más importante: introducción vs. eliminación**

Para cada conectiva el libro intenta responder dos preguntas.

### **Introducción**

¿Cómo puedo **construir** una fórmula cuyo operador principal sea esta conectiva?

*p*, *q* ⊢ *p* ∧ *q*

*p*

*q*

*p* ∧ *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">139</strong></p>



Si **ya tengo** una fórmula cuyo operador principal es esta conectiva, ¿qué puedo sacar de ella?

Esta distinción es extremadamente útil para resolver ejercicios.

Por ejemplo, con:

#### **Introducir ∧**

Si quiero **crear**:

necesito conseguir por separado:

y:

#### **Eliminar ∧**

Si ya tengo:

puedo extraer:

o:

Así que:

**Introducción = construir. Eliminación = desarmar/usar.**

No funciona perfectamente como metáfora para todas las conectivas, pero es una excelente intuición inicial.

# **4. Primera regla: conjunción ∧**

## **Introducción de conjunción — I∧**

La regla dice:

*p* ∧ *q*

*p* ∧ *q*

*p*

*q*

*p* ∧ *q*

*p*

*q*

*φ* ∧ *ψ φ ψ*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">140</strong></p>



Si tengo φ y tengo ψ, puedo construir φ ∧ ψ.

Por ejemplo:

1. p Supuesto 2. q Supuesto 3. p ∧ q I∧ 1,2

Por eso:

#### **Importante**

El orden puede cambiar.

Si tengo:

1. p 2. q

puedo construir:

pero también:

Por ejemplo:

1. p Supuesto 2. q Supuesto 3. q ∧ p I∧ 2,1

# **5. Eliminación de conjunción — E∧**

Si tengo:

puedo sacar cualquiera de sus dos miembros:

o:

*p*, *q* ⊢ *p* ∧ *q*

*p* ∧ *q*

*q* ∧ *p*

*φ* ∧ *ψ*

*φ φ* ∧ *ψ*

*ψ φ* ∧ *ψ*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">141</strong></p>



1. p ∧ q Supuesto 2. p E∧ 1 3. q E∧ 1

Muy importante:

E∧ **desarma solamente el nivel exterior** de la conjunción.

Supongamos:

Su estructura es:

 ∧ / \ p ∧ / \ q r

Con E∧ sobre la fórmula completa puedo obtener:

o:

**No puedo obtener directamente q.**

Primero:

1. p ∧ (q ∧ r) Supuesto 2. q ∧ r E∧ 1 3. q E∧ 2

Esto es importante porque en deducción natural **los paréntesis importan muchísimo**.

## **6. Ejemplo completo con ∧**

Demostremos:

Tenemos:

p ∧ (q ∧ r)

y queremos:

*p* ∧ (*q* ∧ *r*)

*p*

*q* ∧ *r*

*p* ∧ (*q* ∧ *r*) ⊢ *r* ∧ *p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">142</strong></p>



pensamos inmediatamente:

Para usar I∧, necesito conseguir r y p.

Busquemos p:

1. p ∧ (q ∧ r) Supuesto 2. p E∧ 1

Busquemos r.

Primero sacamos:

3. q ∧ r E∧ 1

y después:

4. r E∧ 3

Ahora tenemos las dos piezas:

2. p 4. r

Construimos:

5. r ∧ p I∧ 4,2

Listo.

La lógica de resolución fue:

OBJETIVO: r ∧ p ↓ necesito r y p ↙ ↘ r p ↑ ↑ E∧ E∧

Esta forma de **trabajar hacia atrás desde el objetivo** va a ser fundamental.

# **7. Implicación →: eliminación**

*r* ∧ *p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">143</strong></p>



y:

puedo obtener:

Es decir:

Ejemplo:

1. p → q Supuesto 2. p Supuesto 3. q E→ 1,2

Por lo tanto:

## **8. Cómo pensar E→**

Pensalo como una **máquina**:

p ────────► [ p → q ] ────────► q

La fórmula:

te promete q, pero exige p.

Por eso, si ves:

1. p → q

no podés simplemente escribir:

2. q

Te falta p.

## **9. Ejemplo con varias reglas**

*φ* → *ψ*

*φ*

*ψ*

*ψ φ* → *ψ φ*

*p* → *q*, *p* ⊢ *q*

*p* → *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">144</strong></p>



Objetivo:

Entonces pensamos:

Necesito p y necesito q.

De:

sacamos:

1. p ∧ r Supuesto 2. r → q Supuesto 3. p E∧ 1 4. r E∧ 1

Ahora tenemos:

r → q r

por lo tanto:

5. q E→ 2,4

Ya tenemos p y q:

6. p ∧ q I∧ 3,5

La estrategia fue:

 OBJETIVO p ∧ q / \ p q ↑ ↑ E∧ E→ ↑ r→q + r ↑ E∧

## **10. Introducción de →: acá aparece algo nuevo**

*p* ∧ *r*, *r* → *q* ⊢ *p* ∧ *q*

*p* ∧ *q*

*p* ∧ *r*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">145</strong></p>



No tenemos ninguna premisa.

Nuestro objetivo tiene forma:

La estrategia general es:

**Si quiero demostrar A → B, supongo temporalmente A e intento obtener B.**

En este caso:

Objetivo: (p ∧ q) → p

Suponemos el antecedente:

1. │ p ∧ q Supuesto

Ahora intentamos obtener p:

2. │ p E∧ 1

Lo conseguimos.

Entonces cerramos el supuesto:

3. (p ∧ q) → p I→ 1–2

El bloque:

│ p ∧ q │ ... │ p

significa:

**Durante un rato imaginemos que p ∧ q es verdad. Bajo esa hipótesis logramos derivar p.**

Por eso podemos concluir:

## **11. Cancelar un supuesto**

⊢ (*p* ∧ *q*) → *p*

*A* → *B*

(*p* ∧ *q*) → *p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">146</strong></p>



1. │ p Supuesto 2. │ ... 3. │ q 4. p → q I→ 1–3

el supuesto p queda **cancelado**.

No estamos afirmando:

p es verdad.

Estamos diciendo:

**Si** p fuera el caso, podría derivar q.

Por eso concluimos:

Después de cerrar el bloque, ya **no podemos usar libremente** las fórmulas internas.

# **12. Supuestos anidados**

Acá está una de las partes que suele resultar más difícil al principio.

Supongamos que queremos:

El operador principal del objetivo es:

Entonces:

Supongo p y trato de derivar q → r.

1. │ p Supuesto

Ahora mi nuevo objetivo es:

Otra vez es un condicional.

Entonces vuelvo a aplicar la misma estrategia:

Supongo q y trato de obtener r.

*p* → *q*

⊢ *p* → (*q* → *r*)

→

*q* → *r*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">147</strong></p>



1. │ p Supuesto 2. │ │ q Supuesto 3. │ │ ... 4. │ │ r 5. │ q → r I→ 6. p → (q → r) I→

La estructura es como abrir cajas:

p → (q → r) │ └── supongo p │ └── quiero q → r │ └── supongo q │ └── quiero r

Después las cerramos **desde adentro hacia afuera**:

obtengo r ↓ cierro q ↓ q → r ↓ cierro p ↓ p → (q → r)

Este patrón es fundamental.

# **13. Ejemplo importante del libro**

El libro demuestra:

Al principio parece monstruoso.

Pero no hay que mirar toda la fórmula de golpe.

## **Objetivo 1**

Es A → B.

Entonces suponemos A:

⊢ ((*p* ∧ *q*) → *r*) → (*p* → (*q* → *r*))

((*p* ∧ *q*) → *r*) → (*p* → (*q* → *r*))



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">148</strong></p>



También es A → B.

2. │ │ p Supuesto

Ahora queremos:

Otra implicación:

3. │ │ │ q Supuesto

Ahora finalmente queremos:

¿Qué tenemos disponibles?

(p ∧ q) → r p q

La primera fórmula nos puede dar r, pero necesita:

Y tenemos precisamente p y q.

Entonces:

4. │ │ │ p ∧ q I∧ 2,3 5. │ │ │ r E→ 1,4

Ahora empezamos a cerrar cajas:

6. │ │ q → r I→ 3–5 7. │ p → (q → r) I→ 2–6 8. ((p∧q)→r)→(p→(q→r)) I→ 1–7

La prueba completa queda:

1. │ (p ∧ q) → r Supuesto 2. │ │ p Supuesto 3. │ │ │ q Supuesto 4. │ │ │ p ∧ q I∧ 2,3 5. │ │ │ r E→ 1,4 6. │ │ q → r I→ 3–5 7. │ p → (q → r) I→ 2–6 8. ((p ∧ q) → r) → (p → (q → r)) I→ 1–7

*p* → (*q* → *r*)

*q* → *r*

*r*

*p* ∧ *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">149</strong></p>



La mayor parte se obtuvo simplemente **leyendo el operador principal del objetivo**.

## **14. Regla de repetición — Rep**

La regla más sencilla:

Si ya tengo una fórmula disponible, puedo volver a escribirla.

Por ejemplo:

1. │ p Supuesto 2. │ │ q Supuesto 3. │ │ p Rep 1 4. │ q → p I→ 5. p → (q → p) I→

¿Por qué necesitábamos Rep?

Porque dentro del bloque de q necesitábamos obtener p.

Pero p seguía disponible desde el bloque exterior.

Así demostramos:

# **15. Disyunción ∨: introducción**

Esta regla al principio parece rara.

Si tengo:

puedo concluir:

porque si p es verdadera, entonces p ∨ q necesariamente es verdadera, independientemente de q.

Así:

1. p Supuesto 2. p ∨ q I∨ 1

También:

1. q Supuesto 2. p ∨ q I∨ 1

⊢ *p* → (*q* → *p*)

*p*

*p* ∨ *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">150</strong></p>



Si tu objetivo es:

intentá obtener:

φ, **o** ψ.

No necesitás ambos.

## **16. Eliminación de ∨: razonamiento por casos**

Esta es más interesante.

Supongamos:

Esto **no** significa que tengamos p.

Tampoco significa que tengamos q.

Sólo sabemos:

ocurre p o ocurre q.

Si queremos concluir r, tenemos que demostrar:

Si ocurre p, llego a r.

y también:

Si ocurre q, llego a r.

Entonces no importa cuál de las dos alternativas sea la verdadera: r se sigue de cualquier manera.

En la presentación del libro:

permiten:

mediante E∨.

Es razonamiento **por casos**:

*φ* ∨ *ψ*

*p* ∨ *q*

*p* ∨ *q*, *p* → *r*, *q* → *r*

*r*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">151</strong></p>



 p ∨ q / \ caso p caso q ↓ ↓ r r \ / r

# **17. Ejemplo: conmutar una disyunción**

Queremos:

Tenemos:

1. p ∨ q Supuesto

Como tenemos una disyunción, pensamos en casos.

#### **Caso p**

2. │ p Supuesto 3. │ q ∨ p I∨ 2 4. p → (q ∨ p) I→

#### **Caso q**

5. │ q Supuesto 6. │ q ∨ p I∨ 5 7. q → (q ∨ p) I→

Ahora tenemos:

p ∨ q p → (q ∨ p) q → (q ∨ p)

Así que:

8. q ∨ p E∨ 1,4,7

## **18. Negación ¬: aparece** <sup>⊥</sup>

El libro introduce:

*p* ∨ *q* ⊢ *q* ∨ *p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">152</strong></p>



Si tenemos:

y:

podemos concluir:

mediante E¬.

1. p 2. ¬p 3. ⊥ E¬ 1,2

Pensalo simplemente como:

p ¬p ── �� contradicción

Formalmente el �� es:

# **19. Introducción de negación I¬**

¿Cómo demostramos:

?

La estrategia es:

**Supongo p y trato de llegar a una contradicción.**

Es exactamente el patrón:

1. │ p Supuesto 2. │ ... 3. │ ⊥ 4. ¬p I¬

Es decir:

*p*

¬*p*

⊥

⊥

¬*p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">153</strong></p>



## **20. Ejemplo muy sencillo**

Queremos demostrar:

El objetivo es una negación.

Entonces suponemos lo que estamos negando:

1. │ p ∧ ¬p Supuesto

De la conjunción obtenemos:

2. │ p E∧ 1 3. │ ¬p E∧ 1

Tenemos p y ¬p:

4. │ ⊥ E¬ 2,3

Por lo tanto:

5. ¬(p ∧ ¬p) I¬ 1–4

## **21. EFSQ — de una contradicción sale cualquier cosa**

El libro agrega después:

Es decir:

Si ya llegamos a una contradicción, podemos derivar cualquier fórmula.

Se llama:

**Ex Falso Sequitur Quodlibet** (EFSQ)

o:

**De lo falso se sigue cualquier cosa.**

Por ejemplo:

⊢ ¬(*p* ∧ ¬*p*)

*φ* ⊥



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">154</strong></p>



1. p 2. ¬p 3. ⊥ E¬ 1,2 4. q EFSQ 3

No significa que en la vida cotidiana una contradicción mágicamente haga verdadero q.

Es una propiedad del sistema lógico clásico/intuicionista considerado: **un conjunto inconsistente de premisas permite derivar cualquier fórmula**.

## **22. Doble negación**

Finalmente aparece:

y la regla clásica:

Es decir:

1. ¬¬p 2. p ¬¬ 1

Con esta regla, sumada a las anteriores, obtenemos el sistema clásico presentado por el libro.

# **23. La distinción minimal / intuicionista / clásica**

El texto hace una distinción conceptual interesante:

Lógica minimal │ │ + EFSQ ▼ Lógica intuicionista │ │ + eliminación de ¬¬ ▼ Lógica clásica

En particular, la lógica intuicionista no acepta en general:

La lógica clásica sí.

Esto explica por qué algunas demostraciones clásicas requieren específicamente la regla de doble negación.

¬¬*φ*

*φ* ¬¬*φ*

¬¬*p* ⊢ *p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">155</strong></p>



# **24. El verdadero "algoritmo" para resolver ejercicios**

Esta tabla es probablemente lo más importante para la práctica.

| Si      | tu | OBJETIVO es... Primera estrategia                        |
|---------|----|----------------------------------------------------------|
|         |    | Conseguí φ y ψ ; luego I∧                                |
|         |    | Conseguí φ o ψ ; luego I∨                                |
|         |    | Suponé φ e intentá obtener ψ ; luego I→                  |
|         |    | Suponé φ e intentá llegar a ⊥ ; luego I¬                 |
| fórmula |    | atómica como p Mirá las premisas y buscá cómo producirla |
| φ       | ∧  | ψ                                                        |
| φ       | ∨  | ψ                                                        |
| φ       | →  | ψ                                                        |
| ¬       | φ  |                                                          |

Y, al mismo tiempo, mirá qué **recursos** tenés:

| Si | TENÉS... | Podés intentar...                                         |
|----|----------|-----------------------------------------------------------|
|    |          | sacar φ o ψ con E∧                                        |
|    |          | conseguir φ para sacar ψ con E→                           |
|    |          | demostrar la misma conclusión desde ambos casos y usar E∨ |
|    | y        | obtener ⊥                                                 |
|    |          | obtener cualquier fórmula con EFSQ                        |
|    |          | obtener φ con ¬¬                                          |
| φ  | ∧        | ψ                                                         |
| φ  | →        | ψ                                                         |
| φ  | ∨        | ψ                                                         |
| φ  |          | ¬ φ                                                       |
| ¬¬ | φ        |                                                           |

Esto genera dos movimientos complementarios:

DESDE EL OBJETIVO DESDE LAS PREMISAS

↓ ↓

¿Qué forma tiene? ¿Qué puedo extraer?

↓ ↓

regla de introducción regla de eliminación

 \ / \ / └────── se encuentran ────┘

Ésta es una muy buena manera de pensar deducción natural.

# **25. Cuantificadores: la misma filosofía**

Después el libro extiende exactamente esta idea a:

y:

∀



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">156</strong></p>



La dificultad adicional consiste en saber cuándo una constante representa **un individuo particular** y cuándo debe tratarse como **un individuo arbitrario**.

## **26. Eliminación de universal E∀**

Si sabemos:

sabemos que **todos** son A.

Entonces podemos elegir cualquier individuo:

etc.

Ejemplo:

1. ∀x Ax Supuesto 2. Aa E∀ 1

La intuición es:

Si algo vale para todos, vale para a.

# **27. Introducción de existencial I∃**

Es casi la operación inversa.

Si sabemos:

podemos concluir:

porque a funciona como testigo de que existe al menos un A.

1. Aa Supuesto 2. ∃x Ax I∃ 1

Intuición:

Tengo un caso concreto → puedo afirmar que existe al menos un caso.

*I*∀, *E*∀, *I*∃, *E*∃

∀*x Ax*

*Aa*

*Ab*

*Aa*

∃*x Ax*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">157</strong></p>



## **28. Un patrón extremadamente frecuente**

Por eso:

es muy sencillo:

1. ∀x Ax Supuesto 2. Aa E∀ 1 3. ∃x Ax I∃ 2

Conceptualmente:

Todos son A ↓ a es A ↓ Existe algún A

# **29. Introducción del universal I∀**

Ahora queremos ir en la otra dirección:

¿Cómo demuestro que **todos** tienen una propiedad?

La idea es:

Tomo un individuo **arbitrario** a. Si puedo demostrar que a tiene la propiedad sin haber supuesto nada especial acerca de a, entonces puedo generalizar a todos.

Esquemáticamente:

Aa ← a es completamente arbitrario ──────── ∀x Ax I∀

Pero a tiene que ser genuinamente arbitrario.

No podemos razonar:

Sócrates es filósofo. Por lo tanto, todos son filósofos.

Porque Sócrates es un individuo particular.

Por eso I∀ tiene restricciones sobre la constante utilizada.

La intuición que conviene recordar es:

∀*xAx* ⊢ ∃*xAx*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">158</strong></p>



**Para pasar de un caso a TODOS, el caso no puede tener nada de especial.**

# **30. Eliminación del existencial E∃**

Ésta es probablemente la regla de cuantificadores más difícil.

Si tenemos:

sabemos:

Hay algún A.

Pero **no sabemos quién es**.

Por eso podemos decir temporalmente:

Llamemos a a ese individuo.

y trabajar con:

Pero a debe tratarse como un nombre nuevo y arbitrario.

No podemos concluir algo que dependa específicamente de que ese individuo sea a.

La idea general es:

∃x Ax supongo temporalmente: │ Aa │ ... │ ψ si ψ no depende especialmente de a ─────────────────────────────── ψ

El libro formaliza esto mediante un condicional auxiliar y E∃.

# **31. Las cuatro reglas de cuantificadores en castellano**

Conviene memorizarlas conceptualmente así:

∃*xAx*

*Aa*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">159</strong></p>



| Regla | Idea                                                     |
|-------|----------------------------------------------------------|
| I∃    | Un caso → existe alguno                                  |
| I∀    | Caso arbitrario → todos                                  |
| E∃    | Existe alguno → tomo un testigo arbitrario temporalmente |

Las dos primeras son fáciles:

∀ → particularizar particular → ∃

Las dos últimas requieren controlar que la constante sea **arbitraria**:

arbitrario → ∀ ∃ → testigo arbitrario temporal

## **32. Cómo encarar una derivación desde cero**

Cuando te den algo como:

no empieces aplicando reglas al azar.

Seguí este procedimiento.

## **PASO 1 — Mirá solamente la conclusión**

Preguntate:

¿Cuál es su conectiva principal?

Por ejemplo:

La conectiva principal es:

No importa todavía que adentro haya tres ∧.

Entonces la primera idea es:

│ p ∧ q Supuesto │ ... │ r ∧ s ──────────── (p ∧ q) → (r ∧ s)

premisas ⊢ conclusioˊn

(*p* ∧ *q*) → (*r* ∧ *s*)

→



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">160</strong></p>



Ahora:

Su operador principal es ∧.

Entonces necesitamos:

r s

### **PASO 3 — Mirá las premisas disponibles**

Preguntate:

¿Hay conjunciones que pueda desarmar? ¿Hay condicionales cuyo antecedente pueda conseguir? ¿Hay disyunciones que permitan casos?

## **PASO 4 — Conectá ambas direcciones**

Por ejemplo:

OBJETIVO r ∧ s ↓ necesito r y s ↓ ¿cómo saco r? ¿cómo saco s? ↓ mirar premisas

# **33. El error más frecuente**

Un error muy común es mirar una premisa y pensar:

"¿Qué regla puedo aplicarle?"

Eso muchas veces lleva a generar fórmulas inútiles.

Es mejor combinar:

**¿Qué necesito?**

con:

*r* ∧ *s*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">161</strong></p>



Premisas: p → q q → r p Objetivo: r

Desde el objetivo:

quiero r ↑ veo q → r ↑ necesito q ↑ veo p → q ↑ necesito p ↑ ¡ya lo tengo!

Entonces escribimos en el orden correcto:

1. p → q Supuesto 2. q → r Supuesto 3. p Supuesto 4. q E→ 1,3 5. r E→ 2,4

La prueba se **descubre hacia atrás**, aunque después se **escribe hacia adelante**.

Ésa es una de las ideas más útiles para aprender a resolver estos ejercicios.

# **34. Mapa mental de toda la sección**

Podés reducir gran parte de §4.3 a esto:

![](.assets/gamut_comentarios/_page_160_Diagram_9.jpeg)

y:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">162</strong></p>



 ¿QUÉ TENGO? │ ┌──────────────────┼──────────────────┐ │ │ │ A∧B A→B A∨B │ │ │ sacar A/B conseguir A casos A/B │ │ │ E∧ E→ E∨

Para cuantificadores:

∀x Ax ──E∀──► Aa ──I∃──► ∃x Ax caso arbitrario Aa │ I∀ ▼ ∀x Ax ∃x Ax │ E∃ ▼ testigo arbitrario temporal

## **La idea que quiero que te quede**

Deducción natural parece al principio una colección enorme de reglas, pero en realidad la mayor parte de los ejercicios consiste en reconocer **formas**.

Cuando veas:

pensá automáticamente:

#### **supongo A → intento B.**

Cuando veas:

como objetivo:

#### **necesito A y B.**

Cuando tengas:

*A* → *B*

*A* ∧ *B*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">163</strong></p>



**puedo sacar A o B.**

Cuando quieras:

pensá:

#### **supongo A → busco contradicción.**

Cuando tengas:

y necesites explotarla:

**dos casos → tengo que llegar a lo mismo desde ambos.**

Y cuando aparecen varios → anidados, no hay una técnica nueva: **abrís un supuesto por cada antecedente y después cerrás los bloques de adentro hacia afuera**.

Una vez internalizado esto, las derivaciones dejan de parecer acertijos y empiezan a parecer una especie de **algoritmo de construcción de fórmulas**.

¬*A*

*A* ∨ *B*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">164</strong></p>



# <span id="page-163-0"></span>**4.4 Corrección y completitud — explicación didáctica**

Esta sección es importante porque **une las dos maneras de estudiar la consecuencia lógica** que venimos usando:

la manera **semántica**: la manera **sintáctica**: ⊨ ⊢

La gran conclusión de §4.4 es que, para la lógica de predicados de primer orden, **ambos caminos coinciden exactamente**. Después, el texto usa esto para introducir consistencia, completitud, decidibilidad y algunos resultados metalógicos.

#### **1. Primero: recordemos qué significan y** ⊨ ⊢

Tenemos dos afirmaciones parecidas:

y

Pero significan cosas diferentes.

**Consecuencia semántica:**  ⊨

significa:

En **todo modelo** en el cual las premisas son verdaderas, la conclusión también es verdadera.

Dicho de otra manera:

No existe un contraejemplo: un modelo donde todas las premisas sean verdaderas y la conclusión falsa.

Es una noción basada en:

modelos; interpretaciones; verdad; valores de verdad.

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>*

*φ*1 ,…, *φ<sup>n</sup>* ⊢ *ψ*

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">165</strong></p>



significa:

Existe una **derivación formal** de a partir de esas premisas utilizando las reglas de deducción natural. *ψ*

Por ejemplo:

1. p → q Supuesto 2. p Supuesto 3. q E→ 1,2

Por lo tanto:

Es una noción basada en:

fórmulas; reglas; derivaciones; manipulación sintáctica.

## **2. Dos mundos diferentes**

Conviene imaginarlos así:

| SEMÁNTICA        | SINTAXIS     |
|------------------|--------------|
| ⊨                | ⊢            |
| │                | │            |
| ▼                | ▼            |
| modelos          | derivaciones |
| verdad           | reglas       |
| interpretaciones | símbolos     |
| contraejemplos   | pruebas      |

Hasta acá podríamos preguntarnos:

¿Qué garantía tenemos de que estos dos métodos están diciendo lo mismo?

Ésa es exactamente la pregunta de §4.4.

# **3. El gran resultado**

*φ*1,…, *φ<sup>n</sup>* ⊢ *ψ*

*p* → *q*, *p* ⊢ *q*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">166</strong></p>



El "si y sólo si" contiene **dos afirmaciones diferentes**:

y:

La primera es **corrección**.

La segunda es **completitud**.

Y conviene entenderlas por separado.

## **4. Corrección**

El **teorema de corrección** dice:

En castellano:

**Todo lo que podemos demostrar mediante nuestras reglas realmente es una consecuencia lógica de las premisas.**

O todavía más simple:

**Las reglas no permiten demostrar cosas inválidas.**

## **5. ¿Por qué debería ser cierto?**

Porque cada regla de deducción natural está diseñada para **preservar verdad**.

Tomemos I∧.

Tenemos:

y:

y aplicamos:

Semánticamente sabemos que si:

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>* si y soˊlo si *<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊢ *<sup>ψ</sup>*

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊢ *<sup>ψ</sup>* ⇒ *<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>*

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>* ⇒ *<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊢ *<sup>ψ</sup>*

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊢ *<sup>ψ</sup>* ⇒ *<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>*

*φ*

*ψ*

*I*∧ *φ* ∧ *ψ φ ψ*

*V<sup>M</sup>* (*φ*) = 1



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">167</strong></p>



entonces necesariamente:

Así que I∧ no puede llevarnos de verdades a una falsedad.

Lo mismo debe comprobarse para las demás reglas.

# **6. Una metáfora útil para corrección**

Imaginá que las reglas de deducción natural son las reglas de un juego.

Corrección significa:

**No existe una jugada legal que haga trampa con la verdad.**

Si empezás con premisas verdaderas y solamente realizás movimientos permitidos:

verdad ↓ regla correcta ↓ verdad ↓ regla correcta ↓ verdad ↓ ... ↓ conclusión verdadera

Nunca podés terminar legítimamente con una conclusión falsa.

# **7. ¿Qué pasaría si el sistema NO fuera correcto?**

Supongamos que pudiéramos derivar:

Eso sería problemático porque existen valuaciones donde:

pero:

Entonces tendríamos:

*V<sup>M</sup>* (*ψ*) = 1

*V<sup>M</sup>* (*φ* ∧ *ψ*) = 1

*p* ⊢ ¬*p*

*p* = *V*

¬*p* = *F*

*<sup>p</sup>* ⊨ ¬*<sup>p</sup>*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">168</strong></p>



Nuestro sistema estaría permitiendo una prueba formal de algo que **no es consecuencia lógica**. Sería un sistema defectuoso.

El teorema de corrección garantiza precisamente que esto no sucede.

## **8. Corrección sin premisas**

Hay un caso particularmente importante.

Si:

significa que podemos demostrar **sin ninguna premisa**, entonces por corrección: *φ*

Es decir:

Si una fórmula puede derivarse sin premisas, entonces es universalmente válida.

En lógica proposicional, eso significa que es una **tautología**.

Por ejemplo:

y por corrección:

# **9. Ahora viene la dirección menos obvia: completitud**

El **teorema de completitud** dice:

En castellano:

Si una conclusión realmente es consecuencia lógica de las premisas, entonces nuestras reglas permiten construir una derivación de ella.

Otra forma:

**Nuestro sistema de reglas es suficientemente poderoso para demostrar todas las inferencias semánticamente válidas.**

*p* ⊢ ¬*p*

⊢ *φ*

⊨ *<sup>φ</sup>*

⊢ *p* → *p*

⊨ *<sup>p</sup>* → *<sup>p</sup>*

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>* ⇒ *<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊢ *<sup>ψ</sup>*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">169</strong></p>



## **10. ¿Por qué completitud es diferente de corrección?**

Corrección decía:

**No demostramos demasiado.**

Completitud dice:

**Tampoco demostramos demasiado poco.**

Ésta es probablemente la mejor forma de memorizar la diferencia:

| Propiedad   | Garantiza                                 |
|-------------|-------------------------------------------|
| Corrección  | No demostramos cosas inválidas            |
| Completitud | Podemos demostrar todas las cosas válidas |

O esquemáticamente:

CORRECCIÓN

demostrable

 ↓ válido

COMPLETITUD

válido

 ↓ demostrable

## **11. Pensalo como dos conjuntos**

Imaginemos el conjunto de todas las inferencias **semánticamente válidas**:

┌──────────────────────────────┐ │ inferencias válidas │

└──────────────────────────────┘

Y el conjunto de todas las inferencias **formalmente derivables**:

┌──────────────────────────────┐ │ inferencias demostrables │

└──────────────────────────────┘

Corrección garantiza:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">170</strong></p>



VÁLIDAS

┌───────────────────────────┐

│ │ │ DEMOSTRABLES │

│ ┌───────────┐ │ │ │ │ │ │ └───────────┘ │ │ │ └───────────────────────────┘

Completitud garantiza lo contrario:

Si ambas cosas son verdaderas:

Por eso:

en el sentido de que ambas relaciones capturan exactamente las mismas inferencias.

# **12. Ejemplo sencillo**

Sabemos semánticamente que:

porque no puede existir una valuación donde:

pero:

Completitud nos garantiza que tiene que existir una derivación:

Y efectivamente:

1. p ∧ q Supuesto 2. p E∧ 1

En casos sencillos esto parece trivial.

La potencia del teorema es que afirma esto para **todas las inferencias válidas de la lógica de predicados**, incluidas derivaciones muchísimo más complejas.

vaˊlidas ⊆ demostrables

vaˊlidas = demostrables

⊨ = ⊢

*<sup>p</sup>* ∧ *<sup>q</sup>* ⊨ *<sup>p</sup>*

*p* ∧ *q* = *V*

*p* = *F*

*p* ∧ *q* ⊢ *p*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">171</strong></p>



## **13. El cuadro fundamental de §4.4**

Memorizá esto:

#### **Corrección**

Si lo puedo demostrar, entonces es válido.

#### **Completitud**

Si es válido, entonces lo puedo demostrar.

Juntas:

# **14. ¿Por qué completitud es sorprendente?**

Porque la definición semántica parece gigantesca.

Para comprobar:

en lógica de predicados, conceptualmente estamos hablando de **todos los modelos posibles**.

Y puede haber modelos:

finitos; infinitos; con dominios muy diferentes; con diferentes interpretaciones de predicados; con diferentes interpretaciones de constantes; etc.

Mientras que una derivación es simplemente:

1. fórmula 2. fórmula 3. fórmula ... n. fórmula

una secuencia **finita de símbolos** construida mediante unas pocas reglas.

⊢ ⇒ ⊨

⊨ ⇒ ⊢

*<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊢ *<sup>ψ</sup>* ⟺ *<sup>φ</sup>*1,…, *<sup>φ</sup><sup>n</sup>* ⊨ *<sup>ψ</sup>*

Γ ⊨ *<sup>φ</sup>*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">172</strong></p>



TODOS LOS MODELOS POSIBLES │ │ misma noción de consecuencia ▼ UNA PRUEBA FINITA CON SÍMBOLOS

Eso es lo conceptualmente potente del resultado.

# **15. Ojo: completitud NO significa decidibilidad**

Ésta es una distinción central del texto.

Podríamos pensar:

"Si todo argumento válido tiene una derivación, entonces simplemente busco la derivación y puedo decidir siempre si cualquier argumento es válido."

No.

El problema aparece cuando el argumento **no es válido**.

Supongamos que es válido. Completitud garantiza:

Existe alguna derivación finita.

Podemos empezar a generar sistemáticamente derivaciones:

prueba 1 → no prueba 2 → no prueba 3 → no ... prueba 283729 → ¡sí!

En algún momento, si la inferencia es válida, aparecerá una prueba.

Pero si **no es válida**:

prueba 1 → no prueba 2 → no prueba 3 → no ... prueba 1.000.000 → no ...

¿En qué momento podemos decir:

"Listo, jamás aparecerá una prueba"?



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">173</strong></p>



# **16. Decidibilidad**

Un sistema es **decidible** si existe un procedimiento efectivo que, para cualquier caso, termina y responde correctamente:

¿Es válido?

│

 ▼ procedimiento

 / \ SÍ NO

Y tiene que terminar en ambos casos.

La lógica proposicional es decidible.

Por ejemplo, mediante tablas de verdad.

Para:

sabemos que existen exactamente:

valuaciones.

Las revisamos todas y terminamos.

# **17. Lógica de predicados: indecidible**

En cambio, la lógica de predicados de primer orden es **indecidible**.

El resultado de Church establece que no existe un algoritmo general que, para cualquier fórmula de primer orden, siempre termine diciéndonos correctamente si es universalmente válida o no.

Entonces tenemos algo que al principio parece paradójico:

La lógica de predicados es **completa pero indecidible**.

Pero no hay contradicción.

# **18. Completo ≠ decidible**

Esta distinción es importantísima:

## **Completitud**

Si algo es válido:

*p*, *q*, *r*

2 = <sup>3</sup> 8



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">174</strong></p>



### **Decidibilidad**

Existe un algoritmo que para **cualquier** : *φ*

termina; y responde SÍ o NO.

La lógica de predicados tiene lo primero pero no lo segundo.

Podemos resumir:

 LÓGICA DE PREDICADOS Si es válida: existe una prueba finita ← COMPLETITUD Pero: dada cualquier fórmula, no existe un procedimiento general que siempre termine diciendo "válida" o "no válida" ← INDECIDIBILIDAD

## **19. Consistencia**

Ahora el libro introduce otra noción central.

Un conjunto de fórmulas:

es **inconsistente** si podemos derivar una contradicción:

Es **consistente** si no podemos hacerlo:

Por ejemplo:

es inconsistente porque:

1. p Supuesto 2. ¬p Supuesto 3. ⊥ E¬ 1,2

Entonces:

*φ*1,…, *φ<sup>n</sup>*

*φ*1,…, *φ<sup>n</sup>* ⊢ ⊥

*φ*1 ,…, *<sup>φ</sup><sup>n</sup>* ⊬ ⊥

*p*,¬*p*

*p*,¬*p* ⊢ ⊥



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">175</strong></p>



## **20. Consistente no significa "todo verdadero"**

Esto es importante.

Decir que:

es consistente **no significa**:

p y q son efectivamente verdaderas.

Significa:

No producen una contradicción lógica.

Semánticamente veremos que esto se conecta con que exista **algún modelo** donde puedan ser verdaderas conjuntamente.

# **21. Consistencia y modelos**

El texto llega a otro resultado fundamental:

Si un conjunto de oraciones es consistente, entonces tiene un modelo.

Es decir:

Y, mediante corrección:

Por lo tanto:

Otra vez encontramos la correspondencia:

SINTAXIS SEMÁNTICA

consistente ⇔ tiene modelo

no puedo derivar existe una interpretación

⊥ donde todas son verdaderas

# **22. Ejemplo**

{*p*, *q*}

consistente ⇒ tiene modelo

tiene modelo ⇒ consistente

consistente ⟺ tiene modelo



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">176</strong></p>



Es consistente.

¿Por qué semánticamente?

Porque podemos construir:

Así que existe una valuación que satisface ambas.

En cambio:

no puede tener modelo:

| V | F   |
|---|-----|
| F | V   |
| p | ¬ p |

Nunca son ambas verdaderas.

Sintácticamente:

Así vemos nuevamente:

inconsistencia sintáctica ↕ imposibilidad semántica de satisfacer todo junto

## **23. Una relación muy útil con la consecuencia**

Supongamos que queremos saber si:

Una manera equivalente de pensarlo es preguntar qué pasa si agregamos:

a las premisas.

Si:

entonces:

*p*, *q*

*p* = *V* , *q* = *V*

*p*,¬*p*

*p*,¬*p* ⊢ ⊥

Γ ⊢ *ψ*

¬*ψ*

Γ ⊢ *ψ*

Γ,¬*ψ*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">177</strong></p>



Porque desde obtenemos: Γ

y además tenemos:

por lo tanto:

Es decir:

en el sistema clásico que estamos estudiando.

Esta conexión es extremadamente útil conceptualmente.

## **24. El teorema de consistencia como versión de completitud**

El texto presenta:

**Si una cadena de oraciones es consistente, entonces existe un modelo para ella.**

Es decir:

Ésta es esencialmente otra forma de expresar el teorema de completitud.

La estrategia moderna asociada a Henkin consiste, muy esquemáticamente, en:

Supongo que Γ es consistente

 ↓ construyo un modelo M

 ↓ M satisface Γ

Gödel había demostrado originalmente el teorema de completitud en 1930; el texto menciona luego el enfoque de Henkin de 1949.

# **25. Metalógica**

Acá aparece un cambio de nivel conceptual interesante.

Cuando hacemos:

*ψ*

¬*ψ*

⊥

Γ ⊢ *ψ* ⟺ Γ,¬*ψ* es inconsistente

consistencia sintaˊctica ⇒ satisfacibilidad semaˊntica



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">178</strong></p>



1. p → q 2. p 3. q

estamos haciendo **lógica**.

Pero cuando afirmamos:

"Todo lo derivable mediante este sistema es semánticamente válido"

estamos hablando **acerca del sistema lógico mismo**.

Eso es **metalógica**.

Recordá la distinción anterior entre:

lenguaje objeto; metalenguaje.

Ahora aparece algo análogo:

LÓGICA │ ├── usamos el sistema │ │ p → q, p ⊢ q │ └────────────────────────

METALÓGICA

│

└── estudiamos propiedades del sistema lógico

 ¿es correcto? ¿es completo? ¿es consistente? ¿es decidible?

Corrección, completitud y decidibilidad son, por tanto, **propiedades metalógicas**.

# **26. Löwenheim y los modelos infinitos**

Después el texto entra en resultados metalógicos más avanzados.

La dificultad semántica de la lógica de predicados es que los dominios pueden ser enormes:

puede ser:

finito; infinito numerable; *D*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">179</strong></p>



Por ejemplo:

es infinito numerable.

Mientras que:

es infinito no numerable.

El resultado que presenta el texto, en forma simplificada, dice:

Si una inferencia tiene un contraejemplo con dominio infinito, también tiene uno con dominio infinito numerable.

Esto limita enormemente el tipo de estructuras que necesitamos considerar teóricamente.

# **27. Pero no podemos quedarnos sólo con modelos finitos**

Uno podría preguntar:

"Perfecto. ¿Y no podemos simplificar todavía más y mirar solamente modelos finitos?"

No.

El texto da un ejemplo basado en una relación que sea: *R*

### **Irreflexiva**

y:

#### **Transitiva**

En ciertos modelos finitos aparece necesariamente un elemento máximo.

Pero esto no vale para todos los modelos infinitos.

El ejemplo intuitivo son los números naturales con:

Tenemos:

N

R

∀*x*¬*Rxx*

∀*x*∀*y*∀*z*((*Rxy* ∧ *Ryz*) → *Rxz*)

*Rxy* ≡ *x* < *y*

0 < 1 < 2 < 3 < 4 < 5 < ⋯



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">180</strong></p>



Por eso los modelos infinitos no son simplemente una extravagancia matemática: pueden ser necesarios para encontrar contraejemplos.

## **28. Lógica de segundo orden**

Después aparece otro resultado importante.

La fantástica coincidencia:

no se conserva automáticamente cuando hacemos la lógica más potente.

En particular, bajo la semántica estándar, la **lógica de segundo orden** no posee un sistema de prueba efectivo completo del mismo tipo.

La idea general que quiere transmitir el texto es:

Lógica de primer orden semántica ⇔ sintaxis ⊨ ⊢ COMPLETITUD

Pero al aumentar el poder expresivo:

Lógica de segundo orden la semántica estándar es demasiado rica para que un cálculo sintáctico efectivo capture todas las validezades

Esto hace que la lógica de primer orden ocupe un lugar particularmente especial.

# **29. El resultado de Lindström**

El texto menciona a Lindström porque su resultado ayuda a explicar **por qué la lógica de primer orden es tan especial**.

Muy esquemáticamente:

Si queremos una lógica que extienda la lógica de primer orden, pero conserve determinadas propiedades metalógicas muy fuertes —como completitud y una propiedad tipo Löwenheim—, no podemos realmente obtener una lógica estrictamente más expresiva manteniendo todo eso.

La intuición es:

⊨⟺⊢



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">181</strong></p>



más poder expresivo ↓ hay que pagar un precio ↓ se pierden ciertas propiedades metalógicas

Por eso la lógica de primer orden tiene una especie de punto de equilibrio:

es suficientemente expresiva para muchísimo trabajo lógico y matemático, pero todavía conserva propiedades metalógicas extraordinariamente buenas.

## **30. El mapa conceptual completo**

Toda la sección puede organizarse así:

![](.assets/gamut_comentarios/_page_180_Diagram_5.jpeg)

Y de ahí:

 CONSISTENCIA │ Γ no permite derivar ⊥ │ ⇕ Γ tiene modelo

Después aparece el segundo gran eje:



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">182</strong></p>



#### DECIDIBILIDAD

¿Existe un algoritmo que SIEMPRE termine diciendo válido / inválido?

│

├── Lógica proposicional → SÍ

│

└── Lógica de predicados → NO

# **31. La tabla que conviene memorizar**

| Concepto         | Símbolo / idea                  | Pregunta que  |             | responde     |               |                |                      |
|------------------|---------------------------------|---------------|-------------|--------------|---------------|----------------|----------------------|
|                  | ¿Es                             | verdadera     | en          | todo         | modelo        | donde          | es verdadera?        |
| Derivabilidad    | ¿Puedo                          | construir     | una         | prueba       | de            | desde          | ?                    |
| Corrección       | ¿Todo                           | lo            | demostrable | es           | válido?       |                |                      |
| Completitud      | ¿Todo                           | lo válido     | es          | demostrable? |               |                |                      |
| Consistencia     | ¿Las                            | premisas      | evitan      | llevar       | a             | contradicción? |                      |
| Satisfacibilidad | tiene modelo                    | ¿Pueden todas | ser         | verdaderas   |               |                | conjuntamente?       |
|                  | algoritmo que siempre           |               |             |              |               |                |                      |
|                  |                                 | ¿Podemos      | determinar  |              | mecánicamente |                | sí/no para cualquier |
| Metalógica       | estudio del sistema lógico ¿Qué | propiedades   |             | tiene        | nuestra       | propia         | lógica?              |
| Γ                | ⊨ φ                             | φ             |             |              |               |                | Γ                    |
| Γ                | ⊢ φ                             |               |             |              |               | φ              | Γ                    |
| ⊢⇒               | ⊨                               |               |             |              |               |                |                      |
| ⊨                | ⇒⊢                              |               |             |              |               |                |                      |
| Γ                | ⊬ ⊥                             |               |             |              |               |                |                      |

# **32. Tres distinciones que no hay que mezclar**

## **1. Verdad vs. validez**

Una **oración** puede ser verdadera o falsa.

Una **inferencia** puede ser válida o inválida.

## **2. Validez vs. derivabilidad**

es semántico.

es sintáctico.

En lógica de predicados coinciden gracias a corrección + completitud, pero **conceptualmente siguen siendo nociones diferentes**.

Γ ⊨ *<sup>φ</sup>*

Γ ⊢ *φ*



<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">183</strong></p>



## **3. Completitud vs. decidibilidad**

Ésta probablemente sea la distinción más importante de esta sección:

**Completo ≠ decidible**

La lógica de predicados es **correcta + completa + indecidible**.

No hay contradicción entre esas propiedades.

# **33. La idea central de todo §4.4**

Si tuviera que reducir todo el capítulo a una sola imagen mental, sería ésta:

![](.assets/gamut_comentarios/_page_182_Diagram_8.jpeg)

**Corrección** nos dice:

Las pruebas formales no se pasan de largo: nunca prueban una inferencia semánticamente inválida.

**Completitud** nos dice:

Las pruebas formales tampoco se quedan cortas: toda inferencia semánticamente válida tiene alguna prueba.

Por eso, en lógica de predicados:

**Γ ⊨ φ ⟺ Γ ⊢ φ**

Y ésa es la conexión profunda entre lo que venías haciendo con **modelos/valuaciones** y lo que ahora hacés con **derivaciones de deducción natural**.
