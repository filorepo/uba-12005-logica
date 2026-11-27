## Resumen — §2.6–§2.7 Funciones de verdad; Conectivas coordinantes y subordinantes

Fuente: [Gamut PDF][g] · [§2.6 · PDF 70][§2.6] · [§2.7 · PDF 74][§2.7].  
Cursada: [README Lógica](../../README.md) · [Bibliografía](../../BIBLIOGRAFIA.md) · [Cronograma](../../CRONOGRAMA.md) · [guía](../../bibliografia/practica/guia_de_ejercicios.pdf) · [programa 2026](../../administracion/programa/programa_2026.pdf).  
Siguiente: [Cap. 3 · PDF 81][§3.1] (lógica de predicados).

La §2.6 desarrolla una consecuencia bastante potente de todo lo anterior: las conectivas pueden verse directamente como funciones sobre valores de verdad, y a partir de ahí aparece la **completitud funcional**. La §2.7 cambia un poco el foco: muestra que la sintaxis usual de LP no es la única posible y propone una presentación más parecida a la estructura del lenguaje natural. 

# Gamut — Capítulo 2, §2.6: Funciones de verdad

## 1. De §2.5 a §2.6: ¿qué cambia?

Hasta §2.5, las conectivas se interpretaban principalmente **dentro de fórmulas**.

Por ejemplo, para la conjunción se decía cómo calcular:

$$
V(\varphi\land\psi)
$$

a partir de:

$$
V(\varphi)
\quad\text{y}\quad
V(\psi)
$$

Pero ahora Gamut señala que también podemos interpretar la conectiva $\land$ **directamente como un objeto matemático**: una función de verdad. 

La conjunción es entonces una función:

$$
f_{\land}:\{0,1\}^2\to\{0,1\}
$$

tal que:

$$
f_{\land}(1,1)=1
$$

$$
f_{\land}(1,0)=0
$$

$$
f_{\land}(0,1)=0
$$

$$
f_{\land}(0,0)=0
$$

En otras palabras:

> La conectiva $\land$ puede identificarse con la función que recibe dos valores de verdad y devuelve el valor correspondiente de la conjunción.

Eso vale igualmente para:

$$
\lor,\rightarrow,\leftrightarrow,\neg
$$

---

# 2. Las cinco conectivas como funciones

La negación es **unaria**:

$$
f_{\neg}:\{0,1\}\to\{0,1\}
$$

con:

$$
f_{\neg}(1)=0
$$

$$
f_{\neg}(0)=1
$$

Las otras son binarias:

$$
f:\{0,1\}^2\to\{0,1\}
$$

Por ejemplo:

### Disyunción

$$
f_{\lor}(1,1)=1
$$

$$
f_{\lor}(1,0)=1
$$

$$
f_{\lor}(0,1)=1
$$

$$
f_{\lor}(0,0)=0
$$

### Implicación

$$
f_{\rightarrow}(1,1)=1
$$

$$
f_{\rightarrow}(1,0)=0
$$

$$
f_{\rightarrow}(0,1)=1
$$

$$
f_{\rightarrow}(0,0)=1
$$

### Equivalencia

$$
f_{\leftrightarrow}(1,1)=1
$$

$$
f_{\leftrightarrow}(1,0)=0
$$

$$
f_{\leftrightarrow}(0,1)=0
$$

$$
f_{\leftrightarrow}(0,0)=1
$$

La regla general queda:

$$
V(\neg\varphi)=
f_{\neg}(V(\varphi))
$$

y, para una conectiva binaria $\circ$:

$$
V(\varphi\circ\psi) = f_{\circ}(V(\varphi),V(\psi))
$$

Así queda completamente explícito el carácter **composicional** de la semántica. 

---

# 3. No hay solamente cinco funciones de verdad

Este es uno de los puntos conceptualmente más interesantes de §2.6.

Las cinco conectivas:

$$
\neg,\land,\lor,\rightarrow,\leftrightarrow
$$

no son todas las funciones de verdad posibles.

Son simplemente algunas funciones particulares que nos resultan útiles.

Por ejemplo, si inventáramos una nueva conectiva binaria:

$$
\varphi\star\psi
$$

podríamos definirla mediante:

| $\varphi$ | $\psi$ | $\varphi\star\psi$ |
| --------: | -----: | -----------------: |
|         1 |      1 |                  0 |
|         1 |      0 |                  1 |
|         0 |      1 |                  1 |
|         0 |      0 |                  0 |

Eso ya definiría una función de verdad perfectamente legítima.

No importa que no tenga una palabra cotidiana asociada.

---

# 4. ¿Cuántas funciones binarias hay?

Para una función binaria tenemos cuatro entradas:

$$
(1,1)
$$

$$
(1,0)
$$

$$
(0,1)
$$

$$
(0,0)
$$

Para cada una podemos elegir independientemente una salida:

$$
0 \text{ o }1
$$

Entonces hay:

$$
2^4=16
$$

funciones de verdad binarias posibles.

Las conectivas habituales representan sólo algunas de esas dieciséis.

Esto introduce una pregunta importante:

> ¿Necesitamos dieciséis símbolos diferentes para poder expresar todas las funciones binarias?

La respuesta es **no**.

Y ahí entra la idea principal de esta sección.

---

# 5. Las conectivas pueden definirse unas mediante otras

Muchas conectivas son **redundantes**.

Por ejemplo, sabemos que:

$$
p\rightarrow q
$$

es equivalente a:

$$
\neg p\lor q
$$

Porque ambas tienen exactamente la misma tabla de verdad.

Entonces, si nuestro lenguaje tuviera solamente:

$$
\neg,\lor
$$

no necesitaríamos $\rightarrow$ como símbolo primitivo.

Podríamos definir:

$$
p\rightarrow q
\quad :=\quad
\neg p\lor q
$$

Del mismo modo:

$$
p\land q
$$

puede expresarse mediante negación y disyunción:

$$
p\land q
\equiv
\neg(\neg p\lor\neg q)
$$

por una de las leyes de De Morgan.

Y la equivalencia:

$$
p\leftrightarrow q
$$

también puede construirse a partir de otras conectivas.

La conclusión es:

> Las cinco conectivas estándar son cómodas, pero **no todas son indispensables**.

---

# 6. ¿Qué significa “funcionalmente completo”?

Éste es probablemente **el concepto que más importa de §2.6**.

Un conjunto de conectivas es **funcionalmente completo** si usando exclusivamente esas conectivas podemos expresar **cualquier función de verdad posible**.

Gamut demuestra que:

$$
{\land,\lor,\neg}
$$

es funcionalmente completo. 

Eso significa algo mucho más fuerte que poder expresar nuestras cinco conectivas habituales.

Significa:

> Para cualquier tabla de verdad imaginable con un número finito de variables, existe alguna fórmula construida exclusivamente con $\land,\lor,\neg$ que produce exactamente esa tabla.

---

# 7. Ejemplo sencillo

Supongamos que queremos una función binaria:

| $p$ | $q$ | resultado |
| --: | --: | --------: |
|   1 |   1 |         0 |
|   1 |   0 |         1 |
|   0 |   1 |         0 |
|   0 |   0 |         0 |

Queremos que sea verdadera **solamente** cuando:

$$
p=1,\quad q=0
$$

Eso se expresa muy fácilmente:

$$
p\land\neg q
$$

Porque:

| $p$ | $q$ | $p\land\neg q$ |
| --: | --: | -------------: |
|   1 |   1 |              0 |
|   1 |   0 |              1 |
|   0 |   1 |              0 |
|   0 |   0 |              0 |

Ya “fabricamos” una función de verdad utilizando nuestras conectivas.

---

# 8. El procedimiento general

Gamut muestra que esto puede hacerse **sistemáticamente**.

Supongamos que tenemos una función de tres variables cuya tabla tiene valor (1) exactamente en estas filas:

$$
p=1,\ q=0,\ r=1
$$

y:

$$
p=0,\ q=1,\ r=1
$$

Construimos primero una fórmula para cada fila.

Para:

$$
(1,0,1)
$$

hacemos:

$$
p\land\neg q\land r
$$

Para:

$$
(0,1,1)
$$

hacemos:

$$
\neg p\land q\land r
$$

Cada conjunción es verdadera **solamente en la fila correspondiente**.

Ahora las unimos mediante disyunción:

$$
(p\land\neg q\land r)
\lor
(\neg p\land q\land r)
$$

Esta fórmula será verdadera exactamente en esas dos filas.

---

# 9. El truco general para construir cualquier tabla

El procedimiento es:

Para **cada fila donde la tabla dice 1**:

* si una variable vale (1), la escribimos sin negar;
* si vale (0), la negamos;
* conjuntamos todas las variables.

Luego tomamos todas esas conjunciones y las unimos mediante disyunción.

Así obtenemos una fórmula del tipo:

$$
\varphi_1\lor\varphi_2\lor\cdots\lor\varphi_n
$$

donde cada $\varphi_i$ representa una fila verdadera de la tabla.

Este procedimiento prueba que:

$$
\boxed{{\land,\lor,\neg}\text{ es funcionalmente completo}}
$$

Gamut aclara que si la tabla contiene únicamente ceros, simplemente podemos utilizar cualquier contradicción. 

---

# 10. Esto es la base de las formas normales

Aunque Gamut no necesita desarrollar acá toda la terminología moderna, la construcción que acabamos de hacer corresponde esencialmente a una **forma normal disyuntiva**:

$$
(\text{conjunción})
\lor
(\text{conjunción})
\lor
\cdots
$$

Por ejemplo:

$$
(p\land\neg q\land r)
\lor
(\neg p\land q\land r)
$$

La idea profunda es:

> **Una tabla de verdad puede convertirse mecánicamente en una fórmula.**

Y eso muestra que el lenguaje proposicional tiene enorme poder expresivo.

---

# 11. Podemos reducir todavía más las conectivas

Una vez demostrado que:

$$
{\land,\lor,\neg}
$$

es completo, Gamut muestra que incluso podemos eliminar alguna de ellas.

Por De Morgan:

$$
p\land q
\equiv
\neg(\neg p\lor\neg q)
$$

Por lo tanto, si tenemos:

$$
{\lor,\neg}
$$

podemos reconstruir $\land$.

Así que:

$$
\boxed{{\lor,\neg}}
$$

también es funcionalmente completo.

De manera semejante pueden encontrarse otros conjuntos funcionalmente completos. Las soluciones de los ejercicios muestran también, por ejemplo, la completitud de conjuntos como $\{\land,\neg\}$ y permiten transformar fórmulas para utilizar sólo determinadas conectivas. 

---

# 12. Incluso una sola conectiva puede alcanzar

Esto es bastante llamativo.

Existe una conectiva que por sí sola puede expresar cualquier función de verdad.

Una de ellas es el **NOR**:

$$
p\downarrow q
$$

que corresponde aproximadamente a:

> ni $p$ ni $q$

Su tabla es:

| $p$ | $q$ | $p\downarrow q$ |
| --: | --: | --------------: |
|   1 |   1 |               0 |
|   1 |   0 |               0 |
|   0 |   1 |               0 |
|   0 |   0 |               1 |

A partir de esta única operación puede reconstruirse la negación:

$$
\neg p
\equiv
p\downarrow p
$$

porque:

* si $p=1$, $p\downarrow p=0$;
* si $p=0$, $p\downarrow p=1$.

Y una vez que obtenemos negación y podemos reconstruir otras conectivas, tenemos completitud funcional.

El propio Gamut utiliza en este tramo una conectiva de tipo “ni...ni” para mostrar que **una única conectiva puede constituir un conjunto funcionalmente completo**. 

---

# 13. ¿Por qué importa la completitud funcional?

No es simplemente una curiosidad.

Nos dice que hay una diferencia entre:

### Poder expresivo

Qué funciones podemos representar.

y:

### Vocabulario

Cuántos símbolos primitivos utilizamos.

Podemos tener:

$$
\neg,\land,\lor,\rightarrow,\leftrightarrow
$$

porque resulta cómodo.

Pero podríamos construir una lógica proposicional con muchísimo menos vocabulario y conservar **exactamente el mismo poder expresivo veritativo-funcional**.

Por ejemplo, si dos sistemas son funcionalmente completos:

$$
{\neg,\land,\lor}
$$

y:

$$
{\downarrow}
$$

pueden expresar las mismas funciones de verdad.

El primero probablemente sea más cómodo para los humanos.

El segundo muestra que matemáticamente muchas conectivas son prescindibles.

---

# 14. La gran conclusión de §2.6

La sección comienza diciendo:

> las conectivas pueden interpretarse como funciones de verdad.

Pero termina demostrando algo mucho más fuerte:

$$
\boxed{
\text{Toda función de verdad puede representarse mediante una fórmula de LP}
}
$$

y además:

$$
\boxed{
\text{no necesitamos todas las conectivas primitivas para hacerlo}
}
$$

Esto es la **completitud funcional de la lógica proposicional**. 

---

# §2.7 — Conectivas coordinantes y subordinantes

Esta sección cambia bastante de perspectiva.

Ya no pregunta tanto:

> ¿qué funciones de verdad podemos expresar?

sino:

> **¿tenemos que construir el lenguaje formal exactamente de la manera en que lo construimos hasta ahora?**

Y la respuesta es:

> No.

Gamut quiere mostrar que podemos diseñar una sintaxis diferente que conserve **la misma semántica**, y que además refleje mejor algunas estructuras del lenguaje natural. 

---

# 15. El problema de la implicación

Hasta ahora tratamos:

$$
p\rightarrow q
$$

como una conectiva binaria semejante a:

$$
p\land q
$$

o:

$$
p\lor q
$$

Es decir:

$$
\rightarrow(p,q)
$$

recibe dos fórmulas al mismo nivel.

Por eso podemos llamarla una conectiva **coordinante**.

Pero lingüísticamente:

> Si llueve, entonces me quedo en casa.

no tiene exactamente la misma estructura gramatical que:

> Llueve y hace frío.

“Y” coordina dos oraciones.

En cambio, “si” parece primero tomar:

> llueve

y convertirlo en algo incompleto:

> si llueve...

que después necesita otra oración:

> me quedo en casa.

Esta observación motiva la noción de **conectiva subordinante**. 

---

# 16. Coordinación

Con:

$$
p\land q
$$

tenemos dos fórmulas:

$$
p
\qquad q
$$

y la conjunción las conecta:

$$
p\land q
$$

Esquemáticamente:

$$
\boxed{\text{fórmula}}
+
\boxed{\land}
+
\boxed{\text{fórmula}}
\rightarrow
\boxed{\text{fórmula}}
$$

Lo mismo ocurre con:

$$
\lor
$$

Estas son **conectivas coordinantes binarias**.

---

# 17. Subordinación

Consideremos:

> si $p$, entonces $q$

Gamut propone que podemos analizar primero:

> si $p$, entonces ...

como una expresión incompleta.

Formalmente, la implicación subordinante toma inicialmente $p$ y produce algo que espera todavía otra fórmula.

Podemos pensarlo así:

$$
p
\xrightarrow{\text{si}}
\text{“si }p\text{, entonces ...”}
$$

Después esa expresión se aplica a:

$$
q
$$

produciendo:

$$
p\rightarrow q
$$

Es decir, en vez de construir la implicación **de una sola vez**:

$$
f_{\rightarrow}(p,q)
$$

la construimos **en dos pasos**.

---

# 18. Una analogía con funciones

Esto conecta muy bien con §2.4.

Una función binaria:

$$
f(x,y)
$$

puede imaginarse como algo que recibe dos argumentos simultáneamente.

Pero también podemos pensar:

$$
f(x)
$$

como una nueva función que todavía espera $y$.

Es decir:

$$
x\mapsto g_x
$$

donde:

$$
g_x(y)=f(x,y)
$$

Esto es esencialmente el principio detrás del tratamiento subordinante de la implicación.

Primero fijamos:

$$
p
$$

y obtenemos:

$$
g_p
$$

Luego aplicamos:

$$
g_p(q)
$$

---

# 19. Las cuatro categorías sintácticas

Gamut propone entonces una versión alternativa del lenguaje proposicional con **cuatro categorías**:

1. **Fórmulas**, cuyas expresiones básicas son las letras proposicionales.
2. **Conectivas unarias**, cuya expresión básica es la negación.
3. **Conectivas coordinantes binarias**, con $\land$ y $\lor$.
4. **Conectivas subordinantes**, cuya expresión básica es la implicación. 

Esto es bastante diferente de la presentación original.

Originalmente teníamos básicamente:

$$
\text{letras proposicionales}+\text{conectivas}
$$

Ahora tenemos **tipos sintácticos distintos de expresión**.

---

# 20. Se pueden construir conectivas complejas

Acá aparece una idea interesante.

Supongamos que tenemos:

$$
p\land q
$$

Podemos formar una expresión semejante a:

> si $p\land q$, entonces...

Eso ya no es una fórmula completa.

Es una **conectiva unaria compuesta**, porque está esperando otra fórmula.

Entonces podríamos aplicarla a:

$$
r
$$

y obtener:

$$
(p\land q)\rightarrow r
$$

La sintaxis ahora permite construir no sólo fórmulas complejas, sino también **conectivas complejas**. 

---

# 21. Antes las conectivas eran sincategoremáticas

Esto recupera un término que apareció antes en Gamut.

Una expresión **sincategoremática** no recibe una interpretación independiente, sino que adquiere su papel dentro de una construcción.

En la presentación tradicional de LP, no interpretábamos primero:

$$
\land
$$

aisladamente.

Decíamos directamente cómo interpretar:

$$
\varphi\land\psi
$$

Eso es una interpretación **contextual**.

Gamut observa que podemos hacer otra cosa:

> tratar las conectivas como expresiones independientes y asignarles directamente funciones de verdad.

Esto hace más explícito el principio de composicionalidad. 

---

# 22. El principio de composicionalidad reaparece con fuerza

Recordá la formulación básica:

$$
\boxed{\text{significado del todo} = \text{función del significado de las partes}}
$$

En la presentación alternativa:

* cada expresión básica tiene una interpretación;
* las conectivas tienen directamente funciones como significado;
* las reglas sintácticas dicen cómo combinar esos significados.

Así se ve mucho más claramente cómo se construye la interpretación de una expresión compleja.

Ésta es una de las razones principales por las que Gamut introduce esta presentación alternativa. 

---

# 23. La implicación en dos pasos

Supongamos:

$$
V(p)=1
$$

La implicación material tiene:

$$
f_{\rightarrow}(1,1)=1
$$

$$
f_{\rightarrow}(1,0)=0
$$

Si fijamos el primer argumento en (1), obtenemos una función unaria:

$$
g_1(x)=f_{\rightarrow}(1,x)
$$

Entonces:

$$
g_1(1)=1
$$

$$
g_1(0)=0
$$

Es decir, en este caso (g_1) es simplemente la identidad.

En cambio, si:

$$
V(p)=0
$$

obtenemos:

$$
g_0(x)=f_{\rightarrow}(0,x)
$$

y:

$$
g_0(1)=1
$$

$$
g_0(0)=1
$$

o sea una función constantemente verdadera.

Luego aplicar $q$ a estas funciones produce exactamente la tabla habitual:

| $p$ | $q$ | $p\rightarrow q$ |
| --: | --: | ---------------: |
|   1 |   1 |                1 |
|   1 |   0 |                0 |
|   0 |   1 |                1 |
|   0 |   0 |                1 |

Por eso el tratamiento subordinante **no modifica la lógica**.

Sólo cambia cómo construimos sintácticamente la expresión. Gamut comprueba precisamente que ambos procedimientos dan los mismos valores en las cuatro combinaciones posibles. 

---

# 24. Mismo significado, distinta sintaxis

Este es probablemente **el mensaje filosófico central de §2.7**.

Podemos tener:

### Sistema A

La implicación como conectiva binaria coordinante:

$$
p\rightarrow q
$$

### Sistema B

La implicación como operación subordinante construida en dos pasos.

Y aun así obtener:

$$
\boxed{\text{exactamente las mismas condiciones de verdad}}
$$

Por lo tanto:

> **Una diferencia sintáctica no implica necesariamente una diferencia semántica.**

Gamut lo dice explícitamente al cerrar el capítulo: desde el punto de vista lógico no ganamos ni perdemos nada con la presentación alternativa; simplemente descubrimos que hay diferentes maneras de presentar el mismo sistema. 

---

# 25. ¿Para qué sirve entonces §2.7?

Tiene tres objetivos importantes.

Primero, aproxima el lenguaje lógico a la **sintaxis del lenguaje natural**. La diferencia entre coordinación y subordinación que vemos gramaticalmente puede reflejarse también en el lenguaje formal.

Segundo, muestra que la **notación no es sagrada**. La lógica proposicional no es idéntica a una determinada manera de escribir:

$$
(p\rightarrow q)
$$

Podemos diseñar otra sintaxis que represente el mismo sistema.

Tercero, hace más visible la **composicionalidad**: si cada conectiva es una expresión independiente con su propia interpretación, se ve con mayor claridad cómo el significado de expresiones complejas se construye a partir del significado de sus componentes. 

---

# 26. Cómo encajan §2.4, §2.5, §2.6 y §2.7

Ahora se puede ver muy bien por qué Gamut ordenó el capítulo de esta manera.

En **§2.4 Funciones**, introduce la herramienta matemática:

$$
\boxed{\text{función}}
$$

En **§2.5 Semántica de LP**, usa funciones/valuaciones para definir rigurosamente:

$$
V(\varphi)
$$

y estudiar tautologías, contradicciones, contingencias, equivalencia, etc.

En **§2.6 Funciones de verdad**, interpreta directamente las conectivas como:

$$
\{0,1\}^n\to\{0,1\}
$$

y demuestra la **completitud funcional**.

Finalmente, en **§2.7 Coordinantes y subordinantes**, usa esa concepción funcional para decir:

> si las conectivas son funciones, podemos incluso reorganizar la sintaxis y tratarlas como expresiones independientes que reciben argumentos paso a paso.

---

# 27. El recorrido completo del capítulo 2

Visto desde arriba, el capítulo entero tiene una progresión muy clara:

$$
\boxed{\text{2.1 Conectivas veritativo-funcionales}}
$$

¿Qué parte del significado vamos a estudiar?

↓

$$
\boxed{\text{2.2 Conectivas y tablas de verdad}}
$$

¿Cómo se comportan $\neg,\land,\lor,\rightarrow,\leftrightarrow$?

↓

$$
\boxed{\text{2.3 Fórmulas}}
$$

¿Qué expresiones pertenecen formalmente al lenguaje?

↓

$$
\boxed{\text{2.4 Funciones}}
$$

¿Qué herramienta matemática necesitamos para formalizar la semántica?

↓

$$
\boxed{\text{2.5 Semántica de LP}}
$$

¿Cómo asignamos rigurosamente valores de verdad a todas las fórmulas?

↓

$$
\boxed{\text{2.6 Funciones de verdad}}
$$

¿Qué son realmente las conectivas y cuánto podemos expresar con ellas?

↓

$$
\boxed{\text{2.7 Coordinación y subordinación}}
$$

¿Es ésta la única sintaxis posible para representar esa semántica?

---

# 28. Si tuvieras que estudiar sólo lo esencial de §2.6–2.7

De **§2.6**, asegurate de poder explicar con tus palabras:

$$
\boxed{\text{conectiva = función de verdad}}
$$

y:

$$
\boxed{\text{funcionalmente completo} = \text{capaz de expresar cualquier función de verdad}}
$$

Además, entendé por qué:

$$
{\land,\lor,\neg}
$$

es completo y por qué podemos reducir todavía más el número de conectivas primitivas.

De **§2.7**, quedate principalmente con:

$$
\boxed{
\text{misma semántica}
\not\Rightarrow
\text{única sintaxis posible}
}
$$

y con la diferencia:

$$
\boxed{\text{coordinante: combina dos fórmulas}}
$$

frente a:

$$
\boxed{\text{subordinante: toma una fórmula y genera algo que espera otra}}
$$

La implicación puede tratarse de ambas maneras sin cambiar sus condiciones de verdad.

## La idea final del capítulo

Si tuviera que condensar **todo el capítulo 2** en una sola tesis, sería ésta:

> **La lógica proposicional construye fórmulas mediante reglas sintácticas y les asigna significado composicionalmente mediante funciones sobre valores de verdad. Las conectivas son funciones de verdad; un pequeño conjunto de ellas basta para expresar cualquier comportamiento veritativo-funcional, y la misma semántica puede representarse mediante distintas organizaciones sintácticas.**

Eso cierra el capítulo y deja preparado el paso al **capítulo 3: lógica de predicados**, donde la lógica deja de tratar las oraciones atómicas como bloques indivisibles y empieza a analizar su estructura interna. 
