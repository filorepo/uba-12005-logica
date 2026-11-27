## Resumen — §2.4–§2.5 Funciones; La semántica de la lógica proposicional

Fuente: [Gamut PDF][g] · [§2.4 · PDF 56][§2.4] · [§2.5 · PDF 59][§2.5].  
Cursada: [README Lógica](../../README.md) · [Bibliografía](../../BIBLIOGRAFIA.md) · [Cronograma](../../CRONOGRAMA.md) · [guía](../../bibliografia/practica/guia_de_ejercicios.pdf) · [programa 2026](../../administracion/programa/programa_2026.pdf).  
Siguiente: [§2.6 · PDF 70][§2.6] / [§2.7 · PDF 74][§2.7] → [`gamut_cap02_2_6_fin.md`](gamut_cap02_2_6_fin.md).

# Gamut — Capítulo 2, §2.4: Funciones

La sección **2.4 introduce el concepto matemático de función** porque Gamut necesita una herramienta más precisa para describir algo que ya veníamos haciendo con las tablas de verdad.

La conexión fundamental es:

> Una conectiva veritativo-funcional puede entenderse como una **función que recibe valores de verdad y devuelve un valor de verdad**.

Pero antes de aplicar esto a la lógica, Gamut explica qué es exactamente una función.

---

# 1. ¿Qué es una función?

Intuitivamente, una **función** es una regla que toma ciertos objetos como **entrada** y les asigna un objeto como **salida**.

Podemos imaginar:

$$
\boxed{\text{entrada}} \longrightarrow \boxed{\text{función}} \longrightarrow \boxed{\text{salida}}
$$

Por ejemplo:

$$
f(x)=x+1
$$

Si introducimos:

$$
2
$$

obtenemos:

$$
f(2)=3
$$

Si introducimos:

$$
5
$$

obtenemos:

$$
f(5)=6
$$

Pero hay una condición esencial:

> **A cada entrada la función debe asignarle exactamente una salida.**

Esto es lo verdaderamente definitorio de una función.

---

# 2. Una función relaciona dos conjuntos

Formalmente, una función se establece entre dos conjuntos.

Supongamos:

$$
A=\{a,b,c\}
$$

y:

$$
B=\{1,2,3,4\}
$$

Podemos tener una función:

$$
f:A\rightarrow B
$$

por ejemplo:

$$
f(a)=2
$$

$$
f(b)=4
$$

$$
f(c)=2
$$

Visualmente:

```text
A                  B

a ───────────────→ 2
b ───────────────→ 4
c ───────────────→ 2
```

Observá algo importante: **dos entradas distintas pueden tener la misma salida**.

No hay ningún problema en:

$$
f(a)=f(c)=2
$$

Lo que no podemos tener es que una misma entrada tenga dos salidas diferentes.

Por ejemplo, esto **no** sería una función:

$$
f(a)=2
$$

y simultáneamente:

$$
f(a)=4
$$

porque ya no habría una única salida determinada para (a).

---

# 3. Argumento y valor

Gamut introduce terminología que después será importante.

En:

$$
f(a)=b
$$

(a) es el **argumento** de la función.

Y:

$$
b
$$

es el **valor** que la función toma para ese argumento.

Es decir:

$$
\boxed{\text{argumento}}
\xrightarrow{f}
\boxed{\text{valor}}
$$

Por ejemplo:

$$
f(3)=9
$$

si:

$$
f(x)=x^2
$$

entonces:

* $3$ es el argumento;
* $9$ es el valor de $f$ para ese argumento.

---

# 4. Dominio y codominio

Ahora aparecen dos conceptos centrales.

Si:

$$
f:A\rightarrow B
$$

entonces:

* $A$ es el **dominio** de $f$;
* $B$ es el **codominio** de $f$.

El dominio nos dice:

> ¿Qué objetos puede recibir la función como argumentos?

El codominio nos dice:

> ¿En qué conjunto se encuentran los posibles resultados?

Por ejemplo:

$$
f:\mathbb N\rightarrow\mathbb N
$$

puede significar que la función toma números naturales y devuelve números naturales.

Si:

$$
f(x)=x+1
$$

tenemos:

$$
1\mapsto2
$$

$$
2\mapsto3
$$

$$
3\mapsto4
$$

etc.

---

# 5. Codominio ≠ valores efectivamente obtenidos

Hay una distinción conceptual importante.

Supongamos:

$$
A=\{a,b,c\}
$$

$$
B=\{1,2,3,4\}
$$

y:

$$
f(a)=2
$$

$$
f(b)=4
$$

$$
f(c)=2
$$

El **codominio** es:

$$
B=\{1,2,3,4\}
$$

aunque la función solamente produzca efectivamente:

$$
\{2,4\}
$$

El conjunto de valores efectivamente obtenidos suele llamarse **imagen** o **rango** de la función.

Entonces:

$$
\operatorname{Im}(f)=\{2,4\}
$$

mientras que:

$$
B=\{1,2,3,4\}
$$

Por tanto:

$$
\operatorname{Im}(f)\subseteq B
$$

No es necesario que todos los elementos del codominio sean alcanzados.

---

# 6. Una función puede representarse como un conjunto de pares ordenados

Este punto es matemáticamente importante.

La función anterior también puede escribirse:

$$
f={\langle a,2\rangle,\langle b,4\rangle,\langle c,2\rangle}
$$

Cada par:

$$
\langle x,y\rangle
$$

significa:

> la función asigna $y$ a $x$.

Es decir:

$$
f(x)=y
$$

Pero para que esta relación sea una función, no puede ocurrir:

$$
\langle a,2\rangle
$$

y:

$$
\langle a,4\rangle
$$

porque estaríamos asignando **dos valores distintos al mismo argumento**.

---

# 7. Funciones de más de un argumento

Hasta ahora vimos funciones como:

$$
f(x)
$$

Pero una función puede recibir más de un argumento.

Por ejemplo:

$$
f(x,y)=x+y
$$

Entonces:

$$
f(2,3)=5
$$

Acá la entrada no es simplemente $2$ o $3$, sino el **par ordenado**:

$$
\langle2,3\rangle
$$

Por eso podemos pensar:

$$
f:\mathbb N\times\mathbb N\rightarrow\mathbb N
$$

El símbolo:

$$
\times
$$

indica el **producto cartesiano**.

---

# 8. Producto cartesiano

Dados dos conjuntos $A$ y $B$:

$$
A\times B
$$

es el conjunto de todos los pares ordenados:

$$
\langle a,b\rangle
$$

tales que:

$$
a\in A
$$

y:

$$
b\in B
$$

Por ejemplo:

$$
A=\{0,1\}
$$

Entonces:

$$
A\times A
$$

es:

$$
{
\langle0,0\rangle,
\langle0,1\rangle,
\langle1,0\rangle,
\langle1,1\rangle
}
$$

Esto debería resultarte **muy familiar**.

Es exactamente la estructura que aparece en una tabla de verdad con dos variables.

| $p$ | $q$ |
| --: | --: |
|   1 |   1 |
|   1 |   0 |
|   0 |   1 |
|   0 |   0 |

Es decir, estamos recorriendo:

$$
\{0,1\}\times\{0,1\}
$$

---

# 9. Funciones unarias y binarias

Esto permite distinguir dos casos particularmente importantes.

### Función unaria

Recibe **un argumento**:

$$
f(x)
$$

En lógica:

$$
\neg p
$$

La negación opera sobre una fórmula.

### Función binaria

Recibe **dos argumentos**:

$$
f(x,y)
$$

En lógica:

$$
p\land q
$$

$$
p\lor q
$$

$$
p\rightarrow q
$$

$$
p\leftrightarrow q
$$

Todas estas conectivas reciben dos fórmulas.

---

# 10. Ahora aparece la conexión con la lógica proposicional

Recordemos que nuestros valores de verdad son:

$$
\{0,1\}
$$

Por tanto, la negación puede entenderse como una función:

$$
f_{\neg}:\{0,1\}\rightarrow\{0,1\}
$$

que cumple:

$$
f_{\neg}(1)=0
$$

$$
f_{\neg}(0)=1
$$

Su tabla de verdad:

| $x$ | $f_{\neg}$x$$ |
| --: | ------------: |
|   1 |             0 |
|   0 |             1 |

es literalmente **la tabla de una función**.

---

# 11. La conjunción como función

La conjunción recibe **dos valores de verdad**.

Por eso:

$$
f_{\land}:\{0,1\}^2\rightarrow\{0,1\}
$$

donde:

$$
\{0,1\}^2
$$

es una abreviatura de:

$$
\{0,1\}\times\{0,1\}
$$

Sus posibles argumentos son:

$$
(1,1),(1,0),(0,1),(0,0)
$$

y la función asigna:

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

Eso no es otra cosa que la conocida tabla:

| $p$ | $q$ | $p\land q$ |
| --: | --: | ---------: |
|   1 |   1 |          1 |
|   1 |   0 |          0 |
|   0 |   1 |          0 |
|   0 |   0 |          0 |

---

# 12. Todas las conectivas binarias funcionan así

Podemos caracterizar:

$$
\land,\lor,\rightarrow,\leftrightarrow
$$

como funciones:

$$
\boxed{\{0,1\}^2\rightarrow\{0,1\}}
$$

Lo único que cambia es **qué valor asignan a cada par**.

Por ejemplo:

### Conjunción

$$
(1,1)\mapsto1
$$

y los demás pares van a (0).

### Disyunción

Sólo:

$$
(0,0)\mapsto0
$$

Los demás van a (1).

### Implicación

Sólo:

$$
(1,0)\mapsto0
$$

Los demás van a (1).

### Equivalencia

$$
(1,1)\mapsto1
$$

$$
(0,0)\mapsto1
$$

mientras:

$$
(1,0)\mapsto0
$$

$$
(0,1)\mapsto0
$$

Por eso una **tabla de verdad es una forma de especificar una función**.

---

# 13. ¿Qué significa entonces “veritativo-funcional”?

Ahora podemos entender rigurosamente el término que apareció al comienzo del capítulo.

Una conectiva es **veritativo-funcional** cuando:

> dados los valores de verdad de sus componentes, queda determinado de manera única el valor de verdad de la expresión completa.

Por ejemplo, si sabemos:

$$
V(p)=1
$$

y:

$$
V(q)=0
$$

entonces no necesitamos saber absolutamente nada más acerca de $p$ y $q$ para determinar:

$$
V(p\land q)
$$

Sabemos inmediatamente:

$$
V(p\land q)=0
$$

porque:

$$
f_{\land}(1,0)=0
$$

Esta es la razón profunda por la que las tablas de verdad funcionan.

---

# 14. Ojo: función no significa necesariamente “fórmula matemática”

Cuando pensamos en funciones solemos imaginar:

$$
f(x)=x^2
$$

o:

$$
f(x)=2x+3
$$

Pero esa es solamente una clase de funciones.

Una función no necesita tener una fórmula algebraica elegante.

Puede simplemente especificarse mediante una tabla:

| Entrada | Salida |
| ------- | ------ |
| $a$     | perro  |
| $b$     | gato   |
| $c$     | perro  |

Mientras cada argumento tenga **exactamente un valor**, tenemos una función.

Por eso las tablas de verdad pueden definir perfectamente funciones.

---

# 15. Lo esencial: unicidad del valor

Si querés reducir todo el concepto de función a una regla, es ésta:

$$
\boxed{\text{cada argumento tiene exactamente un valor}}
$$

No significa que cada valor tenga exactamente un argumento.

Esto está permitido:

$$
a\mapsto1
$$

$$
b\mapsto1
$$

Pero esto no:

$$
a\mapsto1
$$

y simultáneamente:

$$
a\mapsto0
$$

Porque entonces (f(a)) no estaría determinado.

Y justamente necesitamos esa determinación para la lógica proposicional.

Si sabemos:

$$
p=1,\quad q=0
$$

la expresión:

$$
p\land q
$$

no puede resultar a veces verdadera y a veces falsa.

La función correspondiente determina:

$$
(1,0)\mapsto0
$$

---

# 16. Funciones y asignaciones de valores de verdad

Acá aparece otra aplicación importante del concepto.

No solamente las **conectivas** pueden entenderse mediante funciones.

También podemos considerar una función que asigna valores de verdad a las letras proposicionales.

Por ejemplo:

$$
V(p)=1
$$

$$
V(q)=0
$$

$$
V(r)=1
$$

Podemos pensar (V) como una función:

$$
V:\text{letras proposicionales}\rightarrow\{0,1\}
$$

Por ejemplo:

```text
p ─────→ 1
q ─────→ 0
r ─────→ 1
s ─────→ 0
...
```

Esta función nos da una **valuación** o asignación de valores de verdad.

---

# 17. De las letras a las fórmulas complejas

Supongamos:

$$
V(p)=1
$$

$$
V(q)=0
$$

Queremos calcular:

$$
V(p\land\neg q)
$$

Primero:

$$
V(q)=0
$$

La función de negación determina:

$$
V(\neg q)=1
$$

Luego tenemos:

$$
V(p)=1
$$

y:

$$
V(\neg q)=1
$$

La función de conjunción determina:

$$
V(p\land\neg q)=1
$$

Es decir:

$$
V(p\land\neg q) = f_{\land}\left(V(p), f_{\neg}(V(q))\right)
$$

No hace falta memorizar ahora esa expresión. Lo importante es entender **qué está diciendo**:

> El valor de una fórmula compleja se calcula aplicando las funciones correspondientes a sus conectivas sobre los valores de sus subfórmulas.

---

# 18. Esto vuelve a conectar con los árboles constructivos

Tomemos:

$$
\neg(p\rightarrow(q\land r))
$$

Su árbol era:

```text
        ¬
        |
        →
       / \
      p   ∧
         / \
        q   r
```

Supongamos:

$$
V(p)=1,\qquad V(q)=1,\qquad V(r)=0
$$

Ahora recorremos el árbol **desde abajo hacia arriba**.

Primero:

$$
q\land r
$$

$$
1\land0=0
$$

Entonces:

```text
        ¬
        |
        →
       / \
      1   0
         / \
        1   0
```

Después:

$$
1\rightarrow0=0
$$

Finalmente:

$$
\neg0=1
$$

Así:

$$
\boxed{V(\neg(p\rightarrow(q\land r)))=1}
$$

Esta es una idea muy importante: **la construcción sintáctica de la fórmula y su evaluación semántica avanzan por la misma estructura recursiva**.

---

# 19. Una distinción que conviene tener muy clara

Tenemos ahora dos tipos diferentes de funciones involucradas.

### 1. Valuación

Asigna valores a las **letras proposicionales**:

$$
V(p)=1
$$

$$
V(q)=0
$$

etc.

Esquemáticamente:

$$
\boxed{\text{letras proposicionales}}
\longrightarrow
\boxed{\{0,1\}}
$$

### 2. Funciones de verdad

Determinan cómo actúan las **conectivas** sobre esos valores.

Por ejemplo:

$$
f_{\neg}(1)=0
$$

o:

$$
f_{\land}(1,0)=0
$$

Esquemáticamente:

$$
\boxed{\{0,1\}^n}
\longrightarrow
\boxed{\{0,1\}}
$$

No conviene confundir ambas cosas.

---

# 20. La gran idea matemática de §2.4

Hasta §2.3 podíamos pensar una tabla de verdad simplemente como una tabla que nos decía cuándo una expresión era verdadera o falsa.

Después de §2.4 podemos verla de una manera mucho más precisa:

> **Una tabla de verdad define una función.**

Por ejemplo:

| $p$ | $q$ |  ? |
| --: | --: | -: |
|   1 |   1 |  0 |
|   1 |   0 |  1 |
|   0 |   1 |  1 |
|   0 |   0 |  0 |

Aunque no sepamos qué conectiva representa, esa tabla ya define perfectamente una función:

$$
f:\{0,1\}^2\rightarrow\{0,1\}
$$

porque para cada posible entrada:

$$
(1,1),(1,0),(0,1),(0,0)
$$

especificamos exactamente una salida.

---

# 21. Algo importante que se desprende de esto

Si una conectiva binaria recibe dos valores de verdad, solamente existen **cuatro entradas posibles**:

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

Y para **cada una** podemos elegir como resultado:

$$
0 \text{ o } 1
$$

Por lo tanto, una función de verdad binaria queda completamente determinada por cuatro elecciones binarias.

El número total posible es:

$$
2^4=16
$$

Así que existen:

$$
\boxed{16}
$$

funciones de verdad binarias posibles.

$\land,\lor,\rightarrow,\leftrightarrow$ son solamente **cuatro de esas dieciséis posibilidades**.

Esta observación será muy importante para entender posteriormente qué conectivas podemos definir utilizando otras conectivas.

---

# 22. El patrón general

Para una conectiva de $n$ argumentos tenemos:

$$
2^n
$$

combinaciones posibles de valores de entrada.

Y para cada combinación podemos elegir una salida:

$$
0\quad\text{o}\quad1
$$

Por lo tanto, el número de funciones de verdad de $n$ argumentos es:

$$
\boxed{2^{2^n}}
$$

Por ejemplo:

### Un argumento

Hay:

$$
2^1=2
$$

entradas posibles.

Por tanto:

$$
2^2=4
$$

funciones unarias posibles.

### Dos argumentos

Hay:

$$
2^2=4
$$

entradas.

Entonces:

$$
2^4=16
$$

funciones binarias.

### Tres argumentos

Hay:

$$
2^3=8
$$

entradas.

Entonces:

$$
2^8=256
$$

funciones ternarias posibles.

---

# 23. Lo que deberías llevarte de §2.4

Si tuvieras que recordar la sección en **cinco conceptos**, serían estos:

1. **Una función asigna a cada argumento exactamente un valor.**

2. En:

$$
f:A\rightarrow B
$$

$A$ es el dominio y $B$ el codominio.

3. Una función de dos argumentos puede entenderse como una función sobre pares:

$$
f:A^2\rightarrow B
$$

4. Las conectivas veritativo-funcionales son literalmente **funciones sobre valores de verdad**:

$$
\neg:\{0,1\}\rightarrow\{0,1\}
$$

y:

$$
\land,\lor,\rightarrow,\leftrightarrow:
\{0,1\}^2\rightarrow\{0,1\}
$$

5. Por eso una **tabla de verdad es una representación de una función de verdad**.

---

## El puente conceptual 2.1 → 2.4

Todo el recorrido que hiciste hasta ahora se puede condensar así:

$$
\boxed{
\text{Fórmulas}
\rightarrow
\text{estructura}
\rightarrow
\text{subfórmulas}
\rightarrow
\text{valores de verdad}
\rightarrow
\text{tablas de verdad}
\rightarrow
\text{funciones}
}
$$

La idea central que Gamut está construyendo es que la semántica de LP puede definirse **matemáticamente y de manera recursiva**.

Una valuación fija inicialmente:

$$
p,q,r,\ldots\mapsto0\text{ o }1
$$

y después las funciones correspondientes a:

$$
\neg,\land,\lor,\rightarrow,\leftrightarrow
$$

permiten **propagar esos valores hacia arriba por el árbol constructivo**, hasta obtener un único valor de verdad para la fórmula completa.

Ese es el punto conceptual fundamental de §2.4 y el que te conviene tener muy claro antes de seguir con la sección siguiente.




# Gamut — Capítulo 2, §2.5: La semántica de la lógica proposicional

La idea central de esta sección es formalizar rigurosamente algo que hasta ahora veníamos haciendo de manera más intuitiva:

> **dar valores de verdad a las fórmulas de la lógica proposicional.**

En §2.4 Gamut introdujo el concepto matemático de **función**. Ahora lo usa para definir qué es una **valuación**.

---

## 1. ¿Qué es una valuación?

Una **valuación** es una función que asigna a cada fórmula de lógica proposicional uno de los dos valores de verdad:

- $1$ = verdadero
- $0$ = falso

Podemos representarlo así:

$$
V : \text{Fórmulas} \to \{0,1\}
$$

Por ejemplo:

$$
V(p)=1
$$

$$
V(q)=0
$$

$$
V(r)=1
$$

Pero hay algo fundamental:

> **No cualquier asignación arbitraria de $0$ y $1$ a las fórmulas constituye una valuación.**

La valuación tiene que respetar las tablas de verdad de las conectivas.

Por ejemplo, no podríamos tener simultáneamente:

$$
V(p)=1
$$

y:

$$
V(\neg p)=1
$$

porque la tabla de la negación exige que, si $p$ vale $1$, entonces $\neg p$ valga $0$.

---

## 2. Las reglas que debe respetar una valuación

Para cualquier fórmula $\varphi$ y $\psi$:

### Negación

$$
V(\neg \varphi)=1
\iff
V(\varphi)=0
$$

Es decir:

> $\neg \varphi$ es verdadera exactamente cuando $\varphi$ es falsa.

---

### Conjunción

$$
V(\varphi \land \psi)=1
\iff
V(\varphi)=1
\text{ y }
V(\psi)=1
$$

La conjunción es verdadera únicamente cuando ambas partes son verdaderas.

---

### Disyunción

$$
V(\varphi \lor \psi)=1
\iff
V(\varphi)=1
\text{ o }
V(\psi)=1
$$

Recordemos que $\lor$ es la **disyunción inclusiva**.

---

### Implicación

$$
V(\varphi \rightarrow \psi)=0
\iff
V(\varphi)=1
\text{ y }
V(\psi)=0
$$

La implicación es falsa únicamente en el caso:

$$
1 \rightarrow 0
$$

---

### Equivalencia

$$
V(\varphi \leftrightarrow \psi)=1
\iff
V(\varphi)=V(\psi)
$$

Es decir, ambos miembros tienen que poseer el mismo valor de verdad.

---

## 3. No elegimos libremente el valor de las fórmulas complejas

Supongamos:

$$
V(p)=1
$$

$$
V(q)=0
$$

Una vez fijados esos valores, ya no podemos decidir arbitrariamente cuánto vale:

$$
p \land q
$$

La semántica obliga a que:

$$
V(p \land q)=0
$$

Del mismo modo:

$$
V(\neg q)=1
$$

Por eso podemos pensar que la libertad inicial está en asignar valores a las **letras proposicionales**.

Una vez fijados esos valores, los valores de todas las fórmulas complejas quedan determinados por las conectivas.

---

## 4. Ejemplo completo

Supongamos:

$$
V(p)=1
$$

$$
V(q)=0
$$

$$
V(r)=1
$$

Queremos calcular:

$$
(p \land \neg q)\rightarrow r
$$

Primero:

$$
V(q)=0
$$

por lo tanto:

$$
V(\neg q)=1
$$

Después:

$$
V(p \land \neg q)=1
$$

Finalmente:

$$
V((p \land \neg q)\rightarrow r)=1
$$

porque:

$$
1 \rightarrow 1 = 1
$$

Así:

$$
V((p \land \neg q)\rightarrow r)=1
$$

La evaluación sigue la estructura de construcción de la fórmula: se calculan primero las subfórmulas más simples y luego se avanza hacia la fórmula completa.

---

## 5. Tablas de verdad de fórmulas complejas

Consideremos:

$$
(p \land q)\rightarrow p
$$

Como aparecen dos letras proposicionales, $p$ y $q$, existen:

$$
2^2=4
$$

asignaciones posibles.

| $p$ | $q$ | $p \land q$ | $(p \land q)\rightarrow p$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 |
| 0 | 0 | 0 | 1 |

Cada fila corresponde a una valuación posible de las letras proposicionales.

Las columnas intermedias corresponden a las subfórmulas.

Por lo tanto, una tabla de verdad sirve para examinar el valor de una fórmula bajo todas las valuaciones relevantes.

---

## 6. Número de valuaciones

Si una fórmula contiene $n$ letras proposicionales distintas, existen:

$$
2^n
$$

asignaciones posibles de valores de verdad.

Por ejemplo:

| Letras distintas | Valuaciones |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 5 | 32 |

Esto ocurre porque cada letra puede recibir independientemente uno de los dos valores:

$$
0 \quad \text{o} \quad 1
$$

---

## 7. Letras proposicionales irrelevantes

Supongamos que queremos evaluar:

$$
p \lor q
$$

Una valuación podría también asignar valores a:

$$
r,s,t,\ldots
$$

Pero esos valores son irrelevantes para determinar:

$$
V(p \lor q)
$$

Sólo necesitamos:

$$
V(p)
$$

y:

$$
V(q)
$$

Por eso las tablas de verdad incluyen únicamente las letras proposicionales que aparecen en la fórmula estudiada.

---

## 8. Equivalencia lógica

Hasta ahora conocíamos la **equivalencia material**:

$$
\varphi \leftrightarrow \psi
$$

que es una fórmula de LP.

Ahora aparece la **equivalencia lógica**.

Dos fórmulas $\varphi$ y $\psi$ son lógicamente equivalentes cuando tienen el mismo valor de verdad bajo toda valuación.

Podemos expresarlo como:

$$
\varphi \equiv \psi
$$

si y sólo si, para toda valuación $V$:

$$
V(\varphi)=V(\psi)
$$

Por ejemplo:

$$
p \equiv \neg\neg p
$$

porque ambas fórmulas tienen siempre el mismo valor de verdad.

---

## 9. Equivalencia material vs. equivalencia lógica

Es importante no confundirlas.

### Equivalencia material

$$
\varphi \leftrightarrow \psi
$$

es una **fórmula de LP**.

Puede valer $1$ o $0$ dependiendo de la valuación.

Por ejemplo:

$$
p \leftrightarrow q
$$

será verdadera cuando $p$ y $q$ tengan el mismo valor y falsa cuando difieran.

---

### Equivalencia lógica

$$
\varphi \equiv \psi
$$

es una afirmación del **metalenguaje**.

Significa que:

> $\varphi$ y $\psi$ tienen siempre el mismo valor de verdad, bajo cualquier valuación.

Ejemplo:

$$
p \land q \equiv q \land p
$$

Estas dos fórmulas son sintácticamente diferentes, pero semánticamente equivalentes.

---

## 10. Relación entre ambas

Dos fórmulas $\varphi$ y $\psi$ son lógicamente equivalentes si y sólo si:

$$
\varphi \leftrightarrow \psi
$$

es verdadera bajo toda valuación.

Es decir:

$$
\varphi \equiv \psi
$$

si y sólo si:

$$
\varphi \leftrightarrow \psi
$$

es una tautología.

Por ejemplo:

$$
p \land q \equiv q \land p
$$

porque:

$$
(p \land q)\leftrightarrow(q \land p)
$$

es siempre verdadera.

---

## 11. Ley de doble negación

Tenemos:

$$
\neg\neg p \equiv p
$$

Tabla:

| $p$ | $\neg p$ | $\neg\neg p$ |
|---:|---:|---:|
| 1 | 0 | 1 |
| 0 | 1 | 0 |

La primera y la última columna coinciden.

---

## 12. Conmutatividad

La conjunción es conmutativa:

$$
p \land q \equiv q \land p
$$

La disyunción también:

$$
p \lor q \equiv q \lor p
$$

Esto significa que cambiar el orden de los componentes no modifica el valor de verdad.

---

## 13. Asociatividad

También tenemos:

$$
(p \land q)\land r
\equiv
p \land (q \land r)
$$

y:

$$
(p \lor q)\lor r
\equiv
p \lor (q \lor r)
$$

Por eso, desde el punto de vista semántico, podemos abreviar:

$$
p \land q \land r
$$

o:

$$
p \lor q \lor r
$$

aunque sintácticamente las fórmulas con distinta asociación siguen siendo diferentes.

---

## 14. Tautologías

Una **tautología** es una fórmula que vale $1$ bajo toda valuación posible.

Ejemplo:

$$
p \lor \neg p
$$

Tabla:

| $p$ | $\neg p$ | $p \lor \neg p$ |
|---:|---:|---:|
| 1 | 0 | 1 |
| 0 | 1 | 1 |

Como la columna final contiene únicamente $1$, la fórmula es una tautología.

Se puede expresar:

$$
\models \varphi
$$

para indicar que $\varphi$ es una tautología.

---

## 15. ¿Qué significa una tautología?

Una tautología es verdadera exclusivamente por su **forma lógica**.

Por ejemplo:

> Llueve o no llueve.

Tiene la forma:

$$
p \lor \neg p
$$

No necesitamos saber si efectivamente está lloviendo.

La fórmula resulta verdadera bajo cualquier valuación posible.

---

## 16. Contradicciones

Una **contradicción** es una fórmula que vale $0$ bajo toda valuación.

Ejemplo:

$$
p \land \neg p
$$

Tabla:

| $p$ | $\neg p$ | $p \land \neg p$ |
|---:|---:|---:|
| 1 | 0 | 0 |
| 0 | 1 | 0 |

No existe ninguna valuación bajo la cual sea verdadera.

---

## 17. Contingencias

Una fórmula es **contingente** cuando resulta verdadera bajo algunas valuaciones y falsa bajo otras.

Ejemplo:

$$
p \land q
$$

| $p$ | $q$ | $p \land q$ |
|---:|---:|---:|
| 1 | 1 | 1 |
| 1 | 0 | 0 |
| 0 | 1 | 0 |
| 0 | 0 | 0 |

Por tanto:

- todos $1$ → tautología
- todos $0$ → contradicción
- mezcla de $1$ y $0$ → contingencia

---

## 18. Tautología y equivalencia lógica

La equivalencia lógica puede caracterizarse mediante tautologías.

Tenemos:

$$
\varphi \equiv \psi
$$

si y sólo si:

$$
\models (\varphi \leftrightarrow \psi)
$$

Esto es importante porque transforma una relación entre dos fórmulas en una propiedad de una única fórmula.

---

## 19. Algunas equivalencias importantes

### Doble negación

$$
\neg\neg p \equiv p
$$

### Conmutatividad

$$
p \land q \equiv q \land p
$$

$$
p \lor q \equiv q \lor p
$$

### Asociatividad

$$
(p \land q)\land r
\equiv
p \land(q \land r)
$$

$$
(p \lor q)\lor r
\equiv
p \lor(q \lor r)
$$

### Leyes de De Morgan

$$
\neg(p \land q)
\equiv
\neg p \lor \neg q
$$

$$
\neg(p \lor q)
\equiv
\neg p \land \neg q
$$

### Implicación material

$$
p \rightarrow q
\equiv
\neg p \lor q
$$

Estas equivalencias permiten transformar fórmulas sin modificar sus condiciones de verdad.

---

## 20. Tres niveles que no conviene confundir

### Nivel 1: fórmula

$$
p \leftrightarrow q
$$

Es una expresión del lenguaje proposicional.

---

### Nivel 2: valor bajo una valuación

$$
V(p \leftrightarrow q)=1
$$

Esto dice qué valor posee la fórmula bajo una valuación concreta.

---

### Nivel 3: propiedad lógica general

$$
p \equiv q
$$

afirma que ambas fórmulas coinciden bajo **todas las valuaciones**.

Del mismo modo:

$$
\models \varphi
$$

afirma que $\varphi$ vale $1$ bajo **todas las valuaciones**.

El paso de:

$$
\text{una valuación}
$$

a:

$$
\text{todas las valuaciones}
$$

es central en esta sección.

---

## 21. ¿Para qué sirven las tablas de verdad?

En §2.5 las tablas de verdad permiten principalmente tres cosas.

### 1. Calcular el valor de una fórmula bajo una valuación

Por ejemplo, si:

$$
V(p)=1
$$

y:

$$
V(q)=0
$$

podemos calcular:

$$
V(p \rightarrow q)=0
$$

---

### 2. Clasificar una fórmula

Mirando la columna final:

- sólo $1$ → tautología
- sólo $0$ → contradicción
- mezcla de $1$ y $0$ → contingencia

---

### 3. Comprobar equivalencia lógica

Si las columnas finales de dos fórmulas coinciden en todas las filas:

$$
\varphi \equiv \psi
$$

Si difieren aunque sea en una fila, no son lógicamente equivalentes.

---

## 22. Relación con §2.4

En §2.4 aprendimos el concepto general de función:

$$
f:A\to B
$$

En §2.5 aplicamos ese concepto a la semántica:

$$
V:\text{Fórmulas}\to\{0,1\}
$$

Por eso una **valuación es una función**.

Pero no una función arbitraria: tiene que respetar las reglas semánticas de las conectivas.

El recorrido conceptual es:

$$
\text{§2.3 Fórmulas}
\rightarrow
\text{§2.4 Funciones}
\rightarrow
\text{§2.5 Valuaciones}
$$

---

## 23. Relación con §2.6

En §2.5 el objeto central es la valuación:

$$
V
$$

que asigna valores de verdad a las fórmulas.

En §2.6 el foco pasa a las propias conectivas, que se interpretan como **funciones de verdad**.

Por ejemplo:

$$
\land:\{0,1\}^2\to\{0,1\}
$$

Por tanto:

- **§2.5:** estudia la semántica de las fórmulas mediante valuaciones.
- **§2.6:** estudia las conectivas mismas como funciones de verdad.

---

# 24. Qué deberías recordar de §2.5

Los conceptos centrales son:

| Concepto | Idea |
|---|---|
| **Valuación** | función que asigna $0$ o $1$ a las fórmulas respetando las conectivas |
| **Tabla de verdad** | muestra el valor de una fórmula bajo todas las valuaciones relevantes |
| **Equivalencia lógica** | dos fórmulas coinciden bajo toda valuación |
| **Tautología** | vale $1$ bajo toda valuación |
| **Contradicción** | vale $0$ bajo toda valuación |
| **Contingencia** | vale $1$ bajo algunas valuaciones y $0$ bajo otras |

La idea fundamental de §2.5 es:

> **La semántica de LP queda definida mediante valuaciones: funciones que asignan valores de verdad a las fórmulas respetando las tablas de las conectivas. Al considerar todas las valuaciones podemos definir propiedades generales como tautología, contradicción y equivalencia lógica.**

Una distinción especialmente importante para los ejercicios es:

$$
p \leftrightarrow q
$$

es una **equivalencia material** y pertenece al lenguaje de LP.

En cambio:

$$
p \equiv q
$$

expresa **equivalencia lógica** y pertenece al metalenguaje: afirma que las dos fórmulas tienen el mismo valor de verdad bajo toda valuación.