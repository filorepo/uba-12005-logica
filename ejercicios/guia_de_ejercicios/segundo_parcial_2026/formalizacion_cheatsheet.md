# Cheatsheet completo de formalización

## 1. Antes de escribir símbolos

**Orden de trabajo:** 1) separá premisas y conclusión; 2) fijá dominio y diccionario; 3) identificá la estructura principal; 4) armá las fórmulas de adentro hacia afuera; 5) releé en castellano y controlá todas las apariciones de variables. No hace falta demostrar un argumento cuando sólo se pide formalizarlo.

En las tablas de conectivas, **A y B representan fórmulas completas**. En las tablas de cuantificación, **Px y Qx son propiedades**, **Rxy es una relación binaria** y **Txyz una relación ternaria**. Cada ejemplo fija su propio diccionario: nunca cambies la aridad o el significado de un símbolo dentro de un mismo ejercicio. El dominio se supone no vacío; las propiedades pueden tener extensión vacía.

| Elemento | Qué representa | Cómo se usa |
| --- | --- | --- |
| a, b, c | Nombres de individuos determinados | a: Ana; Pa: Ana tiene P |
| x, y, z | Variables que pueden recorrer el dominio | Se ligan con ∀ o ∃ cuando el enunciado es una oración cerrada |
| Px | Una propiedad de x | Fx∧Ix: x es filósofo e italiano |
| Rxy | Una relación de x con y, en ese orden | Rxy: x leyó a y; Rab: Ana leyó a Bruno |
| Txyz | Una relación con tres lugares | Txyz: x recomienda y a z; escribí el orden en palabras |
| f(x) | Un término que designa un objeto | Si f(x) es el padre de x, Pf(a) dice que el padre de Ana tiene P |
| x=y; ¬(x=y) | Identidad; negación de identidad | Usalas sólo si el lenguaje del ejercicio incluye identidad |

**Dominio:** debe admitir los objetos mencionados. Si hay personas y libros, no elijas sólo personas. Con dominio mixto, explicitá las restricciones: «toda persona leyó un libro» requiere predicados para persona y libro. Las constantes no se cuantifican. Dos nombres distintos no garantizan dos objetos distintos. Una función designa; un predicado afirma: f(a) no es por sí sola una fórmula.

## 2. Conectivas: del castellano a la estructura

| Castellano | Forma | Qué controlar |
| --- | --- | --- |
| A y B; A pero B; A aunque B | A∧B | «Pero» y «aunque» agregan matices que la lógica clásica no representa |
| A o B, o ambas | A∨B | La disyunción estándar es inclusiva |
| O A o B, pero no ambas | (A∨B)∧¬(A∧B) | Exclusión sólo si el enunciado la exige |
| No A; no es cierto que A | ¬A | Marcá cuánto abarca lo negado |
| Ni A ni B | ¬A∧¬B | Equivale a ¬(A∨B) |
| No ambas: no es cierto que A y B | ¬(A∧B) | Permite una verdadera; no equivale a «ninguna» |
| Si A, entonces B | A→B | A es antecedente, B consecuente |
| A si B; A siempre que B; A cuando B, en lectura condicional | B→A | Lo que sigue a «si» es suficiente para lo anterior |
| A sólo si B | A→B | Lo que sigue a «sólo si» es necesario |
| A si y sólo si B | A↔B | Equivale a (A→B)∧(B→A) |
| A a menos que B; A salvo que B, en lectura inclusiva | ¬B→A | Equivale a A∨B; no afirma por sí sola B→¬A |
| No A a menos que B | ¬B→¬A | Equivale a A→B |

**Atajo necesario/suficiente:** «A es suficiente para B» da **A→B**. «A es necesaria para B» da **B→A**. «B es necesaria para A» vuelve a dar **A→B**. «A es necesaria y suficiente para B» da **A↔B**. Preguntá: ¿qué situación basta para garantizar la otra?, ¿qué no puede faltar? «Tener entrada es necesario para ingresar» dice ingresar→tener entrada, no tener entrada→ingresar.

**No inventes un condicional a partir de cualquier “si”.** «Si todos leen, alguien aprende» tiene como antecedente una universal completa. Primero separá esas dos afirmaciones; después formalizá cada una. Si una expresión del castellano admite lecturas distintas, declarás la elegida y la mantenés. «Porque» y «puesto que» suelen indicar una premisa del argumento, no una conectiva adicional dentro de la conclusión.

## 3. Cuantificadores: todos, algunos, ninguno, no todos

| Castellano | Fórmula | Lectura de control |
| --- | --- | --- |
| Todos son P; todo objeto es P | ∀xPx | Todo el dominio tiene P |
| Alguno es P; hay al menos un P | ∃xPx | Al menos un objeto tiene P |
| Nadie es P; no hay P | ¬∃xPx | Equivale a ∀x¬Px |
| No todos son P | ¬∀xPx | Equivale a ∃x¬Px: existe una excepción |
| Todo P es Q; los P son Q | ∀x(Px→Qx) | Cualquier P tiene Q |
| Algún P es Q | ∃x(Px∧Qx) | El mismo objeto tiene ambas propiedades |
| Ningún P es Q | ∀x(Px→¬Qx) | Equivale a ¬∃x(Px∧Qx) |
| Algún P no es Q; no todo P es Q | ∃x(Px∧¬Qx) | Un P que no tiene Q |
| Todo P es Q y S | ∀x(Px→(Qx∧Sx)) | Las dos propiedades se exigen a cada P |
| Todo P y Q es S | ∀x((Px∧Qx)→Sx) | Se restringe a quienes tienen ambas propiedades |
| Algún P es Q y no es S | ∃x((Px∧Qx)∧¬Sx) | Un único testigo con las tres condiciones |
| Todo P es Q o S | ∀x(Px→(Qx∨Sx)) | La alternativa puede variar entre individuos |

**Regla de uso frecuente:** para un universal restringido, poné el grupo como antecedente de **→**; para una existencia restringida, reuní las propiedades con **∧**. Es una regla para estas formas del castellano, no una prohibición de combinar ∀ con ∧ o ∃ con → en otras fórmulas. «Todos son P y Q» sí se escribe ∀x(Px∧Qx).

**Tres errores:** ∀x(Px∧Qx) no traduce «todo P es Q», porque obliga a que todo el dominio sea P. ∃x(Px→Qx) no traduce «algún P es Q», porque un no-P ya vuelve verdadero el condicional. ∃xPx∧∃yQy no traduce «algún P es Q», porque los testigos pueden ser diferentes.

**Existencia:** ∀x(Px→Qx) no afirma que haya P. Si el texto agrega «y hay P», escribí también ∃xPx. «Alguno» no significa «exactamente uno», ni «algunos» exige dos por defecto en estos ejercicios. «Un P» dentro de una regla general puede significar «cualquier P»: atendé al sentido del enunciado completo.

## 4. “Sólo”: fijar qué condición es necesaria

| Castellano | Fórmula | Explicación |
| --- | --- | --- |
| Sólo los P son Q | ∀x(Qx→Px) | Tener Q exige ser P |
| Sólo los P se relacionan con a | ∀x(Rxa→Px) | Restringe quién ocupa el primer lugar |
| a sólo se relaciona con P | ∀y(Ray→Py) | Restringe quién ocupa el segundo lugar |
| Los P sólo se relacionan con Q | ∀x∀y((Px∧Rxy)→Qy) | Si un P se relaciona con alguien, ese alguien es Q |
| Sólo si todos son P, a es Q | Qa→∀xPx | La universal entera es condición necesaria |

**Ejemplo:** con Px: x es perro, Nx: x es niño y Oxy: x obedece a y, «los perros sólo obedecen a los niños» se escribe ∀x∀y((Px∧Oxy)→Ny). No afirma que cada perro obedezca a alguien ni que obedezca a todos los niños. Si el texto afirmara además que cada perro obedece a algún niño, habría que agregar ∀x(Px→∃y(Ny∧Oxy)).

La palabra «sólo» no se traduce siempre invirtiendo una flecha ya escrita: identificá qué restringe. Si el castellano es ambiguo, explicá su alcance. «Sólo los filósofos leen» restringe a los lectores; «los filósofos sólo leen novelas» restringe lo leído por los filósofos.

## 5. Relaciones y orden de cuantificadores

En esta tabla Rxy significa «x se relaciona con y». Sin restricciones, x e y recorren todo el dominio. Con P y Q se indican los grupos pertinentes.

| Castellano | Fórmula |
| --- | --- |
| Todos se relacionan con todos | ∀x∀yRxy |
| Todos se relacionan con alguien | ∀x∃yRxy |
| Alguien se relaciona con todos | ∃x∀yRxy |
| Hay alguien con quien todos se relacionan | ∃y∀xRxy |
| Todos reciben la relación de alguien | ∀y∃xRxy |
| Alguien se relaciona con alguien | ∃x∃yRxy |
| Todo P se relaciona con algún Q | ∀x(Px→∃y(Qy∧Rxy)) |
| Hay un Q con quien todo P se relaciona | ∃y(Qy∧∀x(Px→Rxy)) |
| Algún P se relaciona con todos los Q | ∃x(Px∧∀y(Qy→Rxy)) |
| Todo P se relaciona con todos los Q | ∀x(Px→∀y(Qy→Rxy)) |
| Nadie se relaciona con todos | ∀x¬∀yRxy |
| Nadie se relaciona con nadie | ∀x∀y¬Rxy |
| Algún P no se relaciona con ningún Q | ∃x(Px∧∀y(Qy→¬Rxy)) |
| No todo P se relaciona con algún Q | ∃x(Px∧∀y(Qy→¬Rxy)) |

**Cómo decidir el orden:** si el segundo individuo puede variar según el primero, su ∃ va dentro de ∀. Si debe ser el mismo para todos, ∃ va afuera. «Cada alumno leyó un libro» permite distintos libros; «hay un libro que todos los alumnos leyeron» exige uno común. Los cuantificadores del mismo tipo pueden intercambiarse preservando su matriz; ∀x∃y no se puede intercambiar libremente por ∃y∀x. Renombrar variables ligadas sin captura sí conserva el significado.

**No confundas estas negaciones:** «ningún perro tiene un amigo niño» niega toda pareja pertinente: ∀x(Px→¬∃y(Ny∧Axy)). «No todo perro tiene un amigo niño» sólo exige un perro sin ninguno: ∃x(Px∧¬∃y(Ny∧Axy)). «Todo perro tiene algún niño que no es su amigo» es otra afirmación: ∀x(Px→∃y(Ny∧¬Axy)).

### Pronombres, voz pasiva y referencia al mismo objeto

| Expresión | Forma con diccionario adecuado | Qué conservar |
| --- | --- | --- |
| a se relaciona consigo mismo | Raa | Repetir el mismo individuo |
| Todos se relacionan consigo mismos | ∀xRxx | Repetir la misma variable |
| a y b se relacionan mutuamente | Rab∧Rba | Las dos direcciones |
| a es admirado por b; Rxy: x admira a y | Rba | La voz pasiva invierte el orden superficial del castellano |
| Quien es P es Q | ∀x(Px→Qx) | «Quien» vuelve a referirse al mismo x |
| Algún P se relaciona con un Q que lo admira; Axy: x admira a y | ∃x(Px∧∃y((Qy∧Rxy)∧Ayx)) | «Lo» remite al P inicial: en Ayx aparece y como admirador |

**Ternarios:** Txyz: x presta y a z. Con p: Pedro, l: este libro y a: Ana, Tpla dice «Pedro presta este libro a Ana». «Todo alumno presta algún libro a Ana» da ∀x(Ex→∃y(Ly∧Txya)), con Ex: alumno y Ly: libro. Comprobá los tres lugares leyendo cada átomo según el diccionario. El número de personas mencionadas no fija la aridad: también pueden ocupar lugares libros, ciudades o fechas.

## 6. Negaciones y alcance: equivalencias de consulta

| Fórmula negada | Forma equivalente |
| --- | --- |
| ¬¬A | A |
| ¬(A∧B) | ¬A∨¬B |
| ¬(A∨B) | ¬A∧¬B |
| ¬(A→B) | A∧¬B |
| ¬(A↔B) | (A∧¬B)∨(¬A∧B) |
| ¬∀xA | ∃x¬A |
| ¬∃xA | ∀x¬A |
| ¬∀x∃yRxy | ∃x∀y¬Rxy |
| ¬∃y∀xRxy | ∀y∃x¬Rxy |

**Procedimiento:** al pasar una negación por un cuantificador, cambiá ∀ por ∃ o ∃ por ∀ y negá la matriz completa. Repetí hacia adentro. No cambies la posición de las variables en Rxy ni el orden restante de cuantificadores. Para negar un condicional necesitás su antecedente y la negación de su consecuente; ¬(A→B) no equivale a A→¬B.

**Paréntesis:** ¬(Pa∧Qa) no equivale a ¬Pa∧Qa. ∀x(Px→Qx) no equivale a ∀xPx→Qa. En ∀xPx∧Qx, el cuantificador sólo liga la x de Px: queda una x libre en Qx. Si querés que alcance ambas propiedades, escribí ∀x(Px∧Qx).

**Fórmulas completas:** «Si todos leen, alguien aprende» puede escribirse (∀xLx)→∃yAy, con dominio personas. No es la misma estructura que «todos los que leen aprenden»: ∀x(Lx→Ax). Identificá primero la conectiva o el cuantificador que gobierna la oración entera.

**Grupo o individuo:** «todos son P o todos son Q» es (∀xPx)∨∀xQx; «todos son P o Q» es ∀x(Px∨Qx), que permite mezclar P y Q dentro del dominio. «Hay un P y hay un Q» es ∃xPx∧∃yQy; «hay alguien que es P y Q» es ∃x(Px∧Qx). No distribuyas cuantificadores sobre conectivas sin comprobar que conservás el significado.

## 7. Cantidad, identidad y excepciones: sólo si la consigna las admite

Estas formas requieren **identidad**. Son una referencia adicional, no una afirmación de que entren en el parcial. Los ejercicios básicos de la guía no autorizan a agregar desigualdades sólo porque usen dos nombres o dos cuantificadores.

| Castellano | Fórmula |
| --- | --- |
| Al menos dos objetos son P | ∃x∃y((Px∧Py)∧¬(x=y)) |
| A lo sumo uno es P | ∀x∀y((Px∧Py)→x=y) |
| Exactamente uno es P | ∃x(Px∧∀y(Py→y=x)) |
| Exactamente dos son P | ∃x∃y(((Px∧Py)∧¬(x=y))∧∀z(Pz→(z=x∨z=y))) |
| Todos se relacionan con alguien distinto de sí mismos | ∀x∃y(Rxy∧¬(y=x)) |
| Todos salvo a son P, y a es una excepción real | ¬Pa∧∀x(¬(x=a)→Px) |
| a es el único P | Pa∧∀x(Px→x=a) |

**Existencia y unicidad son distintas.** «A lo sumo uno» permite cero; «exactamente uno» exige que exista. La restricción ∀x(Px→x=a) por sí sola no afirma Pa. Si «sólo Ana fuma» afirma que Ana fuma y que nadie más fuma, escribí ambas partes. Si una consigna define «sólo» como mera restricción, explicitá esa lectura. Para tres objetos distintos hace falta excluir las tres igualdades entre pares, no sólo una.

## 8. Argumentos y control de entrega

**Indicadores de conclusión:** por lo tanto, por ende, luego, de modo que, en conclusión. **Indicadores de premisa:** porque, puesto que, ya que, dado que, pues. Son pistas interpretativas: no sustituyen entender qué afirmación se sostiene y con qué razones. Una premisa puede aparecer después de la conclusión.

**Ejemplo de orden:** «Todos los P son Q. Por lo tanto, a es Q, puesto que a es P». P1: ∀x(Px→Qx); P2: Pa; C: Qa. No incluyas «puesto que a es P» dentro de C. En cambio, en «por lo tanto, si a es P, a es Q», la conclusión completa es Pa→Qa: no conviertas su antecedente en una premisa permanente.

| Revisión rápida | Pregunta que debe poder responderse |
| --- | --- |
| Dominio | ¿Incluye personas y todos los demás objetos mencionados? |
| Diccionario | ¿Cada símbolo tiene un único significado y aridad? ¿Definí las constantes? |
| Orden | ¿Cada relación conserva sujeto, objeto y destinatario? |
| Conectivas | ¿Distinguí «si» de «sólo si» y «no todos» de «ninguno»? |
| Cuantificadores | ¿El testigo puede variar o debe ser común? ¿Afirmé existencia sólo cuando corresponde? |
| Referencias | ¿Pronombres y propiedades del mismo objeto conservan la misma variable? |
| Alcance | ¿Cada negación y cuantificador gobierna exactamente su subfórmula? |
| Cierre | ¿Quedó alguna variable libre en una oración que debía estar cerrada? |
| Fidelidad | ¿Agregué identidad, existencia, exclusividad o una propiedad que el texto no dice? |
| Argumento | ¿Separé todas las premisas de la conclusión con el mismo diccionario? |

**Último control:** leé la fórmula de vuelta sin mirar el castellano original. Si dice algo más fuerte, más débil o diferente, repará esa diferencia. La formalización conserva el contenido lógico relevante; no es reemplazar palabra por palabra. Para practicar el procedimiento completo, seguí con [las respuestas modelo](preparacion_parcial.md) y [los simulacros](simulacros_practica.md).
