## Guía integral de lógica

### 1. El lenguaje mínimo para no perderse

#### Fórmulas, metavariables y conjuntos

En lógica proposicional, $p$, $q$ y $r$ son letras del lenguaje formal. Una fórmula como $(p\to q)\land p$ se construye con esas letras, conectivas y paréntesis. En cambio, $A$, $B$ y $C$ suelen usarse como **metavariables**: representan fórmulas cualesquiera. Cuando escribimos «de $A\land B$ se obtiene $A$», estamos describiendo un patrón que admite infinitas instancias. Una instancia es pasar de $(p\to q)\land r$ a $p\to q$.

$\Gamma$ y $\Delta$ representan **conjuntos de fórmulas**. No son una fórmula gigante. Por ejemplo, $\Gamma=\lbrace p,p\to q\rbrace $. Escribir $\Gamma,A$ abrevia $\Gamma\cup\lbrace A\rbrace $; escribir $\Gamma,\Delta$ abrevia la unión de los dos conjuntos. Las comas separan premisas en el metalenguaje; $\land$ es una conectiva dentro de una fórmula. Semánticamente todas las premisas deben cumplirse juntas, pero no por eso una coma y una conjunción son el mismo símbolo.

| Expresión | Cómo leerla |
| --- | --- |
| $A\in\Gamma$ | La fórmula $A$ es una de las premisas de $\Gamma$ |
| $\Gamma\subseteq\Delta$ | Toda premisa de $\Gamma$ está también en $\Delta$ |
| $\Gamma\cup\lbrace A\rbrace $ | Las premisas de $\Gamma$, agregando $A$ |
| $\varnothing$ | Conjunto vacío: ninguna premisa |
| $\Gamma\vdash A$ | Hay una derivación de $A$ con supuestos no descargados contenidos en $\Gamma$ |
| $\Gamma\models A$ | No hay una interpretación que haga verdaderas todas las premisas y falsa $A$ |
| $\Gamma\nvdash A$ | No existe tal derivación |
| $\Gamma\not\models A$ | Existe al menos un contramodelo |

**Negar una relación no equivale a negar su conclusión.** $\Gamma\nvdash A$ no dice $\Gamma\vdash\neg A$. Desde ninguna premisa no se deriva $p$, pero tampoco se deriva $\neg p$. El sistema puede no decidir una fórmula a partir de esas premisas sin ser por ello incompleto como cálculo lógico.

#### Conectivas: el recordatorio que vas a usar en todas las pruebas

Una valuación asigna 1 o 0 a las letras y extiende esa asignación a las fórmulas siguiendo estas condiciones:

| $A$ | $B$ | $\neg A$ | $A\land B$ | $A\lor B$ | $A\to B$ | $A\leftrightarrow B$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

La disyunción es inclusiva: admite que los dos miembros sean verdaderos. El condicional sólo es falso cuando su antecedente es verdadero y su consecuente falso. No afirma una relación causal ni que su antecedente sea verdadero. Si $v(p)=0$ y $v(q)=0$, entonces $v(p\to q)=1$; eso no autoriza a concluir $q$.

**Ejemplo guiado.** Si $v(p)=1$ y $v(q)=0$, calculá $v(\neg(p\land q)\to p)$. Primero $v(p\land q)=0$. Luego $v(\neg(p\land q))=1$. Finalmente el condicional tiene antecedente 1 y consecuente 1, por lo que vale 1. El orden depende de los paréntesis y de la conectiva principal, no del orden en que vemos los signos.

#### Sintaxis recursiva y semántica recursiva

Una definición recursiva tiene un caso inicial y reglas que construyen casos nuevos a partir de casos ya disponibles. En LP, las letras son fórmulas; si $A$ y $B$ son fórmulas, también lo son $\neg A$, $(A\land B)$, $(A\lor B)$ y $(A\to B)$. Una cláusula final establece que sólo las expresiones obtenidas así son fórmulas. Esto descarta cadenas como $p\land\to q$.

La evaluación también es recursiva: conocemos los valores de las letras y calculamos los compuestos a partir de los valores de sus componentes. La **composicionalidad** significa que el valor del compuesto depende de los valores de sus partes y del modo en que se combinan. Por ejemplo, una vez dados los valores de $A$ y $B$, la tabla de $\land$ fija el de $A\land B$.

No confundas «definición recursiva», «infinitas fórmulas» y «problema indecidible». Hay infinitas fórmulas proposicionales, pero cada una es finita y su validez puede decidirse mediante una tabla finita. Lo decisivo no es la cantidad total de fórmulas, sino si existe un procedimiento que termine para **cada entrada**.

#### Dos ejemplos de lectura que evitan errores de alcance

**Ejemplo 1: cambiar paréntesis cambia la fórmula.** Con $p=0,q=0,r=0$, $p\to(q\land r)$ vale 1: el antecedente del condicional es falso. En cambio, $(p\to q)\land r$ vale $1\land0=0$. No son intercambiables. Antes de calcular, identificá si la conectiva principal es $\to$ o $\land$.

**Ejemplo 2: «no todos» frente a «ninguno».** «No todos los alumnos aprobaron» se formaliza como $\neg\forall x(Ax\to Px)$, equivalente a $\exists x(Ax\land\neg Px)$. No dice $\forall x(Ax\to\neg Px)$: esta última afirma que ningún alumno aprobó. Dos alumnos, uno aprobado y otro desaprobado, hacen verdadera la primera y falsa la segunda.

### 2. Verdad, satisfacibilidad y validez: tres preguntas distintas

#### Una situación, alguna situación, todas las situaciones

**Verdad en una interpretación:** fijamos una valuación $v$ y preguntamos si $v(A)=1$. La fórmula $p$ es verdadera en una valuación que asigna 1 a $p$. Otra valuación puede asignarle 0. Por eso una fórmula verdadera en un caso no es necesariamente una verdad lógica.

**Satisfacibilidad:** preguntamos si existe al menos una interpretación en la que la fórmula sea verdadera. $p\land q$ es satisfacible: sirve $v(p)=v(q)=1$. No es una tautología, porque falla si $v(p)=0$.

**Validez de una fórmula:** preguntamos si es verdadera bajo toda interpretación admisible. En LP se llama tautología. $p\lor\neg p$ es verdadera tanto si $p$ vale 1 como si vale 0. Se escribe $\models p\lor\neg p$.

| Tipo de fórmula | ¿Tiene un modelo? | ¿Tiene un caso en que sea falsa? | Ejemplo LP |
| --- | --- | --- | --- |
| Tautología | Sí | No | $p\lor\neg p$ |
| Contingencia | Sí | Sí | $p$ |
| Contradicción | No | Sí: todos | $p\land\neg p$ |

**Inválida no significa insatisfacible.** Una fórmula inválida puede ser contingente. «No verdadera en todos» significa «falsa en alguno», no «falsa en todos». Esta diferencia entre los cuantificadores «todo» y «alguno» aparece continuamente en el parcial.

#### Satisfacibilidad de conjuntos

Un modelo de $\Gamma$ debe hacer verdaderas **simultáneamente** todas sus fórmulas. Que cada fórmula tenga algún modelo por separado no alcanza. $p$ tiene modelos y $\neg p$ también; el conjunto $\lbrace p,\neg p\rbrace $ no tiene ninguno en común.

Pensá los modelos como situaciones compatibles con toda la información recibida. Agregar información reduce o conserva las situaciones posibles. No puede crear un modelo nuevo que antes incumplía una premisa. Esta idea explicará la monotonía de la consecuencia y la diferencia entre aumentar consecuencias y disminuir modelos.

#### Validez de argumentos

Un argumento es válido cuando preserva la verdad: no permite premisas todas verdaderas y conclusión falsa. No exige premisas verdaderas de hecho; exige que **si** se cumplen, se cumpla la conclusión. Un argumento con premisas falsas puede tener una forma perfectamente válida.

Ejemplo: $p,p\to q\models q$. Si las dos premisas fueran verdaderas y $q$ falsa, $p\to q$ tendría antecedente verdadero y consecuente falso; por tanto sería falsa, contra lo supuesto. Esa combinación está excluida por las condiciones del condicional.

La noción intuitiva de validez habla de imposibilidad de perder verdad. La definición semántica precisa qué interpretaciones se consideran y cómo se evalúan las expresiones. La caracterización sintáctica fija reglas de derivación. Que ambas coincidan es un resultado que se demuestra; no una confusión de sus definiciones.

#### Ejemplos: satisfacible, contingente y contradictorio

| Fórmula | Clasificación | Verificación |
| --- | --- | --- |
| $p\to q$ | Contingente | Verdadera con $p=q=1$; falsa con $p=1,q=0$ |
| $(p\to q)\land p\land\neg q$ | Contradicción | $p\land\neg q$ exige $p=1,q=0$, que hace falso el condicional |
| $(p\land q)\to p$ | Tautología | Si el antecedente es verdadero, $p$ lo es; si es falso, el condicional es verdadero |

**Caso de conjunto:** $\{p\lor q,\neg p\}$ es satisfacible con $p=0,q=1$. No todas sus fórmulas son tautologías: «tener un modelo común» exige un caso favorable, no todos los casos. Si agregás $\neg q$, ya no queda modelo común.

### 3. Las dos relaciones fundamentales: consecuencia y derivabilidad

#### Consecuencia semántica en LP

$$
\Gamma\models A\quad\Longleftrightarrow\quad
\text{para toda valuación }v,\;\bigl(v(B)=1\text{ para todo }B\in\Gamma\bigr)\Rightarrow v(A)=1.
$$

Para abreviar, $v\models\Gamma$ significa que todas las fórmulas de $\Gamma$ valen 1 bajo $v$. La definición equivale a negar la existencia de un contraejemplo:

$$
\Gamma\not\models A\quad\Longleftrightarrow\quad
\text{existe }v\text{ tal que }v\models\Gamma\text{ y }v(A)=0.
$$

La palabra **misma** es esencial: una sola valuación debe hacer verdaderas todas las premisas y falsa la conclusión. No se pueden elegir valores distintos de $p$ para cada premisa.

#### Derivabilidad sintáctica

$$
\Gamma\vdash A\quad\Longleftrightarrow\quad
\text{existe una derivación finita de }A\text{ cuyos supuestos abiertos pertenecen a }\Gamma.
$$

Cada línea es una premisa, un supuesto temporal admitido por el sistema o una fórmula obtenida mediante una regla a partir de líneas/subderivaciones disponibles. Una derivación puede abrir y cerrar supuestos. Al concluir, los supuestos que siguen abiertos son aquellos de los que depende el resultado. Por eso no basta decir que una prueba es «una secuencia de fórmulas»: las reglas, las dependencias y las descargas son parte de su definición.

La existencia es matemática: $\Gamma\vdash A$ no significa «yo ya encontré una prueba». Puede existir una aunque todavía no sepas construirla. Y $\Gamma\nvdash A$ no significa «lo intenté diez minutos sin éxito».

#### El caso sin premisas

$\vdash A$ abrevia $\varnothing\vdash A$: $A$ es un teorema del cálculo. $\models A$ abrevia $\varnothing\models A$: $A$ es una verdad lógica. ¿Por qué? Toda interpretación satisface el conjunto vacío, pues no hay una premisa que pueda incumplir. Exigir que toda interpretación que satisface ninguna premisa haga verdadera $A$ es exigir que **todas** hagan verdadera $A$.

Una prueba sin premisas puede contener supuestos temporales si después los descarga. Para demostrar $\vdash p\to p$, suponemos $p$, reiteramos $p$ y cerramos la suposición mediante introducción del condicional. Lo que no debe quedar son premisas abiertas.

#### Elegir el procedimiento correcto

| Te piden… | Qué tenés que producir | Qué no alcanza |
| --- | --- | --- |
| Probar $\Gamma\vdash A$ | Una derivación con reglas y descargas | Una valuación favorable |
| Probar $\Gamma\models A$ por definición | Un razonamiento sobre una interpretación arbitraria de las premisas | Probar sólo un modelo particular |
| Probar $\Gamma\not\models A$ | Una interpretación con todas las premisas verdaderas y conclusión falsa | Que una premisa resulte falsa |
| Probar $\Gamma\nvdash A$ usando corrección | Un contramodelo y la contrapositiva de corrección | «No pude derivarlo» |
| Probar satisfacibilidad | Un modelo simultáneo de todas las fórmulas | Un modelo distinto para cada fórmula |
| Probar insatisfacibilidad | Mostrar que no puede existir un modelo simultáneo | Probar sólo que falla un modelo |

#### Ejemplo: consecuencia sin decidir todas las fórmulas

Sea $\Gamma=\{p\lor q\}$. Tenemos $\Gamma\models p\lor q$ por reflexividad, pero $\Gamma\not\models p$ por $p=0,q=1$ y $\Gamma\not\models\neg p$ por $p=1,q=0$. En un cálculo correcto, tampoco se deriva $p$ ni $\neg p$ desde $\Gamma$.

Esto no prueba que el cálculo sea incompleto: completitud sólo exige derivar las consecuencias semánticas, y ninguna de esas dos fórmulas lo es. **«Las premisas no deciden $p$» y «el cálculo es incompleto» son afirmaciones diferentes.**

### 4. Primer orden desde cero: individuos, estructuras y asignaciones

#### Por qué hace falta algo más que letras proposicionales

«Todos los estudiantes leen; Ana es estudiante; por tanto, Ana lee» es válido por una estructura que LP no muestra si reemplazamos las tres oraciones por $p,q,r$. LPO permite representar esa estructura:

$$
\forall x(E x\to L x),\;E a\models L a.
$$

La constante $a$ nombra un objeto; $E$ y $L$ son predicados unarios; $x$ es una variable individual. $\forall$ significa «para todo objeto del dominio» y $\exists$, «para algún objeto del dominio». Las conectivas proposicionales conservan sus condiciones de verdad.

Todo patrón proposicional válido sigue siendo válido al sustituir uniformemente sus letras por fórmulas de LPO. Por ejemplo, $A,A\to B\models B$ admite $A=\forall xPx$. Pero LPO reconoce además validez que depende de cuantificadores. «LPO conserva LP» no significa que ambos lenguajes expresen exactamente lo mismo.

#### Sintaxis que hay que reconocer

Un **término** designa un objeto: una constante, una variable o, si el lenguaje los incluye, una expresión formada mediante símbolos de función. Una **fórmula atómica** aplica un predicado a la cantidad apropiada de términos, por ejemplo $Pa$ o $Rxy$. Las fórmulas complejas se forman con conectivas y cuantificadores.

Una ocurrencia de variable está **ligada** si está bajo el alcance de su cuantificador correspondiente; en caso contrario está libre. En $Px\land\exists yRxy$, las ocurrencias de $x$ están libres y la de $y$ está ligada. En $\forall x(Px\to\exists yRxy)$ no hay variables libres: es una oración. En $Px\land\forall xQx$, el primer $x$ está libre y el segundo ligado: se clasifican ocurrencias, no sólo nombres de variables.

El alcance importa: $\forall x(Px\to Qx)$ dice que todos los $P$ son $Q$. $\forall xPx\to\forall xQx$ sólo exige que, si todos son $P$, todos sean $Q$. Si no todos son $P$, este segundo condicional puede ser verdadero aunque haya un $P$ que no sea $Q$.

#### Qué contiene una estructura

Una estructura $M=\langle D,I\rangle$ para el lenguaje contiene un dominio no vacío $D$ y una interpretación $I$ de sus símbolos no lógicos. El dominio no tiene que ser el mundo real: puede ser $\lbrace 1,2\rbrace $.

| Símbolo | Qué le asigna $I$ | Ejemplo |
| --- | --- | --- |
| Constante $a$ | Un objeto de $D$ | $I(a)=1$ |
| Predicado unario $P$ | Un subconjunto de $D$ | $I(P)=\lbrace 1\rbrace $ |
| Predicado binario $R$ | Un subconjunto de $D\times D$ | $I(R)=\lbrace (1,2),(2,1)\rbrace $ |
| Predicado de aridad $n$ | Un subconjunto de $D^n$ | Tuplas de objetos que satisfacen el predicado |
| Función de aridad $n$, si existe en el lenguaje | Una función total de $D^n$ en $D$ | Un sucesor en $\mathbb N$ |

El predicado unario se interpreta por su **extensión**, los objetos que lo cumplen. Un predicado binario se interpreta por pares **ordenados**: que $(1,2)$ pertenezca a $I(R)$ no garantiza que pertenezca $(2,1)$. Si hay identidad, $=$ se interpreta como identidad de los objetos. Dos constantes diferentes pueden nombrar el mismo objeto; no hay que suponer $I(a)\neq I(b)$ sin una condición que lo exija.

El dominio debe ser no vacío, pero la extensión de un predicado sí puede ser vacía. $D=\lbrace 1\rbrace $ e $I(P)=\varnothing$ es una estructura perfectamente admisible. Allí $\forall x(Px\to Qx)$ es verdadera, pero $\exists xPx$ es falsa. De «todos los unicornios son blancos» no se deduce «hay unicornios».

#### Por qué aparecen las asignaciones

La interpretación fija qué denotan las constantes. Para las variables usamos una asignación $g:\mathrm{Var}\to D$. Si $g(x)=1$ y $I(P)=\lbrace 1\rbrace $, entonces $Px$ es verdadera respecto de $M,g$. Con otra asignación que envíe $x$ a 2, puede ser falsa en la **misma estructura**.

$g[x/d]$ es la asignación que da a $x$ el objeto $d$ y coincide con $g$ en las otras variables. No sustituye un símbolo en una fórmula. No es necesario que $d$ tenga nombre en el lenguaje. La notación $[a/x]A$, en cambio, significa sustituir las ocurrencias libres de $x$ por el símbolo constante $a$ en la expresión $A$.

| Operación | Dónde actúa | Qué cambia |
| --- | --- | --- |
| $[a/x]Px=Pa$ | Sintaxis | Una expresión: cambia una variable libre por una constante |
| $g[x/d]$ | Semántica | La asignación de un objeto a la variable $x$ |
| $I(a)=d$ | Interpretación | La denotación fija de la constante en esa estructura |

#### Las cláusulas de los cuantificadores, explicadas paso a paso

$$
M,g\models\forall xA\quad\Longleftrightarrow\quad
\text{para todo }d\in D,\;M,g[x/d]\models A.
$$

Para evaluar el universal, mantenemos fija la estructura, dejamos fijos los valores de las demás variables y probamos el cuerpo con cada posible valor de $x$. Todos deben satisfacerlo. Para refutarlo basta encontrar un objeto que no lo haga.

$$
M,g\models\exists xA\quad\Longleftrightarrow\quad
\text{existe }d\in D\text{ tal que }M,g[x/d]\models A.
$$

Para evaluar el existencial alcanza un testigo. Para refutarlo hay que mostrar que ningún objeto del dominio sirve. $g$ no es una función «de objetos a fórmulas»: asigna objetos a variables. Las cláusulas cuantificadas consideran sus variantes $g[x/d]$.

En una oración, sin variables libres, la verdad no depende de cuál sea la asignación inicial. Por eso escribimos simplemente $M\models A$. En una fórmula abierta, hay que mantener explícita la asignación o especificar qué convención se usa. En esta guía, para consecuencia entre fórmulas abiertas se exige preservación bajo la **misma** pareja $M,g$; los ejemplos de teorías y compacidad se formulan con oraciones para no mezclar convenciones.

#### Un modelo completamente calculado

Tomemos $D=\lbrace 1,2\rbrace $, $I(P)=\lbrace 1\rbrace $, $I(R)=\lbrace (1,2),(2,1)\rbrace $ e $I(a)=1$.

| Fórmula | Valor | Justificación |
| --- | --- | --- |
| $Pa$ | Verdadera | $I(a)=1\in I(P)$ |
| $\exists xPx$ | Verdadera | El objeto 1 es un testigo |
| $\forall xPx$ | Falsa | El objeto 2 no pertenece a $I(P)$ |
| $\forall x\exists yRxy$ | Verdadera | Para $x=1$ sirve $y=2$; para $x=2$ sirve $y=1$ |
| $\exists y\forall xRxy$ | Falsa | $y=1$ falla con $x=1$; $y=2$ falla con $x=2$ |

La cuarta fila permite que el testigo $y$ dependa de $x$. La quinta pide **un mismo** objeto $y$ relacionado con todos los $x$. Este cambio de dependencia explica la diferencia de alcance. Es más útil que memorizar que «los cuantificadores no conmutan» sin comprender por qué.

#### Sustitución y objetos sin nombre

La interpretación sustitucional de los cuantificadores prueba las instancias con constantes. Para que reproduzca la interpretación objetual en la estructura considerada, cada objeto del dominio debe tener algún nombre: la interpretación de las constantes tiene que cubrir todo $D$. No exige que cada objeto tenga un único nombre.

Ejemplo del problema: $D=\lbrace 1,2\rbrace $, la única constante es $a$, $I(a)=1$ e $I(P)=\lbrace 1\rbrace $. Todas las instancias disponibles $Pa$ son verdaderas; sin embargo, $\forall xPx$ es falsa por el objeto 2, que no tiene nombre. La semántica por asignaciones evita este problema: considera directamente los objetos del dominio.

Que un dominio sea finito no garantiza que el lenguaje ya contenga suficientes nombres. Y un dominio numerable infinito puede tenerlos si se dispone de constantes suficientes. «Tener infinitos decimales» tampoco prueba que un conjunto no sea numerable: los racionales son numerables aunque muchos tengan desarrollos decimales infinitos. No hace falta demostrar Cantor para entender el motivo de introducir asignaciones.

#### Ejemplo: evaluar una relación sin invertir sus argumentos

Sea $D=\{1,2\}$, $I(a)=1$, $I(b)=2$ e $I(R)=\{(1,2)\}$. Entonces $Rab$ es verdadera y $Rba$ falsa: las relaciones binarias reciben pares ordenados. $\exists xRax$ es verdadera por $x=2$; $\exists xRxa$ es falsa porque no hay ningún par cuyo segundo componente sea 1.

Para la fórmula abierta $Rxy$, si $g(x)=1,g(y)=2$, resulta verdadera. Bajo $g[x/2]$, se evalúa $(2,2)$ y resulta falsa. La interpretación de $R$ permanece $\{(1,2)\}$: variar la asignación no cambia los pares que pertenecen a la relación.

### 5. Validez en LPO y construcción de contramodelos

Para oraciones, $\Gamma\models A$ significa que toda estructura que es modelo de $\Gamma$ también hace verdadera $A$. Para fórmulas abiertas, usamos toda estructura y toda asignación común. Una fórmula es universalmente válida si resulta verdadera en todas las estructuras y asignaciones apropiadas. Un ejemplo es $\forall x(Px\lor\neg Px)$: cada objeto pertenece o no pertenece a la extensión de $P$.

**Un contramodelo de un argumento no es una estructura donde todo resulte falso.** Debe satisfacer todas las premisas y hacer falsa la conclusión. Una estructura en la que falla una premisa no sirve para refutar la consecuencia, aunque la conclusión también sea falsa.

#### Procedimiento para construir un contramodelo

1. Escribí las condiciones buscadas: premisas verdaderas, conclusión falsa.
2. Empezá por la conclusión: si es universal, buscá un objeto que la incumpla; si es existencial, asegurá que ningún objeto la cumpla.
3. Elegí un dominio pequeño, normalmente de uno o dos objetos, si las condiciones lo permiten.
4. Especificá las extensiones de los predicados y las denotaciones de las constantes pertinentes.
5. Verificá **una por una** todas las premisas y la conclusión. Mostrar el dominio sin hacer la comprobación deja incompleta la respuesta.

No es una receta que garantice encontrar un modelo finito para cualquier problema: algunas fórmulas sólo tienen modelos infinitos. Es una buena estrategia inicial para los ejemplos elementales de la guía.

#### Ejemplo 1: de algunos a todos

Queremos refutar $\exists xPx\models\forall xPx$. Elegimos $D=\lbrace 1,2\rbrace $ e $I(P)=\lbrace 1\rbrace $. La premisa es verdadera por 1; la conclusión es falsa por 2. Por tanto, $\exists xPx\not\models\forall xPx$. No hay necesidad de constantes si las fórmulas no las contienen.

#### Ejemplo 2: dos existencias no aseguran el mismo testigo

Queremos refutar $\exists xPx,\exists xQx\models\exists x(Px\land Qx)$. Elegimos $D=\lbrace 1,2\rbrace $, $I(P)=\lbrace 1\rbrace $ e $I(Q)=\lbrace 2\rbrace $. Las dos premisas son verdaderas, cada una con su testigo. La intersección $I(P)\cap I(Q)$ es vacía, así que nadie cumple ambas propiedades. La conclusión es falsa.

#### Ejemplo 3: demostrar validez sin revisar todos los modelos uno por uno

Probemos $\forall x(Px\to Qx),\exists xPx\models\exists xQx$. Sea $M$ una estructura arbitraria que satisface ambas premisas. Por el existencial, hay algún $d\in D$ que pertenece a $I(P)$. Por el universal, ese mismo $d$ satisface $Px\to Qx$. Como satisface $Px$, satisface $Qx$. Por tanto es testigo de $\exists xQx$. No elegimos una estructura especial: el razonamiento vale para cualquier modelo de las premisas.

**Control de aprendizaje:** explicá por qué el ejemplo 3 permite reutilizar un mismo testigo y el ejemplo 2 no permite identificar los dos testigos. Si respondés «porque ambos usan una $x$», revisá: la misma letra ligada en existenciales diferentes no fija el mismo objeto.

#### Ejemplo 4: intercambio de cuantificadores

La inferencia $\forall x\exists yRxy\models\exists y\forall xRxy$ es inválida. En $D=\{1,2\}$ y $I(R)=\{(1,2),(2,1)\}$, para cada $x$ existe un $y$ relacionado: 1 usa 2 y 2 usa 1. Pero ningún $y$ sirve para ambos $x$. Con $y=1$ falla $R11$; con $y=2$ falla $R22$. La conclusión es falsa.

La dirección inversa sí es válida: si existe un $y$ que sirve para todo $x$, ese mismo objeto sirve como testigo para cada $x$. La demostración usa un modelo arbitrario, no sólo el dominio de dos objetos.

#### Ejemplo 5: universal verdadero sin objetos del predicado

$\forall x(Px\to Qx)\models\exists xPx$ es inválido. Tomá $D=\{1\}$ e $I(P)=I(Q)=\varnothing$. Para el único objeto, el antecedente $Px$ es falso y el condicional verdadero; por eso la premisa universal es verdadera. La conclusión existencial es falsa. **Un dominio no vacío no obliga a que cada predicado tenga una extensión no vacía.**

### 6. Deducción natural: reglas, decisiones y pruebas completas

La deducción natural permite pasar de premisas a conclusión mediante pasos controlados. Antes de escribir, mirá la **conectiva principal de la conclusión** y las **premisas disponibles**. Si buscás un condicional, probablemente necesites suponer el antecedente; si buscás una conjunción, necesitás sus dos miembros; si disponés de una disyunción, probablemente necesites razonar por casos.

#### Las reglas proposicionales que necesitás recordar

En esta tabla se usa una presentación con falsum $\bot$, explosión y doble negación. El número de reglas básicas depende de qué se tome como primitivo y de cómo se agrupen sus variantes. Una base finita de reglas puede generar infinitas inferencias válidas; una lista incompleta de reglas no necesariamente alcanza.

| Regla | Qué permite | Restricción o advertencia |
| --- | --- | --- |
| $I\land$ | De $A$ y $B$, obtener $A\land B$ | Tenés que disponer de ambas |
| $E\land$ | De $A\land B$, obtener $A$ o bien $B$ | No se aplica a una disyunción |
| $I\lor$ | De $A$, obtener $A\lor B$ o $B\lor A$ | No afirma que el miembro agregado sea verdadero |
| $E\lor$ | De $A\lor B$, una subprueba de $C$ desde $A$ y otra de $C$ desde $B$, obtener $C$ | Misma conclusión en ambos casos; se descargan los supuestos de caso |
| $E\to$ | De $A\to B$ y $A$, obtener $B$ | Tener $B$ no permite recuperar $A$ |
| $I\to$ | Si suponiendo $A$ derivás $B$, obtener $A\to B$ | Descargá el supuesto $A$ |
| $E\neg$ | De $A$ y $\neg A$, obtener $\bot$ | Se necesitan las dos fórmulas |
| $I\neg$ | Si suponiendo $A$ derivás $\bot$, obtener $\neg A$ | Descargá el supuesto $A$ |
| Explosión, $E\bot$ | De $\bot$, obtener cualquier $B$ | Es una regla de la presentación clásica usada aquí |
| Doble negación, $E\neg\neg$ | De $\neg\neg A$, obtener $A$ | Paso característicamente clásico |

Gamut presenta $E\lor$ y $E\exists$ mediante condicionales obtenidos previamente al descargar los supuestos; otras presentaciones usan directamente las subpruebas. Para que el vínculo quede visible, los ejemplos siguientes incluyen esos condicionales. No se están agregando reglas arbitrarias: se explicita el paso de descarga.

No se permite sacar de una subprueba cerrada una línea interna como si siguiera disponible. Lo que queda al cerrarla es el resultado autorizado por la regla de descarga. Si bajo $p$ obtenés $q$, al cerrar queda $p\to q$; no queda automáticamente $q$ sin condición.

#### Ejemplo A: condicional, conjunción y descarga

Queremos demostrar $p\to q\vdash p\to(p\land q)$. La conclusión principal es un condicional: suponemos $p$. Esa suposición permite usar la premisa $p\to q$ y obtener $q$. Con ambos formamos la conjunción.

| Línea | Fórmula | Justificación y dependencia |
| --- | --- | --- |
| 1 | $p\to q$ | Premisa |
| 2 | $p$ | Supuesto temporal |
| 3 | $q$ | $E\to$, 1 y 2; dentro del supuesto |
| 4 | $p\land q$ | $I\land$, 2 y 3; dentro del supuesto |
| 5 | $p\to(p\land q)$ | $I\to$, 2–4; descarga 2 |

La línea 5 depende sólo de la premisa 1. No afirmamos que $p$ sea verdadera; probamos qué se obtiene **si** lo fuera.

#### Ejemplo B: modus tollens como regla derivada

Queremos $p\to q,\neg q\vdash\neg p$. Como la conclusión es una negación, suponemos aquello que vamos a negar y buscamos contradicción.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $p\to q$ | Premisa |
| 2 | $\neg q$ | Premisa |
| 3 | $p$ | Supuesto temporal |
| 4 | $q$ | $E\to$, 1 y 3 |
| 5 | $\bot$ | $E\neg$, 2 y 4 |
| 6 | $\neg p$ | $I\neg$, 3–5; descarga 3 |

**Regla derivada** significa que ese patrón puede obtenerse mediante las reglas básicas. Si en una consigna te piden demostrar el patrón, nombrarlo «modus tollens» no reemplaza el desarrollo.

#### Ejemplo C: silogismo disyuntivo y análisis por casos

Queremos $p\lor q,\neg p\vdash q$. No podemos eliminar el miembro $p$ de una disyunción sin justificarlo. Consideramos los dos casos.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $p\lor q$ | Premisa |
| 2 | $\neg p$ | Premisa |
| 3 | $p$ | Supuesto del primer caso |
| 4 | $\bot$ | $E\neg$, 2 y 3 |
| 5 | $q$ | Explosión, 4 |
| 6 | $p\to q$ | $I\to$, 3–5; descarga 3 |
| 7 | $q$ | Supuesto del segundo caso |
| 8 | $q$ | Reiteración de 7 |
| 9 | $q\to q$ | $I\to$, 7–8; descarga 7 |
| 10 | $q$ | $E\lor$, 1, 6 y 9, presentación de Gamut |

En una presentación por subpruebas, la última línea cita directamente 1 y las dos subpruebas. La idea es la misma: cualquiera de los dos disyuntos conduce a $q$.

#### Cuatro reglas nuevas para cuantificadores

| Regla | Patrón | Condición esencial |
| --- | --- | --- |
| $E\forall$ | De $\forall xA$, obtener $[a/x]A$ | Sustitución admisible; con constantes se evitan capturas de variables |
| $I\exists$ | De $[a/x]A$, obtener $\exists xA$ | La fórmula de partida debe ser una instancia del cuerpo |
| $I\forall$ | De $[a/x]A$, obtener $\forall xA$ | $a$ es un parámetro arbitrario: no aparece en supuestos abiertos de los que depende la línea ni en el cuerpo $A$ antes de sustituir |
| $E\exists$ | De $\exists xA$ y una subprueba de $B$ desde $[a/x]A$, obtener $B$ | $a$ es nuevo respecto de las premisas pertinentes, $A$ y $B$; se descarga el supuesto de testigo |

La diferencia entre las dos reglas delicadas es pedagógicamente decisiva. Para $I\forall$, no podés usar una característica particular del objeto: tiene que ser arbitrario. Para $E\exists$, podés trabajar temporalmente con un testigo, pero no podés dejar su nombre particular en la conclusión.

**Error 1:** $Pa\vdash\forall xPx$ no es una aplicación admisible de $I\forall$. $a$ aparece en la premisa abierta $Pa$. Un solo individuo puede cumplir $P$ y otros no.

**Error 2:** $\exists xPx\vdash Pa$ para una constante ya fijada tampoco es una regla válida. Del hecho de que alguien haya ganado no se sigue que Ana haya ganado. Para usar un testigo se abre una subprueba con un parámetro nuevo y se obtiene una conclusión que no dependa de su identidad particular.

#### Ejemplo D: generalizar sin abusar del parámetro

Queremos $\forall x(Px\to Qx),\forall xPx\vdash\forall xQx$. Elegimos una constante nueva $a$ que no aparece en las premisas.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $\forall x(Px\to Qx)$ | Premisa |
| 2 | $\forall xPx$ | Premisa |
| 3 | $Pa\to Qa$ | $E\forall$, 1 |
| 4 | $Pa$ | $E\forall$, 2 |
| 5 | $Qa$ | $E\to$, 3 y 4 |
| 6 | $\forall xQx$ | $I\forall$, 5; $a$ no aparece en 1 ni 2 y no aparece en $Qx$ |

La línea 4 no es una premisa nueva acerca de Ana: se obtuvo de un universal y sirve con cualquier objeto. Por eso la generalización final es legítima.

#### Ejemplo E: eliminar un existencial y cerrar el testigo

Queremos $\forall x(Px\to Qx),\exists xPx\vdash\exists xQx$. Elegimos un parámetro nuevo $a$ y abrimos el supuesto de que sea un testigo de $P$.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $\forall x(Px\to Qx)$ | Premisa |
| 2 | $\exists xPx$ | Premisa |
| 3 | $Pa$ | Supuesto de testigo, $a$ nuevo |
| 4 | $Pa\to Qa$ | $E\forall$, 1 |
| 5 | $Qa$ | $E\to$, 3 y 4 |
| 6 | $\exists xQx$ | $I\exists$, 5 |
| 7 | $Pa\to\exists xQx$ | $I\to$, 3–6; descarga 3 |
| 8 | $\exists xQx$ | $E\exists$, 2 y 7; $a$ no aparece en premisas, cuerpo original $Px$ ni conclusión |

No se exporta $Qa$ fuera del supuesto. Se exporta $\exists xQx$, que ya no identifica al testigo mediante $a$. Esta misma inferencia fue demostrada semánticamente en §5: ahora tenés las dos maneras de justificarla.

#### Formas y estructuras: válidos e inválidos emparentados

Las letras $A,B$ representan fórmulas completas; $P,Q$ son predicados en los patrones cuantificados. Abstraemos el contenido particular, pero conservamos conectivas, cuantificadores, alcance y repetición de expresiones.

$$
\begin{aligned}
\begin{array}{c|c}
\text{Válido: modus ponens}&\text{Inválido: afirmar el consecuente}\\
A\to B&A\to B\\
A&B\\
\hline
B&A
\end{array}
\end{aligned}
$$

El segundo patrón falla con $A=0$, $B=1$. Ambas premisas valen 1 y la conclusión vale 0. Cambiar el orden de las letras no es un detalle cosmético: cambia la estructura.

| Válido | Parecido, pero inválido | Contramodelo para el segundo |
| --- | --- | --- |
| $A\land B\models A$ | $A\lor B\models A$ | $A=0,B=1$ |
| $A\to B,\neg B\models\neg A$ | $A\to B,\neg A\models\neg B$ | $A=0,B=1$ |
| $\forall xPx\models\exists xPx$ | $\exists xPx\models\forall xPx$ | $D=\lbrace 1,2\rbrace ,I(P)=\lbrace 1\rbrace $ |
| $\exists y\forall xRxy\models\forall x\exists yRxy$ | La inferencia inversa | $D=\lbrace 1,2\rbrace ,I(R)=\lbrace (1,2),(2,1)\rbrace $ |
| $\forall x(Px\land Qx)\models\forall xPx\land\forall xQx$ | $\forall x(Px\lor Qx)\models\forall xPx\lor\forall xQx$ | $D=\lbrace 1,2\rbrace ,I(P)=\lbrace 1\rbrace ,I(Q)=\lbrace 2\rbrace $ |

#### Ejemplo F: dos condicionales, una conjunción y una descarga

**Objetivo:** $p\to q,p\to r\vdash p\to(q\land r)$.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $p\to q$ | Premisa |
| 2 | $p\to r$ | Premisa |
| 3 | $p$ | Supuesto temporal |
| 4 | $q$ | Eliminación de $\to$, 1 y 3 |
| 5 | $r$ | Eliminación de $\to$, 2 y 3 |
| 6 | $q\land r$ | Introducción de $\land$, 4 y 5 |
| 7 | $p\to(q\land r)$ | Introducción de $\to$, 3–6; descarga 3 |

La línea 7 depende de 1 y 2, no de 3. No podés concluir $q\land r$ desde las dos premisas solamente: la línea 6 todavía depende del supuesto $p$.

#### Ejemplo G: una negación obtenida sin agregar una premisa definitiva

**Objetivo:** $p\to q,p\to\neg q\vdash\neg p$.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $p\to q$ | Premisa |
| 2 | $p\to\neg q$ | Premisa |
| 3 | $p$ | Supuesto temporal |
| 4 | $q$ | Eliminación de $\to$, 1 y 3 |
| 5 | $\neg q$ | Eliminación de $\to$, 2 y 3 |
| 6 | $\bot$ | Eliminación de $\neg$, 4 y 5 |
| 7 | $\neg p$ | Introducción de $\neg$, 3–6; descarga 3 |

Las premisas son compatibles: $p=0$ las hace verdaderas. La contradicción aparece al agregar provisionalmente $p$; por eso se demuestra su negación. No se concluye que las premisas originales sean inconsistentes.

### 7. Propiedades tarskianas, estructurales y operador de clausura

**Tarskiana** es una relación de consecuencia que satisface **reflexividad, monotonía y transitividad (o corte)**. Estas tres propiedades describen qué ocurre al usar premisas, ampliarlas y encadenar consecuencias; no son reglas de una conectiva particular. En términos del operador $Cn$, la misma estructura se expresa mediante **extensividad, monotonía e idempotencia**.

| Relación de consecuencia | Operador de clausura | Cómo reconocerla en una consigna |
| --- | --- | --- |
| Reflexividad: si $A\in\Gamma$, entonces $\Gamma\vdash A$ | Extensividad: $\Gamma\subseteq Cn(\Gamma)$ | Usar una premisa como conclusión |
| Monotonía: si $\Gamma\subseteq\Delta$, entonces toda consecuencia de $\Gamma$ lo es de $\Delta$ | $Cn(\Gamma)\subseteq Cn(\Delta)$ | Agregar premisas sin perder consecuencias |
| Transitividad: si $\Gamma$ implica cada fórmula de $\Delta$ y $\Delta\vdash A$, entonces $\Gamma\vdash A$ | Idempotencia: $Cn(Cn(\Gamma))=Cn(\Gamma)$ | Encadenar resultados sin introducir premisas nuevas |

**Respuesta breve:** «La consecuencia es tarskiana si es reflexiva, monótona y transitiva. Las premisas son consecuencias de sí mismas; agregar premisas conserva lo que se seguía; y las consecuencias de consecuencias ya se seguían de las premisas iniciales. Por eso su operador $Cn$ es extensivo, monótono e idempotente».

**No confundir:** permutación, asociación y contracción son otras propiedades estructurales tratadas en el curso. **Compacidad** agrega una condición de finitud; no es sinónimo de transitividad ni de idempotencia. **Tarskiana** tampoco significa por sí sola «clásica»: diferentes lógicas pueden compartir estas tres propiedades sin tener los mismos teoremas.

Estas propiedades describen cómo se comporta la consecuencia frente a sus premisas. **No son reglas sobre una conectiva particular.** Reflexividad no depende de que $A$ sea una conjunción o un condicional; monotonía no exige que la premisa agregada tenga cierta forma.

<div class="concept-map" role="img" aria-label="Propiedades tarskianas y su formulación como operador de clausura">
<div class="map-title">CONSECUENCIA TARSKIANA Y OPERADOR DE CLAUSURA</div>
<div class="map-row"><div class="map-box"><strong>Reflexividad</strong><small>Usar lo supuesto</small></div><div class="map-box"><strong>Monotonía</strong><small>Ampliar premisas</small></div><div class="map-box"><strong>Transitividad / corte</strong><small>Encadenar consecuencias</small></div></div>
<div class="map-row map-connectors"><div>↓</div><div>↓</div><div>↓</div></div>
<div class="map-row"><div class="map-box"><strong>Extensividad</strong><div>$\Gamma\subseteq Cn(\Gamma)$</div></div><div class="map-box"><strong>Monotonía de $Cn$</strong><div>$\Gamma\subseteq\Delta$</div><small>implica $Cn(\Gamma)\subseteq Cn(\Delta)$</small></div><div class="map-box"><strong>Idempotencia</strong><div>$Cn(Cn(\Gamma))$</div><div>$=Cn(\Gamma)$</div></div></div>
<div class="map-note">Las tres condiciones de la relación, tomadas juntas, corresponden a un operador de clausura. Corte da una inclusión de idempotencia; extensividad da la otra.</div>
</div>

#### Reflexividad: lo supuesto es consecuencia

Si $A\in\Gamma$, entonces $\Gamma\models A$ y $\Gamma\vdash A$. El caso mínimo es $A\models A$ y $A\vdash A$.

**Justificación semántica:** cualquier interpretación que hace verdaderas todas las fórmulas de $\Gamma$ hace verdadera $A$, porque $A$ es una de ellas. **Justificación sintáctica:** $A$ puede usarse directamente como premisa. No hace falta producir información nueva para tener consecuencia válida.

Que un argumento circular pueda ser poco convincente en una discusión no lo vuelve semánticamente inválido. La validez no exige novedad informativa ni persuasión: excluye contramodelos.

#### Monotonía: agregar premisas no destruye consecuencias

$$
\Gamma\models A\text{ y }\Gamma\subseteq\Delta\quad\Rightarrow\quad\Delta\models A.
$$

**Demostración semántica.** Tomá una interpretación arbitraria que satisfaga $\Delta$. Como $\Gamma\subseteq\Delta$, satisface también $\Gamma$. Por la primera hipótesis, hace verdadera $A$. Por tanto toda interpretación de $\Delta$ hace verdadera $A$.

**Demostración sintáctica.** Si una derivación de $A$ usa premisas de $\Gamma$, la misma derivación está permitida desde $\Delta$. No es obligatorio usar cada premisa disponible. Si al ampliar el contexto aparecen conflictos con nombres de parámetros de una derivación de LPO, se renombran los parámetros frescos para preservar sus restricciones.

Ejemplo: de $p,p\to q$ se deriva $q$. Agregar $r$, $\neg r$ o incluso $\neg q$ no invalida esa derivación. Puede volver inconsistente al conjunto ampliado, pero eso no borra una consecuencia clásica previa. **Monotonía de consecuencia no significa preservación de consistencia.**

El mecanismo semántico parece ir en sentido inverso: al agregar premisas quedan menos modelos, de modo que puede haber más conclusiones verdaderas en todos ellos. Menos modelos compatibles, más consecuencias posibles.

#### Corte o transitividad: usar resultados intermedios

Una forma general es:

$$
\bigl(\Gamma\models B\text{ para todo }B\in\Delta\bigr)
\text{ y }\Delta\models A\quad\Rightarrow\quad\Gamma\models A.
$$

**Demostración.** Sea $M$ un modelo arbitrario de $\Gamma$. La primera hipótesis garantiza que satisface cada fórmula de $\Delta$. Por tanto $M\models\Delta$. La segunda hipótesis garantiza $M\models A$. Esto vale para cualquier $M$ de $\Gamma$, así que $\Gamma\models A$.

El caso sencillo $A\models B$ y $B\models C\Rightarrow A\models C$ ilustra la idea, pero no agota la formulación para conjuntos. Otra forma útil es: si $\Gamma\models B$ y $\Gamma,B\models C$, entonces $\Gamma\models C$.

Sintácticamente, se reemplazan los usos de los resultados intermedios por sus derivaciones desde las premisas iniciales, cuidando descargas y parámetros. Como una prueba usa sólo un número finito de premisas intermedias, la composición sigue siendo finita. Esto permite usar lemas y corolarios sin abandonar las premisas originales.

#### Permutación, asociación y contracción

| Propiedad | Patrón | Qué expresa |
| --- | --- | --- |
| Permutación | $\Gamma,A,B\vdash C$ si y sólo si $\Gamma,B,A\vdash C$ | El orden de las premisas no cambia las consecuencias |
| Asociación | $(\Gamma\cup\Delta)\cup\Sigma=\Gamma\cup(\Delta\cup\Sigma)$ | La agrupación de contextos no modifica el conjunto de premisas |
| Contracción | $\Gamma,A,A\vdash B$ implica $\Gamma,A\vdash B$ | Duplicar una misma premisa no aporta un elemento nuevo |

Las versiones semánticas también valen. Si las premisas son conjuntos, varias de estas propiedades están incorporadas en la representación: $\lbrace A,A\rbrace =\lbrace A\rbrace $ y $\lbrace A,B\rbrace =\lbrace B,A\rbrace $. Si se presentan como listas, se hacen explícitas las reglas estructurales correspondientes.

**No confundas el orden de premisas con el orden de los pasos de una prueba.** Los pasos sí deben respetar referencias y alcance de los supuestos. No podés citar una fórmula que todavía no se obtuvo ni usar una línea dentro de un supuesto ya cerrado.

**Contracción no permite quitar una premisa distinta.** $p,p\to q\vdash q$, pero $p\nvdash q$. La contravaluación $p=1,q=0$ muestra por qué no podés eliminar $p\to q$. Lo que se elimina en contracción es una copia repetida.

#### Clausura deductiva: reunir todo lo que se sigue

Definimos $Cn(\Gamma)=\lbrace A:\Gamma\vdash A\rbrace $. Si preferimos la versión semántica, $Cn_{\models}(\Gamma)=\lbrace A:\Gamma\models A\rbrace $. En lógica clásica correcta y completa ambas coinciden.

| Propiedad del operador | Fórmula | Traducción |
| --- | --- | --- |
| Extensividad | $\Gamma\subseteq Cn(\Gamma)$ | Toda premisa pertenece a sus consecuencias |
| Monotonía | Si $\Gamma\subseteq\Delta$, entonces $Cn(\Gamma)\subseteq Cn(\Delta)$ | Ampliar premisas conserva consecuencias previas |
| Idempotencia | $Cn(Cn(\Gamma))=Cn(\Gamma)$ | Sacar consecuencias de todas las consecuencias no agrega algo ajeno a la clausura original |

La idempotencia se apoya en corte: si $A$ se obtiene de resultados que ya se seguían de $\Gamma$, entonces se obtiene de $\Gamma$. La otra inclusión procede de extensividad. No significa que una persona descubra todo de inmediato: describe el conjunto matemático de **todas** las consecuencias, incluidas las aún no descubiertas.

Una teoría deductivamente cerrada es un conjunto $T$ tal que $Cn(T)=T$. Un conjunto de axiomas puede ser pequeño, y su clausura contener infinitas fórmulas. No es necesario que todos los miembros de una teoría sean axiomas.

**Miniaplicación.** Sea $\Gamma=\lbrace p,p\to q\rbrace $. $p$ pertenece a $Cn(\Gamma)$ por reflexividad; $q$ por modus ponens; $q\lor r$ por introducción de disyunción. Que aparezca $q\lor r$ no implica que aparezca $r$. Con $p=1,q=1,r=0$ las premisas son verdaderas y $r$ falsa.

#### Ejemplo: agregar una consecuencia no amplía la clausura

Sea $\Gamma=\{p,p\to q\}$. Como $\Gamma\vdash q$, se cumple $Cn(\Gamma\cup\{q\})=Cn(\Gamma)$.

Una inclusión sale por monotonía, pues $\Gamma\subseteq\Gamma\cup\{q\}$. Para la otra, si una prueba desde $\Gamma,q$ usa $q$, reemplazamos esa premisa por su prueba desde $\Gamma$; por corte, su conclusión ya se derivaba de $\Gamma$. Agregar un resultado previamente demostrado puede acortar una presentación, pero no crea una consecuencia nueva.

Si en cambio agregamos una premisa independiente $r$, la clausura puede crecer: $r\in Cn(\Gamma\cup\{r\})$, pero $r\notin Cn(\Gamma)$, como muestra $p=q=1,r=0$.

### 8. Cómo hacer pruebas de resultados metalógicos

Una derivación del lenguaje objeto demuestra, por ejemplo, $A,A\to B\vdash B$. Una metaprueba demuestra una afirmación acerca de las fórmulas o de las relaciones: por ejemplo, «si $A$ y $A\to B$ son tautologías, entonces $B$ es tautología». Usa razonamiento lógico, pero trabaja además con definiciones de valuación, modelo, validez o derivación.

#### Plantilla de prueba semántica directa

1. Identificá las hipótesis y qué conclusión metateórica se pide.
2. Desplegá las definiciones: ¿«para todo modelo», «existe un modelo» o «existe una prueba»?
3. Si tenés que demostrar validez, tomá una interpretación **arbitraria**, no una elegida por conveniencia.
4. Aplicá las hipótesis a esa misma interpretación y las condiciones de verdad pertinentes.
5. Cerrá volviendo a la definición: «Como era arbitraria, vale para todas; por tanto…».

Para una refutación, el procedimiento es diferente: basta un caso que cumpla las hipótesis y no la conclusión. Primero fijá ese objetivo; así evitás producir un ejemplo que no refuta nada.

#### Prueba 1: las tautologías están cerradas bajo modus ponens

**Enunciado:** si $\models A\to B$ y $\models A$, entonces $\models B$.

Tomemos una valuación arbitraria $v$. Por la primera hipótesis, $v(A\to B)=1$. Por la segunda, $v(A)=1$. La única manera de que un condicional con antecedente verdadero sea verdadero es que su consecuente también lo sea. Por tanto $v(B)=1$. Como no impusimos ninguna condición especial a $v$, $B$ vale 1 bajo toda valuación. Luego $\models B$.

**Versión indirecta:** si $B$ no fuera tautología, habría una valuación $v$ con $v(B)=0$. Como $A$ es tautología, $v(A)=1$. Entonces $v(A\to B)=0$, contradiciendo que ese condicional sea tautología.

El punto fino es que la hipótesis sobre $A$ se aplica a la misma valuación que presuntamente refuta $B$. No estamos comparando dos mundos distintos.

#### Prueba 2: la validez de una disyunción no elige un disyunto válido

**Afirmación a evaluar:** si $\models A\lor B$, entonces $\models A$ o $\models B$.

Es falsa. Tomá $A=p$ y $B=\neg p$. $p\lor\neg p$ es tautología. $p$ no lo es, porque es falsa cuando $p=0$; $\neg p$ tampoco, porque es falsa cuando $p=1$. Que en cada valuación alguno de los dos sea verdadero no significa que exista un mismo disyunto verdadero en todas.

En cambio, **sí** vale: si $\models A$ o $\models B$, entonces $\models A\lor B$. Si $A$ es tautología, en cada valuación la disyunción tiene al menos ese miembro verdadero; análogamente para $B$. Comparar ambas direcciones evita tratar todos los «si» como «si y sólo si».

#### Prueba 3: consecuencia y condicional

**Enunciado:** $\Gamma,A\models B$ si y sólo si $\Gamma\models A\to B$.

**De izquierda a derecha.** Supongamos $\Gamma,A\models B$. Sea $M$ un modelo de $\Gamma$. Si $A$ es falsa en $M$, $A\to B$ es verdadera por la cláusula del condicional. Si $A$ es verdadera, $M$ satisface $\Gamma,A$; por hipótesis satisface $B$, y de nuevo satisface $A\to B$. En todos los modelos de $\Gamma$ el condicional es verdadero.

**De derecha a izquierda.** Supongamos $\Gamma\models A\to B$. Sea $M$ un modelo de $\Gamma,A$. Satisface el condicional por la hipótesis y $A$ porque es una premisa. Por la cláusula del condicional satisface $B$. Por tanto $\Gamma,A\models B$.

Para fórmulas abiertas se conserva una misma asignación en cada paso. En LP, reemplazá «modelo» por «valuación». En deducción natural, el análogo sintáctico se obtiene mediante introducción y eliminación del condicional.

#### Prueba 4: validez e insatisfacibilidad del contraejemplo

**Enunciado:** $\Gamma\models A$ si y sólo si $\Gamma\cup\lbrace \neg A\rbrace $ es insatisfacible.

Un modelo de $\Gamma\cup\lbrace \neg A\rbrace $ haría verdaderas todas las premisas y verdadera $\neg A$, es decir, falsa $A$. Sería exactamente un contramodelo de $\Gamma\models A$. Por tanto no hay contramodelo del argumento si y sólo si no hay modelo del conjunto ampliado. Esta equivalencia es semántica: no necesita todavía corrección ni completitud.

**Ejemplo:** para $\lbrace p,p\to q\rbrace \models q$, el conjunto que debe ser insatisfacible es $\lbrace p,p\to q,\neg q\rbrace $. No es $\lbrace p,p\to q\rbrace $, que sí tiene un modelo con $p=q=1$.

#### Prueba 5: clausura de las consecuencias de un conjunto

**Enunciado:** si $\Gamma\models A$ y $\Gamma\models A\to B$, entonces $\Gamma\models B$.

Sea $M$ un modelo arbitrario de $\Gamma$. Por ambas hipótesis, en esa misma estructura son verdaderas $A$ y $A\to B$. Entonces $B$ es verdadera. Luego $\Gamma\models B$. No hace falta que $A$ sea una verdad lógica absoluta: alcanza con que se siga de $\Gamma$.

Esta distinción es frecuente: «tautologías cerradas bajo modus ponens» es el caso $\Gamma=\varnothing$ de un principio más general sobre consecuencias de premisas.

#### Prueba 6: negación de un universal

**Enunciado:** $\neg\forall xPx$ y $\exists x\neg Px$ son lógicamente equivalentes.

En una estructura $M$, $\neg\forall xPx$ es verdadera si y sólo si no todos los objetos de $D$ pertenecen a $I(P)$. Eso equivale a que exista algún $d\in D$ que no pertenece a $I(P)$. Para ese $d$, $\neg Px$ es verdadera bajo $g[x/d]$. Por tanto $\exists x\neg Px$ es verdadera. Cada paso es reversible, y vale para cualquier estructura: queda probada la equivalencia. Análogamente, $\neg\exists xPx$ equivale a $\forall x\neg Px$.

No reemplaces «no todos» por «ninguno». En $D=\lbrace 1,2\rbrace $ con $I(P)=\lbrace 1\rbrace $ no todos son $P$, pero alguno sí lo es.

#### Prueba 7: una conjunción válida tiene ambos miembros válidos

**Enunciado:** $\models A\land B$ si y sólo si $\models A$ y $\models B$.

De izquierda a derecha: sea $M$ una interpretación arbitraria. Por la hipótesis satisface $A\land B$; por la cláusula de conjunción satisface $A$ y $B$. Como era arbitraria, ambos son válidos. De derecha a izquierda: cualquier $M$ satisface ambos miembros por las dos hipótesis; por la cláusula de conjunción satisface $A\land B$. Se demostraron las dos direcciones.

No copies este resultado reemplazando $\land$ por $\lor$: $p\lor\neg p$ es válida y ninguno de sus disyuntos es válido.

#### Prueba 8: agrupar premisas no equivale a eliminarlas

**Enunciado:** $\Gamma,A,B\models C$ si y sólo si $\Gamma,A\land B\models C$.

Una interpretación satisface todas las fórmulas de $\Gamma$ y también $A,B$ exactamente cuando satisface $\Gamma$ y $A\land B$. Los conjuntos de modelos de las dos presentaciones de premisas coinciden; por eso preservan las mismas conclusiones. No se está afirmando $\Gamma,A\models C$: quitar $B$ puede admitir modelos nuevos que hagan falsa $C$.

### 9. Corrección y completitud: el puente entre pruebas y modelos

#### Corrección: las reglas no producen consecuencias inválidas

$$
\Gamma\vdash A\quad\Rightarrow\quad\Gamma\models A.
$$

**Intuición:** si el cálculo acredita una inferencia mediante una prueba legítima, la semántica también la acredita. **Definición:** toda derivación preserva la verdad desde sus supuestos abiertos hasta su conclusión. **Ejemplo:** la prueba de $q$ desde $p,p\to q$ garantiza que no existe un contramodelo. **En el examen:** explicá que no se afirma la verdad efectiva de las premisas; se garantiza la transmisión si se cumplen.

¿Cómo fallaría? Habría un $\Gamma$ y una $A$ tales que $\Gamma\vdash A$ pero $\Gamma\not\models A$. Es decir, tendríamos una derivación y, a la vez, una interpretación con premisas verdaderas y conclusión falsa. Si agregáramos la falsa regla «de $A\lor B$ inferir $A$», el cálculo podría derivar $p$ desde $p\lor q$, aunque $p=0,q=1$ constituye un contramodelo.

La **contrapositiva** de corrección es particularmente útil:

$$
\Gamma\not\models A\quad\Rightarrow\quad\Gamma\nvdash A.
$$

Encontrar un contramodelo permite demostrar que no existe una derivación en un cálculo correcto. No necesitamos revisar una por una todas las pruebas posibles.

#### Estrategia de la prueba de corrección

Se demuestra por inducción sobre la construcción de las derivaciones. La propiedad a mantener es: **cada línea se sigue semánticamente de los supuestos que permanecen abiertos para ella**. Las premisas satisfacen la propiedad por reflexividad. Después se demuestra que cada regla preserva esa propiedad. Como toda derivación es finita y está construida con esas reglas, la conclusión final también la cumple.

Para $I\land$, si las premisas abiertas hacen verdaderas $A$ y $B$, hacen verdadera $A\land B$. Para $E\to$, si hacen verdaderas $A\to B$ y $A$, hacen verdadera $B$. Para $I\to$ hay que atender a la descarga: si una interpretación satisface los supuestos restantes y además satisface el supuesto temporal $A$, la subprueba garantiza $B$; si no satisface $A$, el condicional es verdadero igualmente. Así se obtiene $A\to B$ sin conservar $A$ como premisa.

Para $I\forall$, la restricción sobre el parámetro permite reinterpretarlo como cualquier objeto del dominio sin alterar la verdad de los supuestos abiertos. Si el resultado se sostuvo sin usar propiedades particulares de ese parámetro, se sostiene para cualquier objeto. Esa es la razón semántica de la restricción; no una exigencia de prolijidad.

#### Completitud: ninguna consecuencia válida queda fuera del cálculo

$$
\Gamma\models A\quad\Rightarrow\quad\Gamma\vdash A.
$$

**Intuición:** el cálculo tiene recursos suficientes para obtener toda consecuencia semántica. **Definición:** si no existe un contramodelo, existe una prueba finita. **Ejemplo:** si mostramos semánticamente que $\forall xPx\models\exists xPx$ con dominio no vacío, completitud asegura una derivación. **En el examen:** no digas que «toda fórmula se puede demostrar»; se demuestran las que se siguen de las premisas correspondientes.

¿Cómo fallaría? Habría $\Gamma,A$ con $\Gamma\models A$ pero $\Gamma\nvdash A$. El sistema sería insuficiente, aunque podría seguir siendo correcto. Por ejemplo, un cálculo que sólo permitiera usar premisas y reiterarlas sería correcto, pero no derivaría $q$ de $p,p\to q$; le faltaría poder deductivo.

La contrapositiva de completitud es:

$$
\Gamma\nvdash A\quad\Rightarrow\quad\Gamma\not\models A.
$$

Si realmente no hay prueba, existe un contramodelo. Pero «todavía no encontré prueba» no satisface el antecedente. No se puede usar completitud para convertir una búsqueda frustrada en una refutación.

#### Un cuadro para no invertir las flechas

| Lo que sabés | Lo que obtenés | Propiedad usada |
| --- | --- | --- |
| Existe prueba | No hay contramodelo | Corrección |
| No hay contramodelo | Existe prueba | Completitud |
| Hay contramodelo | No existe prueba | Contrapositiva de corrección |
| No existe prueba | Hay contramodelo | Contrapositiva de completitud |

Juntas establecen $\Gamma\vdash A$ si y sólo si $\Gamma\models A$. Las dos relaciones tienen la misma extensión —acreditan las mismas inferencias— pero siguen teniendo definiciones diferentes. Completitud del cálculo tampoco significa que cada teoría decida toda oración: desde $\varnothing$ no se prueba ni $p$ ni $\neg p$, y eso es compatible con la completitud lógica.

#### Infinitas inferencias a partir de reglas finitas

Las reglas básicas son esquemas: admiten fórmulas de complejidad arbitraria y pueden componerse un número finito de veces sin una cota fija para todas las derivaciones. Así se obtienen infinitas instancias y reglas derivadas. Por ejemplo, para cada $n$ hay una inferencia de $p_1$ y una cadena de condicionales $p_1\to p_2,\ldots,p_n\to p_{n+1}$ a $p_{n+1}$.

La finitud de la lista básica explica cómo se especifica el cálculo; la completitud garantiza que ese cálculo alcanza todas las consecuencias semánticas. Son afirmaciones diferentes: una lista finita cualquiera no queda automáticamente justificada como completa.

#### Ejemplos de lo que falla cuando falta una metapropiedad

**Cálculo incorrecto:** agregamos como axioma la letra proposicional $p$. Entonces $\vdash p$, pero $\not\models p$ porque existe la valuación $p=0$. Hay prueba de una fórmula no válida: falla corrección. Que el cálculo además pruebe otras fórmulas no repara ese contraejemplo.

**Cálculo correcto pero incompleto:** admitimos sólo reiterar premisas, sin otras reglas ni axiomas. Todo lo que prueba desde $\Gamma$ pertenece a $\Gamma$, así que preserva verdad y es correcto. Pero $\models p\lor\neg p$ y no hay prueba de esa fórmula desde el vacío. Falla completitud. Estas descripciones muestran qué garantiza cada propiedad, sin confundir sus direcciones.

### 10. Consistencia y satisfacibilidad: cómo se conectan

#### Primero separá las definiciones

| Noción | Definición | Plano |
| --- | --- | --- |
| $\Gamma$ inconsistente | $\Gamma\vdash\bot$ | Sintáctico: existe una prueba de contradicción |
| $\Gamma$ consistente | $\Gamma\nvdash\bot$ | Sintáctico: no existe tal prueba |
| $\Gamma$ satisfacible | Existe un modelo de todas sus fórmulas | Semántico |
| $\Gamma$ insatisfacible | No existe un modelo de todas sus fórmulas | Semántico |

En el cálculo clásico, inconsistencia equivale también a poder derivar alguna fórmula y su negación, y por explosión a poder derivar cualquier fórmula. Si se derivan $A$ y $\neg A$, se obtiene $\bot$. Si se obtiene $\bot$, por explosión se obtiene cualquier $B$. Si se obtiene cualquier fórmula, en particular se obtiene $\bot$.

**Consistencia no significa ausencia de contradicciones escritas a simple vista.** $\lbrace p,p\to q,\neg q\rbrace $ no contiene literalmente un par $q,\neg q$, pero permite derivar $q$ y contradicción. Es inconsistente. Hay que considerar lo derivable, no sólo la lista original.

#### De modelo a consistencia: usá corrección

Supongamos que $\Gamma$ tiene un modelo $M$. Queremos demostrar que $\Gamma$ es consistente. Supongamos, para obtener una contradicción, que fuera inconsistente: $\Gamma\vdash\bot$. Por corrección, $\Gamma\models\bot$. Entonces todo modelo de $\Gamma$, incluido $M$, debería satisfacer $\bot$. Eso es imposible, porque $\bot$ es falsa en toda interpretación. Por tanto $\Gamma\nvdash\bot$.

**Resumen de la dirección:** satisfacible $\Rightarrow$ consistente, por corrección. Su contrapositiva es: inconsistente $\Rightarrow$ insatisfacible.

Ejemplo: $\Gamma=\lbrace p\lor q,\neg p\rbrace $. La valuación $p=0,q=1$ satisface ambas fórmulas. Por corrección, $\Gamma$ es consistente. No hace falta inspeccionar todas las derivaciones posibles para asegurar que no derivan contradicción.

#### De consistencia a modelo: usá completitud

Supongamos que $\Gamma$ es consistente. Si no tuviera modelos, toda estructura que satisficiera $\Gamma$ satisfaría $\bot$: no habría ninguna que cumpliera las premisas y refutara la conclusión. Por tanto $\Gamma\models\bot$. Por completitud, $\Gamma\vdash\bot$, contradiciendo la consistencia. Luego $\Gamma$ tiene modelo.

La consecuencia semántica desde un conjunto sin modelos es **vacua**: no existe un caso con todas las premisas verdaderas, y por eso no existe un caso con todas verdaderas y conclusión falsa. No significa que hayamos encontrado una interpretación en que $\bot$ sea verdadera.

**Resumen de la dirección:** consistente $\Rightarrow$ satisfacible, por completitud. Su contrapositiva es: insatisfacible $\Rightarrow$ inconsistente.

Estas pruebas usan corrección y completitud como teoremas ya disponibles. No pretenden demostrar completitud desde sí misma. Cuando el teorema de existencia de modelos se usa para **probar** completitud, hay que demostrarlo por una construcción independiente; esa es la dificultad de Henkin que se comenta en §13.

#### El cuadro de cuatro direcciones

| Punto de partida | Conclusión | Justificación |
| --- | --- | --- |
| Tiene modelo | Es consistente | Corrección |
| Es inconsistente | No tiene modelo | Corrección |
| Es consistente | Tiene modelo | Completitud |
| No tiene modelo | Es inconsistente | Completitud |

Por ambas metapropiedades, consistencia y satisfacibilidad coinciden en la lógica clásica estudiada. Sin embargo, no son sinónimos por definición. Si te piden qué teorema permite pasar de una a otra, nombrá la dirección correcta.

#### Derivabilidad y agregar la negación de la conclusión

En deducción natural clásica:

$$
\Gamma\vdash A\quad\Longleftrightarrow\quad
\Gamma\cup\lbrace \neg A\rbrace \vdash\bot.
$$

**Hacia la derecha:** si desde $\Gamma$ se deriva $A$, al agregar $\neg A$ la derivación de $A$ sigue disponible por monotonía. Con $A$ y $\neg A$ obtenemos $\bot$.

**Hacia la izquierda:** si desde $\Gamma$ y el supuesto adicional $\neg A$ se deriva $\bot$, descargamos ese supuesto mediante $I\neg$ y obtenemos $\neg\neg A$. Por eliminación clásica de doble negación obtenemos $A$ desde $\Gamma$. Ese último paso explica por qué explicitamos que trabajamos clásicamente.

Combinada con §8, la relación queda organizada así:

| Argumento | Conjunto obtenido al agregar $\neg A$ |
| --- | --- |
| $\Gamma\models A$ | $\Gamma\cup\lbrace \neg A\rbrace $ es insatisfacible |
| $\Gamma\not\models A$ | $\Gamma\cup\lbrace \neg A\rbrace $ tiene modelo |
| $\Gamma\vdash A$ | $\Gamma\cup\lbrace \neg A\rbrace $ es inconsistente |
| $\Gamma\nvdash A$ | $\Gamma\cup\lbrace \neg A\rbrace $ es consistente |

**Error que hay que evitar:** si $A$ es válida, no es $A$ la que carece de modelos. Lo insatisfacible es $\lbrace \neg A\rbrace $. Una verdad lógica tiene todos los modelos apropiados; su negación no tiene ninguno. Con premisas, el conjunto relevante es siempre $\Gamma\cup\lbrace \neg A\rbrace $.

#### Dos contrastes que conviene practicar

De que $\Gamma$ sea consistente no se sigue que $\Gamma\vdash A$ para cualquier $A$. $\varnothing$ es consistente y no demuestra $p$. Tampoco se sigue que agregar cualquier fórmula preserve consistencia: $\lbrace p\rbrace $ es consistente, pero $\lbrace p,\neg p\rbrace $ no.

En cambio, **todo subconjunto de un conjunto consistente es consistente**. Si un subconjunto permitiera derivar $\bot$, por monotonía el conjunto mayor también permitiría hacerlo. Semánticamente, todo subconjunto de un conjunto satisfacible comparte al menos el modelo del conjunto mayor.

#### Ejemplo: dos conjuntos consistentes pueden tener unión inconsistente

$\Gamma=\{p\}$ tiene un modelo con $p=1$ y $\Delta=\{\neg p\}$ tiene un modelo con $p=0$. Ambos son consistentes por corrección. Su unión $\{p,\neg p\}$ no tiene un modelo común y permite derivar contradicción. Para garantizar consistencia de la unión hace falta compatibilidad conjunta, no dos modelos separados.

#### Ejemplo: decidir qué conjunto debe ser insatisfacible

Para probar $\{p\lor q,\neg p\}\models q$, agregá la negación de la conclusión: $\{p\lor q,\neg p,\neg q\}$. Las últimas dos fórmulas obligan a $p=q=0$, que hace falsa la primera. El conjunto ampliado es insatisfacible y la consecuencia queda probada. El conjunto original sí tiene modelo: $p=0,q=1$.

### 11. Compacidad: una consecuencia usa sólo una parte finita

#### El enunciado completo

$$
\Gamma\models A\quad\Rightarrow\quad
\text{existe }\Gamma_0\subseteq\Gamma\text{ finito tal que }\Gamma_0\models A.
$$

No alcanza con decir «existe un subconjunto finito»: el vacío es finito y está incluido en cualquier conjunto. Lo decisivo es que ese subconjunto **siga teniendo a $A$ como consecuencia**. Esa última cláusula faltaba en la anotación rápida.

La compacidad no dice que $\Gamma$ sea finito. Puede ser infinito. Tampoco dice que un mismo subconjunto finito alcance para obtener **todas** las consecuencias de $\Gamma$. El subconjunto $\Gamma_0$ puede depender de la conclusión $A$.

#### Demostración en cuatro pasos, sin saltos

Supongamos $\Gamma\models A$.

1. **Completitud:** de la consecuencia semántica obtenemos $\Gamma\vdash A$.
2. **Finitud de la derivación:** existe una prueba finita de $A$. Sólo puede emplear un número finito de premisas de $\Gamma$.
3. **Seleccionar esas premisas:** llamemos $\Gamma_0$ al conjunto de premisas efectivamente usadas. Entonces $\Gamma_0\subseteq\Gamma$, $\Gamma_0$ es finito y $\Gamma_0\vdash A$.
4. **Corrección:** de la derivación restringida obtenemos $\Gamma_0\models A$.

La cadena que conviene reconstruir de memoria es:

$$
\Gamma\models A
\;\xRightarrow{\text{completitud}}\;
\Gamma\vdash A
\;\xRightarrow{\text{prueba finita}}\;
\Gamma_0\vdash A
\;\xRightarrow{\text{corrección}}\;
\Gamma_0\models A.
$$

**Dónde suele fallar una respuesta:** decir sólo «las pruebas son finitas» deja sin justificar el paso desde la semántica a una prueba y el regreso a la semántica. Nombrar las dos metapropiedades resuelve esos pasos.

Para $\Gamma$ arbitrario estamos usando la forma **fuerte** de completitud, que admite conjuntos de premisas posiblemente infinitos. El argumento de compacidad requiere esta versión para conjuntos arbitrarios; la completitud restringida a listas finitas no alcanza para ese paso.

<div class="concept-map" role="img" aria-label="Los cuatro pasos de la prueba de compacidad">
<div class="map-title">COMPACIDAD: DE MUCHAS PREMISAS A UN SOPORTE FINITO</div>
<div class="map-row map-chain"><div class="map-box"><strong>1. Consecuencia</strong><div>$\Gamma\models A$</div><small>Hipótesis</small></div><div class="map-arrow">→</div><div class="map-box"><strong>2. Prueba</strong><div>$\Gamma\vdash A$</div><small>Completitud fuerte</small></div></div>
<div class="map-down">↓ La prueba usa sólo finitas premisas</div>
<div class="map-row map-chain"><div class="map-box"><strong>4. Consecuencia</strong><div>$\Gamma_0\models A$</div><small>Corrección</small></div><div class="map-arrow">←</div><div class="map-box"><strong>3. Selección</strong><div>$\Gamma_0\vdash A$</div><small>$\Gamma_0\subseteq\Gamma$ finito</small></div></div>
<div class="map-note">Lo finito es el conjunto de premisas usadas. El dominio del modelo puede ser infinito.</div>
</div>

#### Ejemplo concreto de la selección de premisas

Sea $\Gamma=\lbrace p,p\to q\rbrace \cup\lbrace r_1,r_2,r_3,\ldots\rbrace $. De $\Gamma$ se sigue $q$, pero para probarlo bastan $p$ y $p\to q$. Elegimos $\Gamma_0=\lbrace p,p\to q\rbrace $. Las infinitas fórmulas $r_i$ están disponibles; ninguna se necesita en esa prueba.

El ejemplo ilustra compacidad, pero no la demuestra para todos los conjuntos. La demostración general es la cadena anterior.

#### La versión de satisfacibilidad

$$
\Gamma\text{ es satisfacible}\quad\Longleftrightarrow\quad
\text{todo subconjunto finito de }\Gamma\text{ es satisfacible}.
$$

La dirección de izquierda a derecha es inmediata: un modelo de todas las fórmulas también satisface cualquier parte finita. Para la otra dirección, supongamos que cada subconjunto finito tiene modelo, pero $\Gamma$ no. Entonces $\Gamma\models\bot$. Por compacidad en versión de consecuencia, existe un $\Gamma_0$ finito con $\Gamma_0\models\bot$. Como $\bot$ nunca es verdadera, $\Gamma_0$ no tiene modelos. Esto contradice la hipótesis. Luego $\Gamma$ sí tiene modelo.

Los modelos de los subconjuntos finitos pueden ser diferentes. La compacidad garantiza la existencia de un modelo de todo el conjunto; no dice que cualquiera de los modelos parciales sirva automáticamente.

#### Ejemplo para evitar confundir «compacto» con «modelo finito»

En un lenguaje con identidad, sea $E_n$ la oración «hay al menos $n$ objetos distintos». Por ejemplo, $E_2=\exists x\exists y\neg(x=y)$. Considerá $\Gamma=\lbrace E_1,E_2,E_3,\ldots\rbrace $. Cualquier subconjunto finito sólo exige hasta un tamaño máximo, por lo que tiene un modelo finito suficientemente grande. Por compacidad, $\Gamma$ tiene modelo. Pero ningún modelo finito satisface todas sus oraciones: si tiene $k$ objetos, falla $E_{k+1}$. El modelo de todo $\Gamma$ es infinito.

La conclusión correcta es que la consecuencia tiene **soporte finito de premisas**, no que todo modelo sea finito ni que la búsqueda de ese soporte sea un algoritmo de decisión.

#### Ejemplo: encontrar el soporte finito sin usar todas las premisas

Sea $\Gamma=\{p\}\cup\{p\to r_n:n\geq1\}$. Queremos $r_7$. Basta $\Gamma_0=\{p,p\to r_7\}$: tiene dos premisas y por modus ponens se obtiene $r_7$. Las otras infinitas fórmulas no se necesitan para esta conclusión. Para otra conclusión puede servir otro subconjunto; compacidad no exige que un único subconjunto finito reproduzca todas las consecuencias de $\Gamma$.

#### Ejemplo: insatisfacibilidad detectada en una parte finita

Sea $\Sigma=\{p,\neg p\}\cup\{r_n:n\geq1\}$. Es insatisfacible, y el subconjunto finito $\{p,\neg p\}$ ya lo es. En general, por contrapositiva de compacidad, si un conjunto es insatisfacible, alguna parte finita también lo es. Revisar sólo algunos subconjuntos satisfacibles no prueba satisfacibilidad: hace falta que **todos** los subconjuntos finitos sean satisfacibles.

### 12. Decidibilidad: por qué completa no significa decidible

#### La condición que no se puede omitir: terminar en todos los casos

Un problema es decidible si existe un algoritmo que, para toda entrada admisible finita, termina y contesta correctamente «sí» o «no». Para validez de argumentos, la entrada es una lista finita de premisas y una conclusión. Un conjunto infinito arbitrario no puede entregarse a una computadora como una lista finita sin indicar una representación efectiva especial.

No se pide que todos los casos tarden lo mismo ni que se resuelvan rápido. Se exige terminación en cada caso. «Muy costoso» y «indecidible» no significan lo mismo.

#### Por qué LP es decidible

Una fórmula o un argumento finito de LP contiene un número finito $n$ de letras proposicionales distintas. Hay exactamente $2^n$ distribuciones de valores para esas letras. El algoritmo enumera esas distribuciones, calcula recursivamente las fórmulas y busca una fila con premisas verdaderas y conclusión falsa.

Si la encuentra, responde «inválido». Si termina todas las filas sin encontrarla, responde «válido». Siempre termina porque la cantidad de filas y la complejidad de cada fórmula son finitas. Para tautologicidad se revisa que la fórmula sea verdadera en todas las filas; para satisfacibilidad, que sea verdadera en al menos una.

Este argumento sí justifica decidibilidad: especifica el procedimiento, por qué sus respuestas son correctas y por qué finaliza. No basta afirmar que «las tablas funcionan» sin explicar la finitud.

#### Qué garantiza buscar pruebas en LPO

En un cálculo efectivo, con una lista finita de premisas, podemos enumerar sistemáticamente las derivaciones candidatas y verificar cuáles son correctas. La enumeración debe ser **exhaustiva**: no consiste en elegir siempre la misma regla ni en seguir una sola rama de búsqueda.

Si el argumento es válido, completitud garantiza que existe alguna derivación finita. Una enumeración exhaustiva acabará por alcanzarla y podrá responder «válido». Si el argumento es inválido, corrección garantiza que no habrá una derivación correcta de esa conclusión a partir de esas premisas. La búsqueda de pruebas puede continuar indefinidamente sin producir respuesta.

Eso es **semidecidir la validez**: los casos positivos terminan con una prueba; en los negativos no se garantiza terminación. La espera por sí sola no decide si falta más tiempo o si no existe la prueba buscada.

#### La indecidibilidad de LPO

La validez general de la lógica clásica de primer orden es indecidible: no existe un algoritmo que, para toda fórmula de LPO, termine y determine correctamente si es válida. Por tanto tampoco existe ese decisor general para argumentos finitos de LPO, pues la validez de fórmulas es su caso sin premisas. Es el resultado de Church al que remite Gamut.

**Distinción de justificación:** mostrar que una búsqueda particular puede no terminar no prueba que ningún algoritmo pueda decidir el problema. La imposibilidad general es un teorema adicional. La enumeración de pruebas explica por qué completitud es compatible con indecidibilidad; no constituye por sí sola una demostración del teorema de Church.

Tampoco alcanza decir «hay infinitos modelos»: podría haber un procedimiento finito que decidiera una propiedad sin inspeccionarlos uno por uno. Justamente las metapruebas muestran que a veces podemos razonar sobre infinitos casos. La indecidibilidad exige un resultado sobre todos los algoritmos posibles, no sobre nuestra falta de paciencia.

#### Qué significa el ejemplo del problema de la parada

El problema de la parada pregunta, dado un programa y su entrada, si su ejecución termina. Una máquina universal puede simular programas; eso no significa que pueda **decidir siempre** si terminarán. Si la simulación no terminó, todavía no sabemos por ese solo hecho si terminará después. El teorema de indecidibilidad de la parada excluye un decisor total para todos los pares programa/entrada.

La indecidibilidad de la validez de LPO requiere una demostración, no basta una analogía con la parada. Tampoco implica que las personas puedan resolver todos los casos que las computadoras no resuelven: la capacidad de comprender un teorema de imposibilidad no equivale a disponer de un decisor universal.

#### Cuatro propiedades, cuatro preguntas

| Propiedad | Pregunta que responde | LP clásica | LPO clásica |
| --- | --- | --- | --- |
| Corrección | ¿Todo lo derivable es consecuencia semántica? | Sí | Sí |
| Completitud | ¿Toda consecuencia semántica tiene derivación? | Sí | Sí |
| Compacidad | ¿Una consecuencia de premisas arbitrarias tiene soporte finito? | Sí | Sí |
| Decidibilidad | ¿Hay un procedimiento total de sí/no para cada entrada finita del problema de validez? | Sí | No, en general |

No hay contradicción en la última columna: la prueba que completitud garantiza en los casos válidos es finita; lo que falta es un procedimiento que termine también al responder negativamente en **todos** los casos inválidos.

#### Ejemplo: distinguir un decisor de un buscador de pruebas

**Procedimiento A:** para una fórmula de LP con tres letras, revisar las ocho valuaciones y responder «válida» si ninguna la hace falsa. Siempre termina, y ambos resultados están justificados: es un decisor de validez en LP.

**Procedimiento B:** enumerar exhaustivamente las pruebas de LPO y parar cuando aparezca una prueba de $A$. Si $A$ es válida, completitud y enumeración exhaustiva garantizan que se encontrará. Si no es válida, no aparecerá una prueba en un cálculo correcto, y el procedimiento seguirá. Es un semidecisor, no un decisor.

Detener B después de diez mil pasos y responder «inválida» no lo convierte en decisor correcto: una fórmula válida podría tener su primera prueba más adelante. Un límite de tiempo de búsqueda no demuestra inexistencia de prueba.

### 13. Ampliación: la idea de completitud por conjuntos maximales

#### De no tener prueba a encontrar un contramodelo

Para probar completitud podemos probar su contrapositiva: si $\Gamma\nvdash A$, entonces existe un contramodelo. Por la equivalencia sintáctica de §10, $\Gamma\cup\lbrace \neg A\rbrace $ es consistente. Si logramos demostrar **independientemente** que todo conjunto consistente tiene modelo, obtenemos un modelo de ese conjunto. Ese modelo satisface $\Gamma$ y hace falsa $A$: es el contramodelo buscado.

El trabajo difícil queda concentrado en el teorema de existencia de modelos. No se resuelve simplemente diciendo «por completitud»: eso sería usar la conclusión que estamos intentando demostrar.

#### Qué es maximal consistente

Un conjunto $\Delta$ es maximal consistente si es consistente y no admite agregar ninguna fórmula que todavía no pertenece a él sin volverse inconsistente. «Maximal» es relativo a inclusión, no a cantidad de elementos ni a un número máximo universal de fórmulas. Puede haber diferentes extensiones maximales de un mismo conjunto.

Ejemplo proposicional: de $\lbrace p\rbrace $ no se sigue ni $q$ ni $\neg q$. Se puede extender coherentemente el conjunto hacia una teoría que incluya $q$, o hacia otra que incluya $\neg q$. No se pueden incluir ambas en una extensión consistente. Si se incluye además $p\to r$, la clausura exige incluir $r$; no puede agregarse $\neg r$ sin contradicción.

#### La idea de Lindenbaum

Para un lenguaje numerable, enumeramos las fórmulas y, a partir del conjunto consistente inicial, consideramos cada fórmula: la agregamos si preserva consistencia. La unión de la cadena obtenida es consistente porque cualquier prueba de contradicción sería finita y usaría premisas ya presentes juntas en alguna etapa finita, contra la consistencia preservada en esa etapa. La finitud usada aquí es **sintáctica**; no se presupone compacidad semántica para después probarla circularmente.

La extensión resultante es maximal consistente. No es necesario que se alcance en una etapa finita. Tampoco el criterio «si preserva consistencia» convierte automáticamente esta construcción matemática en un algoritmo de decisión ejecutable: precisamente esa condición puede no ser decidible.

#### El modelo canónico: idea proposicional y límite en LPO

En LP definimos $v(p)=1$ si y sólo si $p\in\Delta$ para las letras proposicionales. Después se prueba por inducción sobre las fórmulas que $v(B)=1$ si y sólo si $B\in\Delta$. La maximalidad y la consistencia aseguran las condiciones de verdad: por ejemplo, $B\land C$ pertenece a $\Delta$ exactamente cuando pertenecen ambos miembros, y $\neg B$ pertenece exactamente cuando no pertenece $B$. Por eso la valuación satisface todo $\Delta$ y también el conjunto inicial contenido en él.

**Límite del esquema:** en LPO no alcanza con asignar 1 a cada fórmula de un conjunto y llamarlo «modelo». Hace falta construir dominio e interpretación y verificar los cuantificadores. La prueba completa de Henkin agrega recursos de testigos para existenciales y demuestra un lema de verdad para el modelo construido. Si hay identidad, también hay que tratar adecuadamente la identificación de términos. Este esquema no sustituye una demostración completa de primer orden.

#### Ejemplo: maximal no significa único ni «el de más fórmulas»

En LP con letras $p,q$, las valuaciones $v(p)=v(q)=1$ y $w(p)=1,w(q)=0$ determinan dos conjuntos maximales consistentes: el de todas las fórmulas verdaderas bajo $v$ y el de todas las verdaderas bajo $w$. Ambos extienden $\{p\}$, pero uno contiene $q$ y el otro $\neg q$. Ninguno contiene al otro. «Maximal» significa que no admite una ampliación propia consistente, no que exista una única extensión máxima.

### 14. Errores frecuentes y correcciones

| Anotación o tentación | Formulación precisa | Por qué importa |
| --- | --- | --- |
| «Validez es tener premisas y conclusión verdaderas» | Validez excluye premisas todas verdaderas y conclusión falsa bajo una misma interpretación | Un caso favorable no prueba validez |
| «Si es válido, no tiene modelo» | El argumento no tiene contramodelo; $\Gamma\cup\lbrace \neg A\rbrace $ no tiene modelo | $A$ válida tiene modelos; $\neg A$ no |
| «Completitud y corrección dicen lo mismo» | Son direcciones inversas entre derivabilidad y consecuencia | Hay que justificar la dirección usada |
| «Completa implica decidible» | Completa garantiza prueba en casos válidos; decidible exige terminar también en los negativos | LPO es el contraejemplo central |
| «LPO no permite responder en tiempo finito cuando es válido» | Una búsqueda exhaustiva de pruebas sí termina en los válidos; falta garantía general de respuesta negativa | Distingue semidecisión de decisión |
| «Compacidad: hay un subconjunto finito» | Hay uno finito que conserva **esa consecuencia** | La cláusula omitida es todo el contenido del teorema |
| «Contracción permite quitar premisas» | Permite quitar copias repetidas de la misma premisa | No elimina premisas distintas que hacen trabajo inferencial |
| «Hay sólo ocho/diez reglas válidas» | Hay una base finita y una infinidad de inferencias y reglas derivadas | Completitud garantiza suficiencia de la base |
| «$g$ va recorriendo objetos en el tiempo» | $g$ es una función matemática; los cuantificadores usan sus variantes | La definición no es un algoritmo que termine de visitar infinitos objetos |
| «Infinitos dígitos significa no numerable» | La numerabilidad es propiedad de conjuntos: posibilidad de enumeración | Muchos racionales tienen expansión infinita y $\mathbb Q$ es numerable |
| «Toda verdad en un modelo es contingente» | Mostrar un modelo prueba satisfacibilidad; para contingencia hace falta también un caso falso | Una verdad lógica también es verdadera en cada modelo |

#### Ejemplo de corrección de una respuesta

**Respuesta equivocada:** «$\{p\to q,q\}$ es consistente; por eso de allí se sigue $p$».

**Corrección:** consistencia sólo afirma que no se deriva contradicción. El conjunto tiene modelos, pero no todos hacen verdadera $p$: $p=0,q=1$ es uno de ellos. Por tanto, no se sigue $p$ y, por corrección, no hay derivación de $p$ desde esas premisas. Una premisa adicional $p$ haría posible derivarlo, pero sería otro argumento.

### 16. Repaso final: una página conceptual para el examen

**Semántica:** $\Gamma\models A$ significa que toda interpretación que satisface $\Gamma$ satisface $A$. Su negación afirma que existe un contramodelo. Con $\Gamma=\varnothing$, $\models A$ dice que $A$ es una verdad lógica.

**Sintaxis:** $\Gamma\vdash A$ significa que existe una prueba finita de $A$ con supuestos abiertos contenidos en $\Gamma$. $\vdash A$ admite supuestos temporales, siempre que se descarguen.

**Tarskianas y estructurales:** reflexividad permite usar lo supuesto; monotonía permite agregar premisas; corte permite encadenar consecuencias. Permutación cambia el orden de premisas, asociación su agrupación y contracción elimina duplicados. Para clausura: $\Gamma\subseteq Cn(\Gamma)$, monotonía e idempotencia $Cn(Cn(\Gamma))=Cn(\Gamma)$.

**Corrección:** prueba $\Rightarrow$ consecuencia. Contrapositiva: contramodelo $\Rightarrow$ no prueba. Estrategia de demostración: inducción sobre las derivaciones y preservación por cada regla, con restricciones y descargas.

**Completitud:** consecuencia $\Rightarrow$ prueba. Contrapositiva: no prueba $\Rightarrow$ contramodelo. No confundir con que una teoría resuelva cada oración ni con decidibilidad.

**Consistencia:** no derivar $\bot$. **Satisfacibilidad:** tener un modelo común. Modelo $\Rightarrow$ consistencia por corrección. Consistencia $\Rightarrow$ modelo por completitud. Siempre distinguir $\Gamma$ de $\Gamma\cup\lbrace \neg A\rbrace $.

**Compacidad:** si $\Gamma\models A$, algún $\Gamma_0\subseteq\Gamma$ finito satisface $\Gamma_0\models A$. Cadena: completitud, finitud de la prueba, corrección. Equivalentemente, si cada parte finita tiene modelo, todo el conjunto tiene modelo.

**Decidibilidad:** algoritmo correcto que termina con sí/no para cada entrada finita. LP: tablas de $2^n$ filas. LPO: validez semidecidible pero indecidible en general. Una prueba finita garantizada para los válidos no garantiza un certificado negativo que la búsqueda encuentre en todos los inválidos.

**Modelos de LPO:** $D\neq\varnothing$; constantes denotan objetos; predicados se interpretan por extensiones; asignaciones envían variables a objetos. $\forall$ exige todos los $d\in D$; $\exists$, alguno. La sustitución por nombres representa todos los objetos sólo si la interpretación de las constantes cubre el dominio.

**Al leer una consigna:** identificá el plano; escribí la definición; decidí si necesitás una interpretación arbitraria, un testigo concreto o una derivación; justificá cada paso; cerrá con exactamente lo pedido.

