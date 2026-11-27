# Variantes resueltas · Formalización (V01–V25)

## V01 · Una propiedad necesaria

**Enunciado:** Formalice y explicite dominio y diccionario: «Sólo los investigadores que publicaron son invitados.».

**Dominio y diccionario:** Personas; Ix: investigador, Px: publicó, Vx: invitado.

1. “Sólo” restringe a los invitados: si alguien es invitado, debe satisfacer lo que sigue a “sólo”.

2. Ser investigador y haber publicado son dos exigencias simultáneas; unilas con ∧.

3. Cuantificá a toda persona. No afirmes la recíproca: cumplir ambas condiciones no garantiza ser invitado.

**Resultado**

$$
\forall x\,(Vx\to (Ix\land Px))
$$

## V02 · Una excepción con dos propiedades

**Enunciado:** Formalice y explicite dominio y diccionario: «No todos los libros breves son fáciles.».

**Dominio y diccionario:** Objetos; Lx: libro, Bx: breve, Fx: fácil.

1. Negar que todos los libros breves sean fáciles exige un libro breve que no sea fácil.

2. El mismo x debe ser libro, breve y no fácil: no separes esas propiedades en testigos distintos.

3. La existencia afirma esa excepción y no dice que ningún libro breve sea fácil.

**Resultado**

$$
\exists x\,((Lx\land Bx)\land \neg Fx)
$$

## V03 · Nadie satisface dos propiedades

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún alumno que trabaja falta.».

**Dominio y diccionario:** Personas; Ax: alumno, Tx: trabaja, Fx: falta.

1. Restringí el universal a quienes sean alumnos y trabajen.

2. A esas personas se les exige no faltar; la negación recae sobre Fx.

3. También sirve ¬∃x((Ax∧Tx)∧Fx), que prohíbe un contraejemplo.

**Resultado**

$$
\forall x\,((Ax\land Tx)\to \neg Fx)
$$

## V04 · Un autor diferente para cada lector

**Enunciado:** Formalice y explicite dominio y diccionario: «Cada lector admira a algún escritor.».

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

1. Fijá primero un lector x; el universal se restringe mediante Lx→.

2. Dentro de esa condición elegí un escritor y al que x admire.

3. Como ∃y queda dentro de ∀x, distintos lectores pueden admirar escritores distintos.

**Resultado**

$$
\forall x\,(Lx\to \exists y\,(Ey\land Axy))
$$

## V05 · Un autor común

**Enunciado:** Formalice y explicite dominio y diccionario: «Hay un escritor al que admiran todos los lectores.».

**Dominio y diccionario:** Personas; Ex: escritor, Lx: lector, Axy: x admira a y.

1. Elegí el escritor y antes de recorrer a los lectores: ∃y queda afuera.

2. Exigí Ey y que cada lector x admire a ese mismo y.

3. Axy conserva al lector como primer argumento. El escritor es quien recibe la admiración.

**Resultado**

$$
\exists y\,(Ey\land \forall x\,(Lx\to Axy))
$$

## V06 · Invertir quién actúa

**Enunciado:** Formalice y explicite dominio y diccionario: «Algún escritor admira a todos los lectores.».

**Dominio y diccionario:** Personas; Ex: escritor, Lx: lector, Axy: x admira a y.

1. El escritor y sigue siendo un testigo fijo para todos los lectores.

2. Ahora el escritor realiza la acción: debe ir primero en Ayx.

3. La diferencia con “al que admiran” está en el orden de argumentos, no en los cuantificadores.

**Resultado**

$$
\exists y\,(Ey\land \forall x\,(Lx\to Ayx))
$$

## V07 · Ninguno admira a todos

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún lector admira a todos los escritores.».

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

1. Para cada lector negá la afirmación completa “admira a todos los escritores”.

2. La universal interior se restringe a escritores mediante Ey→.

3. Equivale a ∀x(Lx→∃y(Ey∧¬Axy)): cada lector debe dejar de admirar a algún escritor.

**Resultado**

$$
\forall x\,(Lx\to \neg \forall y\,(Ey\to Axy))
$$

## V08 · No todos admiran a alguien

**Enunciado:** Formalice y explicite dominio y diccionario: «No todos los lectores admiran a algún escritor.».

**Dominio y diccionario:** Personas; Lx: lector, Ex: escritor, Axy: x admira a y.

1. La negación de “todos” da un lector que constituye la excepción.

2. Lo que ese lector no cumple es “admirar a algún escritor”; negá toda la existencia interior.

3. No alcanza con encontrar un escritor al que no admire: debe no admirar a ninguno.

**Resultado**

$$
\exists x\,(Lx\land \neg \exists y\,(Ey\land Axy))
$$

## V09 · Dos existenciales independientes

**Enunciado:** Formalice y explicite dominio y diccionario: «Algunos alumnos leen y algunos alumnos escriben.».

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. La primera parte afirma un alumno lector; la segunda, un alumno escritor.

2. Uní ambas existencias con ∧. El enunciado no obliga a que sus testigos coincidan.

3. Tampoco obliga a que sean distintos: ambas existencias podrían cumplirse con una misma persona.

**Resultado**

$$
\exists x\,(Ax\land Lx)\land \exists y\,(Ay\land Ey)
$$

## V10 · Un testigo con dos acciones

**Enunciado:** Formalice y explicite dominio y diccionario: «Algunos alumnos leen y escriben.».

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. La frase atribuye leer y escribir a los mismos alumnos.

2. Elegí un único x y reuní las tres propiedades bajo su existencial.

3. Esta fórmula es más fuerte que dos existencias independientes: garantiza un alumno que hace ambas cosas.

**Resultado**

$$
\exists x\,((Ax\land Lx)\land Ex)
$$

## V11 · Conservar el objeto del pronombre

**Enunciado:** Formalice y explicite dominio y diccionario: «Todo alumno que compra un libro lo lee.».

**Dominio y diccionario:** Objetos; Ax: alumno, Lx: libro, Cxy: x compra y, Rxy: x lee y.

1. “Lo” remite al libro comprado, y. No introduzcas un nuevo libro en el consecuente.

2. Cuantificá al comprador x y al libro y. Si x es alumno, y es libro y x compra y, exigí Rxy.

3. La afirmación no dice que todo alumno compre libros; regula lo que pasa si los compra.

**Resultado**

$$
\forall x\,\forall y\,(((Ax\land Ly)\land Cxy)\to Rxy)
$$

## V12 · El dueño del objeto prestado

**Enunciado:** Formalice y explicite dominio y diccionario: «Alguien pidió prestado un libro y no se lo devolvió a su dueño.».

**Dominio y diccionario:** Objetos; Px: persona, Lx: libro, Bxy: x pidió prestado y, Dzy: z es dueño de y, Vxyz: x devolvió y a z.

1. Elegí a quien pidió el libro, al libro y a su dueño: x,y,z.

2. Dzy mantiene a z como dueño del mismo y que se pidió prestado.

3. Negá Vxyz, que devuelve ese libro a ese dueño. La fórmula usa una relación de tres lugares para no perder participantes.

**Resultado**

$$
\exists x\,\exists y\,\exists z\,((((Px\land Ly)\land Bxy)\land Dzy)\land \neg Vxyz)
$$

## V13 · Una ciudad nombrada

**Enunciado:** Formalice y explicite dominio y diccionario: «Todos los turistas que visitaron Roma visitaron alguna ciudad italiana.».

**Dominio y diccionario:** Personas y ciudades; Tx: turista, Cx: ciudad, Ix: italiana, Vxy: x visitó y, r: Roma.

1. El antecedente selecciona turistas que visitaron la ciudad nombrada por r.

2. El consecuente exige una ciudad italiana visitada por el mismo turista.

3. No exijas que y sea distinta de Roma: el enunciado no lo dice.

**Resultado**

$$
\forall x\,((Tx\land Vxr)\to \exists y\,((Cy\land Iy)\land Vxy))
$$

## V14 · Una condición sobre una ciudad

**Enunciado:** Formalice y explicite dominio y diccionario: «Si Clara visitó alguna ciudad, todos visitaron esa ciudad.».

**Dominio y diccionario:** Personas y ciudades; Px: persona, Cx: ciudad, Vxy: x visitó y, c: Clara.

1. “Esa ciudad” debe conservar la referencia y dentro del condicional.

2. Para cada ciudad y, si Clara la visitó, todas las personas la visitaron.

3. No escribas una existencia en el antecedente que deje y libre en el consecuente: la ligadura debe abarcar ambas partes.

**Resultado**

$$
\forall y\,((Cy\land Vcy)\to \forall x\,(Px\to Vxy))
$$

## V15 · Una relación consigo mismo

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún profesor recomienda a quien no se recomienda a sí mismo.».

**Dominio y diccionario:** Personas; Px: profesor, Rxy: x recomienda a y.

1. El que no se recomienda a sí mismo es y: escribí ¬Ryy.

2. Si x es profesor y y cumple esa condición, x no recomienda a y.

3. No confundas ¬Ryy con ¬Rxx, que cambiaría de quién se habla.

**Resultado**

$$
\forall x\,\forall y\,((Px\land \neg Ryy)\to \neg Rxy)
$$

## V16 · Prohibir sólo una clase de destinatarios

**Enunciado:** Formalice y explicite dominio y diccionario: «Los médicos sólo atienden a pacientes registrados.».

**Dominio y diccionario:** Personas; Mx: médico, Px: paciente, Gx: registrado, Axy: x atiende a y.

1. Si un médico x atiende a alguien y, ese destinatario debe ser paciente y estar registrado.

2. La fórmula restringe las atenciones existentes; no afirma que todos los médicos atiendan a alguien.

3. Tampoco afirma que todo paciente registrado reciba atención.

**Resultado**

$$
\forall x\,\forall y\,((Mx\land Axy)\to (Py\land Gy))
$$

## V17 · Una disyunción bajo el universal

**Enunciado:** Formalice y explicite dominio y diccionario: «Todo alumno lee o escribe.».

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. Para cada alumno, exigí al menos una de las dos acciones.

2. La elección puede variar: uno puede leer y otro escribir; también pueden hacer ambas.

3. No reemplaces por “todos leen o todos escriben”, que exige una alternativa común.

**Resultado**

$$
\forall x\,(Ax\to (Lx\lor Ex))
$$

## V18 · Una disyunción entre universales

**Enunciado:** Formalice y explicite dominio y diccionario: «O todos los alumnos leen o todos los alumnos escriben.».

**Dominio y diccionario:** Personas; Ax: alumno, Lx: lee, Ex: escribe.

1. Separá las dos afirmaciones completas: “todos leen” y “todos escriben”.

2. La conectiva principal es ∨; cada lado lleva su propia universal.

3. Puede ocurrir que sean verdaderas ambas. No se necesita una disyunción exclusiva.

**Resultado**

$$
\forall x\,(Ax\to Lx)\lor \forall x\,(Ax\to Ex)
$$

## V19 · Condición necesaria y suficiente

**Enunciado:** Formalice y explicite dominio y diccionario: «Un alumno aprueba si y sólo si estudia y entrega el trabajo.».

**Dominio y diccionario:** Personas; Ax: alumno, Px: aprueba, Ex: estudia, Tx: entrega el trabajo.

1. Leé “un alumno” como una generalización sobre alumnos.

2. El bicondicional une aprobar con la conjunción de estudiar y entregar.

3. Las dos direcciones son necesarias: aprobar exige ambas cosas y ambas cosas bastan para aprobar.

**Resultado**

$$
\forall x\,(Ax\to (Px\leftrightarrow (Ex\land Tx)))
$$

## V20 · Negar toda una condicional universal

**Enunciado:** Formalice y explicite dominio y diccionario: «No es cierto que, si todos estudian, alguien aprueba.».

**Dominio y diccionario:** Personas; Ex: estudia, Px: aprueba.

1. La negación exterior afecta al condicional completo.

2. Un condicional es falso sólo con antecedente V y consecuente F. Por eso equivale a ∀xEx∧¬∃yPy.

3. No distribuyas la negación negando ambas partes: se afirma que todos estudian y nadie aprueba.

**Resultado**

$$
\neg (\forall x\,Ex\to \exists y\,Py)
$$

## V21 · Una relación de tres lugares

**Enunciado:** Formalice y explicite dominio y diccionario: «Cada docente entregó algún libro a algún alumno.».

**Dominio y diccionario:** Personas y libros; Dx: docente, Lx: libro, Ax: alumno, Exyz: x entregó y a z.

1. El verbo requiere tres participantes: docente, libro y destinatario.

2. Fijá un docente x y elegí dentro de su alcance un libro y y un alumno z.

3. Ambos pueden cambiar según el docente; los argumentos de E conservan el orden del diccionario.

**Resultado**

$$
\forall x\,(Dx\to \exists y\,\exists z\,((Ly\land Az)\land Exyz))
$$

## V22 · Un objeto común y destinatarios variables

**Enunciado:** Formalice y explicite dominio y diccionario: «Hay un libro que cada docente recomendó a algún alumno.».

**Dominio y diccionario:** Personas y libros; Lx: libro, Dx: docente, Ax: alumno, Rxyz: x recomendó y a z.

1. Elegí el libro común y afuera del universal de docentes.

2. Para cada docente x, permití elegir un alumno z diferente.

3. El orden ∃y∀x∃z fija sólo el libro; no exige que todos recomienden al mismo alumno.

**Resultado**

$$
\exists y\,(Ly\land \forall x\,(Dx\to \exists z\,(Az\land Rxyz)))
$$

## V23 · Universal negativa con dos restricciones

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún alumno admira a un profesor que lo desaprueba.».

**Dominio y diccionario:** Personas; Ax: alumno, Px: profesor, Rxy: x admira a y, Dxy: x desaprueba a y.

1. x es el alumno e y el profesor. “Lo desaprueba” dice que y desaprueba a x: Dyx.

2. Si se cumplen esas condiciones, se niega que el alumno admire al profesor: ¬Rxy.

3. Las dos relaciones tienen direcciones opuestas; el orden de variables lo muestra.

**Resultado**

$$
\forall x\,\forall y\,(((Ax\land Py)\land Dyx)\to \neg Rxy)
$$

## V24 · Formalizar un argumento con exclusión

**Enunciado:** Formalice y explicite dominio y diccionario: «Ningún investigador es improvisado. Algunos docentes son investigadores. Por lo tanto, algunos docentes no son improvisados.».

**Dominio y diccionario:** Personas; Ix: investigador, Px: improvisado, Dx: docente.

1. La primera oración es la universal que excluye improvisación de los investigadores.

2. La segunda aporta un mismo individuo docente e investigador. Ambas son premisas.

3. La conclusión conserva a ese docente y cambia la información de investigador por la consecuencia no-improvisado. El signo ⊢ separa premisas y conclusión.

**Resultado**

$$
\forall x\,(Ix\to \neg Px), \exists x\,(Dx\land Ix) \vdash  \exists x\,(Dx\land \neg Px)
$$

## V25 · Formalizar un argumento con relaciones

**Enunciado:** Formalice y explicite dominio y diccionario: «Todo lector admira a algún autor. Todo autor es paciente. Por lo tanto, todo lector admira a alguien paciente.».

**Dominio y diccionario:** Personas; Lx: lector, Ax: autor, Px: paciente, Rxy: x admira a y.

1. La primera premisa permite elegir un autor para cada lector. La segunda atribuye paciencia a cualquier autor.

2. La conclusión mantiene la misma relación de admiración y exige paciencia del admirado, no del lector.

3. Conservá y como segundo argumento de R. La forma permite aplicar la propiedad universal al autor elegido.

**Resultado**

$$
\forall x\,(Lx\to \exists y\,(Ay\land Rxy)), \forall x\,(Ax\to Px) \vdash  \forall x\,(Lx\to \exists y\,(Py\land Rxy))
$$
