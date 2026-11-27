# Parte I · Consulta para resolver ejercicios

## 1. Leer la notación y reconocer la tarea

**El dominio D** es el conjunto de objetos del que hablamos; se supone no vacío. Las constantes a,b,c nombran objetos y las variables x,y,z permiten hablar de cualquiera de ellos. **Px** atribuye una propiedad; **Rxy** relaciona a x con y, en ese orden. La cantidad de argumentos del predicado se llama **aridad**. Una función f transforma un objeto en otro: f(a) es un término, no una afirmación. Pf(a), en cambio, sí afirma algo.

| Signo | Cómo leerlo | Cuándo es verdadero |
| --- | --- | --- |
| ¬A | No A | A es falsa |
| A∧B | A y B | Ambas son verdaderas |
| A∨B | A o B, o ambas | Al menos una es verdadera |
| A→B | Si A, entonces B | Siempre, salvo A verdadera y B falsa |
| A↔B | A si y sólo si B | Ambas tienen el mismo valor |
| ∀xA | Para todo x, A | Todos los objetos cumplen A |
| ∃xA | Existe al menos un x tal que A | Algún objeto cumple A |
| ⊥ | Contradicción | Nunca es verdadero |

**Formalizar** es representar un enunciado mediante una fórmula y un diccionario. **Demostrar** Γ⊢C es obtener C desde las premisas Γ aplicando reglas. **Evaluar** es decidir si una fórmula es verdadera en un modelo dado. **Probar consecuencia** Γ⊨C es justificar que todo modelo de las premisas cumple C. Para refutarla, basta un modelo con todas las premisas verdaderas y la conclusión falsa.

## 2. Formalización: qué escribir y en qué orden

**Consulta ampliada:** el [cheatsheet completo de formalización](formalizacion_cheatsheet.md) reúne conectivas, condiciones necesarias y suficientes, cuantificadores, «sólo», relaciones y pronombres, negaciones, identidad cuando se admite y controles de entrega. Está al comienzo de ambas ediciones PDF. Este apartado conserva el recordatorio mínimo.

1. **Definí el dominio y el diccionario.** Escribí, por ejemplo, “Ex: x es estudiante; Lxy: x leyó y”. Si hay personas y libros, el dominio debe admitir ambos. El diccionario fija el orden de cada relación durante todo el ejercicio.
2. **Identificá la afirmación principal.** “Todos” pide ∀; “alguno” pide ∃; “no es cierto que” niega lo que sigue; “si…, entonces…” forma un condicional. Una frase puede combinar varias de estas estructuras.
3. **Completá las condiciones sobre cada objeto.** Con ∀, usá → para restringir a los objetos que interesan. Con ∃, usá ∧ para exigir que el testigo cumpla todas las propiedades mencionadas.
4. **Releé en castellano.** Revisá quién actúa sobre quién, a qué objeto remite cada pronombre y si el testigo puede variar o debe ser siempre el mismo.

| Enunciado | Formalización | Por qué |
| --- | --- | --- |
| Todos los P son Q | ∀x(Px→Qx) | Sólo se exige Q a quien sea P |
| Algunos P son Q | ∃x(Px∧Qx) | Un mismo objeto cumple ambas propiedades |
| Ningún P es Q | ∀x(Px→¬Qx) | No hay un objeto que sea P y Q |
| No todos los P son Q | ∃x(Px∧¬Qx) | Debe existir una excepción |
| Sólo los P son Q | ∀x(Qx→Px) | Ser P es necesario para ser Q |
| P sólo si Q | P→Q | “Sólo si” introduce la condición necesaria |
| Cada P se relaciona con algún Q | ∀x(Px→∃y(Qy∧Rxy)) | El y elegido puede depender de x |
| Algún Q se relaciona con todos los P | ∃y(Qy∧∀x(Px→Ryx)) | El mismo y sirve para todos |
| Nadie se relaciona con todos | ∀x¬∀yRxy | Cada individuo tiene alguna excepción |
| Nadie se relaciona con nadie | ∀x∀y¬Rxy | No hay ningún par relacionado |

**Ejemplo breve.** “Cada alumno leyó algún libro”. Con Ax: alumno, Lx: libro, Rxy: x leyó y, primero fijá un alumno x; después buscá un libro y que haya leído. Resultado: ∀x(Ax→∃y(Ly∧Rxy)). Poner ∃y antes de ∀x exigiría un libro común para todos, algo que la oración no afirma.

> **Tres controles decisivos.** “No todos” no significa “ninguno”. Dos existenciales no exigen dos objetos distintos. “Sólo” no afirma que existan individuos: ∀x(Px→Qx) puede ser verdadera aunque no haya ningún P.

## 3. Sintaxis: estructura, variables y sustitución

**Una fórmula atómica** es un predicado con el número correcto de términos. A partir de fórmulas se construyen otras con conectivas o cuantificadores. Una variable sola no es fórmula y un cuantificador sin matriz tampoco: x∧Pa y ∃x son expresiones incompletas.

Para construir el árbol, buscá el **signo principal**, el último que se aplicó al formar la fórmula. Una conectiva binaria se abre en dos ramas; una negación o cuantificador, en una. Terminá al llegar a átomos. El **alcance** de un cuantificador es la fórmula que gobierna, no todo lo que aparece a su derecha.

En Px∧∀xQx, el signo principal es ∧ y ∀x alcanza sólo Qx. La primera x está **libre** y la segunda **ligada**. La fórmula es abierta porque conserva una aparición libre; una fórmula sin variables libres es una **oración**. Un cuantificador puede ser vacuo: ∃xPa es oración aunque x no aparezca en Pa.

**Para calcular la sustitución**, recorré cada rama y cambiá únicamente las x libres por c. No cambies el x escrito junto al cuantificador ni las apariciones que éste liga. El ejemplo completo es:

$$
[c/x](Px\land\forall x\,Qx)=Pc\land\forall x\,Qx
$$

Si el término que entra es una variable, evitá que quede capturada: antes de reemplazar x por y en ∀yRxy, renombrá la y ligada como z; obtenés ∀zRyz. Si se pregunta si y es libre para x en la fórmula original, la respuesta es no; el renombramiento muestra cómo reparar la captura.

## 4. Deducción natural: elegir la regla

Una prueba tiene premisas, pasos justificados y, a veces, **supuestos temporales**. Abrir un supuesto permite explorar qué se sigue de él; no lo vuelve una premisa. Al cerrarlo, sólo queda disponible la conclusión que autoriza la regla de cierre. En las tablas de este cuadernillo, **Abiertos** indica los números de esos supuestos activos.

| Lo que tenés o querés | Regla | Qué hacés |
| --- | --- | --- |
| Tenés ∀xA(x) | E∀ | Sustituí x por el término necesario y obtené A(c) |
| Tenés A(c) y querés ∃xA(x) | I∃ | Introducí ∃: esa instancia aporta un testigo |
| Querés ∀xA(x) | I∀ | Probá A(c) para c arbitraria; después generalizá |
| Tenés ∃xA(x) | E∃ | Suponé A(c) con c nueva, obtené C, cerrá A(c)→C y usá la existencia para concluir C |

**Restricción de I∀:** c no puede figurar en las premisas ni en los supuestos abiertos de los que depende A(c). De Pa como premisa no sale ∀xPx: sólo conocés una propiedad de a. **Restricción de E∃:** c debe ser nueva para las hipótesis externas relevantes y no aparecer en C. La existencia de alguien con P no permite concluir que una persona ya nombrada tenga P.

| Regla proposicional | Aplicación |
| --- | --- |
| E∧ / I∧ | De A∧B extraé cada parte; de A y B obtené A∧B |
| E→ | De A y A→B obtené B |
| I→ | Suponé A, llegá a B, cerrá el supuesto y obtené A→B |
| I∨ | De A obtené A∨B o B∨A |
| E∨ | De A∨B, A→C y B→C obtené C; ambos casos deben conducir a lo mismo |
| E¬ / I¬ | A y ¬A dan ⊥; si suponiendo A llegás a ⊥, cerrá y obtené ¬A |
| DN | De ¬¬A obtené A, en el sistema clásico |
| EFSQ | De ⊥ obtené cualquier fórmula |

**Cómo empezar.** Mirá primero el signo principal de la meta: para un condicional abrí su antecedente; para una negación abrí lo que querés negar; para una universal elegí un individuo arbitrario. Después buscá premisas útiles: instanciá universales sobre ese individuo y abrí existenciales cuando necesites sus testigos. Para demostrar A↔B, hacé ambas direcciones; ninguna reemplaza a la otra.

**Ejemplo: pasar una propiedad a un testigo.** De ∀x(Px→Qx) y ∃xPx queremos ∃xQx. El universal permitirá transformar P en Q, pero primero hay que trabajar con el testigo de la existencia.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∃xPx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 3,4 | 3 |
| 6 | ∃xQx | I∃ 5 | 3 |
| 7 | Pc→∃xQx | I→ 3-6 | — |
| 8 | ∃xQx | E∃ 2,7 | — |

La línea 6 todavía depende del supuesto Pc de la línea 3. **La línea 7 descarga el supuesto 3 mediante I→** y conserva el condicional Pc→∃xQx. **La línea 8 aplica E∃ a 2 y 7** para concluir ∃xQx a partir de las premisas. c no aparece en las premisas, en la matriz original Px, en la conclusión ni en otros supuestos abiertos. No se puede dar por terminada la prueba en 6.

## 5. Modelos: evaluar desde los átomos

Un modelo M=⟨D,I⟩ fija los objetos y la interpretación de los símbolos. I(a) es el objeto nombrado por a; I(P) es el conjunto de objetos que tienen P; I(R) contiene los pares relacionados. Por ejemplo:

$$
\begin{aligned}
D&=\lbrace1,2\rbrace\\
I(a)&=1\\
I(P)&=\lbrace1\rbrace\\
I(R)&=\lbrace\langle1,2\rangle,\langle2,2\rangle\rbrace
\end{aligned}
$$

Aquí Pa es verdadera porque 1 pertenece a I(P), y Raa es falsa porque ⟨1,1⟩ no pertenece a I(R). Para evaluar fórmulas mayores, calculá sus componentes y aplicá las condiciones de la primera tabla. **Vₘ(A)=1** significa que A es verdadera en M; **Vₘ(A)=0**, que es falsa.

| Cuantificador | Para probar verdad | Para probar falsedad |
| --- | --- | --- |
| ∀xA | Verificá A para todos los objetos | Mostrá un objeto que falle |
| ∃xA | Mostrá un objeto que sirva | Descartá todos los objetos |

En una matriz de R, las filas corresponden al primer argumento y las columnas al segundo. ∀x∃yRxy exige al menos un 1 en cada fila; ∃x∀yRxy exige una fila completa. ∀y∃xRxy exige al menos un 1 en cada columna; ∃y∀xRxy exige una columna completa. **En el ejemplo, todos se relacionan con 2, pero nadie se relaciona con 1.**

Para justificar **por cláusulas**, escribí el valor del átomo, luego el de la fórmula que lo contiene y finalmente el del cuantificador. Para ∃xPx: I(a)=1 pertenece a I(P); por eso Vₘ(Pa)=1 y, por la cláusula de ∃, Vₘ(∃xPx)=1. Para un universal verdadero debés abarcar todos los objetos, no sólo un nombre. Si la fórmula tiene variables libres, necesitás además una **asignación g**: los cuantificadores cambian la variable que ligan y dejan las demás fijas.

## 6. Construir modelos, refutar y clasificar

1. **Convertí la consigna en condiciones.** Hacer falsa A→B exige A verdadera y B falsa. Satisfacer un conjunto exige todas sus fórmulas verdaderas a la vez.
2. **Elegí un dominio pequeño.** Un objeto suele bastar, salvo que necesites separar propiedades o testigos. Dos nombres distintos pueden nombrar al mismo objeto.
3. **Definí todas las constantes y predicados usados.** Después comprobá cada fórmula con esas mismas interpretaciones. No cambies el modelo entre premisas.

| Resultado pedido | Qué alcanza como justificación |
| --- | --- |
| Satisfacible | Un modelo donde la fórmula o todas las premisas sean verdaderas |
| Contingente | Un modelo verdadero y otro falso |
| Válida | Un argumento que cubra cualquier modelo; un ejemplo no alcanza |
| Insatisfacible | Mostrar que las condiciones exigen una contradicción |
| Consecuencia Γ⊨C | Partir de un modelo cualquiera de Γ y obtener C por cláusulas |
| No consecuencia Γ⊭C | Dar dominio e interpretación con Γ verdadera y C falsa |

**Dos separaciones frecuentes.** Para que cada objeto tenga una pareja sin que exista una pareja común para todos, usá:

$$
\begin{aligned}
D&=\lbrace1,2\rbrace\\
I(R)&=\lbrace\langle1,1\rangle,\langle2,2\rangle\rbrace
\end{aligned}
$$

Para que existan P y Q sin que nadie tenga ambas propiedades, usá:

$$
\begin{aligned}
D&=\lbrace1,2\rbrace\\
I(P)&=\lbrace1\rbrace & I(Q)&=\lbrace2\rbrace
\end{aligned}
$$

**Negar cuantificadores:** ¬∀xA equivale a ∃x¬A; ¬∃xA equivale a ∀x¬A. Negar “para cada x hay algún y” da “hay un x para el que no hay ningún y”. En dominios infinitos necesitás una razón general; probar diez casos no prueba una universal. Con dominio no vacío, ∀xPx implica ∃xPx; si una consigna admite expresamente el dominio vacío, esa inferencia deja de valer.
