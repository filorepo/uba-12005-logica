# Catálogo de procedimientos · Guía de Lógica

Fuente: [guía de cátedra en Markdown](../../bibliografia/practica/guia_de_ejercicios.md) · [PDF, 80 páginas](../../bibliografia/practica/guia_de_ejercicios.pdf). Apunte de estudio elaborado y revisado el 07/09/2026; no es un solucionario oficial ni una entrega evaluada.

## Cómo usar este catálogo

Primera lectura: recordatorio y herramientas de la ficha rápida → cómo decidir y avanzar → procedimiento → ejemplo → control. Después: tapá el desarrollo y usá sólo la ficha rápida con sus tablas de reglas. Practicá sin mirar, contrastá y anotá **en qué paso** te equivocaste. Repetí con un inciso distinto, no sólo memorizando el resultado anterior.

**Cada ficha se puede consultar de manera independiente junto con su consigna.** Incluye las herramientas que necesita: no presupone que recuerdes las de fichas anteriores. Esa repetición es deliberada. Los enlaces son de ampliación o cotejo, no un sustituto de reglas o definiciones indispensables. Revisión de autosuficiencia: 07/09/2026, segunda edición.

Hay una ficha por cada uno de los **54 ejercicios numerados de la guía**, incluidos los opcionales y los ejercicios de TAUT. Los incisos de un mismo ejercicio comparten procedimiento; se explicitan las variantes relevantes. La numeración «1.2.2.3» significa sección 1.2.2, ejercicio 3, no un inciso nuevo.

En el Markdown de la fuente, el comentario está asociado al encabezado de cada ejercicio. Este documento reúne las mismas explicaciones para leerlas seguidas o copiarlas. Tus resoluciones anteriores siguen en [resolucion.md](resolucion.md), sin sobrescribirlas.

**Límite importante:** tablas proposicionales y evaluación en un modelo finito sí admiten algoritmos terminantes. Reconstruir lenguaje natural requiere interpretación. Buscar demostraciones es una estrategia sistemática; en primer orden no existe un procedimiento general que decida siempre toda validez e invalidez. No te trabaste necesariamente por no haber aprendido una receta.

## Mapa de elección rápida

| La consigna pide… | Empezá por… | Terminás cuando… |
| --- | --- | --- |
| Reconocer argumento | Qué se defiende / con qué razones | Separaste premisas y conclusión |
| Formalizar | Diccionario → alcance → conectiva principal | La retraducción conserva el sentido |
| Ver si es fórmula | Regla de formación desde afuera | Llegaste a átomos admitidos sin residuos |
| Tabla de verdad | $2^n$ filas → subfórmulas | Clasificaste la columna principal |
| Validez proposicional | Premisas 1, conclusión 0 | Encontraste una fila o descartaste todas |
| Demostrar | Meta hacia atrás y premisas hacia adelante | La conclusión queda fuera de supuestos descargados |
| Evaluar modelo | Dominio, nombres, extensiones | Cada cuantificador tiene testigo o recorrido justificado |
| Refutar metateorema | Antecedente verdadero, consecuente falso | Diste fórmulas/modelo que cumplen ambas condiciones |

<span id="erratas-y-convenciones"></span>

## Erratas y convenciones que no conviene memorizar mal

La transcripción conserva lo que dice el PDF. Las siguientes observaciones son editoriales y se aplican al estudiar, no modifican silenciosamente la fuente.

- **Reconocimiento 0.1.2:** la solución rotulada h en p. 28 responde al texto de Priest, que es i en las consignas; falta allí una respuesta específica al pasaje del *Fedón* (h).
- **1.1.1.i:** la clave incluye el contrafáctico sobre Hitler entre los condicionales materiales. Es una simplificación discutible: en su lectura contrafáctica habitual, la verdad no queda fijada sólo por los valores de antecedente y consecuente. Distinguir la respuesta adoptada por la clave de la prueba conceptual de veritativo-funcionalidad.
- **1.3.1.1.c, p. 39:** la tabla es correcta, pero la prosa invierte los ejemplos de filas. La fórmula equivale a $q$: vale 1 cuando $q=1$, no cuando $q=0$.
- **1.3.1.1.m, p. 42:** comprobar por cuenta propia: $\neg(s\to q)\land(p\land\neg(q\to r))$ es contradictoria. El primer conyunto exige $q=0$ y el segundo $q=1$.
- **1.4.3.j, p. 55:** la línea 6 debe introducir la disyunción desde el supuesto $\psi$ de la línea 5, no desde la línea 4. El resultado es válido; está mal la referencia.
- **1.4.4.r, p. 59:** la línea 14 cierra el bloque 10–13 con I→; la referencia impresa «10–14» se incluye a sí misma y debe leerse «10–13».
- **2.4.2, pp. 77–78:** la solución b es un ejercicio adicional que no coincide con los cinco argumentos de §2.2.2.6. Las soluciones c,d,e,f corresponden respectivamente a las consignas b,c,d,e. En la solución c, línea 7, Tb sale por E∧ de **5**, no de 6. En la solución e, líneas 10–12, hay que formar **Sa∧Ea** usando 9 y 8, luego ∃x(Sx∧Ex); recién esa fórmula contradice la premisa 2. Sa∧Pa no produce ese absurdo.
- **2.1.1.l, p. 60:** afirmar «La primera oración contiene un cuantificador» **menciona** un cuantificador; no aplica por eso un cuantificador a individuos. La lista oficial repite esa oración entre las respuestas sin aclarar la distinción.
- **«A menos que» y «siempre y cuando», 1.2.2.4:** el solucionario adopta lecturas bicondicionales en a–c. No convertir eso en una ley universal del castellano: el «a menos que» inclusivo habitual es $\neg q\to p$, y no implica que $p$ y $q$ no puedan darse juntos. Explicitá la lectura y, para este ejercicio, reconocé la convención oficial.
- **Aridad en 2.2.1:** la notación abreviada de esta guía permite imprimir A para predicados de distinta aridad. Así acepta $Aa\land Aaa$ entendiendo dos letras de predicado diferentes. En un lenguaje con A declarado exclusivamente unario, la segunda expresión sería incorrecta. No trasladar una convención a la otra sin indicarlo.
- **Cero como divisor, 2.3.1.2.d:** el dominio incluye 0, pero la nota de la consigna define divisor por división con resto. Adoptar $a\mid b$ como «existe $k$ natural con $b=ak$» da $0\mid0$; exigir divisor no nulo lo excluye. El inciso 6 cambia de resultado. Indicá la convención; no dividas por cero.
- **Primer orden, 2.2.2.7:** la dificultad «rojo como objeto / rojo como predicado» afecta al diccionario elegido. No demuestra una imposibilidad absoluta: una relación «tiene el color» permite una formalización de primer orden; se muestra en su ficha.

No se presume que todo el solucionario carezca de otras erratas. Los controles mecánicos del apunte verifican los ejemplos y resultados señalados; los resultados semánticos no validan por sí solos la correcta aplicación de cada regla de una demostración.

## 0.1-1 | Reconocer argumentos y conclusión principal

### Ficha rápida

**Qué quiere que acepte → por qué → conclusión / razones.** Probá la frase: «El autor sostiene C porque P». Indicadores: «por tanto», «por ello» suelen anunciar conclusión; «porque», «puesto que», «señal de ello» suelen anunciar razones. Son pistas, no detectores infalibles. Una explicación de un hecho ya aceptado no necesariamente intenta probarlo.

<!-- autosuficiencia-v2 -->

#### Vocabulario y criterio de reconocimiento

Un **enunciado** afirma algo que puede ser verdadero o falso. Un **argumento** ofrece uno o más enunciados, las **premisas** (P1, P2…), como razones para aceptar otro, la **conclusión** (C). No son nombres de posiciones en el párrafo: C puede estar al comienzo. Una conclusión intermedia recibe apoyo y luego apoya otra afirmación.

| Pista del texto | Pregunta que debés hacer |
| --- | --- |
| «Por tanto», «de ahí que», «por ello» | ¿Qué afirmación queda defendida por lo anterior? |
| «Porque», «puesto que», «señal de ello» | ¿Qué razón se está ofreciendo y a favor de qué? |
| «Si… entonces…» | ¿Sólo se afirma una condición o además se dan razones para una conclusión? |
| Descripción o relato | ¿Alguien intenta probar algo, o sólo informa lo que pasó? |

**Prueba práctica:** reescribí «P1 y P2; por eso C». Si tenés que inventar un apoyo que el fragmento no ofrece ni presupone razonablemente, no declares un argumento sólo por haber varias oraciones. Una explicación responde por qué sucedió un hecho ya admitido; un argumento intenta justificar que aceptemos una afirmación. La misma palabra «porque» puede aparecer en ambos.

### Cómo decidir y avanzar

**Recorrido completo:** en «Todos desean saber; señal de ello es el amor por las sensaciones», primero aislá C («todos desean saber»). Después reconstruí P («amamos las sensaciones incluso sin utilidad»). «Señal de ello» explica que P se ofrece como apoyo de C. Si el texto luego explica por qué preferimos la vista, separá esa subexplicación del apoyo a C; no conviertas automáticamente la última frase en conclusión principal. Si dudás entre dos candidatas, preguntá cuál se usa para sostener a la otra. Terminá con una respuesta de dos partes: hay/no hay argumento y la evidencia textual de esa decisión. No hace falta usar reglas de deducción natural en este ejercicio.

### Procedimiento

1. Separá las afirmaciones, sin decidir todavía si son verdaderas.
2. Elegí la afirmación que el pasaje intenta defender. Preguntá qué otras afirmaciones se ofrecen para aceptarla.
3. Si ninguna cumple esa función, respondé «no hay argumento» y explicá qué hace el texto.
4. Si hay apoyo, escribí las razones como P1, P2… y la tesis como C. Si una afirmación recibe apoyo y luego apoya otra, es conclusión intermedia.
5. Volvé al texto: no agregues una conclusión más ambiciosa ni confundas posición con función. C puede aparecer primero.

### Ejemplos y control

**a, Aristóteles:** C = los hombres desean por naturaleza saber. El amor por las sensaciones, aun sin utilidad, se ofrece como señal. «Señal de ello» remite a la tesis anterior. **c, Marx:** «por ello» introduce que la solución no es tarea exclusiva del conocimiento. **b:** la clave oficial toma como conclusión que las grandes cosas del pasado ya no despiertan el mismo ardor; el cierre metafórico resume esa situación. **d, Sarmiento:** la clave lo trata como exposición explicativa, no como argumento a reconstruir.

**Respuesta mínima de examen:** «Sí. C: … Las afirmaciones … se ofrecen como razones». Detectar un argumento **no** implica que sea deductivamente válido. Fuente de contraste: PDF pp. 3–4 y 27.

## 0.1-2 | Reconstruir premisas y juzgar validez informal

### Ficha rápida

**Reconstruí → suponé todas las premisas verdaderas → intentá negar C.** Si podés mantenerlas sin C, falta apoyo deductivo. Una premisa tácita debe rotularse como tácita; una premisa falsa no vuelve inválida la forma.

<!-- autosuficiencia-v2 -->

#### Vocabulario y criterio de reconocimiento

Un **enunciado** afirma algo que puede ser verdadero o falso. Un **argumento** ofrece uno o más enunciados, las **premisas** (P1, P2…), como razones para aceptar otro, la **conclusión** (C). No son nombres de posiciones en el párrafo: C puede estar al comienzo. Una conclusión intermedia recibe apoyo y luego apoya otra afirmación.

| Pista del texto | Pregunta que debés hacer |
| --- | --- |
| «Por tanto», «de ahí que», «por ello» | ¿Qué afirmación queda defendida por lo anterior? |
| «Porque», «puesto que», «señal de ello» | ¿Qué razón se está ofreciendo y a favor de qué? |
| «Si… entonces…» | ¿Sólo se afirma una condición o además se dan razones para una conclusión? |
| Descripción o relato | ¿Alguien intenta probar algo, o sólo informa lo que pasó? |

**Prueba práctica:** reescribí «P1 y P2; por eso C». Si tenés que inventar un apoyo que el fragmento no ofrece ni presupone razonablemente, no declares un argumento sólo por haber varias oraciones. Una explicación responde por qué sucedió un hecho ya admitido; un argumento intenta justificar que aceptemos una afirmación. La misma palabra «porque» puede aparecer en ambos.

#### Definiciones que permiten decidir

**Verdad/falsedad** se predican de enunciados. **Validez/invalidez**, de argumentos: es válido cuando no hay una situación que haga verdaderas todas sus premisas y falsa su conclusión. Un **contraejemplo** es justamente esa situación; no sirve uno que falsee una premisa. **Sólido** significa válido y con premisas verdaderas. **Premisa tácita** es una razón no escrita que se propone reconstruir; agregala rotulada, nunca como si estuviese en el texto.

| Premisas todas verdaderas | Conclusión | ¿Compatible con validez? |
| --- | --- | --- |
| Sí | Verdadera | Sí, pero este caso solo no prueba validez |
| Sí | Falsa | No: es un contraejemplo |
| No | Verdadera | Sí |
| No | Falsa | Sí |

Ejemplo: «Si llueve, la calle se moja; llueve; luego se moja» conserva verdad. «Si llueve, se moja; está mojada; luego llueve» no: pudo mojarla un camión regador sin lluvia. Las premisas de este segundo argumento serían verdaderas y su conclusión falsa. **P→Q** se lee «si P, entonces Q»; **¬P**, «no P»; **P∧Q**, «P y Q»; **P∨Q**, «P o Q, o ambos».

### Cómo decidir y avanzar

**Cómo controlar un puente:** «Todos los A son B; c es A; luego c es B» no deja excepción. «Todos los A son B; c es B; luego c es A» sí: alguien puede ser B por otra razón. En Aquino, asumí H («ahora hay algo»). Si B («hubo un momento sin nada») implicara ¬H, B no puede mantenerse junto con H. Si A implica B, tampoco A puede mantenerse: concluís ¬A. Ésa es la cadena que el esquema reconstruido hace válida; por separado preguntás si el autor justificó realmente A→B.

**Cuando el texto no alcanza:** escribí «P1…, P2…; C…; falta justificar el paso de … a …». En el caso del padre, dos personas diferentes pueden ser ambas padres: ése es un contraejemplo al puente, no una disputa sobre quiénes fueron históricamente. No se exige demostrar con símbolos todos los fragmentos; sí explicitar por qué el apoyo alcanza o dónde deja de alcanzar.

### Procedimiento

1. Separá definiciones, premisas y conclusión. Conservá cuantificadores como «todos», «alguno», «nunca».
2. Escribí el argumento en orden P1…Pn / C. Identificá cambios de significado.
3. Buscá un caso donde las premisas reconstruidas sean verdaderas y C falsa. Si existe, explicitalo.
4. Si falta un puente, escribí «sería válido agregando…», no «el autor probó…».
5. Separá validez de aceptabilidad de las premisas. «Parece válido» en esta consigna no exige inventar una prueba formal completa.

### Ejemplos y variantes

**a, Aquino:** con A = todo puede no existir, B = hubo un momento sin nada y H = ahora hay algo, la reconstrucción $A\to B$, $B\to\neg H$, $H$ permite $\neg A$. Pero «cada cosa falta en algún momento» no basta por sí solo para «hay un momento donde faltan todas»: ese puente requiere defensa.

**b:** extraer las condiciones de pacto y su ausencia en las bestias. **c:** distinguir ser diferente de **una persona que es padre** de no poseer la propiedad de padre; la clave vuelve válido el esquema introduciendo un puente muy discutible. **d–e, Kant:** detectar los puentes que la conclusión necesita. **f:** no confundir pregunta retórica con ausencia de conclusión. **g:** separar «primera causa» de su identificación con Dios. **h, Fedón:** explicitar «el alma no admite la muerte» y el puente hacia imperecibilidad; inmortal e imperecedero no se identifican sin más. **i, Priest:** reconstruir el argumento sobre comprensión/contenido; en la clave está mal rotulado como h. Fuente: pp. 4–6, 27–28.

## 0.2-a | Validez, verdad y solidez

### Ficha rápida

**Válido = nunca premisas todas V y conclusión F. Sólido = válido + premisas de hecho V.** La única combinación prohibida para un argumento válido es V/F. Tener V/V no demuestra validez.

<!-- autosuficiencia-v2 -->

#### Definiciones que permiten decidir

**Verdad/falsedad** se predican de enunciados. **Validez/invalidez**, de argumentos: es válido cuando no hay una situación que haga verdaderas todas sus premisas y falsa su conclusión. Un **contraejemplo** es justamente esa situación; no sirve uno que falsee una premisa. **Sólido** significa válido y con premisas verdaderas. **Premisa tácita** es una razón no escrita que se propone reconstruir; agregala rotulada, nunca como si estuviese en el texto.

| Premisas todas verdaderas | Conclusión | ¿Compatible con validez? |
| --- | --- | --- |
| Sí | Verdadera | Sí, pero este caso solo no prueba validez |
| Sí | Falsa | No: es un contraejemplo |
| No | Verdadera | Sí |
| No | Falsa | Sí |

Ejemplo: «Si llueve, la calle se moja; llueve; luego se moja» conserva verdad. «Si llueve, se moja; está mojada; luego llueve» no: pudo mojarla un camión regador sin lluvia. Las premisas de este segundo argumento serían verdaderas y su conclusión falsa. **P→Q** se lee «si P, entonces Q»; **¬P**, «no P»; **P∧Q**, «P y Q»; **P∨Q**, «P o Q, o ambos».

### Cómo decidir y avanzar

**Cómo fabricar ejemplos:** para una forma válida usá «P; luego P». Si P es «2+2=5», tenés premisa y conclusión falsas sin perder validez. Para una forma inválida usá «P; luego Q», sin relación inferencial: aunque elijas P y Q verdaderas de hecho, el patrón admite otra situación P verdadera/Q falsa. Para «un argumento válido con conclusión falsa…», intentá que todas sus premisas sean verdaderas: obtendrías justamente el caso prohibido; por eso al menos una debe ser falsa. La respuesta de examen no es sólo V/F: añadí la definición aplicada o el ejemplo que prueba la posibilidad.

### Procedimiento

1. Identificá si la frase habla de un caso real o de todos los casos posibles.
2. Para «puede», alcanza un ejemplo; para «debe», buscá una excepción.
3. Aplicá la definición, no tu impresión sobre el contenido.

### Ejemplos y control

$p\therefore p$ es válido aunque p sea falsa: premisa y conclusión F. $p\therefore q$ es inválido aunque de hecho ambas sean V: la valuación p=1, q=0 refuta su forma. De un argumento válido con conclusión falsa se infiere que **al menos una** premisa es falsa; no que todas lo sean.

**Clave de autocontrol 1–10:** V, V, F, V, V, F, V, F, V, V. Explicá cada una por la combinación permitida o prohibida. Coincide con pp. 28–29.

## 1.1-1 | Reconocer conectivas veritativo-funcionales

### Ficha rápida

**Mismos valores de las partes → ¿mismo valor del todo?** Si no alcanza con V/F, la construcción no es veritativo-funcional. «Cree», «sabe», «necesariamente», causas y contrafácticos requieren más información.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Prueba comparativa:** fijá que p y q sean verdaderas. El valor de p∧q queda fijado en verdadero por la tabla; no importa quién lo diga. En cambio, «José cree que p» puede ser verdadera si José lo cree y falsa si no, aunque p siga siendo verdadera en ambos casos. Su verdad depende también de la creencia, no sólo de p. Eso muestra qué significa «no veritativo-funcional». Contá tipos de operaciones, no cada aparición del mismo signo: «ni p ni q» emplea negación y conjunción. En una respuesta discutible como el contrafáctico, distinguí la lectura literal de la simplificación adoptada por la clave.

### Procedimiento

1. Buscá una operación que una o modifique enunciados completos.
2. Preguntá si conocer sólo sus valores permite calcular el resultado.
3. Si lo permite, identificá la conectiva; si no, explicá qué falta: creencias, modalidad, causa, situación contrafáctica.

### Ejemplo y control

**d:** «Ni somos amigos ni enemigos»: $\neg p\land\neg q$. Fijados p y q, queda fijado el todo. **a:** de que la Tierra tenga o no cierta edad no se sigue qué piensa José. **h:** «Argentina ganará únicamente si vuelve Bielsa» se trabaja como condicional material. **j:** «cuando y solamente cuando» expresa bicondicional. La clave selecciona d, h, i y j (p. 29), pero **i es un caso discutible**: «si Hitler hubiera sido juzgado…» tiene lectura contrafáctica, no determinada por V/F de las partes. Aclarar esta salvedad en vez de memorizar «todo si es material». **g** tampoco equivale simplemente a una conjunción: que dos hechos ocurran no establece causalidad.

## 1.1-2 | Autorreferencia y paradojas bivalentes

### Ficha rápida

**Poné una variable por oración → traducí lo que dice → exigí consistencia.** Si la oración dice que ella es falsa, no elijas arbitrariamente F: eso la vuelve verdadera.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**No necesitás álgebra avanzada:** hacé dos pruebas para cada oración autorreferente. Supongamos que vale 1; calculá qué valor tendría lo que dice. Si da 0, descartá esa asignación. Repetí empezando con 0. Si ninguna asignación coincide con su propio contenido, no hay valor bivalente coherente.

**a:** si vale 1, dice que ella es falsa y que 2+2=4: 0∧1=0, contradicción. Si vale 0, su contenido da 1∧1=1: también contradicción. **g:** si vale 0, «ella es falsa y 2+2=5» da 1∧0=0: ahora sí coincide. Para referencias cruzadas c/d probá las cuatro parejas 11,10,01,00 y exigí que ambas ecuaciones se cumplan a la vez. Esta imposibilidad no crea un tercer valor por sí sola: la consigna pide indicar cuándo la asignación solicitada no puede hacerse.

### Procedimiento

1. Llamá $v_1,\ldots,v_8$ a sus valores. Las referencias «oración 1» corresponden a a, «2» a b, etc.
2. Usá que 2+2=4 es V y 2+2=5 es F.
3. Resolvé las ecuaciones booleanas. Una solución debe dar a cada oración el mismo valor que resulta de evaluar su contenido.

### Ejemplos y control

**a:** $v_1=\neg v_1\land1=\neg v_1$: imposible. **c–d:** $v_3=\neg v_4$ y $v_4=v_3$: tampoco admiten solución conjunta. **g:** $v_7=\neg v_7\land0=0$: F es consistente. **h:** $v_8=\neg v_8\lor1=1$: V es consistente. **e:** $v_5=(v_5\to\neg v_5)$ vuelve a exigir $v_5=\neg v_5$. **f** se incluye a sí misma: si es V, afirma que ninguna es V; si es F y las anteriores se consideran F, vuelve a resultar V. El conjunto completo no admite una valuación bivalente coherente; no ocultar esto asignando valores sin justificación. Fuente: pp. 7 y 29.

## 1.2.1-1 | Fórmulas bien formadas y árboles

### Ficha rápida

**Átomo / ¬A / (A conectiva B).** Buscá la operación principal y repetí en sus partes. La negación tiene un hijo; las binarias, dos. En este ejercicio sólo se permite omitir los paréntesis **externos de binarias**.

<!-- autosuficiencia-v2 -->

#### Gramática y algoritmo de lectura

**LP** es lógica proposicional. Una letra como p es una fórmula atómica. Si A y B son fórmulas, también lo son ¬A y (A∧B), (A∨B), (A→B), (A↔B). Nada más es fórmula salvo por repetir estas construcciones un número finito de veces. A/B son casilleros para fórmulas, no nuevos símbolos de la consigna.

Para reconocer la principal, recorré la cadena llevando un contador: «(» suma 1 y «)» resta 1. Dentro de un par exterior, la conectiva que separa ambos componentes está en profundidad 1; si omitiste ese par exterior permitido, está en profundidad 0. Nunca cortes por una conectiva más interna. Dos conectivas binarias competidoras al mismo nivel requieren paréntesis: en este ejercicio no inventes una precedencia para repararlas.

Si no hay binaria externa y la expresión empieza con ¬, el resto debe ser una fórmula. Aplicá el mismo control al resto. Por eso ¬p∧q tiene principal ∧, no ¬. **Subfórmula** es la fórmula de un nodo del árbol, incluido el nodo raíz: no cualquier fragmento de letras. Un árbol tiene un hijo para ¬, dos para una binaria y ninguno para un átomo. Paréntesis balanceados solos no garantizan buena formación.

### Cómo decidir y avanzar

**Ejemplo trabajado h:** en p∨(¬p→q), el ∨ está fuera de los paréntesis y el → dentro: la raíz se divide en p y (¬p→q). Dentro del segundo hijo, → divide ¬p y q. ¬p se divide en p. Ya todos los extremos son letras: la construcción termina correctamente.

- p∨(¬p→q)
    - p
    - ¬p→q
        - ¬p
            - p
        - q

**Criterio de rechazo:** si una rama termina en una expresión que no es letra ni se obtiene por alguna regla de formación, indicá exactamente esa rama. En (p) el único par rodea una letra, operación no autorizada por esta gramática estricta. En el inciso m, en cambio, el contador ya detecta un cierre faltante. No confundas dos motivos distintos de mala formación.

### Procedimiento

1. Comprobá paréntesis balanceados. Es necesario, no suficiente.
2. Si es una letra, terminaste. Si empieza con ¬, comprobá que el resto sea fórmula.
3. Si es binaria, separá exactamente dos fórmulas por una conectiva a profundidad externa.
4. Dibujá la fórmula arriba y sus componentes debajo; descendé hasta letras. No agregues paréntesis para reparar lo que te piden clasificar.

### Ejemplos y control

**h:** $p\lor(\neg p\to q)$ tiene hijos p y $(\neg p\to q)$; éste tiene ¬p y q; ¬p tiene p. **b, (p):** no es fórmula bajo la gramática estricta de la consigna. **g:** $(p\lor q\lor r)$ no especifica una única aplicación binaria. **m:** falta un paréntesis de cierre. **i:** los paréntesis alrededor de una negación son redundantes pero no están autorizados en esta gramática.

**Control a–ñ:** sí, no, sí, no, sí, sí, no, sí, no, sí, sí, sí, no, sí, sí. Las convenciones abreviadas de p. 79 no deben borrar la exigencia particular de este ejercicio. Fuente: pp. 7–8, 29–32.

## 1.2.2-1 | Formalizar enunciados proposicionales

### Ficha rápida

**Diccionario positivo → bloques → conectiva principal → retraducción.** «Pero/aunque» = ∧; «ni A ni B» = ¬A∧¬B; «no ambos» = ¬(A∧B), que es distinto.

| Castellano | Esqueleto |
| --- | --- |
| A y B; A pero B | $A\land B$ |
| A o B, sentido inclusivo | $A\lor B$ |
| Si A, B | $A\to B$ |
| A si y sólo si B | $A\leftrightarrow B$ |
| No es cierto que A | $\neg A$ |

<!-- autosuficiencia-v2 -->

#### Diccionario y reglas de traducción

Elegí una letra por afirmación simple: p = «llueve», q = «salgo». Conservá su significado y tiempo verbal. No hagas p = «no llueve» si después vas a agregar otra negación sin darte cuenta. A y B en los moldes pueden ser bloques complejos.

| Expresión | Forma |
| --- | --- |
| No A / es falso que A | ¬A |
| A y B / A pero B / A aunque B | A∧B |
| A o B (inclusivo) | A∨B |
| O A o B, pero no ambos | (A∨B)∧¬(A∧B) |
| Ni A ni B | ¬A∧¬B |
| No ambos | ¬(A∧B) |
| Si A, B / B si A / A es suficiente para B | A→B |
| A sólo si B / B es necesaria para A | A→B |
| A si y sólo si B | A↔B |

La flecha va de **condición suficiente a condición necesaria**. A→B no dice B→A ni afirma A. Su único caso falso es A verdadero y B falso. ¬ cambia el valor, ∧ exige ambos, ∨ al menos uno, ↔ valores iguales.

**Alcance:** agregá paréntesis para mostrar qué grupo niega ¬ y qué oración entera ocupa cada lado de →. En LP, cuantificaciones y relaciones internas quedan dentro de los átomos; no introduzcas todavía ∀/∃. «Porque», «cree que» y relaciones entre personas no son automáticamente conectivas veritativo-funcionales.

### Cómo decidir y avanzar

**Del castellano a la fórmula, paso a paso:** en «no es cierto que Martín y Susana sean cordobeses», escribí p = Martín es cordobés y q = Susana es cordobesa. El grupo interno «p y q» da p∧q. El «no es cierto que» niega ese grupo completo: ¬(p∧q). No cambies después a ¬p∧¬q: eso exigiría que ninguno fuera cordobés. Para comprobar la diferencia, tomá Martín sí/Susana no: la primera fórmula resulta verdadera y la segunda falsa.

En los ejemplos abreviados k y o, asigná p,q,r,s a los cuatro enunciados simples en el orden en que aparecen en cada inciso; escribí sus frases completas antes de operar. Un átomo puede ser una oración larga: no desarmes «veo un tigre feroz» como si «feroz» fuera por sí solo algo verdadero o falso.

### Procedimiento y ejemplos

1. Asigná una letra a cada afirmación simple relevante. No una letra por palabra.
2. Encerrá en castellano los grupos unidos por «si… entonces» o negados en conjunto.
3. Reemplazá desde adentro hacia afuera. Conservá el mismo diccionario hasta terminar.
4. Leé de nuevo la fórmula en castellano y buscá un caso donde difiera del original.

**g:** p = Martín es cordobés, q = Susana es cordobesa: $\neg(p\land q)$. **h:** $\neg p\land\neg q$. Si sólo Martín es cordobés, g es V pero h F: prueba concreta de que no son intercambiables. **i:** p = obtiene beca, q = se queda, r = viaja: $(p\to q)\land(\neg p\to r)$. **k:** $(p\lor q)\to(r\land s)$. **o:** $(p\land q)\to(r\to s)$. En a–b conservá la descripción completa: «feroz» no es por sí sola otra oración. En c sí hay dos afirmaciones coordinadas: «la lluvia cae lentamente» y «la lluvia cae suavemente», de modo que la clave usa p∧q. Fuente: pp. 8–9, 32–34.

## 1.2.2-2 | Dirección del condicional

### Ficha rápida

**Suficiente → necesaria.** «A si B» = B→A; «A sólo si B» = A→B. La posición en la frase no decide la dirección.

<!-- autosuficiencia-v2 -->

#### Diccionario y reglas de traducción

Elegí una letra por afirmación simple: p = «llueve», q = «salgo». Conservá su significado y tiempo verbal. No hagas p = «no llueve» si después vas a agregar otra negación sin darte cuenta. A y B en los moldes pueden ser bloques complejos.

| Expresión | Forma |
| --- | --- |
| No A / es falso que A | ¬A |
| A y B / A pero B / A aunque B | A∧B |
| A o B (inclusivo) | A∨B |
| O A o B, pero no ambos | (A∨B)∧¬(A∧B) |
| Ni A ni B | ¬A∧¬B |
| No ambos | ¬(A∧B) |
| Si A, B / B si A / A es suficiente para B | A→B |
| A sólo si B / B es necesaria para A | A→B |
| A si y sólo si B | A↔B |

La flecha va de **condición suficiente a condición necesaria**. A→B no dice B→A ni afirma A. Su único caso falso es A verdadero y B falso. ¬ cambia el valor, ∧ exige ambos, ∨ al menos uno, ↔ valores iguales.

**Alcance:** agregá paréntesis para mostrar qué grupo niega ¬ y qué oración entera ocupa cada lado de →. En LP, cuantificaciones y relaciones internas quedan dentro de los átomos; no introduzcas todavía ∀/∃. «Porque», «cree que» y relaciones entre personas no son automáticamente conectivas veritativo-funcionales.

### Cómo decidir y avanzar

**Prueba del caso prohibido:** «Apruebo sólo si saco más de 4» prohíbe aprobar sin sacar más de 4. Con p = saco más de 4 y q = apruebo, se prohíbe q=1,p=0; ésa es exactamente la fila falsa de q→p. «Apruebo si saco más de 4» prohíbe, en cambio, p=1,q=0: p→q.

Para «necesaria y suficiente», escribí primero las dos direcciones y luego abreviá con ↔. No decidas por cuál frase aparece primero ni por lo que sabés del reglamento de aprobación: el procedimiento se aplica a las condiciones que expresa el enunciado del ejercicio.

### Procedimiento

1. Subrayá qué condición alcanza para obtener qué resultado.
2. Dibujá la flecha desde lo suficiente hacia lo necesario.
3. Controlá el único caso prohibido: antecedente V y consecuente F.

### Ejemplos y control

Diccionario dado: p = saco más de 4, q = apruebo. **b:** «Apruebo si saco más de 4»: p→q. **c:** «Apruebo sólo si saco más de 4»: q→p. **j:** «Para que saque más de 4, es suficiente que apruebe»: q→p.

**Clave a–j:** p→q; p→q; q→p; p↔q; q→p; p→q; q→p; q→p; p↔q; q→p. No cambies la consigna porque sepas cómo se aprueba realmente una materia: esto prueba traducción, no reglamentos. Fuente: pp. 9 y 34.

## 1.2.2-3 | Condicionales complejos y anidados

### Ficha rápida

**Primero delimitá qué oración entera es suficiente/necesaria.** En «si A, B sólo si C», la fórmula es A→(B→C), no (A→B)→C.

<!-- autosuficiencia-v2 -->

#### Diccionario y reglas de traducción

Elegí una letra por afirmación simple: p = «llueve», q = «salgo». Conservá su significado y tiempo verbal. No hagas p = «no llueve» si después vas a agregar otra negación sin darte cuenta. A y B en los moldes pueden ser bloques complejos.

| Expresión | Forma |
| --- | --- |
| No A / es falso que A | ¬A |
| A y B / A pero B / A aunque B | A∧B |
| A o B (inclusivo) | A∨B |
| O A o B, pero no ambos | (A∨B)∧¬(A∧B) |
| Ni A ni B | ¬A∧¬B |
| No ambos | ¬(A∧B) |
| Si A, B / B si A / A es suficiente para B | A→B |
| A sólo si B / B es necesaria para A | A→B |
| A si y sólo si B | A↔B |

La flecha va de **condición suficiente a condición necesaria**. A→B no dice B→A ni afirma A. Su único caso falso es A verdadero y B falso. ¬ cambia el valor, ∧ exige ambos, ∨ al menos uno, ↔ valores iguales.

**Alcance:** agregá paréntesis para mostrar qué grupo niega ¬ y qué oración entera ocupa cada lado de →. En LP, cuantificaciones y relaciones internas quedan dentro de los átomos; no introduzcas todavía ∀/∃. «Porque», «cree que» y relaciones entre personas no son automáticamente conectivas veritativo-funcionales.

### Cómo decidir y avanzar

**Ejemplo m:** p = venero al Diablo, q = venero a Dios, r = iré al infierno. La condición interior «si venero a Dios, iré al infierno» es q→r. La condición exterior toma todo eso como resultado: p→(q→r). No obtenés (p→q)→r, que dice que un condicional entero es suficiente para r.

**Ejemplo n:** mantené p y q, pero ahora r = iré al cielo. «Iré al cielo sólo si venero a Dios» se traduce r→q. Anteponer «si venero al Diablo» produce p→(r→q). En ñ: p = Martín viaja en bicicleta; q = el tiempo se lo permite; r = viaja en auto; s = el auto tiene nafta. El «pero» une dos condicionales, no sus antecedentes: (q→p)∧(¬q→(r→s)). Ése es el método de sustituir un bloque completo y volver a abrirlo.

### Procedimiento y ejemplos

1. Sustituí cada bloque largo por una etiqueta provisional A, B, C.
2. Traducí el esqueleto con «suficiente → necesaria».
3. Abrí los bloques que tengan otras conectivas y encerrá cada reemplazo entre paréntesis.
4. Retraducí comprobando la dirección de **cada** flecha.

**h:** b = consigue beca, i = insistimos, a = Alonso se queda: $a\to(b\lor i)$. **i:** r = se recibe, b = gana beca, t = renuncia: $(b\land t)\to r$. **k:** p = argumento bueno, q = Dios existe, r = es el ente más perfecto: $p\to(r\to q)$. **m:** $p\to(q\to r)$. **n:** $p\to(r\to q)$, con el diccionario correspondiente. **ñ:** $(q\to p)\land(\neg q\to(r\to s))$ como en la solución.

«Todos», «alguna chica» y «algunos» quedan dentro de átomos en LP: no introduces todavía ∀/∃. En l hay ambigüedad de alcance del «si» final; la clave toma $(p\lor q)\land(t\to(r\land\neg s))$. Explicitar el alcance es parte de resolver. Fuente: pp. 9–10, 34–36.

## 1.2.2-4 | Traducciones difíciles y trampas del castellano

### Ficha rápida

**No traduzcas palabras aisladas.** Decidí primero si conectan proposiciones, si hay relación recíproca, exclusión o contexto de creencia. Anotá las lecturas ambiguas.

<!-- autosuficiencia-v2 -->

#### Diccionario y reglas de traducción

Elegí una letra por afirmación simple: p = «llueve», q = «salgo». Conservá su significado y tiempo verbal. No hagas p = «no llueve» si después vas a agregar otra negación sin darte cuenta. A y B en los moldes pueden ser bloques complejos.

| Expresión | Forma |
| --- | --- |
| No A / es falso que A | ¬A |
| A y B / A pero B / A aunque B | A∧B |
| A o B (inclusivo) | A∨B |
| O A o B, pero no ambos | (A∨B)∧¬(A∧B) |
| Ni A ni B | ¬A∧¬B |
| No ambos | ¬(A∧B) |
| Si A, B / B si A / A es suficiente para B | A→B |
| A sólo si B / B es necesaria para A | A→B |
| A si y sólo si B | A↔B |

La flecha va de **condición suficiente a condición necesaria**. A→B no dice B→A ni afirma A. Su único caso falso es A verdadero y B falso. ¬ cambia el valor, ∧ exige ambos, ∨ al menos uno, ↔ valores iguales.

**Alcance:** agregá paréntesis para mostrar qué grupo niega ¬ y qué oración entera ocupa cada lado de →. En LP, cuantificaciones y relaciones internas quedan dentro de los átomos; no introduzcas todavía ∀/∃. «Porque», «cree que» y relaciones entre personas no son automáticamente conectivas veritativo-funcionales.

### Cómo decidir y avanzar

**Cómo elegir una lectura sin inventarla:** separá lo que el texto afirma de lo que sólo suponés por contexto. «Comeremos knishes, a menos que comamos varénikes» admite lectura inclusiva: si no comemos varénikes, comeremos knishes, ¬q→p. La clave toma la más fuerte p↔¬q, que además excluye comer ambos. Probá p=q=1: la primera fórmula es verdadera y la segunda falsa. Esa fila identifica exactamente qué contenido agrega la lectura fuerte.

En «respectivamente», primero hacé los pares: condición p con resultado r, condición q con resultado s; después uní ambos condicionales. En los contextos de creencia/causa, no cambies la afirmación interna por otra equivalente suponiendo que el sujeto también cree esa equivalencia. Tu entrega debe indicar diccionario y, cuando haga falta, la lectura elegida.

### Procedimiento y variantes

1. Probá si los términos unidos pueden formar dos afirmaciones independientes con el mismo sentido.
2. Separá «no ambos», «ninguno» y «exactamente uno».
3. En «respectivamente», emparejá cada condición con su resultado.
4. Contrastá con la lectura del solucionario, sin presentarla como la única posible fuera del ejercicio.

**e:** «Luisana y Michael son novios» se trata como un átomo, no como dos afirmaciones independientes. **f:** se quieren mutuamente sí permite $p\land q$ con p = ella lo quiere y q = él la quiere. **j:** $(p\land q)\lor(\neg p\land\neg q)$, equivalente a p↔q. **m:** «si p o q, entonces r o s respectivamente» requiere $(p\to r)\land(q\to s)$, no sólo una flecha entre disyunciones. **n:** la clave adopta disyunción inclusiva para «roja o azul». Si justificás una lectura exclusiva, el bloque sería $(r\lor a)\land\neg(r\land a)$; conservar además el segundo condicional. No añadir exclusión sin avisar.

En a–c la clave usa ↔ para «siempre y cuando»/«a menos que». Recordá la advertencia editorial inicial: justificar lectura fuerte; no aprender que toda excepción lingüística es un bicondicional. Fuente: pp. 10, 36–38.

## 1.2.2-5 | Formalizar argumentos completos

### Ficha rápida

**Una fórmula por premisa; conclusión separada.** No juntes todo con ∧ como si fuera un enunciado. Formalizar no obliga a que el argumento sea válido.

<!-- autosuficiencia-v2 -->

#### Vocabulario y criterio de reconocimiento

Un **enunciado** afirma algo que puede ser verdadero o falso. Un **argumento** ofrece uno o más enunciados, las **premisas** (P1, P2…), como razones para aceptar otro, la **conclusión** (C). No son nombres de posiciones en el párrafo: C puede estar al comienzo. Una conclusión intermedia recibe apoyo y luego apoya otra afirmación.

| Pista del texto | Pregunta que debés hacer |
| --- | --- |
| «Por tanto», «de ahí que», «por ello» | ¿Qué afirmación queda defendida por lo anterior? |
| «Porque», «puesto que», «señal de ello» | ¿Qué razón se está ofreciendo y a favor de qué? |
| «Si… entonces…» | ¿Sólo se afirma una condición o además se dan razones para una conclusión? |
| Descripción o relato | ¿Alguien intenta probar algo, o sólo informa lo que pasó? |

**Prueba práctica:** reescribí «P1 y P2; por eso C». Si tenés que inventar un apoyo que el fragmento no ofrece ni presupone razonablemente, no declares un argumento sólo por haber varias oraciones. Una explicación responde por qué sucedió un hecho ya admitido; un argumento intenta justificar que aceptemos una afirmación. La misma palabra «porque» puede aparecer en ambos.

#### Diccionario y reglas de traducción

Elegí una letra por afirmación simple: p = «llueve», q = «salgo». Conservá su significado y tiempo verbal. No hagas p = «no llueve» si después vas a agregar otra negación sin darte cuenta. A y B en los moldes pueden ser bloques complejos.

| Expresión | Forma |
| --- | --- |
| No A / es falso que A | ¬A |
| A y B / A pero B / A aunque B | A∧B |
| A o B (inclusivo) | A∨B |
| O A o B, pero no ambos | (A∨B)∧¬(A∧B) |
| Ni A ni B | ¬A∧¬B |
| No ambos | ¬(A∧B) |
| Si A, B / B si A / A es suficiente para B | A→B |
| A sólo si B / B es necesaria para A | A→B |
| A si y sólo si B | A↔B |

La flecha va de **condición suficiente a condición necesaria**. A→B no dice B→A ni afirma A. Su único caso falso es A verdadero y B falso. ¬ cambia el valor, ∧ exige ambos, ∨ al menos uno, ↔ valores iguales.

**Alcance:** agregá paréntesis para mostrar qué grupo niega ¬ y qué oración entera ocupa cada lado de →. En LP, cuantificaciones y relaciones internas quedan dentro de los átomos; no introduzcas todavía ∀/∃. «Porque», «cree que» y relaciones entre personas no son automáticamente conectivas veritativo-funcionales.

### Cómo decidir y avanzar

**Formato de entrega:** P1: fórmula; P2: fórmula; …; C: fórmula, debajo de una barra o precedida por «∴» (por tanto). El separador del argumento no es la conectiva →: no estás afirmando un solo condicional, sino distinguiendo razones de tesis.

**Ejemplo b explicado:** «no puedo rechazar…» es ¬p. La premisa ¬p→q dice que si esa situación se da, pienso. Como además tengo ¬p, obtengo q. La otra premisa q→r y el q obtenido permiten r. Esta regla se llama **modus ponens**: de A→B y A, B. La mención sólo verifica la reconstrucción; la consigna principal pide formalizar. En a, a = estudia Anatomía, m = se recibe de médica y t = va al teatro: no conviertas una condición sobre a∧m en una condición sobre m solo.

### Procedimiento

1. Buscá C mediante «por tanto» y la función del pasaje.
2. Recogé todas las razones, incluso si aparecen después de C.
3. Armá un solo diccionario para el argumento entero.
4. Traducí cada enunciado y escribí P1, P2… / C; recién después investigá validez si te lo piden.

### Ejemplo y control

**b:** p = puedo rechazar la idea de que pienso, q = pienso, r = existo. Premisas: $\neg p\to q$, $q\to r$, $\neg p$. Conclusión: r. La cadena se comprueba con dos modus ponens.

**a:** si el texto sólo da $(a\land m)\to\neg t$ y t, no permite concluir ¬m: a=0, m=1, t=1 hace verdaderas las premisas y falsa la conclusión. No “arregles” la traducción para obtener validez. **c:** la conclusión está al comienzo. **d:** «San Lorenzo no tiene chance» no es literalmente «Vélez gana» sin una interpretación contextual; explicitala. **e:** separá la disyunción inicial, el condicional y «nunca me entendés». Fuente: pp. 10 y 38.

## 1.3.1-1 | Tablas de verdad y clasificación

### Ficha rápida

**n letras → $2^n$ filas → columnas de adentro afuera → mirar la principal.** Todas 1 = tautología; todas 0 = contradicción; mezcla = contingencia.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Dónde va cada cálculo:** para ¬((p↔p)→¬q), prepará columnas p, q, p↔p, ¬q, (p↔p)→¬q y negación final. En la fila p=0,q=1: p↔p=1 porque 0=0; ¬q=0; 1→0=0; negar ese resultado da 1. En p=0,q=0, los últimos tres valores son 1,1,0: la final da 0. Tener esas dos filas ya prueba contingencia, aunque la consigna además exige completar toda la tabla. Para cuatro letras, el mismo procedimiento da 16 filas; no se agrega una nueva regla de cálculo.

### Procedimiento y ejemplo

1. Ordená letras p,q,r,s. Para tres letras, p alterna cada 4 filas, q cada 2, r cada 1.
2. Escribí columnas para las subfórmulas. Evaluá ¬ intercambiando 0/1; las binarias con la tabla.
3. Marcá la columna principal, no la última letra visual de la fórmula.
4. Para contingencia, señalá al menos una fila 1 y una 0.

**c:** $\neg((p\leftrightarrow p)\to\neg q)$. Primero p↔p=1; después 1→¬q tiene el valor de ¬q; negar da q. Columna para filas 11,10,01,00: **1,0,1,0**. Es contingente. La prosa de p. 39 invierte las filas de ejemplo.

**m, control que evita memorizar una clasificación equivocada:** ¬(s→q) exige s=1 y q=0. En el otro conyunto, ¬(q→r) exige q=1 y r=0. Ninguna fila puede cumplir q=0 y q=1 a la vez: la fórmula completa es contradictoria, independientemente de p y s.

**Control a–ñ:** contradicción, contingencia, contingencia, contradicción, contingencia, contingencia, contradicción, tautología, contingencia, tautología, tautología, contingencia, contradicción, contingencia, contingencia. **o:** generá cinco casos nuevos en TAUT, resolvé antes de «Check» y reservá «Solve» para corregir. Fuente: pp. 11, 39–43.

## 1.3.1-2 | Construir fórmulas con restricciones

### Ficha rápida

**Elegí un molde de columna → adaptá conectivas/letras → verificá que cumpla todas las restricciones.** Repetir una letra no es agregar una letra distinta.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Construir, no adivinar:** querés cuatro filas verdaderas de ocho con tres letras. p vale 1 en cuatro filas. Para que aparezcan q y r sin cambiar esos resultados, acompañalo por dos tautologías: p∧(q∨¬q)∧(r∨¬r). Ambas valen 1 siempre; la conjunción final conserva el valor de p.

**Por qué algunas consignas son imposibles:** sin ¬ ni ⊥, asignar 1 a todos los átomos da 1 al construir cada ∧,∨,→,↔: ninguna fórmula así puede ser contradicción. Sin repetir letras, una atómica admite 0 y 1; negarla mantiene ambos valores posibles. Al combinar ramas con letras disjuntas podés elegir sus valores independientemente: para ∧ hacé 11/10; para ∨,10/00; para →,00/10; para ↔,11/10. Cada constructor conserva la posibilidad de ambos resultados. Ése es el argumento **inductivo**: base y paso para todos los constructores, no una lista de intentos fallidos. En m, combinar una valuación verdadera de una contingencia con una falsa de la otra es posible porque no comparten letras; por eso no pueden coincidir siempre.

### Procedimiento y ejemplos

1. Traducí «tautología/contradicción/contingencia» a una condición sobre la tabla.
2. Partí de p∨¬p, p∧¬p o p según corresponda.
3. Para añadir letras sin cambiar verdad, combiná con tautologías o contradicciones apropiadas.
4. Si pensás que es imposible, justificá para **cualquier** fórmula admisible, no sólo tus intentos.

**a–d:** p∨¬p; p∧¬p; $(p\to p)\land(q\to q)\land(r\to r)$; p→p. **e:** sin negación ni ⊥, poner todas las letras en 1 hace verdaderas todas las fórmulas construidas con ∧,∨,→,↔: no puede haber contradicción. **f:** p∧q. **g:** sin repetir letras y sin constantes lógicas, cada rama usa letras independientes; se puede conseguir 1 y 0 por inducción: no hay tautología. **h:** ¬(p→p). **i:** p∧q. **j:** $p\land(q\lor\neg q)\land(r\lor\neg r)$: 4 de 8 filas V. **k–l:** p→q y ¬p∨q. **m:** contingencias con vocabularios disjuntos no pueden ser equivalentes: combiná una valuación que hace V la primera con otra que hace F la segunda. Fuente: pp. 11–12, 43–44.

## 1.3.1-3 | Validez mediante tablas

### Ficha rápida

**Buscá una fila con TODAS las premisas 1 y C=0.** Una basta para invalidez; ninguna implica validez. Premisas incompatibles no proporcionan contraejemplo.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Ejemplo b, tabla conjunta:** premisas p→q y q; conclusión p. En la fila p=0,q=1, el condicional vale 1 (no tiene antecedente verdadero/consecuente falso), la segunda premisa q vale 1 y C=p vale 0. Señalá esa fila y terminá «inválido». En a, p→q y p verdaderas obligan p=1 y q=1; ninguna fila admisible falsea q. No confundas una fila descartada por premisa falsa con una prueba de validez: debés controlar todas las filas admisibles.

### Procedimiento y ejemplo

1. Construí una tabla conjunta con todas las letras del argumento.
2. Descartá para este control las filas donde alguna premisa sea 0.
3. En las restantes, mirá C. Anotá la valuación completa si aparece 0.
4. Si no hay filas de premisas todas 1, el argumento es válido vacuamente.

**a:** p→q,p ⊨ q es válido. **b:** p→q,q ⊨ p no: p=0,q=1. **d:** ¬(p→¬q) ⊨ ¬(p∧q) no: p=q=1. **h:** premisas contradictorias; es válido aunque la conclusión no sea tautológica.

**Control a–j:** válido, inválido, válido, inválido, válido, inválido, inválido, válido, inválido, inválido. En e y g no hay premisas: se pregunta si la fórmula es tautológica. **k:** en TAUT completá la tabla antes de mirar su veredicto. Fuente: pp. 12, 44–46.

## 1.3.1-4 | Encontrar una consecuencia

### Ficha rápida

**Conservá lo que es verdadero en todas las filas compatibles con las premisas.** Además, la respuesta no debe copiar una premisa.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Herramientas para proponer una candidata:** de A∧B elegí A o B; de A→B y A obtené B; de A∨B y ¬B obtené A; si A→C y B→C, ambos casos de A∨B llevan a C. Son consecuencias comprobables con las condiciones de verdad, no se exige aquí una demostración formal numerada.

En b, una fila con p∨q verdadera tiene p=1 o q=1. En el primer caso p→r obliga r=1; en el segundo, q→r lo obliga. Así r cumple la consigna. Si las premisas son q y ¬q, no hay fila con ambas 1: no existe contraejemplo a ninguna conclusión. Es la **consecuencia vacua**, no la afirmación de que r sea por eso verdadero en toda valuación.

### Procedimiento y ejemplos

1. Escribí qué obligan a aceptar las premisas: eliminación de ∧, encadenamiento, casos o exclusión.
2. Proponé una fórmula distinta de las premisas.
3. Buscá un contraejemplo. Si aparece, cambiá la propuesta.

**a:** desde p∨¬p podés elegir q→q: es tautológica. **b:** ambos caminos llevan a r; elegí r. **c:** q y ¬q no tienen modelo común; cualquier fórmula sirve, por ejemplo r. **d:** de p∨q y ¬q, p. **e:** de p→q,q→r,p, r.

La consigna admite muchas respuestas. No elijas una contingencia al azar en a: una tautología no fuerza una conclusión contingente. Fuente: pp. 12 y 46.

## 1.3.1-5 | Diseñar fórmulas por su tabla

### Ficha rápida

**Filas deseadas → conjunción por fila → disyunción de esas conjunciones.** Si sólo admiten ciertas conectivas, reemplazalas después por equivalentes.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Cómo elegir exactamente las filas:** enumerá las ocho ternas. Las que tienen exactamente dos 1 son 110,101,011. Para 110 escribí p∧q∧¬r: exige el valor de cada letra de esa fila. Para 101, p∧¬q∧r; para 011, ¬p∧q∧r. Uní con ∨ porque basta cualquiera de esos tres casos. La fila 111 falsea los tres términos: evita incluir «al menos dos».

Para restricciones de conectivas usá equivalencias justificadas por la tabla: A∧B = ¬(A→¬B) y A∧B = ¬(¬A∨¬B); A↔B = (A∧B)∨(¬A∧¬B). Reemplazá también las conjunciones internas si se prohíbe ∧. Para a/b dibujá las parejas de valores admitidas de ϕ y ψ antes de elegir fórmulas: excluir 00 no es lo mismo que excluir 11.

### Procedimiento y ejemplos

Para una fila p=1,q=0,r=1, el término que la selecciona es $p\land\neg q\land r$. Uní todos los términos deseados con ∨ y verificá las filas restantes.

**a:** ϕ=p, ψ=¬p∨q. Pueden ser ambas 1 (p=q=1), nunca ambas 0, y ninguna es tautológica. **b:** ϕ=p, ψ=¬p∧q: pueden ser ambas 0 (p=q=0), nunca ambas 1; ninguna es contradictoria. **c:** $\neg(p\to\neg q)$ reproduce p∧q. **d:** $\neg(\neg p\lor\neg q)\lor\neg(p\lor q)$ reproduce p↔q usando sólo ¬,∨. **e:** exactamente dos verdaderas: $(p\land q\land\neg r)\lor(p\land\neg q\land r)\lor(\neg p\land q\land r)$.

**Control:** e debe tener exactamente tres filas V de ocho, no cuatro. «Al menos dos» incluiría también 111 y sería otra fórmula. Fuente: pp. 12, 46–47.

## 1.3.1-6 | Evaluar una valuación dada

### Ficha rápida

**No hagas $2^n$ filas: te dieron una sola.** Sustituí p=1,q=0,r=1 y calculá de adentro hacia afuera.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Ejemplo sin saltos b:** p∨r usa 1 y 1, por eso da 1. ¬r invierte 1 y da 0. q↔¬r compara 0 con 0 y da 1. La conjunción exterior reúne 1 con 1 y da 1. Guardá cada resultado intermedio: el paso siguiente usa esos valores, no la cercanía gráfica entre letras. Si una fórmula repite p varias veces, reemplazá todas por el mismo 1. No se necesita clasificarla como tautología/contingencia: sólo calcular esta valuación.

### Procedimiento y ejemplo

1. Copiá la fórmula sin cambiar paréntesis.
2. Anotá debajo el valor de cada letra.
3. Resolvé una subfórmula por vez, citando la conectiva.

**b:** $(p\lor r)\land(q\leftrightarrow\neg r)$: p∨r=1; ¬r=0; q↔¬r=0↔0=1; finalmente 1∧1=1. **c:** p→¬q=1; r→(p→¬q)=1; q∧…=0; negar da 1.

**Control a–e:** 1,1,1,1,1. Que todos estos casos den 1 bajo esta valuación no los vuelve tautologías. **f:** repetí con los valores aleatorios de TAUT y guardá el paso donde discrepó tu cálculo. Fuente: pp. 12–13, 47.

## 1.3.1-7 | Probar validez con cláusulas de valuación

### Ficha rápida

**Suponé premisas 1 y conclusión 0 → propagá → contradicción.** No atribuyas a una disyunción verdadera ambos disyuntos verdaderos.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Reglas de propagación inversa:** A∧B=1 obliga A=B=1; A∨B=0 obliga A=B=0; A→B=0 obliga A=1,B=0; ¬A=1 obliga A=0. En cambio A∨B=1 admite tres parejas: 11,10,01. A→B=1 admite 11,01,00. Para una de estas últimas condiciones, ramificá en posibilidades y refutá **todas** las ramas, no sólo la que te conviene.

En a, de ¬q y ¬r verdaderas obtenés q=r=0. Para falsear la conclusión ¬p, p debe valer 1. Calculá q∨r=0; luego p→(q∨r)=1→0=0. Eso contradice que esa premisa fuera 1. Ningún contraejemplo es posible: el argumento es válido. Si una rama queda consistente, completá los valores faltantes y verificá todas las fórmulas: podrías tener un contraejemplo, no una demostración terminada.

### Procedimiento y ejemplo

1. Tomá una valuación arbitraria que supuestamente es contraejemplo.
2. Descomponé primero valores que fuerzan ambas partes: ∧=1, ∨=0, →=0.
3. Usá luego los demás datos. Si una condición admite alternativas, abrí casos o elegí otra información más restrictiva.
4. Al obtener A=1 y A=0, cerrá: no hay contraejemplo.

**a:** ¬q=1 y ¬r=1 fuerzan q=r=0. Si ¬p fuera 0, p=1; entonces p→(q∨r) sería 1→0=0, contra la premisa. **d:** s∧¬r da s=1,r=0; q∨¬s obliga q=1; ¬r→¬q obliga q=0. Las premisas son incompatibles: la conclusión contradictoria se sigue vacuamente. **e–f:** sin premisas, suponé directamente falsa la fórmula y descomponé su condicional principal. Fuente: pp. 13, 47–48.

## 1.3.1-8 | Expresar conectivas usando NAND

### Ficha rápida

**A NAND B = ¬(A∧B).** Para negar, repetí la entrada; para afirmar una conjunción, negá el NAND obtenido.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

### Cómo decidir y avanzar

**Cómo verificar la construcción:** escribí X=(A NAND B), que da 0,1,1,1 en las filas 11,10,01,00. X NAND X niega X, pues nunca hay entradas distintas: da 1,0,0,0, exactamente la columna de A∧B. Para ¬A, A NAND A da 0 cuando A=1 y 1 cuando A=0. Si piden **sólo** la nueva conectiva, la respuesta final para ∧ es (A NAND B) NAND (A NAND B): no dejes un ¬ ni un ∧ oculto en la fórmula final. NAND significa «no ambas», no «ninguna».

### Procedimiento y ejemplos

1. Leé la tabla: sólo 11 produce 0. En castellano: «no ambos» o «no es cierto que A y B».
2. Probá entradas iguales: $A\mid A=\neg A$.
3. Construí $X=A\mid B$. Entonces $X\mid X=\neg X=A\land B$.
4. Verificá las cuatro filas, no sólo una equivalencia memorizada.

**Control:** NAND produce 0,1,1,1 para 11,10,01,00. La conjunción construida produce 1,0,0,0. No confundir NAND con XOR («exactamente uno») ni NOR («ninguno»). Fuente: pp. 13, 49. El símbolo de barra debe conservarse dentro de fórmulas; en tablas Markdown se escapa para que no se convierta en separador.

## 1.3.2-1 | Demostrar metateoremas semánticos

### Ficha rápida

**Traducí ⊨ a “para toda valuación”.** ϕ⊨ significa que ϕ no puede valer 1. «Si…» pide una dirección; «sii» pide dos. Las letras griegas representan fórmulas, no necesariamente átomos independientes.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

#### Diccionario metateórico y plantilla de justificación

Una afirmación **metateórica** habla sobre fórmulas y valuaciones. ϕ, ψ y χ son casilleros para fórmulas cualesquiera; no supongas que son átomos independientes: podrían ser p y ¬p. Γ es un conjunto de premisas. «sii» significa «si y sólo si» y exige probar dos direcciones. «Lógicamente equivalentes» significa igual valor en toda valuación.

| Afirmación | Obligación al justificar |
| --- | --- |
| Para toda valuación / toda fórmula… | Argumento con una elección arbitraria, no un ejemplo favorable |
| Existe / puede ocurrir… | Un ejemplo explícito que cumpla todo |
| Si H, entonces C | Suponer H y derivar C; para refutar, H verdadera y C falsa |
| H si y sólo si C | H⇒C y C⇒H por separado |

**Banco para refutar:** p es contingente; ¬p tiene valores opuestos; p∨¬p es tautología; p∧¬p es contradicción. Reemplazá las letras griegas por fórmulas completas del banco y verificá tanto la hipótesis como la conclusión globales. Una fila que hace falso un condicional entre átomos no basta si el enunciado exige, por ejemplo, que uno de sus componentes sea una tautología.

### Cómo decidir y avanzar

**Ejemplo f, prueba completa en lenguaje ordinario:** suponé que ϕ es contradictoria y que ϕ∨ψ es tautología. Tomá una valuación V cualquiera. Por la primera hipótesis, V(ϕ)=0. Por la segunda, V(ϕ∨ψ)=1. Una disyunción con primer miembro 0 sólo puede dar 1 si el segundo da 1: V(ψ)=1. Como no elegimos una valuación especial, ψ es verdadera en todas: ⊨ψ. Ésa es la forma de escribir «por las cláusulas» sin recurrir a una tabla de átomos que no conocemos.

En una equivalencia, poné dos párrafos explícitos: «ida: supongamos…» y «vuelta: supongamos…». El que hayas probado una dirección no autoriza a invertirla.

### Procedimiento

1. Escribí la hipótesis en términos de V(ϕ), V(ψ), etc.
2. Tomá una valuación arbitraria y aplicá las cláusulas de las conectivas.
3. Mostrá la propiedad exigida para esa valuación, sin haberla elegido especialmente.
4. Si hay «sii», repetí suponiendo el otro lado.

### Ejemplos y mapa de los incisos

**a:** dos contradicciones valen ambas 0 en toda valuación; por eso son equivalentes. **k:** si ⊨ϕ→ψ, ninguna valuación da ϕ=1,ψ=0; por definición ϕ⊨ψ. A la inversa, si ϕ⊨ψ, el condicional nunca tiene su única fila falsa.

Para **b,d,e,f,g,h,i**, reemplazá primero las contradicciones/tautologías por sus valores forzados. **c:** una conjunción vale 1 exactamente cuando ambos miembros valen 1: demostrar ambos sentidos. **j,l:** una disyunción con un miembro siempre 1 ya es 1. **m:** si ψ=1, ϕ∨ψ=1, y la hipótesis obliga ϕ=1. **n:** si ψ=1 y ¬ϕ→¬ψ siempre es 1, no puede ser ¬ϕ=1. **ñ:** equivalencia conserva las valuaciones testigo de verdad y falsedad de la contingencia. Fuente: pp. 13–14, 49–51.

## 1.3.2-2 | Refutar un metateorema

### Ficha rápida

**No basta una fila rara: elegí fórmulas que hagan verdadera la hipótesis global y falsa la conclusión global.** Usá p, ¬p, p∨¬p, p∧¬p como banco de candidatos.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

#### Diccionario metateórico y plantilla de justificación

Una afirmación **metateórica** habla sobre fórmulas y valuaciones. ϕ, ψ y χ son casilleros para fórmulas cualesquiera; no supongas que son átomos independientes: podrían ser p y ¬p. Γ es un conjunto de premisas. «sii» significa «si y sólo si» y exige probar dos direcciones. «Lógicamente equivalentes» significa igual valor en toda valuación.

| Afirmación | Obligación al justificar |
| --- | --- |
| Para toda valuación / toda fórmula… | Argumento con una elección arbitraria, no un ejemplo favorable |
| Existe / puede ocurrir… | Un ejemplo explícito que cumpla todo |
| Si H, entonces C | Suponer H y derivar C; para refutar, H verdadera y C falsa |
| H si y sólo si C | H⇒C y C⇒H por separado |

**Banco para refutar:** p es contingente; ¬p tiene valores opuestos; p∨¬p es tautología; p∧¬p es contradicción. Reemplazá las letras griegas por fórmulas completas del banco y verificá tanto la hipótesis como la conclusión globales. Una fila que hace falso un condicional entre átomos no basta si el enunciado exige, por ejemplo, que uno de sus componentes sea una tautología.

### Cómo decidir y avanzar

**Ejemplo a, con ambas comprobaciones:** elegí ϕ=p y ψ=p. Si p=1, p↔p=1; si p=0, p↔p=1. Así la hipótesis ⊨ϕ↔ψ se cumple. Pero p=0 falsea p, de modo que no se cumple ⊨ϕ ni ⊨ψ. Encontraste un caso en que la hipótesis global es verdadera y la conclusión global falsa: el metateorema queda refutado. No necesitás que p sea siempre falsa; basta que no sea tautología. Repetí esas dos comprobaciones en cada inciso.

### Procedimiento y ejemplos

1. Separá hipótesis y conclusión del «si… entonces» metalingüístico.
2. Decidí qué propiedades necesitás: tautología, contradicción, contingencia o equivalencia.
3. Elegí fórmulas y comprobá esas propiedades sobre todas sus filas.

**a:** ϕ=ψ=p. El bicondicional p↔p es tautológico, pero p no lo es. **b:** ψ=ϕ=p. p→p es tautológico, aunque p no sea contradictoria ni tautológica. **c:** ψ=p, ϕ=p; ψ es contingente pero ϕ→ψ es tautología.

**Control:** decí explícitamente «se cumple la hipótesis porque…; falla la conclusión porque…». Dar sólo «p» sin esas dos comprobaciones no explica la refutación. Fuente: pp. 14 y 52.

## 1.3.2-3 | Verdadero/falso metateórico

### Ficha rápida

**Universal falso → un contraejemplo. Universal verdadero → argumento general. Existencial verdadero → un ejemplo.** No confundas equivalencia con compartir una fila.

<!-- autosuficiencia-v2 -->

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

#### Cómo armar la tabla sin perder filas

Contá letras **distintas**: n letras requieren 2ⁿ filas. Para p,q: 11,10,01,00. Para p,q,r: 111,110,101,100,011,010,001,000. Cada nueva letra duplica las combinaciones. Escribí una columna por cada subfórmula que necesites calcular y marcá cuál representa la fórmula completa.

**Tautología:** columna completa de 1. **Contradicción:** completa de 0. **Contingencia:** tiene al menos un 1 y un 0. **Equivalencia lógica:** dos fórmulas dan el mismo valor en *todas* las filas de una tabla conjunta; no basta que ambas sean contingentes.

**A₁,…,Aₙ ⊨ C** significa que toda valuación que hace verdaderas las premisas hace verdadera C. Para comprobarlo, mirá sólo las filas con premisas todas 1 y buscá C=0. **⊨ C**, sin premisas, exige que C sea tautológica. La notación especial de la guía **A ⊨**, sin conclusión, dice que A es contradictoria. No está incompleta.

#### Diccionario metateórico y plantilla de justificación

Una afirmación **metateórica** habla sobre fórmulas y valuaciones. ϕ, ψ y χ son casilleros para fórmulas cualesquiera; no supongas que son átomos independientes: podrían ser p y ¬p. Γ es un conjunto de premisas. «sii» significa «si y sólo si» y exige probar dos direcciones. «Lógicamente equivalentes» significa igual valor en toda valuación.

| Afirmación | Obligación al justificar |
| --- | --- |
| Para toda valuación / toda fórmula… | Argumento con una elección arbitraria, no un ejemplo favorable |
| Existe / puede ocurrir… | Un ejemplo explícito que cumpla todo |
| Si H, entonces C | Suponer H y derivar C; para refutar, H verdadera y C falsa |
| H si y sólo si C | H⇒C y C⇒H por separado |

**Banco para refutar:** p es contingente; ¬p tiene valores opuestos; p∨¬p es tautología; p∧¬p es contradicción. Reemplazá las letras griegas por fórmulas completas del banco y verificá tanto la hipótesis como la conclusión globales. Una fila que hace falso un condicional entre átomos no basta si el enunciado exige, por ejemplo, que uno de sus componentes sea una tautología.

### Cómo decidir y avanzar

**Ejemplo h, transitividad sin saltos:** tomá una valuación que haga verdaderas todas las premisas Γ. Como Γ⊨ϕ, también hace verdadera ϕ. Como ϕ⊨ψ, hace verdadera ψ. No puede ser un contraejemplo a Γ⊨ψ. Si no hubiera valuaciones que satisfagan Γ, la consecuencia se cumple vacuamente.

**c:** si ϕ∧¬ψ es tautología, en toda valuación ϕ vale 1 y ψ vale 0. Entonces ϕ→ψ vale 0 en todas: contradicción, no contingencia. **d:** con ψ⊨ϕ, una fila que hace verdadera ϕ∨ψ ya tiene ϕ verdadera, o tiene ψ verdadera y la hipótesis obliga ϕ. **l frente a m:** podés asignar 1 a todas las letras, pero entonces sus negaciones valen 0; hacer verdaderos todos los átomos no hace verdaderas todas las fórmulas.

### Procedimiento y ejemplos

1. Detectá el cuantificador implícito: «todas», «existe», «puede».
2. Si es universal, ensayá fórmulas iguales, opuestas, tautológicas y contradictorias.
3. Si no falla, justificá con las definiciones; no afirmes que una búsqueda corta demuestra la generalidad.

**a:** p y ¬p son contingencias, pero su disyunción es tautología. **b:** su conjunción es contradicción. **g:** ϕ=p, ψ=p, χ=(q∨¬q): el bicondicional exterior es tautología; cuando p=0, los tres valores no son iguales. **h:** la consecuencia es transitiva: una valuación que satisface Γ satisface ϕ y por eso ψ. **k:** hay infinitas letras proposicionales; $p_1,p_2,\ldots$ dan infinitas contingencias no equivalentes. **m:** no puede una valuación hacer verdaderas p y ¬p simultáneamente.

**Control a–m:** F,F,F,V,V,F,F,V,V,F,V,V,F. Fuente: pp. 14 y 52.

## 1.4-1 | Deducción natural sin supuestos

### Ficha rápida

**Abrí conjunciones → aplicá condicionales → eliminá dobles negaciones → construí la meta.** E∨ de esta guía usa A∨B, A→C y B→C para obtener C.

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

### Cómo decidir y avanzar

**Cómo empezar sin adivinar:** escribí aparte qué necesitás y qué tenés. Si necesitás r y tenés (p∧q)→r, tu próxima tarea es fabricar p∧q: buscá p y q, y unilos con I∧. Si tenés p y p→q, obtené primero q. No hace falta usar todas las reglas ni agregar pasos porque sí.

**Prioridades cuando te trabás:** (1) extraé los miembros de conjunciones disponibles; (2) quitá dobles negaciones; (3) compará cada antecedente completo de → con tus líneas; (4) si falta un antecedente compuesto, construílo; (5) recién entonces armá la forma final de la meta. Si tenés A∨B, no elijas uno: buscá los dos condicionales con el mismo consecuente para E∨.

**Lectura de una justificación:** «E→ 3,5» significa que la línea 3 contiene A→B y la 5 contiene exactamente A; escribís B. No significa aplicar la regla a las líneas intermedias. En g, la línea 3 no se puede usar con p solo: su antecedente es p∧q. Por eso obtenemos q, construimos la conjunción y recién obtenemos r.

**Qué no está permitido aquí:** abrir supuestos auxiliares. En este ejercicio todas las líneas provienen de las premisas mediante las siete reglas de la ficha. «Eliminar» no significa borrar símbolos arbitrariamente: de p∨q no podés extraer p; de ¬p no podés extraer p. En j, quitar un par de ¬ a ¬¬¬s deja ¬s, no s.

Las derivaciones de abajo muestran todas las variantes. Para practicar, ocultalas después de leer la ficha: intentá anticipar la regla siguiente y justificá por qué sus entradas coinciden.


### Derivaciones comentadas por inciso

#### Inciso a

La meta exterior es una disyunción: alcanza construir su miembro izquierdo p∨q; no necesitás demostrar r∧¬¬s.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | p | Premisa |
| 2 | p∨q | I∨ 1 |
| 3 | (p∨q)∨(r∧¬¬s) | I∨ 2 |

#### Inciso b

El primer condicional entrega otro condicional. Aplicá cada E→ a su antecedente correspondiente.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | p→(q→r) | Premisa |
| 2 | p | Premisa |
| 3 | q | Premisa |
| 4 | q→r | E→ 1,2 |
| 5 | r | E→ 4,3 |

#### Inciso c

Los paréntesis no se mueven solos. Extraé p,q,r y construí primero p∧q, después su conjunción con r.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | p∧(q∧r) | Premisa |
| 2 | p | E∧ 1 |
| 3 | q∧r | E∧ 1 |
| 4 | q | E∧ 3 |
| 5 | r | E∧ 3 |
| 6 | p∧q | I∧ 2,4 |
| 7 | (p∧q)∧r | I∧ 6,5 |

#### Inciso d

Extraé ambos miembros, agregá r mediante I∨ en cada uno y juntá las dos disyunciones.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | p∧q | Premisa |
| 2 | p | E∧ 1 |
| 3 | q | E∧ 1 |
| 4 | p∨r | I∨ 2 |
| 5 | q∨r | I∨ 3 |
| 6 | (p∨r)∧(q∨r) | I∧ 4,5 |

#### Inciso e

Para usar p→r necesitás p sin doble negación; obtenelo en dos pasos desde la conjunción.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | ¬¬p∧q | Premisa |
| 2 | p→r | Premisa |
| 3 | ¬¬p | E∧ 1 |
| 4 | p | DN 3 |
| 5 | r | E→ 2,4 |

#### Inciso f

El antecedente requerido es p∨q. Construílo antes de usar el condicional; luego armá la disyunción final.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | p | Premisa |
| 2 | (p∨q)→r | Premisa |
| 3 | p∨q | I∨ 1 |
| 4 | r | E→ 2,3 |
| 5 | r∨¬s | I∨ 4 |

#### Inciso g

Buscá r hacia atrás: requiere p∧q. Buscá q hacia adelante: p y p→q lo proporcionan.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | p | Premisa |
| 2 | p→q | Premisa |
| 3 | (p∧q)→r | Premisa |
| 4 | q | E→ 2,1 |
| 5 | p∧q | I∧ 1,4 |
| 6 | r | E→ 3,5 |

#### Inciso h

Hay seis negaciones: cada DN quita exactamente dos. Tres aplicaciones, no seis ni una eliminación arbitraria.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | ¬¬¬¬¬¬p | Premisa |
| 2 | ¬¬¬¬p | DN 1 |
| 3 | ¬¬p | DN 2 |
| 4 | p | DN 3 |

#### Inciso i

En E∨, A es p∧q, B es q∧r y C es s. Ambos condicionales llevan a s; luego I∨ agrega t.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | (p∧q)∨(q∧r) | Premisa |
| 2 | (p∧q)→s | Premisa |
| 3 | (q∧r)→s | Premisa |
| 4 | s | E∨ 1,2,3 |
| 5 | s∨t | I∨ 4 |

#### Inciso j

Tres negaciones dejan una después de DN. Esa ¬s inicia una cadena de condicionales con antecedentes negados.

| Línea | Fórmula | Justificación |
| --- | --- | --- |
| 1 | ¬¬¬s | Premisa |
| 2 | ¬s→¬t | Premisa |
| 3 | ¬t→¬r | Premisa |
| 4 | ¬r→p | Premisa |
| 5 | ¬s | DN 1 |
| 6 | ¬t | E→ 2,5 |
| 7 | ¬r | E→ 3,6 |
| 8 | p | E→ 4,7 |

**Autocontrol:** tapá la última columna y reconstruí regla y referencias. Cada antecedente debe coincidir como fórmula completa; la última línea debe ser exactamente la meta. Fuente de consignas y repertorio: pp. 14, 53–54 de la guía.

## 1.4-2 | Práctica de demostraciones en TAUT

### Ficha rápida

**Dos premisas · profundidad máxima 3 · hasta 3 átomos · cinco argumentos.** Resolver primero; «Check» para revisar; «Solve» sólo después de un intento razonado.

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

### Cómo decidir y avanzar

**Ejemplo con control de ámbitos:** 1 p→q (premisa); 2 q→r (premisa); 3 p (supuesto); 4 q (E→1,3); 5 r (E→2,4); 6 p→r (I→3–5). Las líneas 3–5 forman un bloque. Después de 6 podés usar el condicional, pero no p ni r como resultados incondicionales.

**Si el comprobador rechaza una línea:** compará la fórmula de salida con el esquema de regla; revisá después los números y por último si esas líneas siguen accesibles. Son controles diferentes. Si tu versión del programa sólo habilita parte de las reglas, respetá ese repertorio: las reglas con supuestos sólo se usan cuando el nivel las permite. Los ejercicios aleatorios cambian; guardá para cada uno premisas, conclusión y prueba completa. La ficha permite resolverlos en papel aunque no tengas el programa.

### Procedimiento y ejemplo

1. Copiá las premisas y meta generadas. Identificá la regla final probable.
2. Descomponé premisas; si la meta es condicional, abrí su antecedente como supuesto.
3. En cada línea, anotá regla, referencias y supuestos abiertos.
4. Si TAUT rechaza un paso, distinguí fórmula equivocada, regla incorrecta, referencia errónea o alcance del supuesto.
5. Registrá el error y repetí otro ejercicio con la misma estructura.

**Ejemplo equivalente de entrenamiento:** de p→q y q→r, demostrar p→r: suponé p, obtené q y después r por E→; cerrá el bloque p…r con I→. No sigas usando p como si fuese una premisa global. Los cinco ejercicios aleatorios no tienen una clave fija en el PDF; no se inventa aquí una supuesta resolución oficial. Fuente: p. 15 y reglas de pp. 53–59.

## 1.4-3 | Demostraciones con todas las reglas

### Ficha rápida

| Meta | Movimiento inicial |
| --- | --- |
| A→B | Suponer A; buscar B; cerrar con I→ |
| ¬A | Suponer A; buscar ⊥; cerrar con I¬ |
| A∧B | Obtener A y B |
| Atómica sin vía directa | Probar ¬A→⊥ y usar DN, en clásica |

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

### Cómo decidir y avanzar

**Desarrollo de h, sin pasos implícitos:** 1 ¬ϕ→ϕ (premisa); 2 ¬ϕ (supuesto); 3 ϕ (E→1,2); 4 ⊥ (E¬3,2); 5 ¬¬ϕ (I¬2–4); 6 ϕ (DN5). La negación introducida en 5 niega **todo** el supuesto ¬ϕ. No se introduce ϕ directamente por I¬: ése es el paso clásico posterior.

**Método de casos completo:** si tenés A∨B y querés C, abrí A; construí C; cerrá A→C con I→. Abrí otro bloque B, sin usar líneas internas del primero; construí C; cerrá B→C. Con A∨B y esos dos condicionales aplicá E∨. En f, una rama empieza por una conjunción: extraé primero sus componentes. En b,c,d, abrí los antecedentes de izquierda a derecha y cerrá los bloques del más interno al más externo.

**Errata pertinente:** en la solución impresa de j, la línea 6 obtiene la disyunción a partir de la línea 5: la referencia de I∨ debe ser 5, no 4. No copies una referencia que no contiene la fórmula requerida.

### Procedimiento y ejemplo

Trabajá con metas hacia atrás y premisas hacia adelante. En una rama sólo usá premisas y supuestos todavía abiertos. Para eliminar A∨B, conseguí C desde A y C desde B; en la presentación de la guía eso produce A→C y B→C.

**h:** premisa ¬ϕ→ϕ. Suponé ¬ϕ; por E→ obtenés ϕ; ambas dan ⊥. Descargá el supuesto para ¬¬ϕ; DN entrega ϕ. No confundas esa reducción clásica con el procedimiento intuicionista.

**a,i:** introducir ∧. **b,c,d:** abrir los antecedentes de afuera hacia adentro y cerrar al revés. **e,f,j:** casos sobre ∨; f necesita E∧ en una rama. **g:** bajo supuesto ϕ, la premisa ¬ϕ da ⊥; EFSQ entrega ψ y cerrás ϕ→ψ. En j corregí la referencia de línea de la solución original indicada en las erratas. Fuente: pp. 15, 54–55.

## 1.4-4 | Demostraciones intermedias y reglas derivadas

### Ficha rápida

**Una meta por bloque. ⊣⊢ exige dos pruebas.** No cites «De Morgan» o «Modus Tollens» si la consigna pide demostrarlo con reglas básicas: desplegá sus pasos.

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

### Cómo decidir y avanzar

**Receta de modus tollens, que podés desplegar cuando aparece MT:** 1 A→B; 2 ¬B; 3 A (supuesto); 4 B (E→1,3); 5 ⊥ (E¬4,2); 6 ¬A (I¬3–5). Las dos primeras líneas deben estar disponibles; si son supuestos externos, el resultado sigue dependiendo de ellos.

**Receta para extraer de ¬(A→B) sus dos consecuencias:** para A, suponé ¬A; dentro suponé A; la contradicción permite B por EFSQ; cerrá A→B; contradice la premisa; cerrá ¬¬A y usá DN. Para ¬B, suponé B; dentro suponé A y repetí B; cerrá A→B; contradice la premisa; cerrá ¬B. Así se justifican los atajos de m,n,s sin citar una equivalencia no demostrada.

**Ejemplo De Morgan:** desde ¬(A∨B), para ¬A suponé A, introducí A∨B y obtené ⊥; cerrá ¬A. Hacé lo mismo con B y uní ¬A∧¬B. En sentido inverso, extraé ¬A y ¬B; suponé A∨B y construí A→⊥ y B→⊥ por dos bloques; E∨ da ⊥; cerrá ¬(A∨B). Para ¬(A∧B) la otra ley requiere un razonamiento clásico: no confundas los dos patrones.

**Cómo usar las rutas por inciso:** leé primero la conectiva exterior de la meta, abrí el bloque correspondiente, y aplicá estas recetas dentro de él. «Ambos sentidos» significa que la segunda prueba vuelve a empezar con el otro miembro como premisa. No conserves los resultados de la primera como premisas de la segunda. En r, la solución impresa debe citar el bloque 10–13, no 10–14: la línea que cierra un supuesto no forma parte del bloque que descarga.

### Procedimiento

1. Elegí la regla de introducción de la conclusión; identificá si hará falta contradicción clásica.
2. Saturá con E∧ y E→ lo disponible.
3. Una disyunción útil abre dos caminos hacia la misma meta.
4. Cerrá cada supuesto y comprobá dependencias. Una fórmula obtenida dentro de una rama no puede escapar sola.

### Ejemplo y rutas para todos los incisos

**g, Modus Tollens:** de ϕ→ψ y ¬ψ, suponé ϕ; E→ da ψ; E¬ da ⊥; I¬ descarga ϕ y da ¬ϕ.

| Inciso | Ruta útil |
| --- | --- |
| a | Transposición: MT desarrollado en un sentido; contradicción y DN en el otro |
| b | Abrir conjunción antecedente; aplicar el desarrollo de MT |
| c | Casos anidados; reagrupar disyunciones; probar ambos sentidos |
| d | Suponer ¬p para contradecir ¬q mediante q∧r |
| e | Bajo ¬q y q aparece ⊥; EFSQ da el consecuente |
| f | Casos: rama ϕ contradice ¬ϕ; rama ψ repite ψ |
| g | Supuesto ϕ → ψ → ⊥ → ¬ϕ |
| h | Suponer el gran condicional; fabricar su antecedente usando q; concluir p contra ¬p |
| i,j | De Morgan: negar la meta y abrir casos donde haga falta; no perder el alcance de ¬ |
| k,l | Para obtener →, suponer antecedente; para obtener negación, suponer su interior |
| m,n | Desarmar una negación de condicional por contradicción clásica; ambos sentidos |
| ñ | Abrir dos condicionales y una disyunción; ambos caminos dan q |
| o | Bajo t∨¬s, cada caso da q, luego r |
| p | Bajo ¬¬r, obtener r; con s y r→¬¬(s→q), obtener q |
| q | Construir r→¬w con ¬w; obtener ¬q→t; bajo ¬q llegar a s∨r |
| r | Bajo ¬s, negar ¬(p∨r) y usar DN; casos p/r llevan a r |
| s | Bajo p, casos q/r; en q usar ¬t∨s; en r extraer w de ¬(w→¬u) por contradicción |

Fuente: pp. 15, 55–59. Una tabla confirma validez, pero no reemplaza la demostración exigida.

## 1.4-5 | Demostrar con restricciones de reglas

### Ficha rápida

**Lista de reglas prohibidas a la vista.** La meta no cambia; cambia el camino permitido. No uses una regla derivada que oculte las prohibidas.

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

### Cómo decidir y avanzar

**Cómo buscar bajo una prohibición:** tachá primero las reglas vedadas. Si necesitás una segunda aparición de A pero no podés repetirla, buscá una introducción que contenga A y una eliminación permitida que lo recupere en una línea nueva. La equivalencia semántica sola no autoriza el paso.

**a con números:** 1 ϕ (supuesto externo); 2 ¬ϕ (supuesto interno); 3 ⊥ (E¬1,2); 4 ¬¬ϕ (I¬2–3); 5 ϕ (DN4); 6 ϕ→ϕ (I→1–5). La línea 5 reaparece por DN, no por Rep. Las líneas 2–3 ya no están abiertas cuando cerrás el bloque externo.

**b, por qué el rodeo funciona:** I∨ permite ϕ∨ϕ a partir de la primera ϕ. Al juntar ambas fórmulas con I∧ obtenés una conjunción que contiene ϕ; E∧ recupera ϕ en una línea nueva. Entonces I∧ puede citar la primera y la nueva para producir ϕ∧ϕ. No uses DN ni I→ aquí: a diferencia del inciso a, también están prohibidas las reglas de negación y condicional. La lista completa de la ficha es un repertorio; la consigna decide qué parte podés usar.

### Procedimiento y ejemplos

**a, ϕ→ϕ sin repetición:** suponé ϕ. Abrí ¬ϕ; con ϕ llegás a ⊥. Descargá ¬ϕ para obtener ¬¬ϕ. DN entrega una nueva línea ϕ. Cerrá el supuesto inicial con I→. La nueva aparición no se obtuvo por repetición.

**b, ϕ⊢ϕ∧ϕ sin repetición, condicional ni negación:** 1) ϕ premisa; 2) ϕ∨ϕ por I∨1; 3) ϕ∧(ϕ∨ϕ) por I∧1,2; 4) ϕ por E∧3; 5) ϕ∧ϕ por I∧1,4.

**Control:** recorré la columna de reglas: a no debe incluir Rep; b sólo usa I∨, I∧, E∧. El rodeo no es un truco verbal: produce nuevas líneas por reglas autorizadas. Fuente: pp. 15–16 y 59.

## 1.4-6 | Comparar sistemas: tercero excluido y tonk

### Ficha rápida

**Equivalencia de sistemas: demostrar que cada extensión recupera las reglas que le faltaban. Tonk: introducirlo y eliminarlo permite saltar de cualquier A a cualquier B.**

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

#### Qué cambia entre los tres sistemas

| Sistema | Negación y absurdo |
| --- | --- |
| Minimal | I¬ y E¬; no permite EFSQ ni quitar ¬¬A para concluir A |
| Intuicionista | Agrega EFSQ: de ⊥ se obtiene cualquier fórmula |
| Clásico | Agrega eliminación de doble negación: de ¬¬A, A |

La introducción A a ¬¬A sí puede demostrarse incluso en minimal: suponé ¬A, obtené ⊥ junto con A y cerrá por I¬. Lo específicamente clásico es el **sentido inverso**. Un **axioma** puede escribirse sin premisas; un **esquema** permite reemplazar A por cualquier fórmula. Un **teorema** se demuestra sin supuestos abiertos ni premisas. Equivalencia de sistemas significa que demuestran las mismas fórmulas desde las mismas premisas. Para demostrarla, recuperá en cada uno las reglas/axiomas adicionales del otro; no basta un ejemplo compartido.

### Cómo decidir y avanzar

**Qué hay que probar en a:** la extensión intuicionista con todos los casos A∨¬A recupera DN; y la clásica ya demuestra todos esos casos. La primera dirección se detalla abajo. Para la segunda, suponé ¬(A∨¬A). Dentro, suponé A; I∨ da A∨¬A y E¬ da ⊥. Cerrá ¬A. Con esa ¬A, I∨ vuelve a dar A∨¬A, otra contradicción. Cerrá ¬¬(A∨¬A) y aplicá DN. El resultado ya no depende de supuestos: es un teorema clásico.

**Tonk sin una premisa escondida:** sus reglas nuevas son Itonk: de A, A tonk B; Etonk: de A tonk B, B. Primero probá A→A en minimal: suponé A, repetí A, cerrá I→. Ese teorema puede ser el miembro izquierdo de (A→A) tonk ⊥. Itonk lo introduce y Etonk entrega ⊥. Si en vez de ⊥ ponés cualquier C, obtenés C. El colapso no necesita EFSQ ni DN: lo provocan precisamente las reglas agregadas. **No uses las reglas clásicas de la tabla al trabajar en el sistema minimal.**

### Procedimiento y ejemplos

**a:** en intuicionista + ϕ∨¬ϕ, suponé ¬¬ϕ. Por casos: desde ϕ ya tenés ϕ; desde ¬ϕ, junto con ¬¬ϕ obtenés ⊥, y por EFSQ, ϕ. Eliminando ∨ concluís ϕ. Así recuperás DN, la regla clásica faltante. Para el otro sentido, el sistema clásico demuestra tercero excluido; por tanto la extensión no añade más que lo clásico.

**b:** de A, Itonk entrega A tonk B; Etonk entrega B. Para mostrar inconsistencia sin suponer una premisa arbitraria como teorema, partí de un teorema minimal, por ejemplo A→A, y tomá B=⊥. Obtenés ⊥ sin premisas. Análogamente obtenés cualquier fórmula.

**Control:** distinguí «de A se deriva todo» de «hay un teorema del que se deriva todo». No atribuyas EFSQ a la lógica minimal: el colapso en b lo causan las nuevas reglas. Fuente: pp. 16, 59–60.

## 1.4-7 | En qué sentido son incompletos minimal e intuicionista

### Ficha rápida

**Siempre preguntar: ¿incompleto respecto de qué semántica?** Aquí se comparan con las tablas **clásicas**, no con sus semánticas propias.

<!-- autosuficiencia-v2 -->

#### Qué cambia entre los tres sistemas

| Sistema | Negación y absurdo |
| --- | --- |
| Minimal | I¬ y E¬; no permite EFSQ ni quitar ¬¬A para concluir A |
| Intuicionista | Agrega EFSQ: de ⊥ se obtiene cualquier fórmula |
| Clásico | Agrega eliminación de doble negación: de ¬¬A, A |

La introducción A a ¬¬A sí puede demostrarse incluso en minimal: suponé ¬A, obtené ⊥ junto con A y cerrá por I¬. Lo específicamente clásico es el **sentido inverso**. Un **axioma** puede escribirse sin premisas; un **esquema** permite reemplazar A por cualquier fórmula. Un **teorema** se demuestra sin supuestos abiertos ni premisas. Equivalencia de sistemas significa que demuestran las mismas fórmulas desde las mismas premisas. Para demostrarla, recuperá en cada uno las reglas/axiomas adicionales del otro; no basta un ejemplo compartido.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Definiciones que exige la respuesta:** un sistema es correcto para una semántica si todo lo que demuestra es válido en ella; es completo si demuestra todo lo válido en ella. El «en ella» es indispensable. Las tablas clásicas hacen verdaderas ¬¬p→p y ⊥→p en todas las filas; ése es el lado semántico de los ejemplos.

**Por qué no alcanza buscar sin encontrar:** para certificar que una fórmula no es derivable necesitás una propiedad que todas las derivaciones del sistema preserven y que esa fórmula incumpla. Una explicación semántica breve del caso intuicionista usa dos estados de información w₀≤w₁: p todavía no está afirmada en w₀ y sí en w₁. Una afirmación atómica adquirida no se pierde. A∧B exige ambas ahora; A∨B exige alguna ahora; A→B exige que en cada estado posterior donde se afirme A se afirme B; ⊥ no se afirma nunca, y ¬A significa A→⊥. Con estas reglas ¬p no se afirma en ninguno de los estados, porque p aparece en w₁. Entonces ¬¬p sí se afirma en w₀, pero p no: ¬¬p→p falla allí. Las reglas intuicionistas preservan estas condiciones, de modo que no pueden demostrarla. Éste es el contraejemplo semántico, no una tabla clásica.

Para minimal, se permite que un estado afirme ⊥ sin afirmar todos los átomos. Un único estado que afirma ⊥ pero no p falsea ⊥→p; las reglas minimales no obligan a ese salto. Agregar EFSQ elimina ese caso; agregar eliminación de DN permite el paso clásico. No se concluye que estas lógicas carezcan de semánticas para las que sí sean completas.

### Procedimiento y ejemplos

1. Elegí una validez clásica que el sistema más débil no pruebe.
2. Explicá qué regla adicional permite demostrarla en el sistema más fuerte.
3. No concluyas que el sistema débil sea defectuoso o incompleto respecto de toda semántica posible.

Ejemplo clásico no intuicionista: $\neg\neg p\to p$; también p∨¬p. Ejemplo intuicionista no minimal: $\bot\to p$ (explosión). Separa así dos diferencias: intuicionista admite explosión; clásica admite además eliminación de doble negación.

**Control conceptual:** no basta intentar una demostración y fracasar para probar no derivabilidad. Estos son resultados sobre los sistemas; el ejercicio pide explicarlos y ejemplificarlos, no convertir tu búsqueda en metaprueba. Fuente: pp. 16 y 60, remisión de la guía a Gamut §4.3.5.

## 2.1-1 | Reconocer cuantificación en castellano

### Ficha rápida

**Todos/cualquiera → ∀; alguno/hay/un… → ∃; nadie/nada → negación de ∃.** Una expresión plural puede ser universal aunque no diga «todos». Mencionar un cuantificador no es usarlo.

<!-- autosuficiencia-v2 -->

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Prueba práctica:** «Todos los perros ladran» pide revisar cada perro; «Agustina tiene un perro» pide encontrar al menos uno, no exactamente uno. «No todos los perros ladran» pide encontrar un perro que no ladre; puede haber otros que sí. «Ningún perro ladra» los excluye a todos.

Un nombre como Agustina o una descripción como «el perro de Agustina» apunta a un individuo; no es por sí solo una cuantificación universal. Un plural genérico («los perros…») puede recibir lectura universal en el ejercicio, pero en castellano corriente admite excepciones: declarás esa lectura, no la presentás como identidad de significados en cualquier contexto. Tu respuesta puede subrayar la expresión cuantificadora y explicar su alcance sin formalizar más de lo solicitado.

### Procedimiento y ejemplos

1. Preguntá si se afirma algo de todos los individuos relevantes, de al menos uno o de ninguno.
2. Distinguí nombres/descripciones de individuos de expresiones de cantidad.
3. Detectá negación externa: «no todos» significa «alguno no», no «ninguno».

**a:** todos los perros: universal restringido. **c:** Agustina tiene un perro: existe al menos un perro que tiene. **d:** «el todo» no cuantifica: es un sustantivo. **e:** «el perro de Agustina» es una descripción definida tratada como designación en este nivel. **g–h:** plurales genéricos o colectivos; la lectura universal adoptada por la guía debe explicitarse. **j:** «Nada me impresionó» = no existe algo que me haya impresionado. **k:** «No todos» = existe una excepción. **l:** «La primera oración contiene un cuantificador» habla sobre lenguaje; no convierte esa oración en cuantificada por mencionar la palabra. Fuente: pp. 17, 60; ver advertencia editorial.

## 2.2.1-1 | Sintaxis, alcance y variables libres

### Ficha rápida

**Predicado + términos → fórmula atómica. Cuantificador + variable + fórmula → fórmula.** Para cada aparición de x buscá un ∀x/∃x que la gobierne; no alcanza cualquier cuantificador cercano.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

### Cómo decidir y avanzar

**Recorrido por aparición:** en Mx∧∃xBx, separá primero los hijos de ∧. El x de Mx no está en la rama del cuantificador: libre. El x de Bx sí depende de ∃x: ligado. No preguntes sólo «¿x es libre?»: la misma letra puede tener ambos tipos de aparición.

**Para contar:** anotá aparte número de apariciones y número de letras distintas. En Px∧Px hay dos apariciones de predicado y una letra distinta. Si A se usa con uno y con dos argumentos, explicitá que la guía abrevia dos letras predicativas de distinta aridad con la misma impresión. Para una fórmula mal formada, señalá el constructor que falla; no tiene sentido atribuirle una conectiva principal como si ya fuera fórmula.

### Procedimiento

1. Separá términos (variables/constantes) de fórmulas (portadoras de verdad).
2. Respetá la aridad del diccionario. Esta guía permite que la misma A impresa abrevie letras de aridades diferentes; aclaralo al contar.
3. Hallá el signo principal. Construí el árbol: una rama para ¬ o cuantificador, dos para conectiva binaria.
4. Delimitá el alcance de cada cuantificador. Marcá libres las apariciones sin ligador correspondiente.
5. Si no quedan variables libres, es oración/cerrada. Si queda alguna, es abierta. Contá las letras de predicado según la convención declarada.

### Ejemplos y control

**h:** $Mx\land\exists xBx$. Principal ∧. Hijos Mx y ∃xBx. El x de Mx está libre; el de Bx ligado: la fórmula es abierta. **d:** $\exists x(Ab\land Cb)$ es cerrada: cuantificador vacuo, pero fórmula bien formada. **j:** $Pa\land\forall x\neg\forall y\neg\exists z\neg(Bxz\lor Bzy)$ es cerrada y tiene principal ∧. **c,f,k:** no son fórmulas: x no es fórmula, ∃x carece de matriz en f y ¬∀x no constituye antecedente en k. **e,g,m:** considerar las aridades abreviadas, no rechazarlas automáticamente por la misma letra impresa. Fuente: pp. 17–18, 60–61.

## 2.2.1-2 | Verdadero/falso sobre sintaxis de primer orden

### Ficha rápida

**Fórmula no significa oración. Ligadura = misma variable + dentro del alcance + sin un ligador más cercano que la sustituya.** Una traducción uniforme conserva las formas válidas de LP.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

### Cómo decidir y avanzar

**Sustitución uniforme de letras proposicionales:** si reemplazás cada p siempre por la misma fórmula A, cada q siempre por B, y conservás las conectivas, una tautología de LP sigue siendo válida. Por ejemplo, p∨¬p pasa a ∀xPx∨¬∀xPx: en cada interpretación, la fórmula insertada tiene un valor y su negación el opuesto. No vale reemplazar la primera p por A y la segunda por B: eso no es uniforme.

**Alcance no es cercanía:** en ∃xPax∧(∀yPy∧Ay), el ∀y tiene como matriz Py. Para ligar también la y de Ay haría falta ∀y(Py∧Ay). En ∀yPx, la variable que el cuantificador liga es y: x sigue libre aunque esté dentro de la matriz. Aplicá estas dos comprobaciones separadas a cada afirmación.

### Procedimiento y ejemplos

1. Buscá un contraejemplo pequeño si la frase dice «toda» o «basta».
2. Dibujá paréntesis y alcance en vez de decidir por proximidad visual.
3. Separá reglas sintácticas de propiedades semánticas.

**a:** falso bajo traducción uniforme que conserva conectivas: sustituir átomos por fórmulas de LPO no invalida una tautología proposicional. Una mala traducción del castellano es otro problema. **b:** falso: Px es fórmula abierta, no oración. **c:** falso: en $\exists xPax\land(\forall yPy\land Ay)$ el ∀y alcanza Py, no todo Py∧Ay. **d:** falso: en ∀yPx, x está bajo el alcance de ∀y pero no queda ligada por él.

**Control:** justificar cada F con una definición o fórmula concreta. No afirmar «x está libre» sin identificar de qué aparición hablás. Fuente: pp. 18, 61.

## 2.2.1-3 | Expresividad, subfórmulas y conteo

### Ficha rápida

**Subfórmula = nodo del árbol que sea fórmula. No = cualquier trozo de símbolos.** Para contar átomos con n lugares y k términos disponibles, usá $k^n$.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

### Cómo decidir y avanzar

**Cómo listar subfórmulas:** escribí la fórmula entera; quitá sólo su constructor exterior y repetí con cada hijo. ∀x∃yRxx produce ∃yRxx y luego Rxx. Ni x, ni R, ni Rx son subfórmulas de ese árbol: no son fórmulas para el diccionario dado. Si se piden subfórmulas distintas, eliminá repeticiones al final; si se piden ocurrencias, conservá cada nodo.

**Por qué kⁿ:** un predicado con n lugares permite k elecciones en cada lugar, independientes y con repetición. Con R binario y términos x,a: 2×2=4. Para contar oraciones atómicas, sólo sirven constantes en los lugares: Raa es la única cerrada de esas cuatro.

**Precisión de b:** las dualidades ∀xA ≡ ¬∃x¬A y ∃xA ≡ ¬∀x¬A muestran cómo eliminar un cuantificador cuando se conserva negación. Si también se retira ¬, no alcanza citar esas mismas fórmulas: usaron justo el recurso prohibido. La discusión corresponde al lenguaje indicado, sin un símbolo de falsedad añadido que permita reconstruir negación mediante A→⊥.

### Procedimiento y ejemplos

**a:** el contenido atómico se expresa con predicados aplicados a términos; no se necesitan letras proposicionales adicionales. **b:** en clásica, ∀xA equivale a ¬∃x¬A y ∃xA a ¬∀x¬A. Si además quitás ¬, esa traducción ya no está disponible y se pierde expresividad en el lenguaje indicado. **c:** una aparición ligada necesariamente está bajo alcance. **d:** una misma variable puede tener apariciones libres y ligadas: Ax∨∃xBx.

**e:** $\forall x\exists yRxx$ tiene tres subfórmulas distintas: Rxx, ∃yRxx, ∀x∃yRxx. Rx no es fórmula para R binario. **f:** mínimo dos: matriz y cuantificada. **g:** mínimo cero subfórmulas que sean oraciones: en ∀xRxy ambas contienen y libre. **h:** con x,a y R binario, cuatro átomos: Rxx,Rxa,Rax,Raa; sólo Raa es oración. Con aridad n: $2^n$ átomos, uno cerrado. **i:** Px, ∀xPx, ∀x∀xPx…: infinitas fórmulas; sólo Px es abierta.

**Control:** declarás si contás subfórmulas distintas u ocurrencias. Un esquema recursivo que suma ramas suele contar ocurrencias. Fuente: pp. 18, 61–62.

## 2.2.1-4 | Sustituir sólo apariciones libres

### Ficha rápida

**[c/x]: tachá sólo las x libres y poné c.** No cambies el cuantificador, las x ligadas ni otras variables. Hay que sustituir **todas** las x libres.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

#### Regla exacta de sustitución y captura

**[c/x]A** significa reemplazar por c **todas y sólo** las apariciones libres de x en A. Recorré el árbol: en átomos cambiá x por c; atravesá conectivas y ¬ sin alterarlas; al llegar a ∀x o ∃x, no entres a cambiar las x que gobierna. Al llegar a ∀y/∃y, continuá: ese cuantificador no liga x. No reemplaces la variable escrita junto al cuantificador.

Ejemplo: [c/x] (Rxy∧∀xRxx) da Rcy∧∀xRxx. No da Rcc∧∀cRcc. Si no hay x libre, el resultado es idéntico al original. Una **constante** c nunca es capturada por ∀y; si sustituyeras la **variable** y en ∀yRxy, producir ∀yRyy la capturaría. Primero renombrá el ligador con una variable nueva: ∀zRxz; después reemplazá la x libre por y: ∀zRyz. «Libre de captura» exige que una aparición antes libre no se vuelva ligada por la sustitución.

### Cómo decidir y avanzar

**Ejemplo auditado:** en ¬∃x(Fx∧Gx)→Gx, los dos x del antecedente están ligados por ∃x; el x del consecuente está libre. [c/x] deja el antecedente idéntico y produce Gc a la derecha. En Fx∧Gx→Gx los tres x están libres: todos pasan a c, no sólo el último.

Para evaluar cada fila hacé dos controles: ninguna aparición ligada cambió y ninguna libre quedó sin cambiar. Son necesarios ambos. Una cuantificación vacua sigue siendo parte de la fórmula: sustituir no incluye simplificar ni borrar cuantificadores.

### Procedimiento y ejemplo

1. Delimitá alcances de ∀x y ∃x.
2. Marcá cada x que quedó fuera de ellos.
3. Reemplazá simultáneamente las marcadas por c y copiá todo lo demás sin cambios.
4. Compará carácter por carácter con la columna propuesta.

**Fila 5:** $\neg\exists x(Fx\land Gx)\to Gx$ pasa a $\neg\exists x(Fx\land Gx)\to Gc$. **Fila 6:** $Fx\land Gx\to Gx$ debe dar $Fc\land Gc\to Gc$, no cambiar sólo la última aparición. **Fila 2:** ∀xAx no cambia; ∀xAc es incorrecto.

**Clave de filas 1–11:** Sí,No,Sí,Sí,Sí,No,Sí,No,Sí,Sí,Sí. Que el cuantificador sea vacuo no autoriza borrarlo. La constante c no puede quedar capturada por un cuantificador de variables; si sustituyeras una variable, habría además que controlar captura. Fuente: pp. 19 y 62.

## 2.2.1-5 | Términos con funciones

### Ficha rápida

**Función(término) = término. Predicado(términos) = fórmula.** Ni ∧ ni ∃ convierten un término en fórmula por sí solos.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

### Cómo decidir y avanzar

**Regla nueva de L⁺:** si t es término y f es unaria, f(t) es término. «Unaria» significa un argumento: f(x,a) no se admite para esta f. Un término designa un objeto; no afirma algo verdadero o falso. Un predicado aplicado a términos sí afirma algo.

**Construcción desde adentro:** a es término; f(a), f(f(a)) y f(f(f(a))) son términos por tres aplicaciones. Si A es unario, Af(a) es fórmula atómica; f(a) solo no lo es. Si A es binario, Aaf(y) tiene dos argumentos: a y el término completo f(y). En ∀xAaf(y), y sigue libre: el cuantificador liga x, no variables arbitrarias del término. Las conectivas no reparan un error de categoría: f(x)∧f(a) une términos y por eso no es fórmula.

### Procedimiento y ejemplos

1. Partí de constantes y variables: son términos.
2. Cada f unaria exige exactamente un término y devuelve otro término.
3. Recién un predicado aplicado al número adecuado de términos da una fórmula atómica.
4. Las conectivas y cuantificadores se aplican a fórmulas, no a términos desnudos.

**a:** f(x), término. **d:** f(f(f(a))), término por tres aplicaciones recursivas. **b:** f(x)∧f(a), ninguna: ∧ está intentando unir términos. **c:** ∃xf(x), ninguna: falta fórmula como matriz. **e:** ∃x(Af(x)→Af(a)), fórmula si A es unario. **f:** ∀xAaf(y), fórmula para A binario; abierta porque y está libre y x es vacuo.

**Control:** “es fórmula” no significa “es oración”. Anotá aparte la categoría sintáctica y las variables libres. Fuente: pp. 19, 62.

## 2.2.1-6 | Definiciones recursivas de cantidades

### Ficha rápida

**Base atómica → caso ¬ → caso binario → caso cuantificador.** Cada constructor suma sólo lo que agrega. Aclarar que se cuentan **ocurrencias**, no símbolos distintos.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

### Cómo decidir y avanzar

**Cómo leer la tabla:** q(A) cuenta cuantificadores de A; p(A), ocurrencias de predicado; t(A), términos en posiciones argumentales; c(A), conectivas; s(A), símbolos escritos con todos los paréntesis. Son nombres de funciones de conteo, no nuevas conectivas lógicas. La letra Q de «QvA» representa cualquiera de ∀,∃; ⋆ representa una conectiva binaria.

**Traza completa de s:** Px tiene 2 símbolos; Qx, 2; ¬Qx tiene 2+1=3. (Px→¬Qx) tiene 2+3+3=8: dos ramas, flecha y paréntesis. ∀x(Px→¬Qx) agrega ∀ y x: 8+2=10. Para q, las dos atómicas dan 0; negación y flecha no suman cuantificadores; el ∀ exterior suma 1. Para p se suman las dos atómicas: 2. Repetí esa evaluación desde las hojas para la cantidad solicitada, no desde la longitud visual de una abreviatura.

### Procedimiento

Definí una función de conteo por cada propiedad. Para una atómica de aridad n, usá la primera fila. Para A y B compuestas, aplicá las restantes. Q es ∀ o ∃ y v una variable.

| Constructor | Cuantificadores | Predicados | Términos en átomos | Conectivas | Símbolos escritos, gramática completa |
| --- | --- | --- | --- | --- | --- |
| Atómica n-aria | 0 | 1 | n | 0 | n+1 |
| ¬A | q(A) | p(A) | t(A) | c(A)+1 | s(A)+1 |
| (A ⋆ B) | q(A)+q(B) | p(A)+p(B) | t(A)+t(B) | c(A)+c(B)+1 | s(A)+s(B)+3 |
| QvA | q(A)+1 | p(A) | t(A) | c(A) | s(A)+2 |

### Ejemplo y control

En $\forall x(Px\to\neg Qx)$ hay 1 cuantificador, 2 ocurrencias de predicado, 2 términos en posiciones argumentales y 2 conectivas. En notación completa tiene 10 símbolos: ∀,x,(,P,x,→,¬,Q,x,). La x del cuantificador no se cuenta como término argumental. La suma +3 de una binaria incluye conectiva y dos paréntesis; cambia si contás la abreviatura impresa. Esta ficha corresponde a LPO **sin funciones**; contar subterminos de L⁺ exige otra definición. Fuente: pp. 19, 62–63.

## 2.2.2-1 | Formalizar relaciones sin cuantificadores

### Ficha rápida

**Quién / qué propiedad / quién a quién.** Constantes para individuos; predicados para propiedades o relaciones. El orden de argumentos pertenece al diccionario.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Diccionarios de los ejemplos abreviados:** en c, a=Alberto, j=Jorge y Axy=x ama a y; por eso Aaj y Aja no son intercambiables. En d, s=Superman, l=Luisa Lane, c=Clark Kent; Ex=x es extraterrestre, Vx=x es valiente y Axy=x ama a y. En f, j=Juan y m=Mariela; Hxy=x es hermano de y, Gxy=x es más grande que y y Axy=x es más alto que y. Cada inciso tiene su propio diccionario: A no conserva automáticamente el significado de otro inciso.

**Control de negación en b:** «no es cierto que Dinamarca esté entre Alemania y Francia y sea hexagonal» niega la conjunción entera, ¬(Edaf∧Hd). No afirma separadamente ¬Edaf y ¬Hd. En f también hay una negación exterior, esta vez del condicional: Hjm∧¬(Gjm→Ajm). Retraducí el bloque negado antes de dar por terminado el ejercicio.

### Procedimiento y ejemplos

1. Nombrá individuos con a,b,c… y definí la relación indicando el orden: Exy = x escupió a y.
2. Traducí cada atómica; después aplicá conectivas y negaciones.
3. No identifiques dos constantes porque vos sepas algo de los personajes, salvo que el diccionario lo estipule.

**a:** r=Ren,s=Stimpy: $Ers\land\neg Esr$. **b:** d=Dinamarca,a=Alemania,f=Francia; Exyz=x está entre y,z; Hx=x es hexagonal: $\neg(Edaf\land Hd)$. **c:** $ (Aaj\land Aja)\to Ajj$. **d:** $(Es\land Vs)\to(\neg Vl\land Alc)$. **f:** $Hjm\land\neg(Gjm\to Ajm)$ con tres predicados distintos.

**e:** la clave toma «general alemán» como predicado G y «alemán» como A: Gh∧¬Ah. Si decidís descomponer «general alemán» en general y alemán, cambia la estructura y resulta una contradicción explícita. Declarar el diccionario hace evaluable la elección. Fuente: pp. 20 y 63.

## 2.2.2-2 | Cuantificación simple

### Ficha rápida

**Primero dominio y diccionario; después cantidad y alcance.** «Todo A» restringe con →; «algún A» exige un testigo con ∧. La tabla de abajo da los moldes completos.

<!-- autosuficiencia-v2 -->

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Diccionario por inciso:** a: L=libro,F=famoso,A=aburrido. b: A=animal,C=cefalópodo,S=sensible,V=valiente. c: Z=zombie,M=muerto. d: M=mar,A=azul,V=verde. e: H=hereje,V=vivirá. f: M=mafioso,Dxy=x daña a y. Revisá siempre el enunciado impreso: la misma inicial en otro inciso no importa una interpretación.

**Por qué el existencial no lleva → para restringir:** si hay una piedra que no es libro, Lp→Ap es verdadero aunque no exista ningún libro aburrido. ∃x(Lx→Ax) quedaría satisfecho por esa piedra. En cambio Lp∧Ap es falso: ∃x(Lx∧Ax) exige un testigo que cumpla ambas propiedades. Para «sólo los muertos son zombies», el caso prohibido es un zombie no muerto: Zx→Mx, no Mx→Zx.

### Procedimiento y ejemplos

Primero elegí dominio. Si el dominio no está restringido a A, conservá Ax en la fórmula. El universal restringido usa →; el existencial usa ∧.

**a:** algún libro famoso aburrido: $\exists x((Lx\land Fx)\land Ax)$. **b:** $\forall x((Ax\land Cx)\to(Sx\lor Vx))$. **c:** sólo muertos son zombies: $\forall x(Zx\to Mx)$, no al revés. **d:** $\exists x(Mx\land(\neg Ax\land Vx))$. **e:** $\forall x(Hx\to\neg Vx)$. **f:** $\exists x(Mx\land\neg Dxx)$.

**Control:** ∃x(Ax→Bx) puede ser verdadero porque exista algo que **no** sea A; no asegura un A que sea B. ∀x(Ax∧Bx) dice que todo el dominio es A y B, mucho más de lo pedido. Fuente: pp. 20, 63–64.

## 2.2.2-3 | Cuantificación con nombres y relaciones

### Ficha rápida

**Dejá fijos los nombres; cuantificá los individuos variables.** Rxa y Rax dicen cosas diferentes. «Sus novelas» exige mantener a quién pertenecen.

<!-- autosuficiencia-v2 -->

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Diccionario que completa c y d:** en c, Lxy=x conduce a y, Cx=x es camino y r=Roma; en d, Ax=x es animal, Rxy=x ama a y y r=Raúl. Los dominios deben contener los individuos nombrados y los objetos de los que se habla; no uses un dominio de caminos que deje a Roma sin denotación.

**Ejemplo e por bloques:** «novela de Kafka» es Nx∧Dxk. «Max Brod publicó esa novela» es Pbx, con la misma x. «Todas» une condición y resultado: ∀x((Nx∧Dxk)→Pbx). Finalmente agregá las otras dos afirmaciones con ∧. El nombre k no se cuantifica: sigue designando a Kafka en todos los bloques. En d, negar «Raúl ama a todos los animales» exige una excepción animal, no que no ame ninguno.

### Procedimiento y ejemplos

1. Declarar dominio, constantes y sentido de cada lugar del predicado.
2. Marcar quién cambia cuando decís «todos/algunos».
3. Restringir el cuantificador y conservar el mismo individuo dentro de la matriz.
4. Negar la expresión completa cuando el castellano dice «no es cierto que».

**a:** fijos g=Gene Kelly, Fx=famoso, Axy=x admira a y: $\exists x(Fx\land\neg Axg)$. **b:** Jx=x es jazzista, d=Duke Ellington, Exy=x escuchó a y: $\forall x(Jx\to Exd)$. **c:** r=Roma, Cx=camino: $\forall x(Cx\to Lxr)$. **d:** r=Raúl: $\neg\forall x(Ax\to Rrx)$, equivalente a ∃x(Ax∧¬Rrx).

**e:** k=Kafka,b=Max Brod; Vxy=x se avergüenza de y; Nx=x es novela; Dxy=x pertenece a y; Pxy=x publica y: $Vkk\land\neg Vbk\land\forall x((Nx\land Dxk)\to Pbx)$. No formalices «publicó todas sus novelas» como «publicó todas las novelas del mundo». Fuente: pp. 20, 64.

## 2.2.2-4 | Cuantificadores anidados y referencias complejas

### Ficha rápida

**Un cuantificador por elección; orden según dependencia.** ∀x∃y: y puede cambiar con x. ∃y∀x: el mismo y sirve para todos. Ningún pronombre puede quedar sin antecedente formal.

<!-- autosuficiencia-v2 -->

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Procedimiento para pronombres:** escribí primero una versión con nombres de variables: «una persona x prestó el auto a una persona y; x … respecto de ese mismo y». Abrí un único ∃y que alcance ambas cláusulas: ∃y(Persona(y)∧Prestó(x,y)∧Condición(x,y)). Dos existenciales separados permiten que la segunda cláusula se refiera a otra persona. Después colocá afuera el cuantificador o el nombre que corresponde a x.

**Ejemplo de dependencia:** «cada persona llevó a alguien a París» admite que Ana lleve a Bruno y Bruno a Carla. ∀x(Px→∃y(Py∧Lxyp)) permite elegir y después de fijar x. ∃y(Py∧∀x(Px→Lxyp)) exigiría un único acompañante común: es una afirmación más fuerte. Probá esta pequeña situación para decidir el orden.

**Memoria y otras expresiones complejas:** si el texto dice «no recuerda a quién se lo prestó», no lo reduzcas sin aclaración a «no recuerda a esa persona». Podés fijar una relación primitiva Rxy = x recuerda haber prestado su auto a y, y conservar y dentro del alcance de la cláusula del préstamo. Declarás esa lectura extensional para el ejercicio; no afirmás haber analizado toda la estructura de memoria con las conectivas. Lo mismo vale para colectivos y plurales: explicitá si se toma una lectura distributiva. Para exigir una tercera persona distinta, necesitás ≠ o una relación del diccionario que garantice distinción; ∃z solo no la garantiza.

### Procedimiento y ejemplos

1. Reescribí la oración sin pronombres ambiguos: quién hace qué a quién.
2. Elegí dominio y orden de relaciones.
3. Abrí cuantificadores de afuera adentro; mantené cada variable en todas sus referencias.
4. Retraducí y verificá que no hayas obligado a distintos objetos a ser uno solo.

**c:** D=personas y lugares, Px=x es persona, p=París y Lxyz=x lleva a y a z: $\forall x(Px\to\exists y(Py\land Lxyp))$. Los dos participantes son personas; París permanece constante. La clave restringe explícitamente x y deja implícita la condición personal de quien es llevado; aquí se explicitan ambas.

**d:** D=personas y cosas, Px=x es persona, Txy=x tiene y: $\neg\exists x(Px\land\forall yTxy)$, equivalente a ∀x(Px→∃y¬Txy). **f:** D=personas: $\exists x(Vx\land\forall y(Py\to Oxy))$, con V=vecino, P=político y Oxy=x odia a y. **h:** D=personas y argumentos: ∃x((Ax∧Vx)∧∀y(Py→¬Cxy)), con A=argumento, V=válido, P=persona y Cxy=x convence a y. Los diccionarios de estos incisos son independientes. No cuantificar inadvertidamente sobre ciudades cuando «alguien» significa una persona.

**a,b,m:** distinguir genérico universal de referencia a un individuo; en b «sólo asisten filósofos» = ∀x(Ax→Fx). **e,g:** mover la negación correctamente, no reemplazar «no todos» por «ninguno». **i:** si se exige «una tercera distinta», hace falta igualdad/desigualdad o una relación que lo codifique; declararlo, no añadir símbolos fuera del lenguaje. **j:** aclarar lectura distributiva de hermanos y “los de afuera”. **k,l:** el individuo que recibió/tomó el auto debe ser el mismo en la cláusula posterior; no uses otro ∃ independiente. Fuente: pp. 20–21, 64–65.

## 2.2.2-5 | Un diccionario para grupos de oraciones

### Ficha rápida

**No reinicies el diccionario en cada inciso.** Fijá la dirección de la relación con un ejemplo atómico: Bxy = x saca a bailar a y, no al revés.

<!-- autosuficiencia-v2 -->

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Diccionario adicional del grupo perros:** Axy=x es amigo de y; mantené su orientación durante todo el grupo. Aunque en castellano la amistad suele concebirse simétrica, no inviertas Axy a Ayx como regla lógica sin haber fijado esa interpretación.

**Baile (3)/(4), paso a paso:** elegí un anciano x con ∃xAx. En (3), para cada joven y, el anciano no lo invita: Jy→¬Bxy. En (4), para cada joven y, el joven no invita al anciano: Jy→¬Byx. El ∀y se agrega dentro del alcance del anciano elegido, y ambas condiciones se unen con ∧ a Ax. La única diferencia entre las fórmulas finales es decisiva: el orden de B.

**Perros (2):** fijá un perro x; negar que obedezca a todos los niños equivale a ∃y(Ny∧¬Oxy). Por eso ∀x(Px→∃y(Ny∧¬Oxy)) expresa lo mismo que la versión de abajo. Puede obedecer a otros niños. En ciudades, «todos» se restringe a personas y «alguna ciudad» a ciudades: al cambiar a un dominio mixto no se pueden omitir esas restricciones.

### Procedimiento y ejemplos

1. Prepará dominio, nombres y predicados para todo el grupo.
2. Traduce primero frases simples; después restricciones y negaciones.
3. Compará pares casi iguales: suelen evaluar inversión de argumentos u orden de cuantificadores.

**Baile:** D=personas; A=anciano, J=joven, Bxy=x saca a bailar a y. **(3):** ∃x(Ax∧∀y(Jy→¬Bxy)); **(4):** ∃x(Ax∧∀y(Jy→¬Byx)). En uno el anciano no invita; en el otro no es invitado. **(5):** ∀x(Jx→¬Bxx). **(6):** ∃x∃y(Ax∧Ay∧¬Bxy); no exige x≠y sin decirlo.

**Perros:** D=personas y animales; P=perro, N=niño, Oxy=x obedece a y. **(2):** ∀x(Px→¬∀y(Ny→Oxy)); **(3):** ∀x∀y((Px∧Oxy)→Ny). «No obedece a todos» no equivale a «no obedece a nadie». En (6), “éste” conserva el y amigo desobedecido.

**Ciudades:** D=personas y cosas; P=persona, C=ciudad, Vxy=x visitó y, p=Pedro. **(4):** ∀x(Px→∃y(Cy∧Vxy)). **(5):** ∃y(Cy∧∀x(Px→Vxy)). **(7):** ∀y((Cy∧Vpy)→∀x(Px→Vxy)): todos visitaron **esa misma** ciudad. **(8):** ∀x((Px∧∃y(Cy∧Vxy))→∀z(Cz→Vxz)). No omitir P en un dominio que incluye ciudades: «todos» aquí no dice que las ciudades también hayan viajado. Fuente: pp. 21, 65–66.

## 2.2.2-6 | Formalizar argumentos de primer orden

### Ficha rápida

**Dominio + interpretación → premisas separadas → conclusión con todo su alcance.** No confundas un modelo específico con el diccionario general que fija el significado.

<!-- autosuficiencia-v2 -->

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

#### Diccionarios y argumentos completos

Cada inciso usa D = personas y un diccionario independiente. Un predicado se interpreta como el conjunto de personas que cumplen la propiedad: por ejemplo I(N) = {d∈D: d es niño}. g designa a Guillermo. No necesitás inventar qué personas concretas pertenecen a cada conjunto para **formalizar**.

**Inciso a**

- Diccionario: N niño; T travieso; A adorable.
- Premisas: ∀x(Nx→Tx).
- Conclusión: Ng→(∀x(Tx→Ax)→Ag).

**Inciso b**

- Diccionario: G genio; C gran compositor; T temperamental.
- Premisas: ∃xGx→∀x(Cx→Gx); ∃xTx→∀x(Gx→Tx).
- Conclusión: ∃x(Gx∧Tx)→∀x(Cx→Tx).

**Inciso c**

- Diccionario: I inseguro; P psicólogo; E estudioso de la conducta.
- Premisas: ¬∃x(Ix∧Px); ∀x(Ex→Px).
- Conclusión: ¬∃x(Ex∧Ix).

**Inciso d**

- Diccionario: P parapsicólogo; C conductista; S psicólogo; E competente en cuestiones extrasensoriales.
- Premisas: ∀x(Px→¬Cx); ¬∃x(Sx∧Ex); ∀x(¬Cx→Ex).
- Conclusión: ∀x(Px→¬Sx).

**Inciso e**

- Diccionario: E ejecutivo; P poeta; I imaginativo; A amante del riesgo; G gusta de la poesía.
- Premisas: ∀x((Ex∧Px)→Ix); ∀x(Ix→Ax); ∃x(Ax∧¬Gx)→¬∃x(Px∧Ax).
- Conclusión: ∃x(Ix∧¬Gx)→¬∃x(Ex∧Px).

∈ significa «pertenece»; {d∈D: …} nombra el conjunto de miembros de D que cumplen lo que sigue a los dos puntos. En c/d/e el orden de una conjunción puede variar si se conserva la misma pareja de propiedades; no varíes el diccionario dentro del argumento.

### Cómo decidir y avanzar

**Ejemplo b construido desde el castellano:** «si hay un genio» abre ∃xGx como antecedente; «todos los grandes compositores son genios» da ∀x(Cx→Gx) como consecuente. Repetí la operación con la segunda premisa. La conclusión dice «si hay un genio temperamental»: el mismo testigo debe ser G y T, por eso ∃x(Gx∧Tx), no dos existenciales desligados.

**Cómo verificar tu entrega sin resolver otro ejercicio:** leé cada fórmula de los bloques en castellano y compará quiénes quedan incluidos, excluidos o condicionados. En a, Ng y ∀x(Tx→Ax) pertenecen al interior de la conclusión; no son premisas iniciales. En e, conservá tres negaciones en sus sitios: no gustar de poesía, no existir poeta amante del riesgo, no existir ejecutivo poeta. Formalizar no consiste en borrar las diferencias porque creas que el argumento es válido.

### Procedimiento y ejemplos

1. Declarar D y qué denota cada nombre; cada predicado unario se interpreta como conjunto, el binario como conjunto de pares.
2. Formalizar premisas y conclusión por separado, con las mismas letras.
3. Retraducir. Si además querés verificar validez, usar una demostración o buscar contramodelo; no alcanza un solo modelo favorable.

**a:** D=personas, g=Guillermo, N=niño,T=travieso,A=adorable. Premisa ∀x(Nx→Tx); conclusión $Ng\to(\forall x(Tx\to Ax)\to Ag)$. No conviertas los dos antecedentes de la conclusión en premisas originales.

**b:** dos universales condicionados por existencia; la conclusión empieza por «si hay un genio temperamental». **c:** inseguro y psicólogo incompatibles; estudiosos incluidos en psicólogos; concluir incompatibilidad entre estudiosos e inseguros. **d:** cadena parapsicólogo→no conductista→competente, incompatible con psicólogo. **e:** el testigo imaginativo al que no gusta poesía activa la premisa sobre amantes del riesgo; luego se excluye ejecutivo-poeta. Fuente: pp. 21–22, 66. Para las demostraciones, ver ficha 2.4-2.

## 2.2.2-7 | Límites del diccionario: «rojo»

### Ficha rápida

**No usar la misma letra como individuo y como predicado sin explicación.** Antes de declarar algo imposible, preguntá si otro diccionario puede preservar la inferencia.

<!-- autosuficiencia-v2 -->

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

#### Diccionario, dominio y moldes necesarios

El **dominio D** dice qué objetos considerás. Una constante nombra un objeto; Px expresa una propiedad de x y Rxy una relación de x con y. Escribí el orden: si Rxy = «x admira a y», Rab no significa que b admire a a. ∀x recorre todos los objetos de D; ∃x busca al menos uno. Dos variables pueden referirse al mismo objeto salvo que agregues una desigualdad autorizada.

| Castellano | Molde con predicados A y B |
| --- | --- |
| Todo A es B | ∀x(Ax→Bx) |
| Algún A es B | ∃x(Ax∧Bx) |
| Ningún A es B | ∀x(Ax→¬Bx), o ¬∃x(Ax∧Bx) |
| No todo A es B | ∃x(Ax∧¬Bx) |
| Sólo los A son B | ∀x(Bx→Ax) |
| Todo individuo se relaciona con alguno | ∀x∃yRxy; y puede variar con x |
| Hay uno que se relaciona con todos | ∃x∀yRxy; el mismo x sirve para todos |

En un dominio mixto usá un restrictor: ∀x(Persona(x)→…) no exige la propiedad a las ciudades. Para un testigo, ∃x(Persona(x)∧…) sí exige que sea persona. Las palabras Persona(x) son explicativas; en tu fórmula elegí una letra y declarala.

Conectivas: ¬ = no; ∧ = y/pero; ∨ = o inclusivo; A→B = si A entonces B (falla sólo con A verdadera y B falsa); ↔ = si y sólo si. «A si B» es B→A; «A sólo si B» es A→B. Negar cuantificadores cambia su tipo: ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. La negación sigue alcanzando **toda la matriz**. Armá primero el esqueleto en castellano y luego completá los predicados: no una variable nueva para cada pronombre si se refiere al mismo individuo.

### Cómo decidir y avanzar

**Prueba de la alternativa:** 1 Cr (premisa); 2 Tmr (premisa); 3 Cr∧Tmr (introducción de ∧: de A y B obtenés A∧B); 4 ∃y(Cy∧Tmy) (introducción de ∃: de una instancia A(r), obtenés ∃yA(y)). El testigo es r, el color rojo; sustituís sus dos apariciones pertinentes dentro de la fórmula completa. No cambiás m por y.

En el diccionario directo «Marte es rojo» sería Rm y «rojo es un color» sería Cr. Ninguna regla conecta automáticamente R y r por parecerse sus letras. El diccionario alternativo hace explícita esa conexión mediante Tmr: ésa es la razón de que la inferencia pueda reconstruirse. «Cuantificar sobre colores como objetos» no es «cuantificar sobre predicados».

### Procedimiento y ejemplo

La solución de cátedra observa que «rojo es un color» trata rojo como objeto, mientras «Marte es rojo» lo presenta como propiedad. Si ponés r=rojo y Rx=x es rojo sin vínculo entre ambos, la conexión inferencial se pierde.

Una alternativa de primer orden es incluir colores y objetos en el dominio: r=rojo, m=Marte, Cx=x es color, Txy=x tiene el color y. Premisas: Cr y Tmr. Conclusión: $\exists y(Cy\land Tmy)$. Se obtiene Cr∧Tmr y luego se generaliza existencialmente y. No requiere cuantificar sobre predicados: cuantifica sobre objetos del dominio que representan colores.

**Control:** la respuesta adecuada distingue la dificultad de la formalización directa indicada por la guía de una imposibilidad absoluta de expresar el argumento en LPO. Si la consigna espera discutir el límite, exponé ambos y declará la ampliación del diccionario. Fuente: pp. 22, 66.

## 2.3.1-1 | Evaluar en modelos finitos y gráficos

### Ficha rápida

**∀ = revisar todos; ∃ = encontrar uno. Rxy = flecha de x hacia y.** Dos variables pueden recibir el mismo objeto; ∃x∃y no significa «dos distintos».

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Planilla para no perder variables:** para ∃x∀yRyx hacé una fila por candidato a x y una columna por cada y. La celda dice si existe la flecha y→x. Una fila con todas las celdas verdaderas basta; si cada fila tiene una falsa, la fórmula es falsa. En el modelo a, la fila de Aristóteles tiene todas las flechas entrantes exigidas.

Para ∀x∀y∀z((Rxy∧Ryz)→Rxz), recorré ternas, incluyendo repeticiones. Si faltan x→y o y→z, el antecedente es falso y esa terna cumple el condicional. Sólo las cadenas de dos flechas exigen una flecha directa x→z. Para probar falsedad indicá una cadena concreta sin esa flecha; para verdad comprobá todas las cadenas, no sólo un ejemplo. Una flecha de ida no dibuja automáticamente la vuelta.

### Procedimiento

1. Copiá D, la denotación de constantes y las extensiones. Una flecha ausente hace falsa la atómica correspondiente.
2. Para Px, buscá x en el conjunto P. Para Rxy, buscá el par ordenado (x,y) en R.
3. Respetá el orden de cuantificadores: en ∃x∀y elegís un x que sirva para cada y; en ∀y∃x podés variar x.
4. Justificá V con testigos o recorrido; F con excepción o ausencia de testigos.

### Ejemplos y control

**a(4):** ∃x∀yRyx pide alguien que reciba flechas de todos: Aristóteles sirve. **a(7):** ∀x(Rxx∨Rxp) es falsa: Platón no se flecha a sí mismo ni flecha a Platón. **b(8):** ∃x∃y∃z(Px∧Py∧Pz) es V usando 1 para las tres variables: no hay desigualdades. **c(8):** Husserl no tiene flechas salientes; quien pertenece a Q cumple la condición.

**Control por modelos:** a: V,V,V,V,V,V,F. b: F,V,V,F,V,V,F,V. c: F,F,V,F,V,V,V,V. La reconstrucción de los gráficos se coteja con su imagen original y las extensiones explícitas. Fuente: pp. 22–23, 67.

## 2.3.1-2 | Justificar con cláusulas semánticas

### Ficha rápida

**Fórmula → cláusula → instancia/testigo → pertenencia al conjunto.** No te quedes en «se ve en el dibujo» si piden justificación por sustitución.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Expandir cuantificadores cuando el dominio está nombrado:** con D={I(a),I(b),I(c)}, ∀xA(x) se evalúa como A(a)∧A(b)∧A(c), y ∃xA(x) como A(a)∨A(b)∨A(c). Los nombres deben cubrir todo el dominio; no podés revisar sólo los objetos que tienen nombre si quedan otros. En ∃x∀yRxy, probá un candidato, por ejemplo c: Rca∧Rcb∧Rcc. Las tres flechas verifican ese candidato y alcanzan para el ∃ exterior.

**Convenciones que afectan d:** si a divide b significa «existe un entero k tal que b=a·k», entonces 0 divide 0 porque 0=0·k; no divide un número no nulo. Si se exige por definición divisor distinto de cero, 0 no divide ni siquiera 0. Declarar cuál convención se adopta es indispensable para el inciso sobre divisor cero: las respuestas difieren por definición, no por un cálculo mal hecho. Un primo es un entero mayor que 1 con divisores positivos sólo 1 y él mismo: 0 y 1 no son primos.

Para un universal sobre naturales, «probé 1,2,3» no alcanza. Usá una razón válida para n cualquiera: n+1 es natural y mayor que n. Para negar que haya un máximo, aplicá esa construcción al candidato que se proponga.

### Procedimiento y ejemplos

1. Si todos los objetos están nombrados, expandí ∀ como conjunción de instancias y ∃ como disyunción.
2. Aplicá cláusulas proposicionales hasta llegar a atómicas.
3. Cerrá indicando las denotaciones y pares que pertenecen o no a I(R).

**a(3):** ∃x∀yRxy es V: elegí c=P₃; Rca,Rcb,Rcc son V por las tres flechas salientes de P₃. **a(2):** es F por b=P₂: no es P y no tiene flechas salientes. **b(1):** V con x=y=1; no exige individuos distintos. **c(2):** ¬∀x∃yRyx es V: con x=3 no existe y en D={3,4,5,6} tal que y<3. Cuidado con el orden: Ryx significa que y es menor que x, no mayor.

Para **d**, dominio infinito, usá propiedades aritméticas generales; no enumeres algunos números como prueba universal. El inciso 6 depende de la convención sobre divisor cero (ver erratas). Para **e:** 11 prueba que hay un primo mayor que 7; x+1 prueba que siempre hay alguien mayor; no existe un máximo natural; Pa₄ es F porque 4 no es primo, lo que hace F la conjunción del último inciso. **f:** cinco casos nuevos en TAUT, con las condiciones que indica la consigna. Fuente: pp. 23–24, 67–72.

## 2.3.1-3 | Construir modelos y contramodelos de una fórmula

### Ficha rápida

**Intentá dominio {1}; si necesitás distinguir testigos, {1,2}.** Para falsar →: antecedente V y consecuente F. Para falsar ↔: valores distintos.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Qué escribir en la entrega:** modelo = D, constantes y extensiones; después evaluación. «P vacío» no es un modelo completo si faltan dominio o nombres que la fórmula usa. Una fórmula es contingente si tiene un modelo que la hace verdadera y otro que la hace falsa. Es verdad lógica si todos la hacen verdadera y falsedad lógica si ninguno la hace verdadera.

**Ejemplo c con ambas verificaciones:** D={1,2}, I(P)={1}: ∃xPx es verdadero por 1 y ∀xPx falso por 2, así el condicional es falso. Con el mismo dominio e I(P)=∅, el antecedente es falso y por eso el condicional es verdadero. Si el lenguaje de tu modelo incluye nombres, fijales también denotación, aunque no afecten esta fórmula.

**Cómo demostrar que la búsqueda debe parar:** si una fórmula afirma A→A, ninguna interpretación puede falsearla; si exige A∧¬A, ninguna puede satisfacerla. Para cuantificadas, usá un individuo arbitrario o un testigo de la hipótesis y las cláusulas de la ficha. Una lista de modelos pequeños nunca certifica por sí sola verdad lógica. Los resultados d,h,k y j indicados abajo exigen justamente ese argumento general; no se justifican diciendo que el programa no encontró una excepción.

**Certificados de los casos no contingentes:** d: ∃x(Px∧¬Px) nunca es verdadera, de modo que el condicional tiene antecedente falso en todo modelo. h: si todos son P, elegí un objeto del dominio no vacío: es testigo de ∃xPx. k: si hay un d que se relaciona con todos, para cada y ese mismo d prueba ∃xRxy. j: un testigo de ∃xPx sería P, pero ∀y¬Py lo haría no P: imposible.

**Banco completo para los contingentes:** en los siguientes modelos, las constantes que aparecen se interpretan como 1 salvo indicación contraria. a: D={1}, P={1}, Q=∅ da V; quitar P da F. b: D={1}, a=b=1, P={1} da V; P=∅ da F. c: D={1,2}, P=∅ da V; P={1} da F. e: D={1}, P=∅ da V; P={1} da F. f: D={1}, a=1, R={(1,1)} da V; R=∅ da F. g: D={1,2}, R=∅ da V; R={(1,2)} da F. i: D={1}, P=Q=∅, M=∅ da V por antecedente falso; P={1}, Q=M=∅ da F. l: D={1,2}, R=∅ da V por antecedente falso; R={(1,1),(2,2)} da F. En cada caso aplicá las cláusulas de la ficha para reconstruir la comprobación; los conjuntos no mencionados son irrelevantes para esa fórmula.

### Procedimiento y ejemplos

1. Descomponé la condición de verdad/falsedad que querés producir.
2. Elegí un dominio pequeño, denotaciones y extensiones que la satisfagan.
3. Evaluá la fórmula completa. No omitas interpretar constantes presentes.
4. Si decís que no hay contramodelo, justificá en general; no basta no encontrar uno pequeño.

**c:** ∃xPx→∀xPx es F con D={1,2}, P={1}. Es V con P=∅: antecedente F. **g:** simetría es V con R=∅ y F con R={(1,2)}. **l:** ∀y∃xRxy→∃x∀yRxy es F con D={1,2}, R={(1,1),(2,2)}: cada y recibe una flecha, nadie flecha a ambos.

**Clasificación:** d,h,k son verdades lógicas bajo dominio no vacío; j es falsedad lógica; a,b,c,e,f,g,i,l son contingentes. Para **e**, ∀x(Px→¬Px) es V con P vacío y F con P no vacío. Para **f**, agregá o quitá una flecha desde a. Fuente: pp. 24, 72.

## 2.3.1-4 | Satisfacibilidad conjunta

### Ficha rápida

**Un mismo modelo para TODAS las fórmulas.** Que cada fórmula tenga un modelo por separado no prueba satisfacibilidad conjunta.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Construcción acumulativa:** hacé dos listas: hechos obligatorios (por ejemplo P1 o R12) y prohibiciones (por ejemplo no R21). Una existencia agrega un testigo que respete ambas; un universal obliga a recorrer todos los objetos, incluidos los nuevos. Cada vez que agregás uno, revisá otra vez los universales: una existencia satisfecha puede haber roto otra fórmula.

En a, (1) obliga Rab y ¬Rba, mientras (3) obliga Rba. Ninguna elección de objetos elimina esa contradicción. En b completá el ejemplo con I(a)=1: D={1,2}, I(P)={1}, I(R)={(1,2)}. Hay un P, pero 2 no tiene sucesor, de modo que ∀x∃yRxy es falso. Para la segunda consigna, I(P)=∅ ya falsea una exigencia de existencia de P: no hace falta falsear las demás. No presentes varios modelos separados como si fueran uno que satisface conjuntamente el conjunto.

**Verificación completa de c:** con el modelo indicado abajo, (1) Pa,Pb,Pc son verdaderas porque 1,2,3 pertenecen a P, y ¬∀xPx es verdadera por 4. (2) Rab es verdadera y el testigo x=2 verifica Px∧Rax. (3) cada objeto tiene sucesor: 1→2, 2→2, 3→3, 4→4. (4) no hay 1→1 y el único no P, 4, no recibe flecha desde 1. Se satisfacen las cuatro a la vez. Para falsear alguna, mantener dominio y nombres pero poner P=∅ falsea (1).

**La tercera condición de b:** en el modelo D={1,2}, P={1}, a=1, R={(1,2)}, nadie recibe flechas de todos: 1 no recibe ninguna y 2 no recibe de 2. Por tanto ∃x∀yRyx es falsa y su condicional a Pa es verdadero. Esto completa la verificación junto con (1) existencia de P y (2) ausencia de sucesor para 2. En a, como no existe modelo conjunto, para el segundo pedido sirve D={1}, a=b=1, R=∅, P=∅: (1) es falsa porque su condicional interior es verdadero.

### Procedimiento y ejemplos

1. Convertí cada oración en restricciones: pertenencias obligatorias, pares prohibidos, testigos necesarios.
2. Completá un modelo pequeño sin violar lo acumulado.
3. Verificá todas las oraciones. Una incompatibilidad demostrada implica insatisfacibilidad.
4. Para el segundo pedido basta un modelo que falsee al menos una, no todas.

**a:** (1) fuerza Rab y ¬Rba, mientras (3) fuerza Rba: no hay modelo conjunto. **b:** D={1,2}, P={1}, R={(1,2)} da existencia de P y falsea ∀x∃yRxy porque 2 no tiene sucesor. **c:** la construcción oficial usa D={1,2,3,4}, a=1,b=2,c=3; P={1,2,3}; R={(1,2),(2,2),(3,3),(4,4)}. Comprobá fila por fila: no agregar flechas por intuición.

Para falsear al menos una en b o c podés probar P=∅ o R=∅, pero evaluá cuál cae. **d:** los modelos aleatorios de TAUT se resuelven con esta misma tabla de restricciones. Fuente: pp. 24–25, 72–73.

## 2.3.1-5 | Qué se conserva al extender un modelo

### Ficha rápida

**Agregar elementos a P conserva un testigo positivo; puede borrar un contraejemplo a “todos P”.** Leé exactamente qué permite cambiar la definición de extensión.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Definición usada aquí:** D⊆D′ significa que los objetos viejos siguen en el dominio ampliado; I(P)⊆I′(P) significa que quien ya era P sigue siéndolo, aunque puedan agregarse más P. ⊆ quiere decir «cada miembro del conjunto izquierdo pertenece al derecho». No significa que los conjuntos sean distintos: también permite igualdad.

Para ∃xPx, elegí el testigo viejo d∈I(P). Por la inclusión d∈I′(P), y además d∈D′: sigue siendo un testigo. Ese razonamiento cubre **cualquier** extensión admitida. Para ¬∀xPx, el testigo era una excepción, d∉I(P); la inclusión no obliga a que siga fuera. Con D={1,2}, P={1} y la extensión del mismo dominio a P′={1,2}, la excepción desaparece. Si en vez de eso ampliás sólo el dominio a {1,2,3} y dejás P={1}, persiste la falsedad de ∀xPx. Cambiar qué se amplía cambia el resultado.

### Procedimiento y ejemplos

1. Identificá por qué la fórmula original es V: un testigo o una excepción.
2. Preguntá si las modificaciones permitidas pueden hacer desaparecer esa razón.
3. Si pueden, construí una extensión concreta; si no, argumentá para todas las extensiones permitidas.

**a:** ∃xPx permanece V: el 1 ya estaba en P y I(P)⊆I′(P) no permite quitarlo. **b:** ¬∀xPx puede volverse F: mantené D′=D={1,2} y ampliá P′ a {1,2}. Ahora todos son P.

**Control:** no confundas “extensión” definida aquí por inclusiones con una extensión elemental o con una subestructura inducida que preserva exactamente todas las relaciones entre elementos antiguos. Si cambiás la noción de extensión, cambia el análisis. Fuente: pp. 25, 73.

## 2.3.1-6 | Sustitución frente a asignación

### Ficha rápida

**Objetos del dominio ≠ nombres disponibles.** Sustituir sólo por nombres puede omitir objetos sin nombre; las asignaciones recorren todo D.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Asignación frente a interpretación:** I fija lo que significa cada nombre y cada predicado. g asigna objetos a las variables. En Rxy, el par que buscás es (g(x),g(y)); en Rax, es (I(a),g(x)). Al evaluar ∃xA, probás asignaciones g[x/d], iguales a g salvo que x toma el objeto d. Las demás variables mantienen sus valores.

Si se introduce un nombre nuevo para un testigo, su interpretación debe indicar ese objeto; no alcanza escribir una letra. Cambiar sólo un nombre no cambia el dominio ni las extensiones de P o R. Cuando un ejemplo describe sólo las constantes que aparecen en la fórmula, las demás pueden completarse arbitrariamente dentro del dominio: se comparan las fórmulas pertinentes, no se ha descrito por ello una interpretación única de todo un lenguaje infinito.

### Procedimiento y ejemplo

1. Compará D con la lista de denotaciones de las constantes.
2. En el enfoque sustitucional restringido del ejercicio, probá las instancias nombradas.
3. En el asignacional, recorré todos los objetos, incluidos los innombrados.
4. Explicá la diferencia; no la presentes como contradicción dentro de una misma semántica.

En el modelo, Frege, Russell, Tarski y Gödel son P y tienen los nombres a₁…a₄. Quine está en D, no es P y no recibe uno de esos nombres. La conjunción Pa₁∧Pa₂∧Pa₃∧Pa₄ es V. El ∀ sustitucional restringido a esos nombres resulta V; el asignacional es F por x=Quine. Por eso el bicondicional del ejercicio da respectivamente V y F.

**Control:** el vocabulario usual tiene más constantes; el ejercicio presupone que no proporcionan un nombre para Quine. Si se agrega uno, desaparece esta discrepancia. La semántica estándar de primer orden evalúa cuantificadores sobre objetos del dominio. Fuente: pp. 25, 73.

## 2.3.2-1 | Demostrar consecuencia en primer orden

### Ficha rápida

**Modelo arbitrario con premisas V → demostrar C.** Para ∀, objeto arbitrario; para ∃, testigo. Sustitución por nombres requiere que los objetos estén nombrados, o extender el lenguaje con nombres auxiliares.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Probar consecuencia:** empezá «sea M una interpretación cualquiera que hace verdaderas todas las premisas». Tomá un objeto sólo cuando una existencia lo garantiza; tomalo arbitrario cuando vas a justificar un universal. Llegar a la conclusión en ese M arbitrario prueba validez. **Refutarla:** describí un M concreto que haga verdaderas todas las premisas y falsa la conclusión.

**Ejemplo i:** de ∃x¬Px elegí un testigo d con P falso. Por ∀x(Px∨Qx), Pd∨Qd es verdadero. Como Pd es falso, Qd debe ser verdadero. El mismo d prueba ∃xQx. No elegimos el testigo de Q independientemente: lo construimos usando el testigo de la primera premisa. En un universal, en cambio, un único d favorable no autoriza a concluir que todos cumplen la propiedad.

### Procedimiento y ejemplos

1. No fijes un modelo especial: tomá uno cualquiera que satisfaga las premisas.
2. Abrí universales sobre un objeto arbitrario y existenciales eligiendo un testigo disponible.
3. Aplicá las cláusulas hasta obtener la conclusión; indicá por qué el objeto sigue siendo arbitrario.

**e:** si ∃x∀yPxy, hay un d que se relaciona con todos. Para cualquier e, Pde; entonces existe x con Pxe. Como e era arbitrario, ∀y∃xPxy. El testigo d sirve para todos; la inversa no vale.

**a,b:** renombrar variable ligada no cambia verdad. **c,d:** dos universales o dos existenciales del mismo tipo se permutan. **f:** un objeto arbitrario es P y Q; P→R lo hace R. **g:** con dominio no vacío, ∀x(Px∧¬Px) es imposible; consecuencia vacua. **h:** conclusión tautológica para cada objeto. **i:** el testigo que no es P debe ser Q por la primera premisa. Fuente: pp. 25, 73–74.

## 2.3.2-2 | Dominio vacío

### Ficha rápida

**En D=∅, ∀ es V vacuamente y ∃ es F.** No existe testigo. Ésta es una variación deliberada de la convención estándar no vacía.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Cambio de convención:** esta consigna invita a considerar dominio vacío, a diferencia del marco habitual de la ficha. En él, ∀xA es verdadero porque no hay excepciones; ∃xA es falso porque no hay testigos. No evalúes A en un objeto inventado: no hay ninguno. Un lenguaje con constantes que deban denotar objetos no admite interpretación usual de esas constantes en D=∅; la comparación se hace para el fragmento y convención que permiten el dominio vacío.

Así ∀xPx→∃xPx resulta falso: antecedente verdadero y consecuente falso. En cambio ∃xPx→∀xPx resulta verdadero allí por antecedente falso, aunque no sea válido en dominios no vacíos. Para cada inciso recalculá los cuantificadores de afuera adentro y después las conectivas: no traslades automáticamente la respuesta obtenida bajo dominio no vacío.

### Procedimiento y ejemplos

1. Separá los cuantificadores principales.
2. Evaluá universales como V y existenciales como F, porque no hay objetos que los satisfagan o refuten.
3. Aplicá las conectivas externas.

**a:** ∃x(Px∨¬Px) es F: que la matriz sea tautológica no crea un objeto. **b:** ∀xPx→∃xPx es V→F, por tanto F. Ambas dejan de ser verdades lógicas si admitís el modelo vacío.

**Control:** estas fórmulas no usan constantes. Si el lenguaje tiene constantes que deben denotar objetos, admitir D vacío requiere además modificar esa condición de interpretación; no basta asignarles un objeto inexistente. Fuente: pp. 25–26, 75.

## 2.3.2-3 | Una fórmula que exige infinitud

### Ficha rápida

**Irreflexiva + transitiva + todo objeto tiene sucesor → cadena sin repetición.** “Sólo puede ser V en un dominio infinito” no equivale a “es V en todos los dominios infinitos”.

<!-- autosuficiencia-v2 -->

#### Qué es un modelo y cómo calcular en él

Un **modelo M=⟨D,I⟩** consta de un dominio D y una interpretación I. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos con propiedad P; I(R) es un conjunto de **pares ordenados** para una relación binaria. ∈ significa «pertenece»; ∉, «no pertenece»; ∅ es conjunto vacío. Un par ⟨u,v⟩ es una flecha de u hacia v; cambiar el orden cambia el par. Un bucle representa ⟨u,u⟩.

| Fórmula | Condición para ser verdadera |
| --- | --- |
| Pa | I(a) pertenece a I(P) |
| Rab | ⟨I(a),I(b)⟩ pertenece a I(R) |
| ∀xA(x) | A es verdadera para **cada** objeto de D |
| ∃xA(x) | A es verdadera para **al menos un** objeto de D |

Para una fórmula abierta, una **asignación** g elige un objeto para cada variable libre; reemplazá las variables por esos objetos al evaluar. A(x) significa aquí una fórmula en la que puede aparecer x. Los nombres se interpretan por I y las variables por g: no son lo mismo.

**Recorrido mecánico finito:** elegí un valor de la variable del cuantificador externo; recorré los valores de la siguiente dentro de ese caso; calculá los átomos y conectivas; recién entonces cerrá el cuantificador interior y seguí con el exterior. Para ∀, una excepción basta para F; para ∃, un testigo basta para V. Para ∀ verdadero o ∃ falso hay que revisar todos. Con D={1,2}, ∀x∃yRxy revisa «x=1 tiene algún sucesor» y «x=2 tiene algún sucesor» por separado. No exige un mismo sucesor.

#### Reglas de cálculo: todas las conectivas

Una **valuación** asigna 1 (verdadero) o 0 (falso) a cada letra p,q…; una misma letra conserva su valor en todas sus apariciones de una fila. A y B representan fórmulas completas, no necesariamente letras sueltas.

| A | B | ¬A | A∧B | A∨B | A→B | A↔B |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |

¬ invierte el valor; ∧ exige ambos verdaderos; ∨ exige al menos uno; → sólo falla con antecedente 1 y consecuente 0; ↔ exige valores iguales. **⊥**, si aparece, representa absurdo y vale 0 en la semántica clásica.

**Cómo calcular:** encontrá la operación más externa (**signo principal**); evaluá primero sus partes, desde las más internas. En ¬(p∧q) la principal es ¬; en ¬p∧q es ∧. V(A) significa «valor de A en la valuación V». No confundas calcular un valor con demostrar una fórmula mediante reglas de deducción.

### Cómo decidir y avanzar

**Traducí las condiciones:** irreflexiva = ningún x se relaciona consigo mismo; transitiva = si Rxy y Ryz entonces Rxz; cada objeto tiene sucesor = ∀x∃yRxy. «Sucesor» aquí significa alguien relacionado por R, no necesariamente el número siguiente.

**Por qué no alcanza un dominio finito:** suponé n objetos. Empezá por uno (dominio no vacío) y elegí sucesor n veces: obtenés una cadena de n+1 posiciones. Algún objeto se repite, porque sólo había n disponibles. La porción entre sus dos apariciones es un ciclo; por transitividad, el objeto se relaciona consigo mismo, contra irreflexividad. Por eso las tres condiciones no pueden cumplirse juntas en un modelo finito no vacío.

**Construcción que sí funciona:** D=ℕ y Rxy si x<y. Ningún número es menor que sí mismo; si x<y<z entonces x<z; cada x tiene x+1. Esa verificación muestra satisfacibilidad infinita. No significa que cualquier relación sobre un dominio infinito sirva: R=∅ falla en la exigencia de sucesores.

### Procedimiento y ejemplos

1. Traducí cada conyunto: no Rxx; si Rxy y Ryz, Rxz; para cada x hay y con Rxy.
2. Elegí un objeto inicial y seguí sucesores.
3. En un dominio finito, algún objeto se repite. La transitividad convertiría el ciclo en Raa, contradiciendo irreflexividad.
4. Para probar satisfacibilidad infinita, exhibí una relación adecuada; para negar verdad en todo modelo infinito, otra inadecuada.

**Modelo verdadero:** D=ℕ, R=<. Ningún n<n; < es transitiva; n+1 es sucesor de n. **Modelo falso infinito:** D=ℕ, R=∅: falla que todos tengan sucesor. También R=≤ falla irreflexividad.

**Control:** probar sólo que no hay bucles directos no excluye ciclos; para eso se usa transitividad. Fuente: pp. 26, 75.

## 2.4-1 | Deducción natural con cuantificadores

### Ficha rápida

**Instanciá universales; abrí existencias con testigos nuevos; generalizá sólo lo arbitrario.** Antes de cerrar una prueba, revisá supuestos abiertos y nombres que no pueden escapar. Abajo están las reglas proposicionales y las cuatro reglas cuantificacionales con sus restricciones.

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

#### Regla exacta de sustitución y captura

**[c/x]A** significa reemplazar por c **todas y sólo** las apariciones libres de x en A. Recorré el árbol: en átomos cambiá x por c; atravesá conectivas y ¬ sin alterarlas; al llegar a ∀x o ∃x, no entres a cambiar las x que gobierna. Al llegar a ∀y/∃y, continuá: ese cuantificador no liga x. No reemplaces la variable escrita junto al cuantificador.

Ejemplo: [c/x] (Rxy∧∀xRxx) da Rcy∧∀xRxx. No da Rcc∧∀cRcc. Si no hay x libre, el resultado es idéntico al original. Una **constante** c nunca es capturada por ∀y; si sustituyeras la **variable** y en ∀yRxy, producir ∀yRyy la capturaría. Primero renombrá el ligador con una variable nueva: ∀zRxz; después reemplazá la x libre por y: ∀zRyz. «Libre de captura» exige que una aparición antes libre no se vuelva ligada por la sustitución.

#### Reglas de cuantificadores y restricciones

En A(x), x indica los lugares libres elegidos de una fórmula; A(c) es el resultado de sustituirlos por c sin capturar variables. **Nombre fresco**: no aparece previamente en las premisas, en la meta ni en los otros supuestos abiertos relevantes. Usar nombres distintos para testigos distintos evita introducir igualdades que no te dieron.

| Regla | Desde | Hacia / condición |
| --- | --- | --- |
| E∀ | ∀xA(x) | A(c), con sustitución correcta |
| I∃ | A(c) | ∃xA(x); debe poder recuperarse A(c) reemplazando x por c en la matriz |
| I∀ | A(c), demostrada para c arbitrario | ∀xA(x); c no aparece en ninguna premisa o supuesto abierto del que dependa esa línea |
| E∃, forma de esta guía | ∃xA(x) y A(c)→C | C; c fresco no figura en C ni en las hipótesis externas de las que depende el condicional |

Para E∃, abrí A(c) como supuesto temporal con c nuevo, obtené una conclusión C **sin c**, cerrá por I→ y aplicá E∃. No reemplaces sin más «existe alguien» por una propiedad de un nombre previamente conocido. De ∃xPx no sale Pa para el a que ya estaba en el problema.

**Arbitrario ≠ testigo particular:** de Pa supuesto no podés concluir ∀xPx mientras siga abierto Pa. En cambio, de ∀x(Px→Qx), suponé Pc; obtené Qc; cerrá Pc→Qc y recién generalizá, siempre que c no aparezca en otra premisa o supuesto abierto del que dependas. La variable x de la conclusión debe dejar libres sólo las apariciones que querías cuantificar.

### Cómo decidir y avanzar

**Ejemplo del mecanismo universal:** de ∀x(Px→Qx) demostrá ∀xPx→∀xQx. 1 ∀x(Px→Qx), premisa; 2 ∀xPx, supuesto; 3 Pc→Qc, E∀1; 4 Pc, E∀2; 5 Qc, E→3,4; 6 ∀xQx, I∀5; 7 ∀xPx→∀xQx, I→2–6. c se eligió nueva y no aparece en la premisa ni en el supuesto abierto: Qc se obtuvo para un objeto arbitrario, no para uno especial.

**Ejemplo de la prohibición:** de ∃xPx no podés obtener ∀xPx. El testigo de la existencia puede ser el único P: D={1,2}, P={1}. Para E∃, usá una c nueva, suponé Pc y obtené una conclusión C que no mencione c; cerrá Pc→C y aplicá E∃ con la existencia. Si C contiene c, todavía dependés de quién era el testigo: no lo podés exportar como resultado general.

Al copiar la solución controlá cada I∀ y E∃ antes de revisar el resto: son los lugares donde una prueba de aspecto correcto suele dejar escapar un parámetro. En una equivalencia demostrable, hacé dos pruebas independientes.

### Procedimiento y ejemplo

1. Trabajá primero hacia la conectiva o cuantificador principal de la meta.
2. Elegí nombres nuevos y anotá cuándo son arbitrarios y cuándo testigos particulares.
3. Usá reglas proposicionales dentro de cada bloque.
4. Descargá los supuestos antes de generalizar o dejar escapar una conclusión.

**b, ∃xPx⊢∃yPy:** 1) ∃xPx, premisa. 2) Pa, supuesto con a fresco. 3) ∃yPy, I∃2. 4) Pa→∃yPy, I→2–3. 5) ∃yPy, E∃1,4 en la presentación de la guía. No concluís ∀yPy: el testigo no es arbitrario.

**a:** E∀ a un nombre arbitrario e I∀ con otro nombre de variable. **c:** dos testigos frescos y luego dos I∃ en orden inverso. **d:** testigo existencial fijo; objeto universal arbitrario. **e:** combinar instancia universal y testigo existencial. **f,g:** descomponer ∧ y negar/introducir ∨ según meta. **h,k:** supuesto que contradiga el existencial/universal. **i:** el testigo de P→Q recibe P de R y ¬Q de la universal; llegar a ⊥. **j:** instanciar z en un objeto arbitrario; casos Raz/Rbz dan el mismo ∃y. **l–ñ:** dualidades: dos direcciones y reglas clásicas donde hagan falta. **o:** el testigo ¬Q∧P, junto con Q∨R, fuerza R. **p:** TAUT 27–29 con control de frescura. Fuente: pp. 26, 75–77.

## 2.4-2 | De la formalización a la demostración

### Ficha rápida

**Usá el diccionario y los argumentos completos de esta ficha → copiá sus premisas → abrí la conclusión de afuera hacia adentro.** No cambies qué significa una letra a mitad de la prueba.

<!-- autosuficiencia-v2 -->

#### Reglas permitidas, con su significado

En estas reglas A, B y C representan **fórmulas completas**. I = introducción (construye una fórmula con la conectiva); E = eliminación (usa una fórmula que tiene esa conectiva principal). Las columnas indican qué fórmulas necesitás y cuál podés obtener; no autorizan a agregar premisas. ∧ = conjunción; ∨ = disyunción; → = condicional; ¬ = negación. DN = doble negación; Rep = repetición. E→ también se llama modus ponens.

| Regla | Datos | Resultado |
| --- | --- | --- |
| I∧ | A y B | A∧B |
| E∧ | A∧B | A, o B, según necesites |
| I∨ | A | A∨B, o B∨A; B puede ser cualquier fórmula |
| E∨ | A∨B, A→C, B→C | C: ambos casos llevan a la misma meta |
| E→ | A→B y A | B; el antecedente debe coincidir exactamente |
| DN | ¬¬A | A; también se admite el sentido A a ¬¬A en clásica |
| Rep | A en una línea accesible | A, sin cambiarla |

**Cómo escribir una prueba:** numerá cada premisa; debajo, una fórmula por línea y a su lado regla + números utilizados. «E→ 2,1» dice que usaste el condicional de 2 y su antecedente en 1. De p∧(q∧r), E∧ da p o q∧r: para obtener r necesitás otra E∧. De p→q y q **no** sale p. De p∨q **no** podés extraer p ni q. No borres una sola ¬: ¬¬¬p se reduce a ¬p, no a p.

Un argumento Γ⊢C pide derivar C desde las premisas Γ; con ⊢C no hay premisas. ⊣⊢ pide dos derivaciones, una por sentido. Escribir una fórmula que casualmente sea verdadera no es una justificación de prueba.

#### Supuestos: reglas adicionales y cómo cerrar bloques

Un **supuesto** es una hipótesis temporal para explorar una meta. Marcá el comienzo del bloque y trabajá dentro de él; no es una nueva premisa permanente. Una línea es **accesible** si pertenece al bloque actual o a un bloque exterior aún abierto. Las líneas internas de un bloque cerrado no se pueden citar desde fuera; sí su conclusión descargada.

| Regla | Bloque o datos necesarios | Resultado fuera del bloque |
| --- | --- | --- |
| I→ | Suponer A en i; obtener B en j | A→B, citando i–j y cerrando A |
| E¬ | A y ¬A disponibles | ⊥ (contradicción) |
| I¬ | Suponer A en i; obtener ⊥ en j | ¬A, citando i–j y cerrando A |
| EFSQ · explosión | ⊥ disponible | C, cualquier fórmula; no descarga supuestos por sí misma |
| DN clásica | ¬¬A | A; habilita prueba por contradicción clásica |

**Cómo elegir el siguiente paso:** si la meta es A→B, suponé A y buscá B; si es ¬A, suponé A y buscá ⊥; si es A∧B, conseguí cada parte. Si tenés A∨B y querés C, construí A→C y B→C con dos bloques separados, luego E∨. Si buscás una fórmula positiva y no hay vía directa, en clásica podés suponer su negación, llegar a ⊥, cerrar con I¬ y quitar la doble negación con DN.

**Si te trabás:** extraé conjunciones, aplicá condicionales cuyo antecedente ya tengas y mirá qué le falta a la regla final de tu meta. No hagas I∨ con una fórmula enorme al azar. Cerrá del bloque más interno al externo. Por ejemplo: 1) p supuesto; 2) q supuesto; 3) p por Rep 1; 4) q→p por I→2–3; 5) p→(q→p) por I→1–4. En 4 ya no podés usar q fuera de su bloque. Esto es una estrategia de búsqueda, no una garantía de prueba breve.

#### Cómo leer primer orden desde cero

**LPO** = lógica de predicados de primer orden. a,b,c… son constantes (nombres); x,y,z… son variables. Ambas clases son **términos**: ocupan lugares de individuos. P,Q,R… son predicados. La **aridad** es el número de lugares: P unario da Px; R binario da Rxy o Rab. Un término solo no afirma algo; un predicado con los términos requeridos sí forma una fórmula atómica.

Las fórmulas se construyen desde átomos con ¬A, (A∧B), (A∨B), (A→B), (A↔B), ∀xA y ∃xA. ∀ se lee «para todo»; ∃, «existe al menos uno». El **alcance** de un cuantificador es su fórmula matriz. ∀xPx∧Qx tiene principal ∧: ∀x alcanza sólo Px. En ∀x(Px∧Qx) alcanza ambos predicados. Una negación o cuantificador tiene un hijo en el árbol; una conectiva binaria tiene dos.

Una aparición de x está **ligada** si, dentro del alcance de ∀x o ∃x, ese cuantificador la gobierna; el más cercano de la misma variable es su ligador. Si no, está **libre**. ∀y no liga x. **Cerrada/oración**: no queda ninguna aparición libre. **Abierta/función proposicional**: queda al menos una. Un cuantificador **vacuo**, como ∃xPb, no liga ninguna aparición pero no hace mal formada la fórmula.

En esta guía una misma A impresa puede abreviar predicados de aridades distintas: Aa y Aaa se tratan como dos letras de predicado. Declarar esa convención; no rechazar automáticamente las expresiones mixtas.

#### Regla exacta de sustitución y captura

**[c/x]A** significa reemplazar por c **todas y sólo** las apariciones libres de x en A. Recorré el árbol: en átomos cambiá x por c; atravesá conectivas y ¬ sin alterarlas; al llegar a ∀x o ∃x, no entres a cambiar las x que gobierna. Al llegar a ∀y/∃y, continuá: ese cuantificador no liga x. No reemplaces la variable escrita junto al cuantificador.

Ejemplo: [c/x] (Rxy∧∀xRxx) da Rcy∧∀xRxx. No da Rcc∧∀cRcc. Si no hay x libre, el resultado es idéntico al original. Una **constante** c nunca es capturada por ∀y; si sustituyeras la **variable** y en ∀yRxy, producir ∀yRyy la capturaría. Primero renombrá el ligador con una variable nueva: ∀zRxz; después reemplazá la x libre por y: ∀zRyz. «Libre de captura» exige que una aparición antes libre no se vuelva ligada por la sustitución.

#### Reglas de cuantificadores y restricciones

En A(x), x indica los lugares libres elegidos de una fórmula; A(c) es el resultado de sustituirlos por c sin capturar variables. **Nombre fresco**: no aparece previamente en las premisas, en la meta ni en los otros supuestos abiertos relevantes. Usar nombres distintos para testigos distintos evita introducir igualdades que no te dieron.

| Regla | Desde | Hacia / condición |
| --- | --- | --- |
| E∀ | ∀xA(x) | A(c), con sustitución correcta |
| I∃ | A(c) | ∃xA(x); debe poder recuperarse A(c) reemplazando x por c en la matriz |
| I∀ | A(c), demostrada para c arbitrario | ∀xA(x); c no aparece en ninguna premisa o supuesto abierto del que dependa esa línea |
| E∃, forma de esta guía | ∃xA(x) y A(c)→C | C; c fresco no figura en C ni en las hipótesis externas de las que depende el condicional |

Para E∃, abrí A(c) como supuesto temporal con c nuevo, obtené una conclusión C **sin c**, cerrá por I→ y aplicá E∃. No reemplaces sin más «existe alguien» por una propiedad de un nombre previamente conocido. De ∃xPx no sale Pa para el a que ya estaba en el problema.

**Arbitrario ≠ testigo particular:** de Pa supuesto no podés concluir ∀xPx mientras siga abierto Pa. En cambio, de ∀x(Px→Qx), suponé Pc; obtené Qc; cerrá Pc→Qc y recién generalizá, siempre que c no aparezca en otra premisa o supuesto abierto del que dependas. La variable x de la conclusión debe dejar libres sólo las apariciones que querías cuantificar.

#### Diccionarios y argumentos completos

Cada inciso usa D = personas y un diccionario independiente. Un predicado se interpreta como el conjunto de personas que cumplen la propiedad: por ejemplo I(N) = {d∈D: d es niño}. g designa a Guillermo. No necesitás inventar qué personas concretas pertenecen a cada conjunto para **formalizar**.

**Inciso a**

- Diccionario: N niño; T travieso; A adorable.
- Premisas: ∀x(Nx→Tx).
- Conclusión: Ng→(∀x(Tx→Ax)→Ag).

**Inciso b**

- Diccionario: G genio; C gran compositor; T temperamental.
- Premisas: ∃xGx→∀x(Cx→Gx); ∃xTx→∀x(Gx→Tx).
- Conclusión: ∃x(Gx∧Tx)→∀x(Cx→Tx).

**Inciso c**

- Diccionario: I inseguro; P psicólogo; E estudioso de la conducta.
- Premisas: ¬∃x(Ix∧Px); ∀x(Ex→Px).
- Conclusión: ¬∃x(Ex∧Ix).

**Inciso d**

- Diccionario: P parapsicólogo; C conductista; S psicólogo; E competente en cuestiones extrasensoriales.
- Premisas: ∀x(Px→¬Cx); ¬∃x(Sx∧Ex); ∀x(¬Cx→Ex).
- Conclusión: ∀x(Px→¬Sx).

**Inciso e**

- Diccionario: E ejecutivo; P poeta; I imaginativo; A amante del riesgo; G gusta de la poesía.
- Premisas: ∀x((Ex∧Px)→Ix); ∀x(Ix→Ax); ∃x(Ax∧¬Gx)→¬∃x(Px∧Ax).
- Conclusión: ∃x(Ix∧¬Gx)→¬∃x(Ex∧Px).

∈ significa «pertenece»; {d∈D: …} nombra el conjunto de miembros de D que cumplen lo que sigue a los dos puntos. En c/d/e el orden de una conjunción puede variar si se conserva la misma pareja de propiedades; no varíes el diccionario dentro del argumento.

### Cómo decidir y avanzar

**a completo:** 1 ∀x(Nx→Tx), premisa; 2 Ng, supuesto externo; 3 ∀x(Tx→Ax), supuesto interno; 4 Ng→Tg, E∀1; 5 Tg, E→4,2; 6 Tg→Ag, E∀3; 7 Ag, E→6,5; 8 ∀x(Tx→Ax)→Ag, I→3–7; 9 Ng→(∀x(Tx→Ax)→Ag), I→2–8. No generalices sobre g: es Guillermo, y la conclusión habla de él.

**b, todas las decisiones:** suponé ∃x(Gx∧Tx). Para obtener ∃xGx, abrí un testigo nuevo c con Gc∧Tc, extraé Gc y aplicá I∃; cerrá ese bloque y eliminá el ∃ inicial. Hacé análogamente ∃xTx. Con las dos premisas condicionales obtenés ∀x(Cx→Gx) y ∀x(Gx→Tx). Ahora elegí un parámetro nuevo d, suponé Cd, instanciá los dos universales y aplicá E→ dos veces para Td. Cerrá Cd→Td; generalizá ∀x(Cx→Tx); cerrá el supuesto existencial inicial. No generalices sobre c mientras el supuesto sobre su propiedad particular esté abierto.

**c:** suponé ∃x(Ex∧Ix); bajo su testigo nuevo c, extraé Ec e Ic; E∀ y E→ dan Pc; I∧ e I∃ dan ∃x(Ix∧Px), que contradice la primera premisa. Exportá ⊥ mediante E∃ y cerrá la negación del supuesto existencial.

**d:** tomá c arbitraria y suponé Pc. La primera y tercera premisas, por E∀ y E→, dan ¬Cc y Ec. Suponé Sc; juntá Sc∧Ec, introducí ∃x(Sx∧Ex) y contradice la segunda premisa. Cerrá ¬Sc; cerrá Pc→¬Sc; generalizá, porque c ya no está en ningún supuesto abierto.

**e:** suponé ∃x(Ix∧¬Gx). Su testigo c tiene Ic y ¬Gc; la segunda premisa da Ac, y así ∃x(Ax∧¬Gx). Exportá esta existencia mediante E∃; la tercera premisa da ¬∃x(Px∧Ax). Suponé ahora ∃x(Ex∧Px), con testigo nuevo d. Ed∧Pd da Id por la primera premisa y Ad por la segunda; Pd∧Ad da ∃x(Px∧Ax), contradicción. Exportá ⊥; cerrá ¬∃x(Ex∧Px); cerrá el condicional exterior. Las dos existencias requieren bloques separados: no identifiques sus testigos.

**Numeración de la clave:** el solucionario impreso incluye un ejemplo adicional como b; los argumentos c,d,e,f de esa clave corresponden respectivamente a b,c,d,e de esta consigna. Guiate por las premisas enumeradas arriba, no sólo por la letra impresa.

**Otras dos erratas que afectan las pruebas:** en la solución c de la clave, línea 7, Tb se extrae por E∧ de la línea 5, no de 6. En la solución e, líneas 10–12, hay que construir Sa∧Ea con las líneas 9 y 8 y luego ∃x(Sx∧Ex): sólo esa existencia contradice la premisa 2. Sa∧Pa no lo hace.

### Procedimiento y ejemplos

**a:** desde ∀x(Nx→Tx), suponé Ng y después ∀x(Tx→Ax). Instanciá ambas universales en g: Ng→Tg y Tg→Ag. Dos E→ dan Ag. Cerrá primero el segundo supuesto y después el primero: $Ng\to(\forall x(Tx\to Ax)\to Ag)$.

**b:** suponé que existe un genio temperamental y abrí un testigo fresco d. Gd permite introducir ∃xGx y así habilita la primera premisa; Td permite ∃xTx para la segunda. Para un c arbitrario con Cc, obtenés Gc y luego Tc. Cerrá Cc, generalizá c, eliminá el testigo d y cerrá el antecedente existencial. No uses d como si fuera el compositor arbitrario.

**c:** un supuesto estudioso e inseguro da psicólogo e inseguro, contra la premisa. **d:** suponé parapsicólogo c; obtené ¬Cc y luego Ec; si fuera psicólogo, contradicción. Cerrá la negación, el condicional y la universal. **e:** un testigo imaginativo que no gusta de poesía es amante del riesgo; activa «ningún poeta es amante del riesgo». Un supuesto ejecutivo-poeta genera imaginación y riesgo, contradicción. Cerrá ese supuesto antes de eliminar el testigo inicial.

**Control final:** conclusión fuera de todos los supuestos auxiliares, nombres frescos que no escapan y referencias a líneas disponibles. En pp. 77–78 el solucionario tiene desajustes de rótulos; emparejá por la fórmula, no sólo por la letra del inciso. Fuente: pp. 21–22, 26, 66, 77–78.
