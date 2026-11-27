# Variantes resueltas · Modelos y validez (V51–V75)

## V51 · Un condicional con consecuente falso

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(a)&=1 \\
I(b)&=2 \\
I(P)&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 2,1\rangle\rbrace
\end{aligned}
$$

$$
Pa\to Rab
$$

1. I(a)=1 pertenece a I(P), así que Pa es V.

2. El par necesario para Rab es (1,2). No está en I(R): Rab es F. La presencia de (2,1) no sirve porque invierte la relación.

3. Un condicional con antecedente V y consecuente F es F.

**Resultado: falsa.**

## V52 · Una fila vacía refuta una universal

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,1\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,\exists y\,Rxy
$$

1. Para x=1 sirve y=2; para x=2 sirve y=1.

2. Para x=3 no hay ningún par que empiece con 3. Todos los y del dominio fallan.

3. La instancia ∃yR3y es F; ese solo x hace falso el universal.

**Resultado: falsa.**

## V53 · Una fila completa prueba una existencia

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,3\rangle, \langle 2,1\rangle, \langle 2,2\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\exists x\,\forall y\,Rxy
$$

1. Probá x=2. Los tres pares (2,1),(2,2),(2,3) están en I(R).

2. Por eso el universal interior es V para x=2.

3. Ese testigo basta para la existencia exterior. No importa que otras filas estén incompletas.

**Resultado: verdadera.**

## V54 · Una columna completa

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,3\rangle, \langle 2,3\rangle, \langle 3,3\rangle\rbrace
\end{aligned}
$$

$$
\exists y\,\forall x\,Rxy
$$

1. Elegí y=3 y mantenelo fijo.

2. Para x=1,2,3, los pares con destino 3 pertenecen a I(R). El universal interior es V.

3. Por ∃, la fórmula es V: todos se relacionan con el mismo objeto 3.

**Resultado: verdadera.**

## V55 · Una columna que no recibe flechas

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 2,1\rangle, \langle 3,2\rangle\rbrace
\end{aligned}
$$

$$
\forall y\,\exists x\,Rxy
$$

1. Los destinos 1 y 2 reciben flechas: (1,1) y (3,2) ofrecen testigos.

2. El destino 3 no aparece como segundo componente de ningún par. Para y=3 la existencia es F.

3. Por ∀, la fórmula es F. Que todas las filas tengan salida no alcanza para que cada columna reciba una.

**Resultado: falsa.**

## V56 · Un universal restringido verdadero

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(P)&=\lbrace 1, 3\rbrace \\
I(Q)&=\lbrace 2\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 3,2\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,(Px\to \exists y\,(Qy\land Rxy))
$$

1. Los únicos objetos con P son 1 y 3. Para ambos, y=2 tiene Q y recibe una flecha desde ellos.

2. Para x=2, Px es F y su condicional es V, aunque no tenga salidas.

3. Todas las instancias son V; el universal es V.

**Resultado: verdadera.**

## V57 · Ningún testigo satisface toda la conjunción

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(R)&=\lbrace \langle 2,1\rangle, \langle 2,2\rangle\rbrace
\end{aligned}
$$

$$
\exists x\,(Px\land \forall y\,Rxy)
$$

1. x=1 tiene P, pero su fila está vacía; no cumple ∀yRxy.

2. x=2 se relaciona con todos, pero no tiene P.

3. Cada candidato falla en alguna parte de la conjunción. No se pueden combinar propiedades de distintos objetos: la existencia es F.

**Resultado: falsa.**

## V58 · Una sola flecha sin inversa

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,1\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,\forall y\,(Rxy\to Ryx)
$$

1. Para refutar una universal basta una pareja que falle. Probá x=2,y=3.

2. R2,3 es V porque (2,3) está en I(R); R3,2 es F porque falta (3,2).

3. El condicional de esa pareja es F. La fórmula es F: la relación no es simétrica.

**Resultado: falsa.**

## V59 · Dos pasos sin conexión directa

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\forall x\,\forall y\,\forall z\,((Rxy\land Ryz)\to Rxz)
$$

1. Elegí x=1,y=2,z=3. Están las flechas 1 a 2 y 2 a 3.

2. El antecedente Rxy∧Ryz es V, pero falta (1,3), de modo que Rxz es F.

3. Ese condicional falso refuta la universal. La relación no es transitiva.

**Resultado: falsa.**

## V60 · El mayor de un dominio finito

**Enunciado:** Evalúe la fórmula en el modelo dado y justifique el resultado paso a paso.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle, \langle 1,3\rangle, \langle 2,3\rangle\rbrace
\end{aligned}
$$

$$
\exists x\,\forall y\,(Ryx\lor Rxx)
$$

1. R significa aquí menor que según la extensión dada. Todos los lazos Rxx son F.

2. Para cualquier candidato x, el universal incluye y=x. Allí Ryx también se vuelve Rxx y la disyunción es F.

3. Ningún x sirve, ni siquiera 3. Ser el mayor no significa ser mayor que sí mismo: la fórmula es F.

**Resultado: falsa.**

## V61 · Afirmar el consecuente no prueba el antecedente

**Enunciado:** Decida si la conclusión se sigue semánticamente de las premisas. Si no, construya un contramodelo.

$$
\forall x\,(Px\to Qx), \exists x\,Qx \models  \exists x\,Px
$$

$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\emptyset \\
I(Q)&=\lbrace 1\rbrace
\end{aligned}
$$

1. La primera premisa es V: para el único objeto Px es F, de modo que el condicional es V.

2. La segunda premisa es V por el testigo 1, que tiene Q.

3. La conclusión es F porque no hay ningún P. El mismo modelo hace verdaderas ambas premisas y falsa la conclusión: no es una consecuencia válida.

## V62 · Una existencia de condicional no conecta dos existencias

**Enunciado:** Decida si la conclusión se sigue semánticamente de las premisas. Si no, construya un contramodelo.

$$
\exists x\,(Px\to Qx) \models  \exists x\,Px\to \exists x\,Qx
$$

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\emptyset
\end{aligned}
$$

1. La premisa es V: x=2 no tiene P, por lo que su condicional Px→Qx es V aunque Q esté vacío.

2. En la conclusión, ∃xPx es V por 1 y ∃xQx es F. Su condicional es F.

3. El testigo que hace verdadero el condicional de la premisa no es un P que produzca Q. El argumento es inválido.

## V63 · Una fila completa no completa las demás

**Enunciado:** Decida si la conclusión se sigue semánticamente de las premisas. Si no, construya un contramodelo.

$$
\exists x\,\forall y\,Rxy \models  \forall x\,\exists y\,Rxy
$$

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 1,2\rangle\rbrace
\end{aligned}
$$

1. La premisa es V: x=1 se relaciona con ambos objetos.

2. En la conclusión falla x=2, cuya fila no tiene ninguna salida.

3. Es un contramodelo: la existencia de un objeto relacionado con todos no asegura una salida para cada objeto.

## V64 · Tener salidas no garantiza recibir flechas

**Enunciado:** Decida si la conclusión se sigue semánticamente de las premisas. Si no, construya un contramodelo.

$$
\forall x\,\exists y\,Rxy \models  \forall y\,\exists x\,Rxy
$$

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 2,1\rangle\rbrace
\end{aligned}
$$

1. Para x=1 y x=2 sirve y=1. La premisa es V.

2. La columna y=2 no recibe flechas; su existencia interior es F. La conclusión es F.

3. La diferencia es la dirección: filas con salida y columnas con entrada son condiciones distintas.

## V65 · Cada objeto elige una alternativa diferente

**Enunciado:** Decida si la conclusión se sigue semánticamente de las premisas. Si no, construya un contramodelo.

$$
\forall x\,(Px\lor Qx) \models  \forall x\,Px\lor \forall x\,Qx
$$

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\lbrace 2\rbrace
\end{aligned}
$$

1. El objeto 1 cumple P y el 2 cumple Q. Cada instancia de Px∨Qx es V; la premisa es V.

2. ∀xPx es F por 2; ∀xQx es F por 1. La disyunción de universales es F.

3. El universal de una disyunción no exige que todos cumplan el mismo disyunto. El argumento es inválido.

## V66 · Un condicional entre universales

**Enunciado:** Clasifique ∀xPx→∀xQx como válida, contingente o insatisfacible. Dé los modelos necesarios.

1. Para falsearlo necesitás que todos tengan P y que alguien no tenga Q. Un objeto alcanza.

2. Para hacerlo verdadero podés hacer falso el antecedente: basta dejar P vacío.

3. Los dos modelos siguientes dan resultados diferentes; la fórmula es contingente.

**Modelo verdadero**

$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\emptyset \\
I(Q)&=\emptyset
\end{aligned}
$$

**Modelo falso**

$$
\begin{aligned}
D&=\lbrace 1\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\emptyset
\end{aligned}
$$

## V67 · Debilitar la propiedad de una existencia

**Enunciado:** Clasifique ∃xPx→∃x(Px∨Qx) y justifique sin limitarse a un ejemplo.

1. Sea M cualquier modelo. Si no hay P, el antecedente es F y el condicional V.

2. Si hay P, elegí un testigo d. Como Pd es V, Pd∨Qd es V aunque no sepamos Qd.

3. El mismo d prueba la existencia del consecuente. En todos los casos el condicional es V: es válida.

## V68 · Una condición universal y su excepción

**Enunciado:** Clasifique ∀x(Px→Qx)∧∃x(Px∧¬Qx).

1. Si la fórmula fuera V, su existencia daría un objeto d con Pd V y Qd F.

2. Su universal exigiría Pd→Qd V para ese mismo d. Pero ese condicional tiene antecedente V y consecuente F.

3. Las dos partes no pueden ser verdaderas a la vez: la fórmula es insatisfacible. En cualquier modelo falla al menos una.

## V69 · Satisfacer una inclusión y una excepción

**Enunciado:** Construya un modelo de las tres oraciones: ∃xPx; ∀x(Px→Qx); ∃x¬Qx. Explique por qué un solo objeto no alcanza.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(P)&=\lbrace 1\rbrace \\
I(Q)&=\lbrace 1\rbrace
\end{aligned}
$$
1. 1 pertenece a P, así que satisface la primera existencia.

2. Todo P pertenece a Q: 1 tiene ambas propiedades y para 2 el antecedente P es F. La universal es V.

3. 2 no tiene Q y satisface la última existencia.

4. Con un único objeto, la primera y segunda oraciones le exigirían Q y la tercera ¬Q. Necesitás al menos dos objetos.

## V70 · Reflexividad sin simetría

**Enunciado:** Construya un modelo de ∀xRxx y ∃x∃y(Rxy∧¬Ryx).

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 2,2\rangle\rbrace
\end{aligned}
$$
1. Incluí los dos lazos: así cada objeto se relaciona consigo mismo y la universal es V.

2. Agregá (1,2), pero no (2,1). Para x=1,y=2, Rxy es V y Ryx es F.

3. Ese par satisface la existencia. La reflexividad no exige simetría; ambas condiciones de la consigna son compatibles.

## V71 · Un conjunto incompatible por dos pasos

**Enunciado:** Decida si {∀x(Px→Qx), ∀x(Qx→Rx), ∃x(Px∧¬Rx)} es satisfacible.

1. La existencia obligaría a tener un objeto d con P y sin R.

2. La primera universal le daría Q; la segunda, R.

3. El mismo objeto tendría R y ¬R. No puede existir un modelo común: el conjunto es insatisfacible.

## V72 · Tres propiedades distintas de una relación

**Enunciado:** Determine si la relación del modelo es reflexiva, simétrica y transitiva. Justifique cada respuesta.

$$
\begin{aligned}
D&=\lbrace 1, 2, 3\rbrace \\
I(R)&=\lbrace \langle 1,1\rangle, \langle 1,2\rangle, \langle 2,2\rangle, \langle 2,3\rangle, \langle 3,3\rangle\rbrace
\end{aligned}
$$
1. Reflexiva significa ∀xRxx. Están los tres lazos: es reflexiva.

2. Simétrica significa ∀x∀y(Rxy→Ryx). Está (1,2) y falta (2,1): no es simétrica.

3. Transitiva significa ∀x∀y∀z((Rxy∧Ryz)→Rxz). Están (1,2) y (2,3), pero falta (1,3): no es transitiva.

## V73 · Una variable libre y otra ligada con el mismo nombre

**Enunciado:** Evalúe Rxy∧∃xRxy con g(x)=2 y g(y)=2 en el modelo siguiente.

$$
\begin{aligned}
D&=\lbrace 1, 2\rbrace \\
I(R)&=\lbrace \langle 1,2\rangle\rbrace
\end{aligned}
$$
1. En el primer átomo usá la asignación inicial: Rxy se evalúa como R2,2, que es F.

2. En el existencial se cambia sólo x. Con x=1 y manteniendo y=2, el par (1,2) está en R: ∃xRxy es V.

3. La conjunción tiene valores F y V, por lo que es F. La x ligada del segundo componente no modifica la x libre del primero.

## V74 · Funciones dentro de una evaluación

**Enunciado:** En D={1,2}, a nombra 1, P se interpreta como {1}, y f intercambia los objetos: f(1)=2, f(2)=1. Evalúe Pf(a) y ∀xPf(f(x)).


$$
\begin{aligned}
D&=\lbrace1,2\rbrace\\
I(a)&=1 & I(P)&=\lbrace1\rbrace\\
I(f)(1)&=2 & I(f)(2)&=1
\end{aligned}
$$

1. Evaluá el término de adentro hacia afuera: a denota 1 y f(a) denota 2. Como 2 no pertenece a P, Pf(a) es F.

2. Aplicar f dos veces devuelve el objeto inicial: f(f(1))=1 y f(f(2))=2.

3. Para x=2, Pf(f(x)) es F. Esa instancia refuta la universal, que también es F.

## V75 · Justificar una consecuencia sin elegir un modelo

**Enunciado:** Pruebe por modelos: ∀x(Px→∃y(Qy∧Rxy)), ∀y(Qy→Sy) ⊨ ∀x(Px→∃y(Sy∧Rxy)).

1. Sea M un modelo cualquiera de las dos premisas. Elegí un objeto d cualquiera. Si d no tiene P, el condicional de la conclusión ya es V.

2. Si d tiene P, la primera premisa da un objeto e con Q y relacionado desde d: Qe y Rde son V.

3. La segunda premisa exige Qe→Se; por eso Se es V. El mismo e cumple Se∧Rde y prueba la existencia del consecuente.

4. Así el condicional es V para cualquier d. Por ∀, la conclusión es V en todo modelo de las premisas: la consecuencia es válida.
