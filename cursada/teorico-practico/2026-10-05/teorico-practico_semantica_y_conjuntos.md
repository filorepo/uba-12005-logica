# Lógica — Semántica de predicados y teoría de conjuntos

## Datos de la clase

| Campo | Información |
| --- | --- |
| Fecha | 05/10/2026 |
| Tipo | Teórico-práctico |
| Docente | No identificado con seguridad |
| Tema principal | Modelos, interpretación de expresiones y herramientas de teoría de conjuntos |
| Bibliografía mencionada | Gamut, sección 3; definiciones 6 y 7. Se recomienda revisar también la sección 3.5 sobre conjuntos. |
| Ficha | No identificada |

## Objetivos de la clase

- Distinguir la evaluación proposicional de la evaluación de fórmulas de predicados basada en modelos.
- Reconocer los componentes de un modelo: dominio y función de interpretación.
- Comprender por qué la teoría de conjuntos permite definir la interpretación de constantes y predicados monádicos.
- Diferenciar pertenencia de inclusión y extensión de comprensión.
- Entender por qué la comprensión irrestricta conduce a problemas para los fundamentos de la teoría de conjuntos.

## Mapa conceptual

| Noción | Función en la clase |
| --- | --- |
| Modelo | Aporta los significados de las expresiones suboracionales y determina una evaluación. |
| Dominio | Conjunto no vacío de objetos sobre los que se cuantifica y a los que refieren las constantes. |
| Interpretación | Asigna elementos del dominio a las constantes y subconjuntos del dominio a los predicados monádicos. |
| Pertenencia | Permite expresar la condición de verdad de una oración atómica monádica. |
| Inclusión | Relación entre conjuntos; no debe confundirse con la pertenencia. |
| Comprensión | Define conjuntos mediante una propiedad; su uso irrestricto plantea paradojas. |

## Desarrollo

### 1. De las valuaciones proposicionales a los modelos

En lógica proposicional, se asignan valores de verdad a las letras proposicionales. En lógica de predicados, una oración como «Juan camina» se analiza en sus partes: una constante individual que refiere a Juan y un predicado que expresa la propiedad de caminar. Para determinar si la oración es verdadera, hace falta explicar qué denotan esas expresiones y cómo se relacionan.

La semántica de predicados conserva las cláusulas de las conectivas: negación, conjunción, disyunción, condicional y bicondicional se evalúan como en la lógica proposicional clásica. La novedad está en las cláusulas para las fórmulas atómicas y los cuantificadores. La clase comienza por la interpretación de las fórmulas atómicas y deja para el encuentro siguiente el tratamiento de los cuantificadores y de los predicados relacionales.

Un modelo determina una evaluación porque fija los significados de las expresiones suboracionales. El recorrido indicado para Gamut es la sección 3: la definición 6 presenta los modelos y la definición 7, la evaluación basada en un modelo. También se menciona la diferencia entre una semántica por sustitución, más sencilla pero limitada, y la semántica por asignación, que será el marco de trabajo principal.

### 2. Conjuntos, pertenencia e inclusión

Un conjunto puede entenderse como una colección idealizada. Sus objetos se llaman elementos y la relación entre un objeto y el conjunto al que pertenece se expresa mediante la pertenencia. Un conjunto puede tener uno, muchos, infinitos o ningún elemento; hay un único conjunto vacío.

Los conjuntos quedan determinados por sus elementos. Por eso, el orden en que se enumeran no altera el conjunto y repetir un elemento tampoco lo modifica. Dos conjuntos con exactamente los mismos elementos son el mismo conjunto. Un objeto no es idéntico al conjunto unitario que lo contiene: el primero es un elemento; el segundo, una entidad matemática que tiene ese elemento.

La inclusión es otra relación: un conjunto está incluido en otro cuando cada elemento del primero también es elemento del segundo. La pertenencia relaciona un objeto con un conjunto; la inclusión relaciona dos conjuntos. Todo conjunto está incluido en sí mismo y el conjunto vacío está incluido en cualquier conjunto, porque no hay elementos del vacío que puedan incumplir la condición. Esto no significa que el vacío pertenezca a todos los conjuntos: pertenencia e inclusión siguen siendo distintas.

Los conjuntos también pueden ser elementos de otros conjuntos. Por ejemplo, el conjunto unitario cuyo único elemento es el conjunto vacío no es el conjunto vacío: el primero tiene un elemento y el segundo no tiene ninguno.

### 3. Dos maneras de definir conjuntos

La definición **por extensión** enumera los elementos entre llaves. Resulta práctica cuando la lista es breve. La definición **por comprensión** especifica una propiedad y reúne todos y solamente los objetos que la cumplen. Por ejemplo, el conjunto de los objetos pares de un dominio puede describirse por la propiedad de ser par.

En ambos casos, el conjunto queda fijado por sus elementos. Por ello, dos descripciones distintas que seleccionan exactamente los mismos objetos definen el mismo conjunto. Una propiedad que no satisface ningún objeto del dominio determina el conjunto vacío; una propiedad que satisface a todos determina el dominio entero.

### 4. El dominio y la función de interpretación

El modelo contiene dos componentes:

1. **Un dominio**, que es un conjunto no vacío. Fija de qué objetos se habla; los cuantificadores recorren sus elementos.
2. **Una función de interpretación**, que asigna a cada constante individual un elemento del dominio y a cada predicado monádico un subconjunto del dominio.

En la lógica clásica que se estudia, el dominio no es vacío y las constantes refieren a elementos suyos. La clase contrasta esta restricción con las lógicas libres, mencionadas como una alternativa que queda fuera del desarrollo.

Si un predicado se interpreta mediante un subconjunto, ese subconjunto reúne los objetos del dominio que satisfacen la propiedad. Puede ser vacío, coincidir con todo el dominio o ser un subconjunto propio. La negación, en cambio, es una operación sobre oraciones; el conjunto de objetos que no satisfacen un predicado puede describirse como su complemento relativo al dominio.

### 5. La verdad de una fórmula atómica

Sea un predicado monádico `A` y una constante `b`. La oración `A(b)` es verdadera en un modelo si y solo si el objeto que la interpretación asigna a `b` pertenece al subconjunto que asigna a `A`.

La clase ilustra la condición con un dominio numérico y el predicado «ser par»: si `b` refiere al 2 y la extensión de `A` contiene al 2, `A(b)` es verdadera; si una constante `c` refiere al 3 y el 3 no pertenece a esa extensión, `A(c)` es falsa. Del mismo modo, «Juan camina» resulta verdadera si el individuo que interpreta «Juan» pertenece al conjunto de las personas que interpretan el predicado «camina».

Así, la verdad de una oración atómica se explica por la relación de pertenencia entre el referente de la constante y la extensión del predicado. Las propiedades se representan mediante conjuntos de los objetos que las satisfacen. La clase vincula esta estrategia con la concepción tarskiana de la verdad.

### 6. Comprensión irrestricta y paradojas

La definición por comprensión invita a preguntar si cualquier propiedad determina un conjunto. Si se toma la propiedad de ser idéntico a sí mismo, que corresponde a todo objeto, se obtendría el conjunto universal, el conjunto de todo lo que hay. La clase señala que la comprensión irrestricta produce paradojas —entre ellas, la paradoja de Russell— y que las teorías de conjuntos posteriores restringen qué propiedades pueden determinar conjuntos. Se menciona Zermelo-Fraenkel como una teoría que impone restricciones de ese tipo.

La cuestión de qué propiedades determinan conjuntos y cuáles no es un problema fundacional de la matemática. Para esta clase, lo importante es la cautela: no toda propiedad puede usarse sin más para formar un conjunto.

### 7. Lo que queda para el próximo encuentro

La clase aplica el aparato de conjuntos a predicados monádicos. La evaluación rigurosa en un modelo se retomará con la definición 7 de Gamut. También quedan pendientes los predicados de más de un lugar, cuya interpretación requiere trabajar con secuencias ordenadas, y las cláusulas de los cuantificadores.

## Puntos para repasar

- Gamut, sección 3.5: elementos, pertenencia, inclusión y definición de conjuntos.
- Gamut, definición 6: componentes de un modelo.
- Gamut, definición 7: evaluación basada en un modelo.
- La condición de verdad de `A(b)`: el referente de `b` pertenece a la extensión de `A`.
- La diferencia entre pertenencia (`∈`) e inclusión (`⊆`).
- Por qué el dominio clásico es no vacío y qué restricción cumple la comprensión de conjuntos.
