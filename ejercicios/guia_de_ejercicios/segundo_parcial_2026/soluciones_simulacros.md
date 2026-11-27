# Soluciones de los simulacros

## Cómo corregir después de resolver

Abrí esta sección cuando hayas terminado el simulacro correspondiente. Cada respuesta es una solución posible. Se aceptan otros diccionarios consistentes, modelos que satisfagan exactamente lo pedido y derivaciones válidas en el sistema de la materia. La extensión de estas explicaciones sirve para estudiar; una entrega de examen puede ser más breve si permite comprobar el razonamiento.

## Soluciones del simulacro A

### A1. Formalización

**Dominio:** personas. **Diccionario:** Ix: x es investigador; Ax: x es argentino; Cxy: x consultó a y; e: Eva; n: Noé; a: Ada. Usar A para el predicado «argentino» y a para el nombre de Ada no los confunde: mayúsculas y minúsculas cumplen funciones distintas.

**P1:** todo investigador argentino consultó a Eva o a Noé. **P2:** Ada es investigadora argentina y no consultó a Eva. **C:** algún investigador argentino consultó a Noé. «Puesto que» introduce P2, aunque aparezca después de C.

| Parte | Fórmula |
| --- | --- |
| P1 | ∀x((Ix∧Ax)→(Cxe∨Cxn)) |
| P2 | (Ia∧Aa)∧¬Cae |
| C | ∃x((Ix∧Ax)∧Cxn) |

Ix y Ax atribuyen dos propiedades a la misma x. Poner dos existenciales independientes permitiría un investigador y otra persona argentina sin garantizar que nadie tenga ambas propiedades. En P1, → restringe lo exigido a los investigadores argentinos; en C, ∧ exige todas las propiedades al testigo. No se pidió una prueba de validez.

### A2a. Evaluación

**Datos:** D={1,2,3}, I(a)=1, I(P)={1,3}, I(Q)={2}, I(R)={(1,2),(2,2),(3,1)}.

**Vₘ(A)=0.** Tomá x=3: P(3) es verdadera. El único Q es 2, pero (3,2) no pertenece a R; por eso no existe un y que cumpla Qy∧R3y. El condicional para x=3 tiene antecedente 1 y consecuente 0, por lo que vale 0. Un contraejemplo basta para que ∀x(Px→∃y(Qy∧Rxy)) sea falsa. El par (3,1) no rescata la existencia: 1 no pertenece a Q.

**Vₘ(B)=1.** Elegí x=3: 3 pertenece a P y (3,I(a))=(3,1) pertenece a R. Las dos partes de Px∧Rxa valen 1 para ese mismo testigo; la cláusula de ∃ da 1. No basta que algún P exista y, por separado, alguien se relacione con a: debe ser el mismo objeto.

### A2b. Construcción

**Un modelo posible:** D={1,2}, I(P)={1}, I(Q)={1}.

Para C=∀x(Px→Qx), en 1 tenemos 1→1 y en 2 tenemos 0→0: ambos condicionales son verdaderos. Luego Vₙ(C)=1. Para E=∃x(Px∧¬Qx), 1 falla porque es Q y 2 falla porque no es P. No hay testigo y Vₙ(E)=0. No hay constantes ni relaciones que falte interpretar en este lenguaje.

También sirve D={1}, I(P)=∅, I(Q)=∅: la universal es verdadera por antecedente falso y la existencia es falsa por falta de P. Ambas soluciones son correctas. En general, C equivale a ¬E: la verdad de C excluye exactamente el testigo que haría verdadera E.

### A3a. Prueba sin supuestos

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | Pa | premisa | — |
| 3 | Pa→Qa | E∀ 1 | — |
| 4 | Qa | E→ 2,3 | — |
| 5 | ∃xQx | I∃ 4 | — |

Se aplica la universal al objeto nombrado en la segunda premisa. I∃ sólo exige una instancia. No autoriza I∀ sobre Qa: a aparece en Pa, una premisa de la que depende Qa.

### A3b. Conservar dos propiedades del mismo testigo

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∃x(Px∧Rx) | premisa | — |
| 3 | Pc∧Rc | supuesto | 3 |
| 4 | Pc | E∧ 3 | 3 |
| 5 | Rc | E∧ 3 | 3 |
| 6 | Pc→Qc | E∀ 1 | 3 |
| 7 | Qc | E→ 4,6 | 3 |
| 8 | Qc∧Rc | I∧ 7,5 | 3 |
| 9 | ∃x(Qx∧Rx) | I∃ 8 | 3 |
| 10 | (Pc∧Rc)→∃x(Qx∧Rx) | I→ 3-9 | — |
| 11 | ∃x(Qx∧Rx) | E∃ 2,10 | — |

El supuesto reproduce la matriz completa Px∧Rx para un único c. Separar esa existencia en dos testigos sin conservar su identidad haría perder la información necesaria. La línea 10 descarga 3 mediante I→; la 11 usa E∃ con 2 y 10. c no aparece en las premisas, la matriz original, la conclusión ni hipótesis externas. La línea 9 todavía dependía del supuesto 3.

## Soluciones del simulacro B

### B1. Formalización binaria y ternaria

**Dominio:** personas y libros. **Diccionario:** Bx: x es bibliotecario; Lx: x es libro; Rxy: x leyó y; Txyz: x recomienda y a z; a: Ana; b: Bruno.

**P1:** todo bibliotecario recomienda algún libro a Ana. **P2:** Bruno es bibliotecario y no leyó ningún libro. **C:** alguien recomienda a Ana un libro que esa misma persona no leyó.

| Parte | Fórmula |
| --- | --- |
| P1 | ∀x(Bx→∃y(Ly∧Txya)) |
| P2 | Bb∧∀y(Ly→¬Rby) |
| C | ∃x∃y((Ly∧Txya)∧¬Rxy) |

P2 también puede escribirse Bb∧¬∃y(Ly∧Rby). No leyó ningún libro no significa que no leyó ningún objeto del dominio: la restricción Ly importa. En Txya, el destinatario fijo es Ana; en Rxy, quien no leyó es quien recomienda. La conclusión no afirma que x sea bibliotecario: agregar Bx la haría más fuerte que el texto, aunque las premisas permitieran demostrarla. El ejercicio pide conservar lo dicho.

### B2a. Evaluación de la primera pareja

**Datos:** D={1,2}, I(P)={1}, I(R)={2}.

| Objeto d | P(d) | R(d) | ¬P(d)→R(d) | P(d)∧¬R(d) |
| --- | --- | --- | --- | --- |
| d=1 | 1 | 0 | 1 | 1 |
| d=2 | 0 | 1 | 1 | 0 |

Vₘ(A)=1 porque la matriz del universal vale 1 para ambos objetos: para 1 es 0→0; para 2 es 1→1. Vₘ(B)=1 porque 1 es P y no es R. El universal A no exige R a los P: su antecedente es ¬P. Por eso es compatible con el testigo que hace verdadera B.

### B2b. Construcción para la segunda pareja

**Modelo único:** D={1}, I(P)={1}, I(R)=∅.

En A′=∀x(Px→¬Rx), el único objeto satisface P y ¬R: el condicional vale 1→1 y Vₙ(A′)=1. En B′=∃x(¬Px∧Rx), el único objeto no satisface ninguna de las dos partes: 0∧0 da 0 y Vₙ(B′)=0.

A exige R a quienes no son P; A′ exige no ser R a quienes son P. B busca un P que no sea R; B′ busca un no-P que sea R. Son condiciones diferentes. Como control adicional, en el modelo dado en B2a la segunda pareja también vale V/V: 1 satisface P→¬R, 2 tiene antecedente falso, y 2 es testigo de ¬P∧R. Por eso ese modelo no cumple B2b, que pide V/F.

### B3a. Generalizar un parámetro arbitrario

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xPx∧∀xQx | premisa | — |
| 2 | ∀xPx | E∧ 1 | — |
| 3 | ∀xQx | E∧ 1 | — |
| 4 | Pc | E∀ 2 | — |
| 5 | Qc | E∀ 3 | — |
| 6 | Pc∧Qc | I∧ 4,5 | — |
| 7 | ∀x(Px∧Qx) | I∀ 6 | — |

c no figura en la premisa ni en ningún supuesto abierto: sólo recibe propiedades derivadas de leyes universales. Por eso es arbitrario y puede generalizarse. Es indispensable usar el mismo parámetro en las líneas 4 y 5. Las fórmulas derivadas no se convierten en supuestos por contener c.

### B3b. Encadenar condicionales sin perder la descarga

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∀x(Qx→Rx) | premisa | — |
| 3 | ∃xPx | premisa | — |
| 4 | Pc | supuesto | 4 |
| 5 | Pc→Qc | E∀ 1 | 4 |
| 6 | Qc | E→ 4,5 | 4 |
| 7 | Qc→Rc | E∀ 2 | 4 |
| 8 | Rc | E→ 6,7 | 4 |
| 9 | ∃xRx | I∃ 8 | 4 |
| 10 | Pc→∃xRx | I→ 4-9 | — |
| 11 | ∃xRx | E∃ 3,10 | — |

La línea 10 descarga 4, la 11 elimina la existencia usando 3 y 10. El parámetro c es auxiliar y no aparece en las premisas, la matriz Px ni la conclusión ∃xRx. Terminar en 8 dejaría el nombre del testigo; terminar en 9 dejaría el supuesto abierto. Ambas omisiones afectan el razonamiento, no sólo la presentación.

## Pauta de autocorrección y siguiente paso

| Bloque | Distribución orientativa | Error material que exige volver a practicar |
| --- | --- | --- |
| Formalización, 3 puntos | 1 por estructura y diccionario; 2 por fórmulas fieles | Invertir argumentos o condicional; cambiar alcance; perder una premisa |
| Semántica, 3 puntos | 1,5 por evaluar y justificar; 1,5 por modelo y comprobación conjunta | Dar 0/1 sin fundamento; cambiar modelo entre fórmulas; usar sólo un caso para probar ∀ verdadera |
| Deducción, 4 puntos | 1,5 por prueba breve; 2,5 por prueba con E∃ | Instanciar ∃ como dato incondicionado; generalizar un nombre no arbitrario; no descargar el supuesto |

Esta pauta organiza la revisión; no asigna una nota docente ni una probabilidad de aprobar. Una notación equivalente o una prueba más corta válida no son errores. El puntaje parcial depende de cuánto del procedimiento sea correcto; no evalúes por cantidad de renglones ni por coincidencia literal con la clave.

**Para elegir la próxima práctica:** si falló la formalización, rehacé diccionario, premisas y conclusión antes de simbolizar. Si falló semántica, escribí primero la condición de verdad o falsedad y luego buscá los objetos que la satisfacen. Si falló E∃, reconstruí el supuesto, la conclusión sin parámetro, I→ y E∃ en ese orden. Si todo salió con consulta, repetí más tarde una variante sin consultar. Si salió sin ayuda, verificá que podés explicar por qué un cambio de negación, de orden o de hipótesis invalidaría tu solución.
