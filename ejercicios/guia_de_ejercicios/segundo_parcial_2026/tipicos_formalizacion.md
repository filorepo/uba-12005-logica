# Formalización de argumentos

## Separar premisas y conclusión

La palabra “por tanto” marca qué se quiere concluir. Un “si” dentro de esa conclusión no agrega una premisa: introduce un antecedente que debe quedar dentro de los paréntesis. “Todos los A son B” se escribe con un condicional; “algunos A son B”, con una conjunción bajo el existencial.


### F-base-1 · Animales en extinción

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos animales están en extinción. Si están en extinción, no están a salvo. Por lo tanto, algunos animales no están a salvo.»

**Dominio y diccionario:** Seres; Ax: animal; Ex: está en extinción; Sx: está a salvo.

**Resolución paso a paso**

1. La segunda oración elide el sujeto. Aquí se lee “todo ser que está en extinción no está a salvo”. Si se la restringe a animales, también es adecuada ∀x((Ax∧Ex)→¬Sx). Elegí una lectura y explicitala; ambas permiten la conclusión.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Ax\land Ex)
$$

**Premisa 2**

$$
\forall x\,(Ex\to \neg Sx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ax\land \neg Sx)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F-base-2 · Moby Dick y dos condicionales

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todas las ballenas son mamíferos. Por ende, si Moby Dick es una ballena, entonces, si todos los mamíferos son vertebrados, Moby Dick es vertebrado.»

**Dominio y diccionario:** Animales; Bx: ballena; Mx: mamífero; Vx: vertebrado; m: Moby Dick.

**Resolución paso a paso**

1. Hay una sola premisa. La conclusión completa empieza en “si Moby Dick…”. Primero armá el condicional interior ∀x(Mx→Vx)→Vm y después anteponé Bm→. No reemplaces esa conclusión por Vm.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Bx\to Mx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Bm\to (\forall x\,(Mx\to Vx)\to Vm)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F01 · Animales y protección

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos animales están heridos. Todo ser herido necesita atención. Por lo tanto, algunos animales necesitan atención.»

**Dominio y diccionario:** Seres; Ax: animal; Hx: herido; Nx: necesita atención.

**Resolución paso a paso**

1. “Algunos animales” introduce un mismo individuo con dos propiedades. La conclusión conserva que es animal.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Ax\land Hx)
$$

**Premisa 2**

$$
\forall x\,(Hx\to Nx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ax\land Nx)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F02 · Estudiantes y becas

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos estudiantes trabajan. Ninguna persona que trabaja recibe esta beca. Por lo tanto, algunos estudiantes no reciben esta beca.»

**Dominio y diccionario:** Personas; Ex: estudiante; Tx: trabaja; Bx: recibe esta beca.

**Resolución paso a paso**

1. “Ninguna” se traduce como una condición universal con consecuente negado; no como inexistencia de trabajadores.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Ex\land Tx)
$$

**Premisa 2**

$$
\forall x\,(Tx\to \neg Bx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ex\land \neg Bx)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F03 · Plantas y sequía

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunas plantas están en sequía. Si una planta está en sequía, necesita agua. Por lo tanto, algunas plantas necesitan agua.»

**Dominio y diccionario:** Seres; Px: planta; Sx: está en sequía; Ax: necesita agua.

**Resolución paso a paso**

1. La segunda premisa restringe explícitamente a plantas: su antecedente reúne Px y Sx.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Px\land Sx)
$$

**Premisa 2**

$$
\forall x\,((Px\land Sx)\to Ax)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Px\land Ax)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F04 · Pacientes y alta

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos pacientes tienen fiebre. Ningún individuo con fiebre puede recibir el alta. Por lo tanto, algunos pacientes no pueden recibir el alta.»

**Dominio y diccionario:** Personas; Px: paciente; Fx: tiene fiebre; Ax: puede recibir el alta.

**Resolución paso a paso**

1. La negación de la conclusión queda dentro del alcance de ∃: existe un paciente sin alta.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Px\land Fx)
$$

**Premisa 2**

$$
\forall x\,(Fx\to \neg Ax)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Px\land \neg Ax)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F05 · Libros sin catalogar

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos libros no están catalogados. Todo objeto no catalogado requiere revisión. Por lo tanto, algunos libros requieren revisión.»

**Dominio y diccionario:** Objetos; Lx: libro; Cx: catalogado; Rx: requiere revisión.

**Resolución paso a paso**

1. El antecedente de la segunda premisa es ¬Cx. No se niega el condicional entero.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Lx\land \neg Cx)
$$

**Premisa 2**

$$
\forall x\,(\neg Cx\to Rx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Lx\land Rx)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F06 · Músicos y artistas

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los músicos son artistas. Algunos estudiantes son músicos. Por lo tanto, algunos estudiantes son artistas.»

**Dominio y diccionario:** Personas; Mx: músico; Ax: artista; Ex: estudiante.

**Resolución paso a paso**

1. La palabra “todos” no aporta existencia; el testigo aparece en la segunda premisa.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Mx\to Ax)
$$

**Premisa 2**

$$
\exists x\,(Ex\land Mx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ex\land Ax)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F07 · Investigadores y curiosidad

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos investigadores son docentes. Todos los docentes son curiosos. Por lo tanto, algunos investigadores son curiosos.»

**Dominio y diccionario:** Personas; Ix: investigador; Dx: docente; Cx: curioso.

**Resolución paso a paso**

1. El investigador y el docente de la primera premisa son el mismo x.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Ix\land Dx)
$$

**Premisa 2**

$$
\forall x\,(Dx\to Cx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ix\land Cx)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F08 · Viajeros y documentos

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos viajeros perdieron el pasaporte. Quien perdió el pasaporte no puede embarcar. Por lo tanto, algunos viajeros no pueden embarcar.»

**Dominio y diccionario:** Personas; Vx: viajero; Px: perdió el pasaporte; Ex: puede embarcar.

**Resolución paso a paso**

1. “Quien” expresa una generalización: para cualquier persona, perder el pasaporte implica no poder embarcar.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Vx\land Px)
$$

**Premisa 2**

$$
\forall x\,(Px\to \neg Ex)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Vx\land \neg Ex)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F09 · Minerales y conductividad

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los metales son conductores. Por ende, si esta muestra es un metal, entonces, si todos los conductores transmiten corriente, esta muestra transmite corriente.»

**Dominio y diccionario:** Objetos; Mx: metal; Cx: conductor; Tx: transmite corriente; a: esta muestra.

**Resolución paso a paso**

1. La única premisa es la primera oración. Los dos “si” pertenecen a la conclusión y se anidan.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Mx\to Cx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Ma\to (\forall x\,(Cx\to Tx)\to Ta)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F10 · Robles y raíces

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los robles son árboles. Por ende, si este ejemplar es un roble, entonces, si todos los árboles tienen raíces, este ejemplar tiene raíces.»

**Dominio y diccionario:** Seres; Rx: roble; Ax: árbol; Tx: tiene raíces; a: este ejemplar.

**Resolución paso a paso**

1. El nombre queda fijo como a. El universal dentro de la conclusión sigue cuantificando sobre x.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Rx\to Ax)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Ra\to (\forall x\,(Ax\to Tx)\to Ta)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F11 · Cuadrados y lados

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los cuadrados son rectángulos. Por ende, si esta figura es un cuadrado, entonces, si todos los rectángulos tienen cuatro lados, esta figura tiene cuatro lados.»

**Dominio y diccionario:** Figuras; Cx: cuadrado; Rx: rectángulo; Lx: tiene cuatro lados; a: esta figura.

**Resolución paso a paso**

1. La forma exterior de la conclusión es Ca→(…→La). No conviertas el segundo antecedente en premisa.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Cx\to Rx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Ca\to (\forall x\,(Rx\to Lx)\to La)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F12 · Poetas y sensibilidad

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los poetas son escritores. Por ende, si Ana es poeta, entonces, si todos los escritores son sensibles, Ana es sensible.»

**Dominio y diccionario:** Personas; Px: poeta; Ex: escritor; Sx: sensible; a: Ana.

**Resolución paso a paso**

1. Usá a en las afirmaciones sobre Ana; usá x en las generalizaciones.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Px\to Ex)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Pa\to (\forall x\,(Ex\to Sx)\to Sa)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F13 · Delfines y vertebrados

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los delfines son mamíferos. Por ende, si Flipper es un delfín, entonces, si todos los mamíferos son vertebrados, Flipper es vertebrado.»

**Dominio y diccionario:** Animales; Dx: delfín; Mx: mamífero; Vx: vertebrado; f: Flipper.

**Resolución paso a paso**

1. Conservá los dos condicionales y el orden de sus antecedentes.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Dx\to Mx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Df\to (\forall x\,(Mx\to Vx)\to Vf)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F14 · Becarios y acceso

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los becarios son estudiantes. Por ende, si Bruno es becario, entonces, si todos los estudiantes tienen acceso, Bruno tiene acceso.»

**Dominio y diccionario:** Personas; Bx: becario; Ex: estudiante; Ax: tiene acceso; b: Bruno.

**Resolución paso a paso**

1. La constante b no es una variable cuantificada; designa siempre a Bruno.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Bx\to Ex)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Bb\to (\forall x\,(Ex\to Ax)\to Ab)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F15 · Aves y respiración

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todas las aves son animales. Por ende, si este ejemplar es un ave, entonces, si todos los animales respiran, este ejemplar respira.»

**Dominio y diccionario:** Seres; Ax: ave; Nx: animal; Rx: respira; a: este ejemplar.

**Resolución paso a paso**

1. Ave y animal son predicados distintos, aunque empiecen con la misma letra en castellano.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Ax\to Nx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Aa\to (\forall x\,(Nx\to Rx)\to Ra)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F16 · Programadores y lectura

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los programadores son lectores. Por ende, si Carla es programadora, entonces, si todos los lectores comprenden instrucciones, Carla comprende instrucciones.»

**Dominio y diccionario:** Personas; Px: programador; Lx: lector; Cx: comprende instrucciones; c: Carla.

**Resolución paso a paso**

1. La C mayúscula es un predicado; c minúscula es un nombre. Cc es una fórmula atómica.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Px\to Lx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Pc\to (\forall x\,(Lx\to Cx)\to Cc)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F17 · Universal seguido de condición existencial

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los investigadores son curiosos. Si existe algún investigador, entonces existe alguien curioso.»

**Dominio y diccionario:** Personas; Ix: investigador; Cx: curioso.

**Resolución paso a paso**

1. Leé la segunda oración como conclusión del argumento. La existencia figura como antecedente, no como premisa afirmada.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Ix\to Cx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,Ix\to \exists x\,Cx
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F18 · Condición con dos propiedades

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los médicos son profesionales. Por tanto, si Ana es médica y docente, Ana es profesional.»

**Dominio y diccionario:** Personas; Mx: médica; Px: profesional; Dx: docente; a: Ana.

**Resolución paso a paso**

1. “Médica y docente” forma todo el antecedente; la conjunción queda dentro de los paréntesis.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Mx\to Px)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
(Ma\land Da)\to Pa
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F19 · Nadie imprudente está protegido

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Ningún imprudente está protegido. Algunos navegantes son imprudentes. Por lo tanto, algunos navegantes no están protegidos.»

**Dominio y diccionario:** Personas; Ix: imprudente; Px: protegido; Nx: navegante.

**Resolución paso a paso**

1. “Ningún I es P” permite que existan I; sólo exige que no sean P.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Ix\to \neg Px)
$$

**Premisa 2**

$$
\exists x\,(Nx\land Ix)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Nx\land \neg Px)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F20 · Negación y nombre propio

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los exploradores son valientes. Por tanto, si Diego es explorador, entonces, si ningún valiente abandona, Diego no abandona.»

**Dominio y diccionario:** Personas; Ex: explorador; Vx: valiente; Ax: abandona; d: Diego.

**Resolución paso a paso**

1. La negación afecta al abandono, tanto en el universal interior como en la afirmación sobre Diego.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Ex\to Vx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Ed\to (\forall x\,(Vx\to \neg Ax)\to \neg Ad)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F21 · Dos condiciones encadenadas

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los lectores estudian. Todos los que estudian aprueban. Por tanto, si Julia es lectora, Julia aprueba.»

**Dominio y diccionario:** Personas; Lx: lector; Ex: estudia; Ax: aprueba; j: Julia.

**Resolución paso a paso**

1. Aquí sí hay dos premisas afirmadas antes de “por tanto”; no las metas dentro de la conclusión.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Lx\to Ex)
$$

**Premisa 2**

$$
\forall x\,(Ex\to Ax)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
Lj\to Aj
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.


### F22 · Conservar dos propiedades

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos estudiantes son músicos y trabajadores. Todo trabajador es responsable. Por tanto, algunos estudiantes son músicos y responsables.»

**Dominio y diccionario:** Personas; Ex: estudiante; Mx: músico; Tx: trabajador; Rx: responsable.

**Resolución paso a paso**

1. Las tres propiedades iniciales corresponden al mismo testigo. No separes la premisa en tres existencias.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Ex\land (Mx\land Tx))
$$

**Premisa 2**

$$
\forall x\,(Tx\to Rx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ex\land (Mx\land Rx))
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F23 · Relación con una persona nombrada

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Algunos estudiantes admiran a Ada. Quien admira a Ada lee. Por tanto, algunos estudiantes leen.»

**Dominio y diccionario:** Personas; Ex: estudiante; Axy: x admira a y; Lx: lee; a: Ada.

**Resolución paso a paso**

1. En Axa, x es quien admira y a es Ada. El mismo orden se conserva en ambas premisas.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Ex\land Axa)
$$

**Premisa 2**

$$
\forall x\,(Axa\to Lx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Ex\land Lx)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F24 · No todos cumplen la condición

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «No todos los turistas tienen seguro. Quien no tiene seguro no puede ingresar. Por tanto, algún turista no puede ingresar.»

**Dominio y diccionario:** Personas; Tx: turista; Sx: tiene seguro; Ix: puede ingresar.

**Resolución paso a paso**

1. “No todos los turistas” exige una excepción: un turista sin seguro; no afirma que ningún turista lo tenga.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\exists x\,(Tx\land \neg Sx)
$$

**Premisa 2**

$$
\forall x\,(\neg Sx\to \neg Ix)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\exists x\,(Tx\land \neg Ix)
$$

**Control:** La misma variable une las propiedades del individuo cuya existencia se concluye.


### F25 · Condicional con el universal primero

**Enunciado:** Formalice el siguiente razonamiento, indicando dominio, diccionario, premisas y conclusión: «Todos los perros son mamíferos. Por tanto, si todos los mamíferos respiran, entonces, si Lila es una perra, Lila respira.»

**Dominio y diccionario:** Animales; Px: perro; Mx: mamífero; Rx: respira; l: Lila.

**Resolución paso a paso**

1. El orden verbal cambió: el universal es ahora el antecedente exterior. Los paréntesis reproducen ese orden.
2. Traducí las afirmaciones dadas como premisas:

**Premisa 1**

$$
\forall x\,(Px\to Mx)
$$

3. Escribí como conclusión toda la afirmación que se intenta obtener, con sus condiciones y negaciones:

$$
\forall x\,(Mx\to Rx)\to (Pl\to Rl)
$$

**Control:** La conclusión es condicional: no afirma por sí sola el consecuente.
