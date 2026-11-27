# Consulta rápida para resolver

Convenciones: lógica clásica y dominios no vacíos. Al usar corrección o completitud, se presupone un cálculo con la propiedad correspondiente.

## A1. Leer la consigna y elegir el método

| Si la consigna pide… | Empezá así | Entregá esto |
| --- | --- | --- |
| Definir | Identificá si habla de fórmulas, conjuntos, argumentos o cálculos | La condición precisa, con «todo»/«alguno» y los supuestos necesarios |
| Probar consecuencia por definición | «Sea una valuación/modelo arbitrario que satisface todas las premisas…» | Una razón que obligue a hacer verdadera la conclusión |
| Refutar consecuencia | Buscá conclusión falsa y premisas verdaderas | Un contramodelo completo y la verificación de cada fórmula |
| Mostrar una derivación | Mirá la conectiva principal y los recursos disponibles | Líneas justificadas, dependencias y descarga de supuestos |
| Probar que no hay derivación | Construí un contramodelo | Contramodelo más contrapositiva de corrección |
| Probar un «si y sólo si» | Separá las dos direcciones | Dos argumentos; una dirección no prueba la equivalencia |
| Refutar una afirmación metalógica | Instanciá las metavariables por fórmulas concretas | Hipótesis verdadera y conclusión falsa de esa afirmación |
| Probar satisfacibilidad | Buscá una misma interpretación para todas las fórmulas | Un modelo común, no modelos independientes |
| Probar consistencia | Si está disponible corrección, buscá un modelo | Modelo y explicación de por qué no puede derivarse contradicción |

**Chequeo antes de entregar:** ¿respondí en el plano pedido?, ¿usé la misma interpretación para todas las premisas?, ¿distinguí no derivable de negación derivable?, ¿justifiqué el paso entre sintaxis y semántica?, ¿la conclusión coincide exactamente con la consigna?

## A2. Diccionario de signos y definiciones

| Signo o expresión | Lectura y condición |
| --- | --- |
| $A,B,C$ | Metavariables que representan fórmulas; no nombres fijos de letras proposicionales |
| $\Gamma,\Delta$ | Conjuntos de fórmulas; $\Gamma,A$ abrevia $\Gamma\cup\{A\}$ |
| $v\models\Gamma$ | Todas las fórmulas de $\Gamma$ son verdaderas en una misma valuación $v$ |
| $\Gamma\models A$ | Toda interpretación que satisface $\Gamma$ satisface $A$ |
| $\Gamma\not\models A$ | Existe una interpretación que satisface $\Gamma$ y hace falsa $A$ |
| $\Gamma\vdash A$ | Existe una derivación finita de $A$ con supuestos abiertos contenidos en $\Gamma$ |
| $\Gamma\nvdash A$ | No existe esa derivación; no significa $\Gamma\vdash\neg A$ |
| $\models A$ | $A$ es lógicamente válida; en LP, tautológica |
| $\vdash A$ | $A$ es un teorema: tiene prueba sin supuestos abiertos |
| Satisfacible | Tiene por lo menos un modelo; para un conjunto, un modelo común |
| Insatisfacible | No tiene modelos |
| Consistente | No deriva contradicción: $\Gamma\nvdash\bot$ |
| Inconsistente | Deriva contradicción: $\Gamma\vdash\bot$ |
| Contingente | Verdadera en alguna interpretación y falsa en alguna otra |
| $Cn(\Gamma)$ | Conjunto de todas las consecuencias de $\Gamma$; indicar si se define sintáctica o semánticamente |

Para LPO, la interpretación comprende una estructura $M=\langle D,I\rangle$ y, cuando hay variables libres, una asignación $g$. La consecuencia local entre fórmulas abiertas preserva verdad bajo la misma pareja $M,g$. Las oraciones no dependen de la asignación inicial.

**Cuantificadores que cambian la respuesta:** «verdadera en esta interpretación» no equivale a «verdadera en alguna» ni a «verdadera en todas». Para negar «todas», basta «alguna no»; para negar «alguna», hace falta «ninguna».

## A3. Flechas que no hay que invertir

| Punto de partida | Resultado | Teorema |
| --- | --- | --- |
| $\Gamma\vdash A$ | $\Gamma\models A$ | Corrección |
| $\Gamma\models A$ | $\Gamma\vdash A$ | Completitud |
| $\Gamma\not\models A$ | $\Gamma\nvdash A$ | Contrapositiva de corrección |
| $\Gamma\nvdash A$ | $\Gamma\not\models A$ | Contrapositiva de completitud |
| $\Gamma$ tiene modelo | $\Gamma$ es consistente | Corrección |
| $\Gamma$ es inconsistente | $\Gamma$ no tiene modelo | Corrección |
| $\Gamma$ es consistente | $\Gamma$ tiene modelo | Completitud |
| $\Gamma$ no tiene modelo | $\Gamma$ es inconsistente | Completitud |

**Para recordar:** corrección impide que una prueba legítima termine en una consecuencia inválida. Completitud impide que una consecuencia válida quede sin prueba. «No encontré una prueba» no acredita «no existe una prueba».

Dos equivalencias de uso constante:

$$
\Gamma\models A\quad\Longleftrightarrow\quad\Gamma\cup\{\neg A\}\text{ es insatisfacible}.
$$

$$
\Gamma\vdash A\quad\Longleftrightarrow\quad\Gamma\cup\{\neg A\}\vdash\bot.
$$

La primera equivalencia es puramente semántica. La segunda usa las reglas clásicas: en la vuelta, derivar contradicción desde $\neg A$ permite obtener $\neg\neg A$ y luego $A$. No reemplaces el conjunto ampliado por $\Gamma$ solo.

## A4. Propiedades tarskianas, clausura y metateoremas

**Tarskianas:** reflexividad, monotonía y transitividad/corte. **En el operador $Cn$:** extensividad, monotonía e idempotencia. Compacidad es una condición adicional de finitud.

| Propiedad | Enunciado | Idea de justificación |
| --- | --- | --- |
| Reflexividad | Si $A\in\Gamma$, entonces $\Gamma\models A$ | Un modelo de todas las premisas satisface esa premisa |
| Monotonía | Si $\Gamma\models A$ y $\Gamma\subseteq\Delta$, entonces $\Delta\models A$ | Todo modelo de $\Delta$ es modelo de $\Gamma$ |
| Transitividad / corte | Si $\Gamma\models B$ y $\Delta,B\models A$, entonces $\Gamma,\Delta\models A$ | Un modelo común satisface primero $B$ y después $A$ |
| Extensividad | $\Gamma\subseteq Cn(\Gamma)$ | Las premisas son consecuencias de sí mismas |
| Idempotencia | $Cn(Cn(\Gamma))=Cn(\Gamma)$ | Añadir consecuencias no crea consecuencias que antes no se siguieran |
| Compacidad | Si $\Gamma\models A$, algún $\Gamma_0\subseteq\Gamma$ finito cumple $\Gamma_0\models A$ | Completitud, prueba finita, premisas usadas, corrección |

Las versiones sintácticas de las propiedades estructurales se justifican con el uso de premisas, la reutilización de pruebas y la composición de derivaciones. Si una consigna pide demostrar una propiedad, no basta repetir su nombre.

**Compacidad en cuatro pasos:** (1) de $\Gamma\models A$ obtenemos $\Gamma\vdash A$ por completitud fuerte; (2) elegimos una prueba finita; (3) reunimos sus premisas efectivamente usadas en $\Gamma_0$, finito y contenido en $\Gamma$, de modo que $\Gamma_0\vdash A$; (4) por corrección, $\Gamma_0\models A$. «Finito» se refiere al soporte de premisas, no al tamaño de los modelos.

**Decidibilidad:** un algoritmo correcto termina con sí o no para toda entrada finita del problema. LP: recorrer las $2^n$ valuaciones de las $n$ letras presentes. LPO: la validez general es indecidible, aunque semidecidible por enumeración exhaustiva de pruebas. Completitud garantiza prueba para los casos válidos; no garantiza terminación de esa búsqueda en los inválidos.

## A5. Kit de contramodelos y controles de cuantificación

| Tentación inválida | Contramodelo breve |
| --- | --- |
| $p\to q,q\models p$ | $p=0,q=1$: premisas verdaderas, conclusión falsa |
| $p\lor q\models p$ | $p=0,q=1$ |
| $p\to q,\neg p\models\neg q$ | $p=0,q=1$ |
| Si $\models A\lor B$, entonces $\models A$ o $\models B$ | $A=p,B=\neg p$: disyunción válida, disyuntos contingentes |
| $\exists xPx\models\forall xPx$ | $D=\{1,2\}$, $P^M=\{1\}$ |
| $\exists xPx,\exists xQx\models\exists x(Px\land Qx)$ | $D=\{1,2\}$, $P^M=\{1\}$, $Q^M=\{2\}$ |
| $\forall x(Px\lor Qx)\models\forall xPx\lor\forall xQx$ | El mismo dominio y extensiones anteriores |
| $\forall x\exists yRxy\models\exists y\forall xRxy$ | $D=\{1,2\}$, $R^M=\{(1,2),(2,1)\}$ |
| $\forall x(Px\to Qx)\models\exists xPx$ | $D=\{1\}$, $P^M=Q^M=\varnothing$: universal verdadero, existencial falso |
| $\exists x(Px\to Qx)\models(\exists xPx\to\exists xQx)$ | $D=\{1,2\}$, $P^M=\{1\}$, $Q^M=\varnothing$: en 2 el condicional es verdadero; el consecuente global es falso |
| $\forall x(Px\to Qx),\exists xQx\models\exists xPx$ | $D=\{1\}$, $P^M=\varnothing$, $Q^M=\{1\}$ |
| $\exists xPx\models Pa$ | $D=\{1,2\}$, $I(a)=1$, $P^M=\{2\}$: el testigo no es el objeto nombrado por $a$ |

En el ejemplo con $R$, cada objeto se relaciona con alguno, pero no hay uno que sirva para todos. Los casos con $P^M=\{1\}$ y $Q^M=\{2\}$ distinguen testigos diferentes de un testigo común. En los cuatro casos finales, verificá también los universales vacíos y la diferencia entre un testigo existencial y un nombre previamente fijado.

**Asignaciones:** $g[x/d]$ cambia sólo el objeto asignado a $x$. $M,g\models\forall xA$ exige $M,g[x/d]\models A$ para cada $d\in D$. $M,g\models\exists xA$ exige que ocurra para alguno. La sustitución $[a/x]A$ es una operación sobre símbolos; no es lo mismo que variar $g$.

**Restricciones de prueba:** para introducir $\forall$, el parámetro debe ser arbitrario y no aparecer en supuestos abiertos de los que depende la línea. Para eliminar $\exists$, el testigo temporal debe ser nuevo y no escapar a la conclusión. De $Pa$ como premisa no se obtiene $\forall xPx$; de $\exists xPx$ no se obtiene $Pa$ para una constante previamente fijada.

**Tres verificaciones finales:** un dominio se declara no vacío; cada predicado recibe una extensión con la aridad correcta; todas las premisas y la conclusión se calculan en esa misma estructura.
