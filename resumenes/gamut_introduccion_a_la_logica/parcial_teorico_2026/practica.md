## Práctica — Parcial teórico de Lógica

Compañero de la [guía detallada](guia.md). Fuente conceptual: [clase del 28/10](../../../cursada/teorico/2026-10-28/teorico_repaso_consecuencia_y_metalogica.md) y Gamut: [PDF](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf) · <a class="ocr-md" href="../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md"><img src="../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>. Todas las consignas siguientes son elaboración didáctica propia; no son un examen oficial ni una predicción de sus preguntas.

### Cómo practicar

Intentá cada ejercicio en papel antes de bajar a las soluciones. Si no sabés empezar, escribí la definición involucrada. Después de comparar, anotá **el primer paso que te faltó justificar**. Rehacer ese paso aporta más que copiar una solución entera.

Los ejercicios 1–6 son diagnóstico; 7–12 trabajan modelos y pruebas; 13–20 integran metalógica. El simulacro final combina las familias. La guía contiene las herramientas necesarias: no se presupone que ya domines LPO.

### Consignas 1–6: diagnóstico de conceptos

#### 1. Tres propiedades de fórmulas

Clasificá $p\lor\neg p$, $p\land q$ y $p\land\neg p$ como tautología, contingencia o contradicción. Para cada clasificación, explicá qué ocurre con sus modelos y sus casos falsos.

#### 2. Un argumento y una contravaluación

¿Es válido $p\to q,q\models p$? Justificá. ¿Se puede concluir de tu respuesta que $p\to q,q\nvdash p$? ¿Qué propiedad necesitás?

#### 3. Negar una relación

Explicá por qué $\Gamma\nvdash A$ no equivale a $\Gamma\vdash\neg A$. Da un ejemplo concreto en LP clásica.

#### 4. Identificar propiedades

Indicá qué propiedad aparece en cada paso: (a) de $p,p\to q\vdash q$ a $p,p\to q,r\vdash q$; (b) de $A\vdash B$ y $B\vdash C$ a $A\vdash C$; (c) de $A,A\vdash B$ a $A\vdash B$; (d) $A\vdash A$.

#### 5. Consistencia y verdad efectiva

¿Que un conjunto sea consistente garantiza que sus fórmulas describan verdaderamente el mundo real? ¿Que una fórmula aparezca como premisa obliga a que sea verdadera? Explicá sin usar sólo un «no».

#### 6. Cuatro flechas

Completá y justificá: (a) prueba $\Rightarrow$ ausencia de contramodelo; (b) ausencia de contramodelo $\Rightarrow$ prueba; (c) contramodelo $\Rightarrow$ ausencia de prueba; (d) ausencia de prueba $\Rightarrow$ contramodelo. Identificá la metapropiedad en cada caso.

### Consignas 7–12: modelos, asignaciones y deducción

#### 7. Evaluación completa en un modelo

Sea $D=\lbrace 1,2\rbrace $, $I(P)=\lbrace 1\rbrace $, $I(Q)=\lbrace 2\rbrace $, $I(R)=\lbrace (1,2),(2,1)\rbrace $ e $I(a)=1$. Evaluá y justificá: (a) $Pa$; (b) $\exists x(Px\land Qx)$; (c) $\forall x(Px\lor Qx)$; (d) $\forall x\exists yRxy$; (e) $\exists y\forall xRxy$.

#### 8. Cambiar la asignación

En el modelo anterior, sea $g(x)=1$, $g(y)=2$. ¿Son verdaderas $Rxy$ y $Rxx$ respecto de $g$? ¿Qué ocurre con $Rxy$ bajo $g[x/2]$? Explicá qué se mantiene fijo.

#### 9. Falta un nombre

Un lenguaje sólo tiene la constante $a$. En $D=\lbrace 1,2\rbrace $ se interpreta $I(a)=1$ e $I(P)=\lbrace 1\rbrace $. ¿Por qué comprobar todas las instancias disponibles $Pa$ no prueba $\forall xPx$? ¿Qué condición falta para usar ese procedimiento sustitucional?

#### 10. Deducción con descarga

Construí una derivación de $p\to q,q\to r\vdash p\to r$ usando reglas básicas. Marcá qué supuesto se descarga y qué premisas permanecen.

#### 11. Deducción con cuantificador universal

Construí una derivación de $\forall x(Px\land Qx)\vdash\forall xPx\land\forall xQx$. Explicá por qué tus generalizaciones están permitidas.

#### 12. Detectar una generalización inválida

Alguien escribe: «1. $Pa$ (premisa); 2. $\forall xPx$ ($I\forall$, 1)». Identificá la restricción infringida y construí un contramodelo de la inferencia. Explicá la relación entre ambos diagnósticos.

### Consignas 13–20: metapruebas

#### 13. Clausura de tautologías

Demostrá por definición: si $\models A\to B$ y $\models\neg B$, entonces $\models\neg A$. No alcanza con nombrar modus tollens.

#### 14. Una afirmación falsa sobre la disyunción

Evaluá: «Si $\models A\lor B$, entonces $\models A$ o $\models B$». Si es falsa, elegí fórmulas concretas que refuten la afirmación completa.

#### 15. Premisas, conclusión y negación

Demostrá $\Gamma\models A$ si y sólo si $\Gamma\cup\lbrace \neg A\rbrace $ es insatisfacible. Aclará si necesitaste completitud. Aplicalo a $\Gamma=\lbrace p,p\to q\rbrace $ y $A=q$.

#### 16. Probar consistencia con un modelo

Probá que $\lbrace p\lor q,\neg p\rbrace $ es consistente sin examinar todas las pruebas posibles. Indicá la propiedad que autoriza tu conclusión.

#### 17. Del plano sintáctico al semántico

Suponé que $\Gamma$ es consistente. Demostrá que tiene modelo usando completitud. Después explicá por qué eso no es una demostración independiente de completitud.

#### 18. Compacidad con cada paso justificado

Suponé que $\Gamma\models A$, donde $\Gamma$ podría ser infinito. Mostrá que existe un $\Gamma_0\subseteq\Gamma$ finito con $\Gamma_0\models A$. Identificá dónde se usan corrección, completitud y finitud de las pruebas.

#### 19. Clausura deductiva

Sea $Cn(\Gamma)=\lbrace A:\Gamma\vdash A\rbrace $. Explicá por qué $Cn(Cn(\Gamma))=Cn(\Gamma)$. ¿Significa que el estudiante ya conoce todas las consecuencias? ¿Todo conjunto inicial es ya deductivamente cerrado?

#### 20. La computadora que sigue buscando

Un programa enumera exhaustivamente pruebas de LPO a partir de una lista finita de premisas. Lleva una hora sin encontrar la conclusión. ¿Se sigue que el argumento es inválido? ¿Qué ocurre si es válido? ¿Por qué este procedimiento no contradice la indecidibilidad de LPO? Explicá además por qué el mero fracaso de ese programa no demuestra por sí solo el teorema de indecidibilidad.

### Soluciones razonadas 1–6

#### Solución 1

$p\lor\neg p$ es tautología: para $p=1$ el primer disyunto es verdadero, y para $p=0$ lo es el segundo. Tiene modelos y ningún caso falso. $p\land q$ es contingente: $p=q=1$ la hace verdadera y $p=0,q=1$ la hace falsa. $p\land\neg p$ es contradicción: para cualquiera de los dos valores de $p$ uno de sus miembros es falso. No tiene modelos.

#### Solución 2

Es inválido. La valuación $v(p)=0,v(q)=1$ hace verdaderas $p\to q$ y $q$, pero falsa $p$. Por la contrapositiva de corrección, no existe una derivación de $p$ desde esas premisas en el cálculo correcto. El contramodelo prueba una inexistencia de prueba sin enumerar derivaciones.

#### Solución 3

Con $\Gamma=\varnothing$ y $A=p$, no se deriva $p$, pues no es válida. Tampoco se deriva $\neg p$, que también tiene una contravaluación. No tener pruebas de $p$ no es tener una prueba de su negación. Si se afirma ausencia de prueba aquí a partir de los casos falsos, se usa corrección.

#### Solución 4

(a) Monotonía: se agrega una premisa. (b) Transitividad o corte: se compone una consecuencia con otra. (c) Contracción: se elimina una copia de la misma premisa. (d) Reflexividad o identidad. Ninguna de estas propiedades depende de una conectiva determinada en $A,B,C$.

#### Solución 5

Consistencia es no derivar contradicción. En un cálculo correcto y completo garantiza que las premisas **pueden** ser conjuntamente verdaderas en algún modelo, no que ese modelo sea la realidad. Tomar una oración como premisa tampoco certifica su verdad: permite investigar qué se seguiría de ella. La corrección del razonamiento preserva verdad bajo la condición de que las premisas la tengan.

#### Solución 6

(a) Corrección, $\vdash\Rightarrow\models$. (b) Completitud, $\models\Rightarrow\vdash$. (c) Contrapositiva de corrección. (d) Contrapositiva de completitud. En (d), ausencia de prueba es una afirmación matemática, no el informe de que no logré encontrar una.

### Soluciones razonadas 7–12

#### Solución 7

(a) Verdadera: $1\in I(P)$. (b) Falsa: no hay objeto que pertenezca a ambas extensiones. (c) Verdadera: 1 cumple $P$ y 2 cumple $Q$, así que cada objeto cumple la disyunción. (d) Verdadera: para 1 sirve 2, y para 2 sirve 1. (e) Falsa: el candidato 1 falla con $x=1$ y el candidato 2 falla con $x=2$. No hay un testigo común para todos.

#### Solución 8

$Rxy$ es verdadera porque $(1,2)\in I(R)$. $Rxx$ es falsa porque $(1,1)\notin I(R)$. Bajo $g[x/2]$, $Rxy$ pasa a evaluar $(2,2)$ y es falsa. Se conservan el dominio, las interpretaciones de predicados y constantes y el valor de las demás variables; sólo cambia el valor asignado a $x$.

#### Solución 9

El objeto 2 no tiene nombre, pero sí pertenece al dominio. No cumple $P$, por lo que refuta el universal. La interpretación de las constantes debe ser sobreyectiva sobre $D$ para que revisar instancias con nombres alcance a todos los objetos. La semántica por asignaciones no necesita esa condición.

#### Solución 10

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $p\to q$ | Premisa |
| 2 | $q\to r$ | Premisa |
| 3 | $p$ | Supuesto temporal |
| 4 | $q$ | $E\to$, 1 y 3 |
| 5 | $r$ | $E\to$, 2 y 4 |
| 6 | $p\to r$ | $I\to$, 3–5; descarga 3 |

Permanecen como premisas 1 y 2. El resultado de cerrar la subprueba es el condicional de la línea 6, no $r$ sin condición.

#### Solución 11

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | $\forall x(Px\land Qx)$ | Premisa |
| 2 | $Pa\land Qa$ | $E\forall$, 1; $a$ nuevo |
| 3 | $Pa$ | $E\land$, 2 |
| 4 | $Qa$ | $E\land$, 2 |
| 5 | $\forall xPx$ | $I\forall$, 3 |
| 6 | $\forall xQx$ | $I\forall$, 4 |
| 7 | $\forall xPx\land\forall xQx$ | $I\land$, 5 y 6 |

$a$ no aparece en el único supuesto abierto, la línea 1, ni en los cuerpos originales $Px$ y $Qx$. Las líneas 2–4 no son nuevas premisas sobre un individuo particular; se obtienen del universal. Por eso se puede generalizar.

#### Solución 12

El parámetro $a$ aparece en una premisa abierta de la que depende $Pa$. No es arbitrario en el sentido requerido por la regla. Con $D=\lbrace 1,2\rbrace $, $I(a)=1$ e $I(P)=\lbrace 1\rbrace $, $Pa$ es verdadera y $\forall xPx$ falsa. La restricción sintáctica impide precisamente esa pérdida semántica de verdad.

### Soluciones razonadas 13–20

#### Solución 13

Sea $v$ una valuación arbitraria. Por $\models\neg B$, tenemos $v(B)=0$. Por $\models A\to B$, tenemos $v(A\to B)=1$. Si $v(A)=1$, el condicional sería falso, contra la hipótesis. Por tanto $v(A)=0$ y $v(\neg A)=1$. Como vale para toda $v$, $\models\neg A$. La prueba usa la definición de tautología y las cláusulas de las conectivas.

#### Solución 14

Es falsa con $A=p$ y $B=\neg p$. La disyunción es tautología; ninguno de los disyuntos lo es. Para refutar una implicación general hay que verificar que sus hipótesis se cumplen y que su conclusión no. Aquí se cumple $\models A\lor B$ y son falsas tanto $\models A$ como $\models B$.

#### Solución 15

Un modelo del conjunto ampliado hace verdaderas todas las premisas y verdadera $\neg A$, es decir, falsa $A$. Es exactamente un contramodelo del argumento. Por eso la ausencia de uno equivale a la ausencia del otro. No se usó completitud: ambas afirmaciones son semánticas. Para el ejemplo, el conjunto relevante es $\lbrace p,p\to q,\neg q\rbrace $. Suponer un modelo obligaría a $p=1$, $q=0$ y $p\to q=1$, combinación imposible.

#### Solución 16

La valuación $p=0,q=1$ satisface las dos premisas. Si el conjunto derivara $\bot$, por corrección esa valuación debería hacer verdadera $\bot$. Imposible. Luego el conjunto es consistente. Dar el modelo y nombrar correctamente el paso por corrección es suficiente; no hace falta producir una lista de todas las fórmulas derivables.

#### Solución 17

Si $\Gamma$ no tuviera modelos, entonces $\Gamma\models\bot$ por vacuidad. Por completitud, $\Gamma\vdash\bot$, contradiciendo la consistencia. Luego tiene modelo. Esta prueba **usa** completitud: es una aplicación o un corolario. Para demostrar completitud mediante existencia de modelos hay que obtener ese resultado de manera independiente, mediante la construcción apropiada.

#### Solución 18

Por completitud fuerte, $\Gamma\vdash A$. Elegí una derivación finita y reuní en $\Gamma_0$ las premisas de $\Gamma$ que esa derivación efectivamente usa. Son finitas y están incluidas en $\Gamma$. La misma derivación prueba $\Gamma_0\vdash A$. Por corrección, $\Gamma_0\models A$. La conclusión conserva la consecuencia, no sólo la inclusión y la finitud.

#### Solución 19

Por extensividad, $Cn(\Gamma)\subseteq Cn(Cn(\Gamma))$. Para la inclusión inversa, si $A$ se deriva de premisas tomadas de $Cn(\Gamma)$, cada una de esas premisas ya se deriva de $\Gamma$. Componiendo las derivaciones por corte, $\Gamma\vdash A$. Entonces $A\in Cn(\Gamma)$. La igualdad describe todas las consecuencias matemáticas, no el conocimiento efectivo de una persona. Un conjunto inicial como $\lbrace p,p\to q\rbrace $ no es cerrado: no contiene literalmente $q$, aunque lo deriva.

#### Solución 20

No se sigue invalidez de una hora de búsqueda. Puede existir una prueba más larga o posterior en la enumeración. Si el argumento es válido, completitud garantiza una prueba finita y la búsqueda exhaustiva terminará encontrándola. Si es inválido, no hay prueba correcta, y esa búsqueda puede continuar indefinidamente. Es un semidecisor, no un decisor total. Que este procedimiento no decida todos los casos no demuestra que ningún otro pueda hacerlo; esa imposibilidad general requiere el teorema de indecidibilidad.

### Simulacro integrador — 60 minutos sugeridos

Distribución orientativa para practicar, sin pretensión de reproducir la extensión ni la calificación oficial. Usá 50 minutos para responder y 10 para revisar signos, cuantificadores y descargas. Si necesitás más tiempo, terminá igualmente y registrá qué parte costó.

#### S1. Definiciones y alcance — 2 puntos orientativos

Definí $\Gamma\models A$ en LP y en LPO, y $\Gamma\vdash A$. Explicá el caso $\Gamma=\varnothing$. Mostrá con un ejemplo por qué satisfacibilidad de una fórmula no implica validez.

#### S2. Contramodelo y corrección — 2 puntos orientativos

Evaluá $\forall x(Px\lor Qx)\models\forall xPx\lor\forall xQx$. Si no vale, construí un contramodelo y explicá qué podés concluir sobre la derivabilidad en un cálculo correcto.

#### S3. Metaprueba — 2 puntos orientativos

Demostrá: si $\Gamma\models A$ y $\Gamma\models B$, entonces $\Gamma\models A\land B$. Indicá qué cambia si reemplazamos ambas hipótesis por «$A$ es satisfacible» y «$B$ es satisfacible».

#### S4. Consistencia — 2 puntos orientativos

Explicá por qué un modelo de $\Gamma$ garantiza su consistencia y qué propiedad se necesita para la dirección inversa. Aplicalo al conjunto $\lbrace p\to q,p\rbrace $ y después al conjunto obtenido al agregar $\neg q$.

#### S5. Compacidad y decidibilidad — 2 puntos orientativos

Probá compacidad mediante corrección, completitud y finitud de pruebas. Explicá por qué el resultado no hace decidible la lógica de primer orden.

### Pauta de corrección del simulacro

#### S1: qué debería contener una respuesta suficiente

En LP se cuantifica sobre todas las valuaciones; en LPO sobre todas las estructuras y, para fórmulas abiertas bajo la convención local, asignaciones comunes. En ambos casos se exige que no haya premisas verdaderas y conclusión falsa. Derivabilidad exige una prueba finita con supuestos abiertos contenidos en $\Gamma$. Sin premisas se obtienen, respectivamente, verdad lógica y teorema. $p$ tiene un modelo con $p=1$ y un caso falso con $p=0$, por lo que no es válida. No se exige reproducir toda la tabla de reglas para definir derivabilidad.

#### S2: contramodelo y consecuencia metateórica

$D=\lbrace 1,2\rbrace $, $I(P)=\lbrace 1\rbrace $, $I(Q)=\lbrace 2\rbrace $. Cada objeto cumple al menos uno de los predicados, así que el universal de la disyunción es verdadero. $\forall xPx$ es falso por 2 y $\forall xQx$ es falso por 1; la disyunción de universales es falsa. Por corrección no existe derivación de la conclusión desde esa premisa. Si sólo se escribió el modelo sin verificar los valores, falta desarrollar la justificación.

#### S3: trabajar con un mismo modelo

Sea $M$ un modelo arbitrario de $\Gamma$. Por la primera hipótesis satisface $A$ y por la segunda satisface $B$. Por la cláusula de conjunción satisface $A\land B$. Entonces $\Gamma\models A\land B$. La variante con mera satisfacibilidad es falsa: $p$ y $\neg p$ son satisfacibles por separado, pero su conjunción no. El error sería confundir dos modelos posiblemente diferentes con un modelo común.

#### S4: las dos direcciones

Modelo a consistencia usa corrección: una prueba de contradicción obligaría al modelo a satisfacer $\bot$. Consistencia a modelo usa completitud, mediante el argumento de vacuidad e inconsistencia de §10 de la guía. $\lbrace p\to q,p\rbrace $ tiene modelo con $p=q=1$ y es consistente. Al agregar $\neg q$, se deriva $q$ por modus ponens y luego $\bot$; el conjunto es inconsistente y, por corrección, insatisfacible.

#### S5: qué no debe faltar

La cadena es consecuencia semántica, derivación por completitud, selección finita de premisas utilizadas, consecuencia semántica desde esas premisas por corrección. Compacidad garantiza soporte finito cuando ya hay consecuencia; no proporciona un algoritmo total para detectar todos los casos negativos de validez en LPO. La búsqueda exhaustiva de pruebas sólo garantiza terminar positivamente cuando existe prueba.

### Cómo decidir qué repasar después

| Dificultad observada | Volvé a | Acción concreta |
| --- | --- | --- |
| Mezclé verdadero, satisfacible y válido | Guía §§2–3 | Escribí los cuantificadores «este», «alguno», «todos» |
| Mi contramodelo vuelve falsa una premisa | Guía §5 | Recalculá cada premisa antes de mirar la conclusión |
| No sé qué suponer en deducción | Guía §6 | Mirá la conectiva principal de la conclusión |
| Invertí corrección y completitud | Guía §9 | Dibujá prueba $\to$ modelos y modelos $\to$ prueba |
| No sé justificar consistencia | Guía §10 | Construí un modelo y explicá el paso por corrección |
| Mi prueba de compacidad salta pasos | Guía §11 | Escribí las cuatro expresiones de la cadena |
| Creo que buscar indefinidamente decide | Guía §12 | Separá explícitamente casos positivos y negativos |

Una respuesta está lista para el parcial cuando podés explicar por qué funciona cada paso esencial, no cuando coincide palabra por palabra con esta solución. Estos criterios son de autoestudio; no modifican tus registros personales de aprendizaje en la plataforma.
