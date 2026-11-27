# Notas integradas — Repaso del parcial teórico de Lógica

Clase: miércoles 28/10/2026 · Eduardo Barrio. Base: [apunte de la grabación](teorico_repaso_consecuencia_y_metalogica.md) · [audio](teorico_repaso_consecuencia_y_metalogica.m4a) · [notas rápidas originales](notas_rapidas_originales.txt). Desarrollo para estudiar: [guía detallada](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/guia.md) · [práctica](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/practica.md).

Este documento reúne los temas de las notas personales con el apunte de la clase, corrige el tipeo y explicita las rectificaciones conceptuales necesarias. No reemplaza el original ni presenta las notas personales como citas literales del docente. Las referencias temporales permiten localizar el tramo relevante del audio; los desarrollos paso a paso están en la guía.

## 1. Qué entra y qué conviene priorizar

El parcial teórico del miércoles 4/11 es integrador de LP y LPO. El repaso comprende definiciones de consecuencia, propiedades tarskianas y estructurales, modelos por sustitución y por asignaciones, verdad lógica, pruebas de resultados metalógicos y las propiedades de corrección, completitud, compacidad y decidibilidad. Saber las fórmulas no alcanza: hay que poder leerlas, aplicarlas y explicar qué ocurriría si una propiedad fallara.

**Matiz importante frente a la anotación «probar corrección, completitud, compacidad, decidibilidad»:** el audio distingue exigencias. En 1:19:46–1:20:17 el docente excluye una comprobación de todas las reglas para corrección y pide conocer la estrategia. En torno a 1:30:31–1:30:41 pide entender cómo se cumplen las propiedades tarskianas, sin requerir allí sus pruebas completas. Desde aproximadamente 1:31:36 separa la construcción técnica de completitud del parcial; lo reitera alrededor de 1:48:03. Compacidad sí se reconstruye como consecuencia de corrección, completitud y finitud. La clase explica decidibilidad e indecidibilidad, pero no ofrece una demostración técnica completa de Church.

La demostración de Cantor y el desarrollo de lógicas no monótonas quedan fuera del foco evaluable indicado. Sus menciones sirven para motivar las asignaciones y contrastar las propiedades de la consecuencia clásica.

## 2. Definiciones de consecuencia: prueba y contramodelo

$\Gamma\vdash A$ significa que existe una prueba finita de $A$ desde supuestos abiertos contenidos en $\Gamma$, mediante las reglas del cálculo. Los pasos están ordenados; hay premisas, inferencias y supuestos temporales que pueden descargarse. La cantidad de reglas básicas depende de la presentación: la referencia a ocho o diez reglas proposicionales no equivale a contar todas las reglas válidas. En LPO se incorporan las cuatro reglas de los cuantificadores.

$\Gamma\models A$ significa que no existe una interpretación que haga verdaderas simultáneamente todas las fórmulas de $\Gamma$ y falsa $A$. En LP se consideran valuaciones; en LPO, estructuras con sus asignaciones cuando corresponda. La afirmación también puede escribirse universalmente: todo modelo de las premisas satisface la conclusión.

Para fórmulas sin premisas, $\models A$ expresa verdad lógica; $\vdash A$ expresa que es teorema. Una fórmula verdadera en una interpretación no es por eso lógicamente válida. Una fórmula inválida puede tener modelos: lo que tiene es al menos un caso falso.

## 3. Propiedades tarskianas y clausura

| Propiedad | Formulación de estudio | Idea |
| --- | --- | --- |
| Reflexividad | Si $A\in\Gamma$, entonces $\Gamma\vdash A$ | Lo supuesto se sigue de las premisas |
| Monotonía | Si $\Gamma\vdash A$ y $\Gamma\subseteq\Delta$, entonces $\Delta\vdash A$ | Agregar premisas no borra consecuencias |
| Transitividad / corte | Si $\Gamma\vdash B$ y $\Gamma,B\vdash C$, entonces $\Gamma\vdash C$ | Se pueden encadenar resultados |

Las versiones semánticas también se cumplen. El operador $Cn(\Gamma)$ reúne todas las consecuencias de $\Gamma$. Sus propiedades son extensividad, monotonía e idempotencia. Esta última expresa que obtener consecuencias de lo que ya se sigue no excede la clausura inicial.

Las notas escriben a veces sólo $A\vdash B$ y $B\vdash C$. Es un caso sencillo; conviene recordar que la relación general tiene conjuntos de premisas. El ejemplo docente de usar corolarios explica por qué corte es central para trabajar dentro de una teoría.

## 4. Otras propiedades estructurales

Permutación: intercambiar el orden de las premisas no cambia qué se sigue. Asociación: reagrupar los contextos unidos por comas no cambia el conjunto. Contracción: dos copias de la misma premisa pueden contarse como una. La razón, en esta presentación, es que las premisas forman conjuntos de fórmulas.

Esto **no** autoriza quitar una premisa distinta: de $A,C\vdash B$ no se sigue en general $A\vdash B$. Tampoco autoriza alterar arbitrariamente el orden de una derivación, donde siguen importando las referencias y el alcance de los supuestos. Las comas se interpretan conjuntivamente en el metalenguaje; no son literalmente la conectiva $\land$ del lenguaje objeto.

## 5. Primer orden, sustitución y asignaciones

Un modelo se basa en una estructura $M=\langle D,I\rangle$, con dominio no vacío e interpretación de constantes y predicados. Una asignación $g$ envía variables a objetos del dominio. $g[x/d]$ modifica el valor de $x$ a $d$ y conserva los demás. Para $\forall xA$ se exige que $A$ sea verdadera bajo todas esas variantes; para $\exists xA$, bajo alguna.

$[a/x]A$ es una operación sintáctica: reemplazar las ocurrencias libres de $x$ por la constante $a$. No es lo mismo que modificar una asignación. La interpretación sustitucional requiere nombres que cubran todos los objetos del dominio; la objetual por asignaciones no. La diferencia no se reduce a «dominio finito o infinito»: incluso en un dominio finito pueden faltar nombres, y un dominio infinito numerable puede tenerlos suficientes.

**Aclaración de las notas:** no es correcto caracterizar los conjuntos no numerables como «los que tienen infinitos dígitos». La cuestión es la posibilidad de enumerar el conjunto mediante los naturales. La clase usa la diferencia de cardinalidades para motivar por qué puede ser imposible nombrar todos los objetos con un lenguaje numerable. No hace falta reproducir la prueba de Cantor para entender esta motivación.

## 6. Verdad lógica frente a verdad en una estructura

El ejemplo $Pa$ se interpreta primero con $a$ como 2 y $P$ como el conjunto de los pares. Eso produce una fórmula verdadera en ese modelo. Luego se cambia la interpretación: $a$ es Eduardo y $P$ el conjunto de alumnos del curso. Como el docente no es alumno, la fórmula es falsa allí. No se demuestra que 2 no sea par: se demuestra que la forma $Pa$ no obliga a verdad bajo toda interpretación.

En cambio, $\forall x(Px\lor\neg Px)$ es universalmente válida. Un supuesto contramodelo requeriría un objeto que hiciera falsa la disyunción; eso exigiría hacer falsos a la vez $Px$ y $\neg Px$, imposible con las cláusulas clásicas. La prueba no enumera todos los dominios ni sus objetos.

## 7. Pruebas metalógicas y reglas derivadas

El ejemplo de las notas es correcto una vez completado: si $\models A\to B$ y $\models A$, entonces $\models B$. Para demostrarlo, tomamos una valuación arbitraria; las hipótesis garantizan que hace verdaderos el condicional y su antecedente; la cláusula de $\to$ obliga a que haga verdadero $B$. Como la valuación era arbitraria, $B$ es tautología.

El docente sugiere practicar con versiones metalógicas de inferencias válidas conocidas. La metaprueba utiliza las definiciones de verdad, consecuencia y prueba; no consiste sólo en escribir una derivación del lenguaje objeto y cambiar los signos. Hay infinitas inferencias válidas y reglas derivadas, aunque el cálculo se especifique mediante una base finita.

## 8. Corrección y completitud

Corrección: $\Gamma\vdash A\Rightarrow\Gamma\models A$. Garantiza preservación de verdad por las pruebas. Si fallara, habría una prueba y un contramodelo para la misma inferencia. La estrategia de demostración verifica las reglas y la construcción finita de las derivaciones, atendiendo a supuestos y descargas.

Completitud: $\Gamma\models A\Rightarrow\Gamma\vdash A$. Garantiza suficiencia de las reglas para todas las consecuencias válidas. Si fallara, habría una consecuencia semántica sin derivación. No afirma que toda fórmula sea un teorema ni que las premisas sean verdaderas de hecho.

Para estudiar, practicá también las contrapositivas: un contramodelo excluye una prueba por corrección; ausencia de prueba implica un contramodelo por completitud. «No encontré prueba» no equivale a «no existe prueba».

## 9. Consistencia y satisfacibilidad

Consistencia es no poder derivar $\bot$; satisfacibilidad es tener un modelo común. En lógica clásica correcta y completa coinciden, pero no por definición. Modelo implica consistencia por corrección; consistencia implica modelo por completitud. Las direcciones negativas son: inconsistencia implica insatisfacibilidad por corrección, e insatisfacibilidad implica inconsistencia por completitud.

La anotación «si $A$ es válido… no va a tener un modelo» debe corregirse: si $\models A$, lo que no tiene modelo es $\lbrace \neg A\rbrace $. En general, $\Gamma\models A$ equivale a que $\Gamma\cup\lbrace \neg A\rbrace $ sea insatisfacible. El conjunto $\Gamma$ por sí solo puede tener modelos.

## 10. Compacidad y decidibilidad

Compacidad: si $\Gamma\models A$, existe $\Gamma_0\subseteq\Gamma$ finito **tal que $\Gamma_0\models A$**. Esta cláusula final es indispensable. La demostración usa completitud para obtener una prueba, su finitud para seleccionar las premisas utilizadas y corrección para regresar a la consecuencia semántica desde esa selección.

Decidibilidad exige un algoritmo que termine correctamente con sí o no para cada entrada finita. LP dispone de tablas de verdad finitas. LPO es correcta y completa, pero su validez general es indecidible. Una búsqueda exhaustiva de pruebas termina en los casos válidos; puede continuar indefinidamente en los inválidos.

Por eso debe corregirse la anotación que parece negar toda respuesta finita en los casos válidos de LPO. Lo que falta es garantía de terminación para ambos resultados en todos los casos. El problema de la parada aparece como referencia explicativa, no como una demostración técnica completa desarrollada en el audio.

## 11. Ampliación final: máximos consistentes y modelo canónico

La clase concluye explicando que puede estudiarse la existencia de modelos extendiendo un conjunto consistente a uno maximal consistente mediante Lindenbaum. Si se construye un modelo de esa extensión, también se satisface el conjunto inicial. Puede haber distintas extensiones: la maximalidad no implica unicidad.

La exposición es esquemática y queda fuera del detalle exigido para este parcial. En LPO no alcanza con asignar informalmente 1 a cada fórmula: una demostración completa requiere una estructura que verifique las cláusulas de los cuantificadores. La guía conserva esta ampliación en una sección de prioridad baja y concentra la práctica en las definiciones, las aplicaciones y las pruebas breves del repaso.
