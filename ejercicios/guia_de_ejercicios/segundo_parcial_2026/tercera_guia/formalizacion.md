# Formalización: 28 casos resueltos

**Cómo consultar:** reconocé el giro del castellano, buscá su código y usá el procedimiento con el diccionario de tu consigna. Las fórmulas con igual letra en ejercicios diferentes no necesariamente tienen el mismo significado.

## F01. Animales en extinción

**Enunciado:** Algunos animales están en extinción. Si están en extinción, no están a salvo. Por lo tanto, algunos animales no están a salvo.

**Dominio y diccionario:** Seres vivos. Ax: x es animal; Ex: x está en extinción; Sx: x está a salvo.

**Cómo resolver:** Primero reuní “animal” y “en extinción” en el mismo testigo: ∃x(Ax∧Ex). Interpretamos la segunda oración como regla para todo ser vivo en extinción: ∀x(Ex→¬Sx). La conclusión conserva el animal y niega sólo estar a salvo.

| Parte | Formalización |
| --- | --- |
| Premisa 1 | ∃x(Ax∧Ex) |
| Premisa 2 | ∀x(Ex→¬Sx) |
| Conclusión | ∃x(Ax∧¬Sx) |

**Control:** Declarar el alcance de la segunda premisa evita una ambigüedad. Si se refiere únicamente a animales, escribí ∀x((Ax∧Ex)→¬Sx); el argumento también funciona. No traduzcas “algunos” con un condicional.

## F02. Moby Dick y dos condicionales

**Enunciado:** Todas las ballenas son mamíferos. Por ende, si Moby Dick es una ballena entonces, si todos los mamíferos son vertebrados, Moby Dick es vertebrado.

**Dominio y diccionario:** Animales. Bx: ballena; Mx: mamífero; Vx: vertebrado; d: Moby Dick.

**Cómo resolver:** Hay una premisa antes de “por ende”. Dentro de la conclusión, separá Bd, ∀x(Mx→Vx) y Vd. Armá primero ∀x(Mx→Vx)→Vd; después anteponé Bd→(…).

| Parte | Formalización |
| --- | --- |
| Premisa 1 | ∀x(Bx→Mx) |
| Conclusión | Bd→(∀x(Mx→Vx)→Vd) |

**Control:** Ni Bd ni ∀x(Mx→Vx) están afirmadas como premisas. Son antecedentes dentro de la conclusión. La prueba correspondiente está en DN11.

## F03. Voltaire: premisa después de la conclusión

**Enunciado:** Todo filósofo empirista criticó a Descartes o a Leibniz. Por lo tanto, Voltaire fue un empirista francés que criticó a Leibniz, puesto que ningún filósofo francés criticó a Descartes.

**Dominio y diccionario:** Personas. Px: filósofo; Ex: empirista; Fx: francés; Cxy: x criticó a y; d: Descartes; l: Leibniz; v: Voltaire.

**Cómo resolver:** “Por lo tanto” presenta la conclusión; “puesto que” introduce otra premisa aunque esté al final. “Filósofo empirista” exige Px∧Ex. “Empirista francés que criticó” reúne tres predicaciones sobre v.

| Parte | Formalización |
| --- | --- |
| Premisa 1 | ∀x((Px∧Ex)→(Cxd∨Cxl)) |
| Premisa 2 | ∀x((Px∧Fx)→¬Cxd) |
| Conclusión | (Ev∧Fv)∧Cvl |

**Control:** La formalización conserva lo que se afirma; no agregues Pv ni otras premisas para hacer válido el razonamiento. Estas premisas no garantizan por sí solas la conclusión sobre Voltaire. La consigna de formalización no exige reparar el argumento.

## F04. Giordano Bruno: dos propiedades y relación

**Enunciado:** Todo filósofo italiano leyó a Aquino o a Maquiavelo. Giordano Bruno es filósofo italiano y no leyó a Maquiavelo. Por lo tanto, algún filósofo italiano leyó a Aquino.

**Dominio y diccionario:** Personas. Fx: filósofo; Ix: italiano; Lxy: x leyó a y; a: Aquino; m: Maquiavelo; g: Giordano Bruno.

**Cómo resolver:** Separá las propiedades filósofo e italiano; repetí la constante g en las tres afirmaciones sobre Bruno. En la conclusión, el existencial abarca la conjunción completa.

| Parte | Formalización |
| --- | --- |
| Premisa 1 | ∀x((Fx∧Ix)→(Lxa∨Lxm)) |
| Premisa 2 | (Fg∧Ig)∧¬Lgm |
| Conclusión | ∃x((Fx∧Ix)∧Lxa) |

**Control:** Lxa significa que x leyó a Aquino; Lax diría que Aquino leyó a x. No cambies la dirección. El ejemplo desarrolla la estructura de la respuesta manuscrita con un diccionario desagregado.

## F05. Todos los de un grupo

**Enunciado:** Todos los estudiantes trabajadores son responsables.

**Dominio y diccionario:** Personas. Ex: estudiante; Tx: trabajador; Rx: responsable.

**Cómo resolver:** El grupo restringido tiene dos propiedades: Ex∧Tx. “Todos los del grupo” exige una regla: si pertenece al grupo, tiene R.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x((Ex∧Tx)→Rx) |

**Control:** ∀x(Ex∧Tx∧Rx) diría que todo el dominio estudia y trabaja. Un no estudiante no debe volver falsa tu traducción.

## F06. Alguno con tres propiedades

**Enunciado:** Algún estudiante trabaja y no tiene beca.

**Dominio y diccionario:** Personas. Ex: estudiante; Tx: trabaja; Bx: tiene beca.

**Cómo resolver:** Buscá un único individuo que cumpla las tres condiciones. Poné ∃x afuera y reuní el contenido con ∧. La negación afecta Bx.

| Parte | Formalización |
| --- | --- |
| Resultado | ∃x((Ex∧Tx)∧¬Bx) |

**Control:** Tres existencias separadas permitirían tres personas distintas y perderían la afirmación original.

## F07. Ninguno

**Enunciado:** Ningún filósofo italiano criticó a Descartes.

**Dominio y diccionario:** Personas. Fx: filósofo; Ix: italiano; Cxy: x criticó a y; d: Descartes.

**Cómo resolver:** Restringí a filósofos italianos y prohibí que cada uno critique a d. Equivale a ¬∃x((Fx∧Ix)∧Cxd).

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x((Fx∧Ix)→¬Cxd) |

**Control:** No afirma que no existan filósofos italianos: pueden existir y no criticar a Descartes.

## F08. No todos

**Enunciado:** No todos los filósofos italianos criticaron a Descartes.

**Dominio y diccionario:** Personas. Fx: filósofo; Ix: italiano; Cxy: x criticó a y; d: Descartes.

**Cómo resolver:** Negá la regla universal: ¬∀x((Fx∧Ix)→Cxd). Una universal falla por una excepción: alguien es filósofo italiano y no criticó a d.

| Parte | Formalización |
| --- | --- |
| Resultado | ∃x((Fx∧Ix)∧¬Cxd) |

**Control:** Compará con F07: “no todos” exige una excepción; “ninguno” prohíbe todas las críticas del grupo.

## F09. Sólo los

**Enunciado:** Sólo los estudiantes tienen acceso.

**Dominio y diccionario:** Personas. Ex: estudiante; Ax: tiene acceso.

**Cómo resolver:** Preguntá qué no puede faltar para acceder: ser estudiante. Por eso acceso va en el antecedente y estudiante en el consecuente.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Ax→Ex) |

**Control:** No afirma que todos los estudiantes accedan ni que alguien acceda. Ex→Ax invertiría la condición.

## F10. Sólo si y si

**Enunciado:** Ana entra sólo si tiene entrada. Ana entra si tiene invitación.

**Dominio y diccionario:** Personas. Ex: entra; Tx: tiene entrada; Ix: tiene invitación; a: Ana.

**Cómo resolver:** La entrada es necesaria para entrar: Ea→Ta. La invitación es suficiente para entrar: Ia→Ea. Las dos oraciones se afirman y se unen con ∧.

| Parte | Formalización |
| --- | --- |
| Resultado | (Ea→Ta)∧(Ia→Ea) |

**Control:** “A si B” se lee “si B, A”. No traduzcas ambos órdenes de castellano con la misma flecha.

## F11. Necesaria y suficiente

**Enunciado:** Para toda persona, aprobar es condición necesaria y suficiente para recibir el certificado.

**Dominio y diccionario:** Personas. Ax: aprueba; Cx: recibe el certificado.

**Cómo resolver:** Necesaria da Cx→Ax; suficiente da Ax→Cx. El bicondicional exige ambas direcciones para cada persona.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Ax↔Cx) |

**Control:** Si sólo dijera “necesaria”, conservarías únicamente Cx→Ax.

## F12. A menos que

**Enunciado:** Ana asiste a menos que esté enferma.

**Dominio y diccionario:** Personas. Ax: asiste; Ex: está enferma; a: Ana.

**Cómo resolver:** Lectura inclusiva de “a menos que”: si no está enferma, asiste. Equivale a Ea∨Aa.

| Parte | Formalización |
| --- | --- |
| Resultado | ¬Ea→Aa |

**Control:** No deduzcas Ea→¬Aa: estar enferma no excluye asistir bajo esta lectura. Declarar otra lectura requiere apoyo del contexto.

## F13. Ni y no ambas

**Enunciado:** Ana no estudia ni trabaja. Bruno no hace ambas cosas: estudiar y trabajar.

**Dominio y diccionario:** Personas. Ex: estudia; Tx: trabaja; a: Ana; b: Bruno.

**Cómo resolver:** “Ni… ni…” niega las dos actividades de Ana. “No ambas” sólo excluye que Bruno haga las dos simultáneamente.

| Parte | Formalización |
| --- | --- |
| Resultado | (¬Ea∧¬Ta)∧¬(Eb∧Tb) |

**Control:** Bruno podría estudiar sin trabajar. Ana no puede estudiar bajo esta afirmación.

## F14. Disyunción exclusiva

**Enunciado:** Ana leyó a Platón o a Aristóteles, pero no a ambos.

**Dominio y diccionario:** Personas. Lxy: x leyó a y; a: Ana; p: Platón; r: Aristóteles.

**Cómo resolver:** Una disyunción pide al menos una lectura. La segunda parte excluye ambas. Uní esas dos condiciones con ∧.

| Parte | Formalización |
| --- | --- |
| Resultado | (Lap∨Lar)∧¬(Lap∧Lar) |

**Control:** La disyunción sola permite ambas; dos negaciones exigirían que no leyera a ninguno.

## F15. Cada uno tiene algún destinatario

**Enunciado:** Todo estudiante admira a algún profesor.

**Dominio y diccionario:** Personas. Ex: estudiante; Px: profesor; Axy: x admira a y.

**Cómo resolver:** Fijá primero un estudiante x. Para ese estudiante buscá un profesor y admirado por x. El ∃y queda dentro del alcance del ∀x.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Ex→∃y(Py∧Axy)) |

**Control:** Distintos estudiantes pueden admirar profesores diferentes. No se exige un profesor común.

## F16. Un mismo destinatario para todos

**Enunciado:** Hay un profesor a quien admiran todos los estudiantes.

**Dominio y diccionario:** Personas. Ex: estudiante; Px: profesor; Axy: x admira a y.

**Cómo resolver:** Elegí primero un profesor y. Exigí después que cualquier estudiante x lo admire. El y elegido se mantiene fijo.

| Parte | Formalización |
| --- | --- |
| Resultado | ∃y(Py∧∀x(Ex→Axy)) |

**Control:** Aunque no haya estudiantes, sí se afirma que existe un profesor. El ∃ no puede desaparecer por vacuidad.

## F17. Alguien actúa sobre todos

**Enunciado:** Algún estudiante admira a todos los profesores.

**Dominio y diccionario:** Personas. Ex: estudiante; Px: profesor; Axy: x admira a y.

**Cómo resolver:** Elegí un estudiante x y exigí que admire a cualquier y que sea profesor. La existencia es de un estudiante; el interior restringe profesores mediante →.

| Parte | Formalización |
| --- | --- |
| Resultado | ∃x(Ex∧∀y(Py→Axy)) |

**Control:** No es F15 ni F16: cambia quién es el individuo fijo. No afirma que existan profesores.

## F18. Todos con todos

**Enunciado:** Todo estudiante admira a todos los profesores.

**Dominio y diccionario:** Personas. Ex: estudiante; Px: profesor; Axy: x admira a y.

**Cómo resolver:** Fijá x y después y; si x es estudiante e y profesor, exigí Axy. También puede escribirse ∀x∀y((Ex∧Py)→Axy).

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Ex→∀y(Py→Axy)) |

**Control:** Cada par relevante debe cumplir la relación. No se exige que existan miembros de los dos grupos.

## F19. Nadie admira a todos

**Enunciado:** Nadie admira a todos.

**Dominio y diccionario:** Personas. Axy: x admira a y.

**Cómo resolver:** Ninguna persona x tiene a todo el dominio entre sus admirados. Para cada x tiene que haber al menos una persona y que no admire. Equivale a ¬∃x∀yAxy.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x∃y¬Axy |

**Control:** No equivale a no admirar a nadie: pueden existir muchas flechas, mientras falte alguna en cada fila.

## F20. Nadie admira a nadie

**Enunciado:** Nadie admira a nadie.

**Dominio y diccionario:** Personas. Axy: x admira a y.

**Cómo resolver:** Se prohíbe cada par de personas relacionado. Equivale a ¬∃x∃yAxy.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x∀y¬Axy |

**Control:** Compará con F19: aquí ninguna flecha está permitida, ni siquiera un lazo.

## F21. Sólo restringe lo admirado

**Enunciado:** Los estudiantes sólo admiran a profesores.

**Dominio y diccionario:** Personas. Ex: estudiante; Px: profesor; Axy: x admira a y.

**Cómo resolver:** Si x es estudiante y admira a y, y debe ser profesor. La condición “profesor” se atribuye al segundo argumento.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x∀y((Ex∧Axy)→Py) |

**Control:** No implica que cada estudiante admire a alguien ni que admire a todos los profesores. Es una restricción, no una existencia.

## F22. Pasiva y reflexivo

**Enunciado:** Ana es admirada por Bruno y Bruno se admira a sí mismo.

**Dominio y diccionario:** Personas. Axy: x admira a y; a: Ana; b: Bruno.

**Cómo resolver:** En la primera cláusula quien admira es Bruno: b va primero. En la segunda, los dos lugares remiten a Bruno.

| Parte | Formalización |
| --- | --- |
| Resultado | Aba∧Abb |

**Control:** Aab significaría que Ana admira a Bruno. La pasiva no cambia el diccionario.

## F23. Pronombre que vuelve al primer sujeto

**Enunciado:** Todo estudiante admira a algún profesor que lo ayuda.

**Dominio y diccionario:** Personas. Ex: estudiante; Px: profesor; Axy: x admira a y; Hxy: x ayuda a y.

**Cómo resolver:** Fijá estudiante x, elegí profesor y; x admira a y y ese profesor ayuda a x. “Lo” recupera al estudiante, por eso la última relación es Hyx.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Ex→∃y((Py∧Axy)∧Hyx)) |

**Control:** Los dos verbos tienen actores diferentes. Mantener Hxy afirmaría que el estudiante ayuda al profesor.

## F24. Ternario con nombre fijo

**Enunciado:** Todo alumno presta algún libro a Ana.

**Dominio y diccionario:** Objetos que incluyen personas y libros. Ex: alumno; Lx: libro; Txyz: x presta y a z; a: Ana.

**Cómo resolver:** El diccionario tiene tres lugares: prestador, cosa prestada, receptor. Elegí alumno x y libro y; Ana ocupa el tercero con a.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Ex→∃y(Ly∧Txya)) |

**Control:** No cuantifiques a ni uses un dominio de sólo personas: el libro también pertenece a D.

## F25. Ternario con tres cuantificadores

**Enunciado:** Cada profesor recomienda a cada alumno algún libro.

**Dominio y diccionario:** Personas y libros. Px: profesor; Ex: alumno; Lx: libro; Txyz: x recomienda y a z.

**Cómo resolver:** Elegí profesor x y alumno z. El libro y puede depender de ambos, de modo que ∃y queda dentro de los dos universales. Txyz conserva el orden profesor-libro-alumno.

| Parte | Formalización |
| --- | --- |
| Resultado | ∀x(Px→∀z(Ez→∃y(Ly∧Txyz))) |

**Control:** El orden de mención en castellano no cambia el orden que fijaste en T. Un solo libro para todos requeriría ∃y afuera.

## F26. Negar una relación con algún miembro

**Enunciado:** No todo estudiante leyó algún libro.

**Dominio y diccionario:** Personas y libros. Ex: estudiante; Lx: libro; Rxy: x leyó y.

**Cómo resolver:** Negá ∀x(Ex→∃y(Ly∧Rxy)). Para que falle, existe un estudiante sin ningún libro leído. La negación entra al existencial y prohíbe todos sus testigos.

| Parte | Formalización |
| --- | --- |
| Resultado | ∃x(Ex∧∀y(Ly→¬Rxy)) |

**Control:** No dice “todo estudiante no leyó algún libro”: eso permitiría que cada uno hubiese leído otros libros.

## F27. Universal dentro del antecedente

**Enunciado:** Si todos los alumnos leen, Ana aprende; pero no todos los alumnos leen.

**Dominio y diccionario:** Personas. Ex: alumno; Lx: lee; Ax: aprende; a: Ana.

**Cómo resolver:** Construí U=∀x(Ex→Lx). La primera parte es U→Aa y la segunda ¬U. “Pero” une las afirmaciones con ∧.

| Parte | Formalización |
| --- | --- |
| Resultado | (∀x(Ex→Lx)→Aa)∧¬∀x(Ex→Lx) |

**Control:** No se sigue ¬Aa: el condicional puede ser verdadero por antecedente falso, y Ana podría aprender por otra vía.

## F28. Cantidad e identidad, si se admite

**Enunciado:** Hay exactamente dos estudiantes.

**Dominio y diccionario:** Personas; Ex: estudiante. Este lenguaje debe incluir identidad =.

**Cómo resolver:** Ex y Ey dan estudiantes; ¬(x=y) los hace distintos; la universal prohíbe un tercer estudiante diferente de ambos. Para “al menos dos” quitá la universal final.

| Parte | Formalización |
| --- | --- |
| Resultado | ∃x∃y(((Ex∧Ey)∧¬(x=y))∧∀z(Ez→(z=x∨z=y))) |

**Control:** Dos cuantificadores existenciales solos no garantizan dos personas distintas. Si la consigna no admite identidad, no agregues = como si perteneciera al lenguaje.
