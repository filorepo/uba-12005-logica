## Resumen — Conectivas, tablas de verdad y fórmulas (§2.1–§2.3)

Fuente: [Gamut PDF][g] · [§2.1 · PDF 42][§2.1] · [§2.2 · PDF 43][§2.2] · [§2.3 · PDF 50][§2.3].  
Cursada: [README Lógica](../../README.md) · [Bibliografía](../../BIBLIOGRAFIA.md) · [Cronograma](../../CRONOGRAMA.md) · [guía](../../bibliografia/practica/guia_de_ejercicios.pdf) · [programa 2026](../../administracion/programa/programa_2026.pdf).  
Siguiente: [§2.4 · PDF 56][§2.4] / [§2.5 · PDF 59][§2.5] → [`gamut_cap02_2_4_2_5.md`](gamut_cap02_2_4_2_5.md).

Sí. Te conviene retomar **desde la arquitectura general del capítulo 2**, porque la sección 2.4 (“Funciones”) se apoya directamente en lo construido en 2.1–2.3. La idea central hasta acá es: **qué es una fórmula de lógica proposicional, cómo se construye y cómo se determina su valor de verdad**.

# Capítulo 2 — Lógica proposicional: repaso hasta §2.3

## 1. ¿Qué estamos haciendo en lógica proposicional?

La **lógica proposicional (LP)** estudia argumentos atendiendo a la manera en que las **oraciones completas** se combinan mediante ciertas expresiones lógicas.

Por ejemplo:

> Si llueve, entonces llevo paraguas.
> Llueve.
> Por lo tanto, llevo paraguas.

A la lógica proposicional no le interesa analizar internamente:

> “Llueve”

No pregunta quién hace qué, ni analiza sujetos, predicados, objetos, etc. La toma como una **unidad indivisible**, que puede ser:

* verdadera → valor de verdad **1**
* falsa → valor de verdad **0**

Podemos representarla simplemente mediante una letra:

$$
p
$$

Por eso hablamos de **letras proposicionales**:

$$
p,q,r,s,\ldots
$$

Cada una representa una oración declarativa completa.

---

# 2. El concepto fundamental: valor de verdad

La LP clásica supone que las proposiciones que consideramos tienen uno de exactamente dos valores:

$$
1 = \text{verdadero}
$$

$$
0 = \text{falso}
$$

Por ejemplo:

* “Buenos Aires está en Argentina” → 1
* “Buenos Aires está en Brasil” → 0

Este supuesto se denomina **bivalencia**.

Lo importante es que las conectivas de la lógica proposicional permiten construir proposiciones más complejas cuyo valor de verdad depende de los valores de verdad de sus componentes.

Por ejemplo:

> Buenos Aires está en Argentina **y** Montevideo está en Uruguay.

Si llamamos:

$$
p = \text{Buenos Aires está en Argentina}
$$

$$
q = \text{Montevideo está en Uruguay}
$$

tenemos:

$$
p \land q
$$

---

# 3. §2.1 — Conectivas veritativo-funcionales

Este es probablemente **el concepto más importante que conviene recordar antes de entrar en §2.4**.

Una conectiva es **veritativo-funcional** cuando el valor de verdad de la oración compuesta queda completamente determinado por los valores de verdad de las oraciones que la componen.

Por ejemplo:

$$
p \land q
$$

Para saber si esto es verdadero no necesitamos saber **qué significan** $p$ y $q$.

Sólo necesitamos saber:

$$
V(p)
$$

y

$$
V(q)
$$

Si:

$$
V(p)=1
$$

y

$$
V(q)=0
$$

entonces automáticamente:

$$
V(p\land q)=0
$$

Es decir:

> **El valor de verdad del todo depende exclusivamente de los valores de verdad de las partes.**

Esto anticipa directamente el tema de **funciones** de §2.4.

---

# 4. Negación

La negación es una conectiva **unaria**: opera sobre una sola fórmula.

$$
\neg p
$$

Se lee:

> no $p$

Su comportamiento es:

| $p$ | $\neg p$ |
| --: | -------: |
|   1 |        0 |
|   0 |        1 |

Por lo tanto:

$$
V(\neg p)
$$

depende exclusivamente de:

$$
V(p)
$$

Si $p$ es verdadera, $\neg p$ es falsa, y viceversa.

---

# 5. Conjunción

La conjunción:

$$
p\land q
$$

se lee:

> $p$ y $q$

Es verdadera **únicamente cuando ambas proposiciones son verdaderas**.

| $p$ | $q$ | $p \land q$ |
| --: | --: | ---------: |
|   1 |   1 |          1 |
|   1 |   0 |          0 |
|   0 |   1 |          0 |
|   0 |   0 |          0 |

La regla conceptual es:

$$
p\land q = 1
\iff
p=1 \text{ y } q=1
$$

Ejemplo:

> Sócrates es griego y Platón es ateniense.

Basta que uno de los dos componentes sea falso para que toda la conjunción sea falsa.

---

# 6. Disyunción

La disyunción:

$$
p\lor q
$$

se lee:

> $p$ o $q$

En lógica proposicional clásica se utiliza normalmente la **disyunción inclusiva**.

| $p$ | $q$ | $p \lor q$ |
| --: | --: | --------: |
|   1 |   1 |         1 |
|   1 |   0 |         1 |
|   0 |   1 |         1 |
|   0 |   0 |         0 |

Por lo tanto, solamente es falsa cuando **ambos componentes son falsos**.

### Inclusiva vs. exclusiva

En el lenguaje cotidiano, “o” puede significar dos cosas.

**Inclusiva:**

> Juan estudia Filosofía o Informática.

No excluye que estudie ambas.

Formalmente:

$$
p\lor q
$$

**Exclusiva:**

> O vamos al cine o vamos al teatro.

Puede sugerir “una de las dos, pero no ambas”.

La lógica proposicional estándar toma $\lor$ como **inclusiva**.

---

# 7. Implicación material

Tenemos:

$$
p\rightarrow q
$$

que se lee:

> si $p$, entonces $q$

Aquí:

* $p$ = **antecedente**
* $q$ = **consecuente**

Su tabla es:

| $p$ | $q$ | $p \rightarrow q$ |
| --: | --: | ---------------: |
|   1 |   1 |                1 |
|   1 |   0 |            **0** |
|   0 |   1 |                1 |
|   0 |   0 |                1 |

La regla fundamental para recordarla es:

> **Una implicación material solamente es falsa cuando el antecedente es verdadero y el consecuente es falso.**

Es decir:

$$
p\rightarrow q =0
$$

solamente cuando:

$$
p=1,\qquad q=0
$$

---

## 7.1. ¿Por qué los casos con antecedente falso son verdaderos?

Esta suele ser la parte menos intuitiva.

Supongamos:

> Si apruebo Lógica, entonces festejo.

Formalmente:

$$
p\rightarrow q
$$

¿Qué situación demuestra claramente que lo dicho era falso?

Que:

> apruebo Lógica **pero no festejo**.

Es decir:

$$
p\land\neg q
$$

Por eso:

$$
p\rightarrow q
$$

es falsa exactamente cuando:

$$
p=1,\quad q=0
$$

Si no apruebo Lógica, la proposición condicional no queda refutada, independientemente de si festejo o no.

Por eso:

$$
0\rightarrow1=1
$$

y:

$$
0\rightarrow0=1
$$

Esto es la **implicación material**, que no debe confundirse con causalidad, explicación o conexión necesaria.

---

# 8. Condición suficiente y condición necesaria

Esto es especialmente importante para traducir lenguaje natural.

En:

$$
p\rightarrow q
$$

$p$ es **condición suficiente** para $q$.

Y $q$ es **condición necesaria** para $p$.

Por ejemplo:

> Si es un perro, entonces es un animal.

$$
p\rightarrow q
$$

Ser perro es suficiente para ser animal.

Ser animal es necesario para ser perro.

Pero ser animal **no es suficiente** para ser perro.

---

## 8.1. El problemático “sólo si”

Una construcción que conviene tener perfectamente clara:

> $p$ sólo si $q$

significa:

$$
p\rightarrow q
$$

Porque decir:

> “Apruebo sólo si estudio”

significa que estudiar es una **condición necesaria** para aprobar.

$$
\text{apruebo}\rightarrow\text{estudio}
$$

En cambio:

> $p$ si $q$

normalmente expresa:

$$
q\rightarrow p
$$

Ejemplo:

> Apruebo si estudio.

$$
\text{estudio}\rightarrow\text{apruebo}
$$

---

# 9. Equivalencia

La equivalencia o bicondicional:

$$
p\leftrightarrow q
$$

se lee:

> $p$ si y sólo si $q$

Su tabla:

| $p$ | $q$ | $p \leftrightarrow q$ |
| --: | --: | -------------------: |
|   1 |   1 |                    1 |
|   1 |   0 |                    0 |
|   0 |   1 |                    0 |
|   0 |   0 |                    1 |

La idea sencilla:

> Es verdadera cuando $p$ y $q$ tienen **el mismo valor de verdad**.

Puede entenderse como la conjunción de dos implicaciones:

$$
(p\rightarrow q)\land(q\rightarrow p)
$$

Es decir:

> $p$ es suficiente para $q$ **y**, al mismo tiempo, $q$ es suficiente para $p$.

O equivalentemente:

> cada una es condición necesaria y suficiente de la otra.

---

# 10. El vocabulario formal de LP

Hasta acá tenemos dos grandes tipos de símbolos.

### Letras proposicionales

$$
p,q,r,s,\ldots
$$

Representan proposiciones simples.

### Conectivas

$$
\neg,\land,\lor,\rightarrow,\leftrightarrow
$$

Y además utilizamos símbolos auxiliares como:

$$
( \quad )
$$

para indicar la estructura de las fórmulas.

Con estos elementos podemos construir:

$$
p
$$

$$
\neg p
$$

$$
p\land q
$$

$$
p\rightarrow(q\lor r)
$$

etc.

Pero **no cualquier sucesión de símbolos es una fórmula**.

Por ejemplo:

$$
\land p q \neg
$$

no es una fórmula bien formada.

Esto nos lleva a la gramática de LP.

---

# 11. §2.2 — La definición inductiva de fórmula

Este fue otro punto importante.

El conjunto de fórmulas de LP se define **inductivamente**.

En términos simplificados:

### Regla base

Toda letra proposicional es una fórmula.

Por ejemplo:

$$
p
$$

$$
q
$$

$$
r
$$

son fórmulas.

### Negación

Si $\varphi$ es una fórmula, entonces:

$$
\neg\varphi
$$

también es una fórmula.

### Conectivas binarias

Si $\varphi$ y $\psi$ son fórmulas, entonces también lo son:

$$
(\varphi\land\psi)
$$

$$
(\varphi\lor\psi)
$$

$$
(\varphi\rightarrow\psi)
$$

$$
(\varphi\leftrightarrow\psi)
$$

Y **no hay otras fórmulas** aparte de las obtenidas aplicando estas reglas.

---

# 12. ¿Qué significan $\varphi$ y $\psi$?

Acá aparecía la distinción entre **lenguaje objeto y metalenguaje**.

Las letras:

$$
p,q,r
$$

pertenecen al vocabulario de la lógica proposicional.

En cambio:

$$
\varphi,\psi,\chi
$$

se utilizan en el **metalenguaje** para hablar de fórmulas arbitrarias.

Por ejemplo:

> Si $\varphi$ es una fórmula, entonces $\neg\varphi$ es una fórmula.

$\varphi$ significa:

> “una fórmula cualquiera”.

Puede ser:

$$
p
$$

pero también:

$$
p\land q
$$

o:

$$
(p\rightarrow q)\lor\neg r
$$

etc.

---

# 13. Lenguaje objeto vs. metalenguaje

Esta distinción del capítulo 1 sigue siendo fundamental acá.

El **lenguaje objeto** es el lenguaje que estamos estudiando.

En este caso: LP.

El **metalenguaje** es el lenguaje que utilizamos para hablar acerca de LP.

Por ejemplo, cuando decimos:

> “$p \land q$ es una fórmula”

estamos utilizando español como metalenguaje para hablar de una expresión del lenguaje objeto.

Esto también se relaciona con la distinción entre **uso y mención**.

> Buenos Aires es una ciudad.

Estamos **usando** “Buenos Aires” para referirnos a la ciudad.

En:

> “Buenos Aires” contiene dos palabras.

Estamos **mencionando la expresión**.

---

# 14. Fórmulas como estructuras, no como simples cadenas

Esta idea es muy importante para lo que viene.

Consideremos:

$$
\neg(p\rightarrow(q\land r))
$$

No debemos verla simplemente como una fila de símbolos.

Tiene una **estructura jerárquica**.

Primero tenemos:

$$
q
\qquad
r
$$

con ellas construimos:

$$
q\land r
$$

Luego:

$$
p\rightarrow(q\land r)
$$

Y finalmente:

$$
\neg(p\rightarrow(q\land r))
$$

Por eso una fórmula puede representarse mediante un **árbol constructivo**.

---

# 15. Árbol constructivo

Para:

$$
\neg(p\rightarrow(q\land r))
$$

la estructura conceptual es:

```text
        ¬
        |
        →
       / \
      p   ∧
         / \
        q   r
```

El árbol muestra **cómo fue construida la fórmula**.

De abajo hacia arriba:

$$
q,r
$$

permiten construir:

$$
q\land r
$$

Luego:

$$
p,\quad q \land r
$$

permiten construir:

$$
p\rightarrow(q\land r)
$$

Finalmente:

$$
\neg(p\rightarrow(q\land r))
$$

---

# 16. Subfórmulas

Una **subfórmula** es, aproximadamente, una fórmula que aparece como componente estructural de otra.

Para:

$$
\neg(p\rightarrow(q\land r))
$$

las subfórmulas son:

$$
p
$$

$$
q
$$

$$
r
$$

$$
q\land r
$$

$$
p\rightarrow(q\land r)
$$

$$
\neg(p\rightarrow(q\land r))
$$

Normalmente la propia fórmula cuenta como subfórmula de sí misma.

El árbol constructivo permite verlas inmediatamente: **cada nodo corresponde a una subfórmula**.

---

# 17. Conectiva principal

Toda fórmula compuesta tiene una operación que fue aplicada **en el último paso de su construcción**.

Esa es su **conectiva principal**.

Por ejemplo:

$$
(p\land q)\rightarrow r
$$

La conectiva principal es:

$$
\rightarrow
$$

No $\land$.

Porque estructuralmente tenemos:

$$
\underbrace{(p \land q)}_{\text{antecedente}}
\rightarrow
\underbrace{r}_{\text{consecuente}}
$$

En:

$$
\neg(p\land q)
$$

la conectiva principal es:

$$
\neg
$$

En:

$$
(\neg p)\land(q\lor r)
$$

la principal es:

$$
\land
$$

Identificarla es esencial porque nos dice **cómo descomponer la fórmula**.

---

# 18. Los paréntesis expresan estructura lógica

Consideremos:

$$
(p\land q)\lor r
$$

frente a:

$$
p\land(q\lor r)
$$

No son la misma fórmula.

La primera tiene estructura:

```text
      ∨
     / \
    ∧   r
   / \
  p   q
```

La segunda:

```text
      ∧
     / \
    p   ∨
       / \
      q   r
```

En la primera, la conectiva principal es $\lor$.

En la segunda, es $\land$.

Por eso los paréntesis **no son meramente decorativos**: codifican la estructura sintáctica.

---

# 19. Sintaxis vs. semántica

Esta distinción organiza prácticamente toda la lógica.

## Sintaxis

La sintaxis estudia:

> **cómo están construidas las fórmulas.**

Por ejemplo:

$$
(p\rightarrow q)\land r
$$

Podemos preguntar:

* ¿es una fórmula?
* ¿cuál es su conectiva principal?
* ¿cuáles son sus subfórmulas?
* ¿cuál es su árbol constructivo?

Todo eso es **sintáctico**.

No necesitamos saber si $p,q,r$ son verdaderas.

---

## Semántica

La semántica estudia:

> **qué significan las fórmulas desde el punto de vista de sus valores de verdad.**

Por ejemplo, dado:

$$(p\rightarrow q)\land r$$

si:

$$p=1,\quad q=0,\quad r=1$$

entonces:

$$p\rightarrow q=0$$

y por lo tanto:

$$(p\rightarrow q)\land r=0$$

Eso es un análisis **semántico**.

Esta diferencia conviene tenerla muy clara:

$$
\boxed{\text{sintaxis = estructura}}
$$

$$
\boxed{\text{semántica = interpretación/verdad}}
$$

---

# 20. §2.3 — Tablas de verdad

Una vez definida la sintaxis de LP, podemos estudiar sistemáticamente su semántica.

La herramienta básica son las **tablas de verdad**.

Si tenemos una sola letra:

$$
p
$$

hay dos posibilidades:

$$
p=1
$$

o:

$$
p=0
$$

Con dos letras:

$$
p,q
$$

tenemos:

$$
2^2=4
$$

combinaciones:

| $p$ | $q$ |
| --: | --: |
|   1 |   1 |
|   1 |   0 |
|   0 |   1 |
|   0 |   0 |

Con tres letras:

$$
2^3=8
$$

Con $n$ letras:

$$
\boxed{2^n}
$$

filas.

---

# 21. Evaluación de fórmulas complejas

Supongamos:

$$
(p\lor q)\rightarrow\neg r
$$

y:

$$
p=1,\quad q=0,\quad r=0
$$

No evaluamos todo mágicamente de una vez.

Seguimos la **estructura de construcción**.

Primero:

$$
p\lor q
$$

Como:

$$
1\lor0=1
$$

tenemos:

$$
p\lor q=1
$$

Después:

$$
\neg r
$$

Como:

$$
r=0
$$

entonces:

$$
\neg r=1
$$

Finalmente:

$$
(p\lor q)\rightarrow\neg r
$$

queda:

$$
1\rightarrow1
$$

por lo tanto:

$$
1
$$

Fijate en algo importante: **el árbol sintáctico determina el orden natural de la evaluación semántica**.

---

# 22. Composicionalidad

Detrás de todo esto aparece un principio muy importante:

> **El valor semántico de una expresión compleja depende del valor semántico de sus componentes y de la manera en que están combinados.**

En lógica proposicional, esto aparece de una manera particularmente sencilla porque el “valor semántico” relevante es simplemente:

$$
0 \quad\text{o}\quad 1
$$

Por ejemplo, para:

$$
(p\land q)\rightarrow r
$$

no necesitamos conocer el contenido de $p,q,r$.

Sólo necesitamos sus valores:

$$
V(p),V(q),V(r)
$$

y las reglas de:

$$
\land,\rightarrow
$$

Esto es justamente lo que hace posible mecanizar las tablas de verdad.

---

# 23. La conexión crucial con §2.4: “Funciones”

Ahora estás exactamente en el punto donde Gamut puede formalizar matemáticamente todo lo anterior.

Hasta ahora dijimos, por ejemplo:

> La negación recibe un valor de verdad y produce otro.

Es decir:

$$
1\mapsto0
$$

$$
0\mapsto1
$$

Eso ya tiene la forma de una **función**.

La conjunción recibe **dos valores de verdad** y produce **uno**:

$$
(1,1)\mapsto1
$$

$$
(1,0)\mapsto0
$$

$$
(0,1)\mapsto0
$$

$$
(0,0)\mapsto0
$$

Eso también es una función.

Por lo tanto, cuando decíamos que:

$$
\land
$$

es una conectiva **veritativo-funcional**, literalmente estamos diciendo que se comporta como una función:

$$
\{0,1\}^2\rightarrow\{0,1\}
$$

Es decir:

> recibe un par de valores de verdad y devuelve exactamente un valor de verdad.

Y la negación:

$$
\{0,1\}\rightarrow\{0,1\}
$$

recibe un valor y devuelve otro.

---

# 24. La imagen global que deberías tener antes de empezar §2.4

Hasta este punto, el capítulo puede verse como una cadena:

$$
\boxed{\text{oraciones}}
$$

↓

$$
\boxed{\text{letras proposicionales}}
$$

↓

$$
\boxed{\text{conectivas}}
$$

↓

$$
\boxed{\text{fórmulas}}
$$

↓

$$
\boxed{\text{estructura sintáctica}}
$$

↓

$$
\boxed{\text{subfórmulas / árboles}}
$$

↓

$$
\boxed{\text{asignación de valores }0,1}
$$

↓

$$
\boxed{\text{tablas de verdad}}
$$

↓

$$
\boxed{\text{conectivas como funciones}}
$$

Y ahí comienza naturalmente **§2.4 Funciones**.

La idea que conviene llevarte a la lectura es esta:

> **Una fórmula de LP es un objeto construido recursivamente a partir de letras proposicionales mediante conectivas. Sintácticamente podemos estudiar cómo está construida mediante subfórmulas y árboles. Semánticamente asignamos 0 o 1 a las letras y calculamos recursivamente el valor de toda la fórmula. Esto funciona porque las conectivas son veritativo-funcionales: cada una determina una función que toma uno o más valores de verdad como entrada y produce un único valor de verdad como salida.**

Si eso está fresco, estás en muy buena posición para entrar a **2.4**, porque “función” no va a aparecer como un tema matemático desconectado: **Gamut lo introduce precisamente para poder expresar con rigor matemático la semántica que ya venías usando con las tablas de verdad.**
