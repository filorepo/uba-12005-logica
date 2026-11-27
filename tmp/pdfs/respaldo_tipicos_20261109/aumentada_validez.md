# Una semántica para LPO · Validez

## Validez · Ejercicio 1 · Página 25

**Consigna:** Pruebe los siguientes hechos por sustitución.

En cada caso se parte de un modelo cualquiera de las premisas. Los nombres auxiliares c,d designan objetos de ese modelo; si hace falta, se amplía el lenguaje con nombres para ellos. Así la sustitución no omite objetos sin nombre. Ninguna prueba se limita a un dominio particular.

<span data-original="SV1a"></span>

### a) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,Px \models  \forall y\,Py
$$

1. Sea M cualquier modelo de ∀xPx. Por la cláusula de ∀, Pc es verdadera para todo nombre c que designe un objeto del dominio.

2. La sustitución de c por y en Py da la misma instancia Pc. Todas esas instancias son V.

3. Por ∀, ∀yPy es V. Cambiar la letra ligada no cambia los objetos recorridos.

<span data-original="SV1b"></span>

### b) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\exists x\,Px \models  \exists y\,Py
$$

1. Si M satisface la premisa, existe un objeto d con P. Nombralo c; entonces Pc es V.

2. Pc es también una instancia de Py al reemplazar y por c.

3. Por ∃, ∃yPy es V. El mismo objeto sirve para ambas variables.

<span data-original="SV1c"></span>

### c) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,\forall y\,Pxy \models  \forall y\,\forall x\,Pxy
$$

1. Si la premisa es V, Pcd es V para cualesquiera nombres c,d del dominio.

2. Fijá d arbitrario. Como Pcd es V para todo c, ∀xPxd es V.

3. Como d también fue cualquiera, ∀y∀xPxy es V. No se invirtieron los argumentos: sólo el orden de recorrerlos.

<span data-original="SV1d"></span>

### d) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\exists x\,\exists y\,Pxy \models  \exists y\,\exists x\,Pxy
$$

1. La premisa da un par de objetos nombrados c,d con Pcd verdadera.

2. Con d fijo, c prueba ∃xPxd.

3. Ese d prueba ∃y∃xPxy. Se conserva el mismo par y se cambia el orden de introducir las existencias.

<span data-original="SV1e"></span>

### e) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\exists x\,\forall y\,Pxy \models  \forall y\,\exists x\,Pxy
$$

1. Existe un objeto c tal que Pcd es V para cada d.

2. Tomá un d cualquiera. Ese mismo c sirve para ∃xPxd.

3. Como el argumento vale para cada d, ∀y∃xPxy es V. El testigo común de la premisa puede reutilizarse.

<span data-original="SV1f"></span>

### f) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,Px\land \forall x\,Qx, \forall x\,(Px\to Rx) \models  \forall x\,Rx
$$

1. Sea M un modelo de ambas premisas y c cualquier nombre del dominio. Por ∧ y ∀, Pc es V.

2. Por la segunda premisa, Pc→Rc es V. Si Pc es V, Rc tiene que ser V para que el condicional sea V.

3. Como c fue arbitrario, ∀xRx es V. La información sobre Q no hace falta.

<span data-original="SV1g"></span>

### g) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,(Px\land \neg Px) \models  \exists y\,Ry
$$

1. El dominio es no vacío: tomá cualquier objeto y nombralo c.

2. Si la premisa fuera V, Pc∧¬Pc sería V; exigiría Pc V y Pc F a la vez. No hay modelo de esa premisa.

3. Por eso no hay modelo con premisa V y conclusión F. La consecuencia es válida, aunque ∃yRy por sí sola no sea válida.

<span data-original="SV1h"></span>

### h) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,Rx \models  \forall x\,(Px\lor \neg Px)
$$

1. En cualquier modelo y para cada objeto c, Pc es V o F.

2. Si es V, la disyunción Pc∨¬Pc es V. Si es F, ¬Pc es V y la disyunción también.

3. Por ∀, la conclusión es V en cualquier modelo, incluidos todos los de la premisa. No hace falta usar R.

<span data-original="SV1i"></span>

### i) Consecuencia semántica

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,(Px\lor Qx), \exists x\,\neg Px \models  \exists y\,Qy
$$

1. La segunda premisa da un objeto c con ¬Pc verdadera, es decir, Pc falsa.

2. La primera premisa exige Pc∨Qc verdadera para ese mismo c. Como Pc es F, Qc debe ser V.

3. Por la cláusula existencial, ∃yQy es V.

<span data-extra="V61" data-group="v1" data-number="1"></span>

### extra-1) Afirmar el consecuente no prueba el antecedente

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

<span data-extra="V62" data-group="v1" data-number="2"></span>

### extra-2) Una existencia de condicional no conecta dos existencias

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

<span data-extra="V63" data-group="v1" data-number="3"></span>

### extra-3) Una fila completa no completa las demás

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

<span data-extra="V64" data-group="v1" data-number="4"></span>

### extra-4) Tener salidas no garantiza recibir flechas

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

<span data-extra="V65" data-group="v1" data-number="5"></span>

### extra-5) Cada objeto elige una alternativa diferente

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

<span data-extra="V75" data-group="v1" data-number="6"></span>

### extra-6) Justificar una consecuencia sin elegir un modelo

**Enunciado:** Pruebe por modelos: ∀x(Px→∃y(Qy∧Rxy)), ∀y(Qy→Sy) ⊨ ∀x(Px→∃y(Sy∧Rxy)).

1. Sea M un modelo cualquiera de las dos premisas. Elegí un objeto d cualquiera. Si d no tiene P, el condicional de la conclusión ya es V.

2. Si d tiene P, la primera premisa da un objeto e con Q y relacionado desde d: Qe y Rde son V.

3. La segunda premisa exige Qe→Se; por eso Se es V. El mismo e cumple Se∧Rde y prueba la existencia del consecuente.

4. Así el condicional es V para cualquier d. Por ∀, la conclusión es V en todo modelo de las premisas: la consecuencia es válida.

<span data-extra="N-V1-1" data-group="v1" data-number="7"></span>

### extra-7) Proyectar una propiedad universal

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,(Px\land Qx) \models  \forall x\,Px
$$

1. Sea M un modelo cualquiera de la premisa. Para cualquier nombre c del dominio, Pc∧Qc es V por ∀.

2. Por la cláusula de ∧, Pc es V. Como c designa un objeto arbitrario, todas las instancias de Px son V.

3. Por ∀, la conclusión es V. Si hay objetos sin nombre, se usan nombres auxiliares para abarcar también esos objetos.

<span data-extra="N-V1-2" data-group="v1" data-number="8"></span>

### extra-8) Combinar una universal y una existencia

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,(Px\to Qx), \exists x\,Px \models  \exists x\,Qx
$$

1. Sea M cualquier modelo de ambas premisas. La existencia da un objeto nombrado c con Pc V.

2. La universal exige Pc→Qc V. Como Pc es V, Qc debe ser V.

3. Por la cláusula de ∃, c prueba ∃xQx. No se eligió un modelo particular.

<span data-extra="N-V1-3" data-group="v1" data-number="9"></span>

### extra-9) Negar una existencia a partir de una incompatibilidad

**Enunciado:** Pruebe el siguiente hecho por sustitución.

$$
\forall x\,(Px\to \neg Qx) \models  \neg \exists x\,(Px\land Qx)
$$

1. Sea M cualquier modelo de la premisa. Si la conclusión fuera F, habría un objeto c con Pc y Qc verdaderas.

2. La premisa exigiría Pc→¬Qc V; con Pc V, ¬Qc tendría que ser V. Esto contradice Qc V.

3. No puede existir ese testigo. La existencia es F y su negación V: la consecuencia es válida.


## Validez · Ejercicio 2 · Página 25–26 · Opcional

**Consigna:** Suponga que dejamos de lado la restricción de que el dominio de un modelo es siempre no vacío. Indique si las siguientes fórmulas siguen siendo lógicamente verdaderas.

<span data-original="SV2a"></span>

### a) Admitir un dominio vacío

**Enunciado:** Suponga que dejamos de lado la restricción de que el dominio de un modelo es siempre no vacío. Indique si la fórmula sigue siendo lógicamente verdadera.

$$
\exists x\,(Px\lor \neg Px)
$$

1. Con dominio vacío no existe un objeto que pueda servir de testigo.

2. La existencia es falsa, aunque su matriz sea una instancia de tercero excluido. Deja de ser lógicamente verdadera si se permiten dominios vacíos.

<span data-original="SV2b"></span>

### b) Admitir un dominio vacío

**Enunciado:** Suponga que dejamos de lado la restricción de que el dominio de un modelo es siempre no vacío. Indique si la fórmula sigue siendo lógicamente verdadera.

$$
\forall x\,Px\to \exists x\,Px
$$

1. En dominio vacío el universal es V porque no hay excepciones; la existencia es F porque no hay testigos.

2. El condicional tiene antecedente V y consecuente F, por lo que es F. También deja de ser lógicamente verdadero.

<span data-extra="N-V2-1" data-group="v2" data-number="1"></span>

### extra-1) Un existencial exterior con matriz válida

**Enunciado:** ¿Sigue siendo lógicamente verdadera ∃x∀y(Py∨¬Py) si se admite el dominio vacío?

1. En cualquier dominio no vacío, Py∨¬Py es V para cada y; el universal es V y cualquier x prueba la existencia exterior.

2. En el dominio vacío, el universal interior sigue siendo V por vacuidad. Pero no hay x para la existencia exterior.

3. La fórmula completa es F en el vacío: deja de ser lógicamente verdadera al permitirlo.

<span data-extra="N-V2-2" data-group="v2" data-number="2"></span>

### extra-2) Una dualidad que resiste el dominio vacío

**Enunciado:** ¿Sigue valiendo ¬∀xPx↔∃x¬Px si se admite el dominio vacío?

1. Sí. En un dominio no vacío, negar que todos tengan P equivale a que exista un objeto sin P.

2. En el dominio vacío, ∀xPx es V y su negación F; ∃x¬Px también es F porque no hay testigos.

3. Los dos lados tienen el mismo valor incluso en el vacío; el bicondicional sigue siendo válido.


## Validez · Ejercicio 3 · Página 26 · Opcional

**Consigna:** ¿Puede la siguiente fórmula ser verdadera en algún modelo con dominio finito? ¿Es verdadera en todo modelo con dominio infinito?

<span data-original="SV3"></span>

### Fórmula y resolución) Una condición que exige infinitud

**Enunciado:** ¿Puede la siguiente fórmula ser verdadera en algún modelo con dominio finito? ¿Es verdadera en todo modelo con dominio infinito?

$$
\forall x\,\neg Rxx\land \forall x\,\forall y\,\forall z\,((Rxy\land Ryz)\to Rxz)\land \forall x\,\exists y\,Rxy
$$

1. La primera parte exige irreflexividad; la segunda, transitividad; la tercera, una salida desde cada objeto.

2. Partí de d₀. Debe haber d₁ con Rd₀d₁, luego d₂ con Rd₁d₂ y así sucesivamente.

3. En un dominio finito no vacío algún objeto se repetiría. La transitividad a lo largo del ciclo produciría Rdd para ese objeto, contradiciendo la irreflexividad. Por eso no hay modelo finito no vacío.

4. Sí hay un modelo infinito: D=ℕ y R es “menor que”. Nadie es menor que sí mismo, el orden es transitivo y cada n tiene n+1.

5. No es verdadera en todo modelo infinito: sobre ℕ con R vacío falla la tercera parte, porque ningún objeto tiene salida.

<span data-extra="N-V3-1" data-group="v3" data-number="1"></span>

### extra-1) Qué pasa al quitar transitividad

**Enunciado:** ¿Puede ∀x¬Rxx∧∀x∃yRxy ser verdadera en un dominio finito? Dé un modelo y explique por qué no se aplica el argumento de infinitud.

1. Sí. En D={1,2}, usá R={(1,2),(2,1)}. No hay lazos y cada objeto tiene una salida.

2. Al seguir salidas se repiten objetos, pero ya no se exige transitividad. El ciclo no obliga a agregar (1,1) ni (2,2).

3. La transitividad era indispensable para convertir un ciclo en un lazo y obtener la contradicción.

$$
\begin{aligned}D&=\lbrace1,2\rbrace\\I(R)&=\lbrace\langle1,2\rangle,\langle2,1\rangle\rbrace\end{aligned}
$$

<span data-extra="N-V3-2" data-group="v3" data-number="2"></span>

### extra-2) Qué pasa al permitir lazos

**Enunciado:** ¿Puede ∀x∀y∀z((Rxy∧Ryz)→Rxz)∧∀x∃yRxy ser verdadera en un dominio con un solo objeto?

1. Sí: elegí D={1} e I(R)={(1,1)}. El único objeto tiene una salida hacia sí mismo.

2. La única terna posible es (1,1,1). Su condicional es V, pues tanto el antecedente como el consecuente son V.

3. La relación es transitiva y cumple la existencia para cada objeto. Sin irreflexividad, no se fuerza un dominio infinito.

$$
\begin{aligned}D&=\lbrace1\rbrace\\I(R)&=\lbrace\langle1,1\rangle\rbrace\end{aligned}
$$
