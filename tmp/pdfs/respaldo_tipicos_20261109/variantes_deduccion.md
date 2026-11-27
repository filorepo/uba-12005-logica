# Variantes resueltas · Deducción natural (V26–V50)

## V26 · Encadenar dos condiciones universales

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\to Qx), \forall x\,(Qx\to Rx) \vdash  \forall x\,(Px\to Rx)
$$

1. La meta es universal y condicional: elegí c arbitraria y suponé Pc.

2. Las dos premisas permiten pasar de Pc a Qc y de Qc a Rc. Cerrá el condicional antes de generalizar.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∀x(Qx→Rx) | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 3,4 | 3 |
| 6 | Qc→Rc | E∀ 2 | 3 |
| 7 | Rc | E→ 5,6 | 3 |
| 8 | Pc→Rc | I→ 3-7 | — |
| 9 | ∀x(Px→Rx) | I∀ 8 | — |

## V27 · Separar una conjunción universal

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\land Qx) \vdash  \forall x\,Qx
$$

1. Elegí c arbitraria e instanciá la universal.

2. Extraé Qc con E∧; no necesitás conservar Pc para esta meta. Generalizá después.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px∧Qx) | premisa | — |
| 2 | Pc∧Qc | E∀ 1 | — |
| 3 | Qc | E∧ 2 | — |
| 4 | ∀xQx | I∀ 3 | — |

## V28 · Reunir dos universales

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,Px, \forall x\,Qx \vdash  \forall x\,(Px\land Qx)
$$

1. Usá el mismo individuo arbitrario c para las dos universales.

2. Reuní Pc y Qc con I∧. Como c no tiene ninguna propiedad especial asumida, aplicá I∀.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xPx | premisa | — |
| 2 | ∀xQx | premisa | — |
| 3 | Pc | E∀ 1 | — |
| 4 | Qc | E∀ 2 | — |
| 5 | Pc∧Qc | I∧ 3,4 | — |
| 6 | ∀x(Px∧Qx) | I∀ 5 | — |

## V29 · Contraponer una condición

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\to Qx) \vdash  \forall x\,(\neg Qx\to \neg Px)
$$

1. Para el condicional, suponé ¬Qc. Para negar Pc, abrí además Pc.

2. La universal da Qc, que contradice ¬Qc. Cerrá primero Pc, luego ¬Qc, y recién después generalizá.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ¬Qc | supuesto | 2 |
| 3 | Pc | supuesto | 2, 3 |
| 4 | Pc→Qc | E∀ 1 | 2, 3 |
| 5 | Qc | E→ 3,4 | 2, 3 |
| 6 | ⊥ | E¬ 2,5 | 2, 3 |
| 7 | ¬Pc | I¬ 3-6 | 2 |
| 8 | ¬Qc→¬Pc | I→ 2-7 | — |
| 9 | ∀x(¬Qx→¬Px) | I∀ 8 | — |

## V30 · Extraer una propiedad de un testigo

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,(Px\land Qx) \vdash  \exists x\,Px
$$

1. Abrí Pc∧Qc con c nueva. Un testigo que cumple ambas propiedades también cumple P.

2. Extraé Pc e introducí la existencia antes de cerrar el supuesto: la conclusión exterior ya no menciona c.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∧Qx) | premisa | — |
| 2 | Pc∧Qc | supuesto | 2 |
| 3 | Pc | E∧ 2 | 2 |
| 4 | ∃xPx | I∃ 3 | 2 |
| 5 | (Pc∧Qc)→∃xPx | I→ 2-4 | — |
| 6 | ∃xPx | E∃ 1,5 | — |

## V31 · Aplicar una universal a un testigo

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,Px, \forall x\,Qx \vdash  \exists x\,(Px\land Qx)
$$

1. Abrí Pc para el testigo de la existencia.

2. La universal vale también para ese c, por lo que obtenés Qc. Uní ambas propiedades antes de volver a cuantificar.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx | premisa | — |
| 2 | ∀xQx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Qc | E∀ 2 | 3 |
| 5 | Pc∧Qc | I∧ 3,4 | 3 |
| 6 | ∃x(Px∧Qx) | I∃ 5 | 3 |
| 7 | Pc→∃x(Px∧Qx) | I→ 3-6 | — |
| 8 | ∃x(Px∧Qx) | E∃ 1,7 | — |

## V32 · Dos existencias a partir de un mismo testigo

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,(Px\land Qx) \vdash  \exists x\,Px\land \exists x\,Qx
$$

1. El testigo inicial tiene ambas propiedades: puede probar cada existencia por separado.

2. Construí la conjunción de existencias dentro del supuesto y después eliminá el testigo. La conclusión no lo nombra.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∧Qx) | premisa | — |
| 2 | Pc∧Qc | supuesto | 2 |
| 3 | Pc | E∧ 2 | 2 |
| 4 | Qc | E∧ 2 | 2 |
| 5 | ∃xPx | I∃ 3 | 2 |
| 6 | ∃xQx | I∃ 4 | 2 |
| 7 | ∃xPx∧∃xQx | I∧ 5,6 | 2 |
| 8 | (Pc∧Qc)→(∃xPx∧∃xQx) | I→ 2-7 | — |
| 9 | ∃xPx∧∃xQx | E∃ 1,8 | — |

## V33 · Una universal negativa y una existencia

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,\neg Px, \exists x\,Px \vdash  \bot 
$$

1. La existencia aporta temporalmente Pc y la universal da ¬Pc para el mismo c.

2. La contradicción no menciona c, de modo que puede salir del supuesto mediante E∃.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x¬Px | premisa | — |
| 2 | ∃xPx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | ¬Pc | E∀ 1 | 3 |
| 5 | ⊥ | E¬ 3,4 | 3 |
| 6 | Pc→⊥ | I→ 3-5 | — |
| 7 | ⊥ | E∃ 2,6 | — |

## V34 · Un contraejemplo se transmite hacia atrás

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\to Qx), \exists x\,\neg Qx \vdash  \exists x\,\neg Px
$$

1. Abrí ¬Qc con c nueva. Para obtener ¬Pc, suponé Pc y aplicá la condición universal.

2. La contradicción con ¬Qc permite negar Pc. Introducí ∃x¬Px y eliminá el testigo de la premisa.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∃x¬Qx | premisa | — |
| 3 | ¬Qc | supuesto | 3 |
| 4 | Pc | supuesto | 3, 4 |
| 5 | Pc→Qc | E∀ 1 | 3, 4 |
| 6 | Qc | E→ 4,5 | 3, 4 |
| 7 | ⊥ | E¬ 3,6 | 3, 4 |
| 8 | ¬Pc | I¬ 4-7 | 3 |
| 9 | ∃x¬Px | I∃ 8 | 3 |
| 10 | ¬Qc→∃x¬Px | I→ 3-9 | — |
| 11 | ∃x¬Px | E∃ 2,10 | — |

## V35 · Aplicar simetría a un par nombrado

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,\forall y\,(Rxy\to Ryx), Rab \vdash  Rba
$$

1. Eliminá un cuantificador por vez: primero x por a, después y por b.

2. Obtenés Rab→Rba. La segunda premisa aporta el antecedente y E→ da la meta.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x∀y(Rxy→Ryx) | premisa | — |
| 2 | Rab | premisa | — |
| 3 | ∀y(Ray→Rya) | E∀ 1 | — |
| 4 | Rab→Rba | E∀ 3 | — |
| 5 | Rba | E→ 2,4 | — |

## V36 · Elegir una fila de una relación

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,\exists y\,Rxy \vdash  \exists y\,Ray
$$

1. La premisa ya afirma una existencia para cada x. Sólo necesitás el caso x=a.

2. Aplicá E∀ a la matriz ∃yRxy. No hay que eliminar ∃y: es justamente la conclusión pedida.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x∃yRxy | premisa | — |
| 2 | ∃yRay | E∀ 1 | — |

## V37 · Agregar una existencia al primer argumento

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,Rax \vdash  \exists y\,\exists x\,Rxy
$$

1. Abrí Rac con c nueva: c ocupa el segundo argumento.

2. Primero cuantificá el primer argumento a para obtener ∃xRxc; después cuantificá c mediante y. Cerrá el testigo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xRax | premisa | — |
| 2 | Rac | supuesto | 2 |
| 3 | ∃xRxc | I∃ 2 | 2 |
| 4 | ∃y∃xRxy | I∃ 3 | 2 |
| 5 | Rac→∃y∃xRxy | I→ 2-4 | — |
| 6 | ∃y∃xRxy | E∃ 1,5 | — |

## V38 · La diagonal de una relación universal

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,\forall y\,Rxy \vdash  \forall x\,Rxx
$$

1. Elegí c arbitraria para el primer cuantificador y el mismo c para el segundo.

2. Rcc es la instancia de la diagonal. Generalizá para todos los objetos.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x∀yRxy | premisa | — |
| 2 | ∀yRcy | E∀ 1 | — |
| 3 | Rcc | E∀ 2 | — |
| 4 | ∀xRxx | I∀ 3 | — |

## V39 · Fortalecer el antecedente

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\to Qx) \vdash  \forall x\,((Px\land Rx)\to Qx)
$$

1. Suponé Pc∧Rc para un c arbitrario. La primera parte alcanza para activar la premisa.

2. Obtené Qc, cerrá el supuesto completo y generalizá. No hace falta usar Rc.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | Pc∧Rc | supuesto | 2 |
| 3 | Pc | E∧ 2 | 2 |
| 4 | Pc→Qc | E∀ 1 | 2 |
| 5 | Qc | E→ 3,4 | 2 |
| 6 | (Pc∧Rc)→Qc | I→ 2-5 | — |
| 7 | ∀x((Px∧Rx)→Qx) | I∀ 6 | — |

## V40 · Dos consecuencias del mismo antecedente

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\to Qx), \forall x\,(Px\to Rx) \vdash  \forall x\,(Px\to (Qx\land Rx))
$$

1. Suponé Pc para c arbitraria. Aplicá ambas condiciones a esa misma hipótesis.

2. Una vez obtenidos Qc y Rc, unilos con I∧. Cerrá Pc antes de I∀.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∀x(Px→Rx) | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Pc→Rc | E∀ 2 | 3 |
| 6 | Qc | E→ 3,4 | 3 |
| 7 | Rc | E→ 3,5 | 3 |
| 8 | Qc∧Rc | I∧ 6,7 | 3 |
| 9 | Pc→(Qc∧Rc) | I→ 3-8 | — |
| 10 | ∀x(Px→(Qx∧Rx)) | I∀ 9 | — |

## V41 · Un testigo con una disyunción

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,(Px\lor Qx) \vdash  \exists x\,Px\lor \exists x\,Qx
$$

1. El testigo c cumple Pc∨Qc, pero no sabés qué disyunto. Abrí y cerrá los dos casos.

2. En el primer caso obtené ∃xPx y la disyunción final; en el segundo obtené ∃xQx y esa misma disyunción.

3. Usá E∨ dentro del supuesto del testigo; después cerrá ese supuesto con E∃.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∨Qx) | premisa | — |
| 2 | Pc∨Qc | supuesto | 2 |
| 3 | Pc | supuesto | 2, 3 |
| 4 | ∃xPx | I∃ 3 | 2, 3 |
| 5 | ∃xPx∨∃xQx | I∨ 4 | 2, 3 |
| 6 | Pc→(∃xPx∨∃xQx) | I→ 3-5 | 2 |
| 7 | Qc | supuesto | 2, 7 |
| 8 | ∃xQx | I∃ 7 | 2, 7 |
| 9 | ∃xPx∨∃xQx | I∨ 8 | 2, 7 |
| 10 | Qc→(∃xPx∨∃xQx) | I→ 7-9 | 2 |
| 11 | ∃xPx∨∃xQx | E∨ 2,6,10 | 2 |
| 12 | (Pc∨Qc)→(∃xPx∨∃xQx) | I→ 2-11 | — |
| 13 | ∃xPx∨∃xQx | E∃ 1,12 | — |

## V42 · Una disyunción entre existencias

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,Px\lor \exists x\,Qx \vdash  \exists x\,(Px\lor Qx)
$$

1. La disyunción principal exige dos casos. Dentro de cada uno, la existencia requiere su propio testigo.

2. Desde Pc, construí Pc∨Qc y después la existencia final. En el caso de Q, repetí con Qd y Pd∨Qd.

3. Cerrá primero cada testigo y después cada caso; E∨ reúne los resultados.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃xPx∨∃xQx | premisa | — |
| 2 | ∃xPx | supuesto | 2 |
| 3 | Pc | supuesto | 2, 3 |
| 4 | Pc∨Qc | I∨ 3 | 2, 3 |
| 5 | ∃x(Px∨Qx) | I∃ 4 | 2, 3 |
| 6 | Pc→∃x(Px∨Qx) | I→ 3-5 | 2 |
| 7 | ∃x(Px∨Qx) | E∃ 2,6 | 2 |
| 8 | ∃xPx→∃x(Px∨Qx) | I→ 2-7 | — |
| 9 | ∃xQx | supuesto | 9 |
| 10 | Qd | supuesto | 9, 10 |
| 11 | Pd∨Qd | I∨ 10 | 9, 10 |
| 12 | ∃x(Px∨Qx) | I∃ 11 | 9, 10 |
| 13 | Qd→∃x(Px∨Qx) | I→ 10-12 | 9 |
| 14 | ∃x(Px∨Qx) | E∃ 9,13 | 9 |
| 15 | ∃xQx→∃x(Px∨Qx) | I→ 9-14 | — |
| 16 | ∃x(Px∨Qx) | E∨ 1,8,15 | — |

## V43 · Una disyunción entre universales

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,Px\lor \forall x\,Qx \vdash  \forall x\,(Px\lor Qx)
$$

1. Abrí primero el caso ∀xPx. Instanciá en c y construí Pc∨Qc; podés generalizar porque c no aparece en el supuesto universal.

2. Repetí desde ∀xQx. Ambos casos producen la misma universal, así que aplicá E∨.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀xPx∨∀xQx | premisa | — |
| 2 | ∀xPx | supuesto | 2 |
| 3 | Pc | E∀ 2 | 2 |
| 4 | Pc∨Qc | I∨ 3 | 2 |
| 5 | ∀x(Px∨Qx) | I∀ 4 | 2 |
| 6 | ∀xPx→∀x(Px∨Qx) | I→ 2-5 | — |
| 7 | ∀xQx | supuesto | 7 |
| 8 | Qd | E∀ 7 | 7 |
| 9 | Pd∨Qd | I∨ 8 | 7 |
| 10 | ∀x(Px∨Qx) | I∀ 9 | 7 |
| 11 | ∀xQx→∀x(Px∨Qx) | I→ 7-10 | — |
| 12 | ∀x(Px∨Qx) | E∨ 1,6,11 | — |

## V44 · Un testigo que cumple un condicional

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,(Px\to Qx), \forall x\,Px \vdash  \exists x\,Qx
$$

1. La existencia no afirma Q directamente: el testigo sólo satisface Pc→Qc.

2. La otra premisa sí garantiza Pc. Aplicá E→, cuantificá Qc y cerrá el testigo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px→Qx) | premisa | — |
| 2 | ∀xPx | premisa | — |
| 3 | Pc→Qc | supuesto | 3 |
| 4 | Pc | E∀ 2 | 3 |
| 5 | Qc | E→ 3,4 | 3 |
| 6 | ∃xQx | I∃ 5 | 3 |
| 7 | (Pc→Qc)→∃xQx | I→ 3-6 | — |
| 8 | ∃xQx | E∃ 1,7 | — |

## V45 · Excluir el antecedente para todos

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\to Qx), \forall x\,\neg Qx \vdash  \forall x\,\neg Px
$$

1. Para c arbitraria, suponé Pc. La primera universal da Qc y la segunda ¬Qc.

2. La contradicción permite cerrar ¬Pc. Ya sin el supuesto particular, generalizá.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px→Qx) | premisa | — |
| 2 | ∀x¬Qx | premisa | — |
| 3 | Pc | supuesto | 3 |
| 4 | Pc→Qc | E∀ 1 | 3 |
| 5 | Qc | E→ 3,4 | 3 |
| 6 | ¬Qc | E∀ 2 | 3 |
| 7 | ⊥ | E¬ 5,6 | 3 |
| 8 | ¬Pc | I¬ 3-7 | — |
| 9 | ∀x¬Px | I∀ 8 | — |

## V46 · Conservar una propiedad mientras cambia otra

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,(Px\land Rx), \forall x\,(Rx\to Qx) \vdash  \exists x\,(Px\land Qx)
$$

1. El testigo inicial aporta Pc y Rc. Conservá Pc y usá Rc para obtener Qc.

2. La conclusión debe juntar Pc y Qc del mismo testigo antes de introducir la existencia.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x(Px∧Rx) | premisa | — |
| 2 | ∀x(Rx→Qx) | premisa | — |
| 3 | Pc∧Rc | supuesto | 3 |
| 4 | Pc | E∧ 3 | 3 |
| 5 | Rc | E∧ 3 | 3 |
| 6 | Rc→Qc | E∀ 2 | 3 |
| 7 | Qc | E→ 5,6 | 3 |
| 8 | Pc∧Qc | I∧ 4,7 | 3 |
| 9 | ∃x(Px∧Qx) | I∃ 8 | 3 |
| 10 | (Pc∧Rc)→∃x(Px∧Qx) | I→ 3-9 | — |
| 11 | ∃x(Px∧Qx) | E∃ 1,10 | — |

## V47 · Un testigo dependiente de cada individuo

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,\exists y\,Rxy, \forall x\,\forall y\,(Rxy\to Qy) \vdash  \forall x\,\exists y\,(Rxy\land Qy)
$$

1. Fijá c arbitraria. La primera premisa da alguien relacionado con c; abrí Rcd con d nueva.

2. La segunda premisa transforma Rcd en Qd. Reuní ambas cosas e introducí ∃y antes de cerrar el testigo d.

3. Una vez que d desapareció, podés generalizar c: el argumento sirve para cada individuo.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x∃yRxy | premisa | — |
| 2 | ∀x∀y(Rxy→Qy) | premisa | — |
| 3 | ∃yRcy | E∀ 1 | — |
| 4 | Rcd | supuesto | 4 |
| 5 | ∀y(Rcy→Qy) | E∀ 2 | 4 |
| 6 | Rcd→Qd | E∀ 5 | 4 |
| 7 | Qd | E→ 4,6 | 4 |
| 8 | Rcd∧Qd | I∧ 4,7 | 4 |
| 9 | ∃y(Rcy∧Qy) | I∃ 8 | 4 |
| 10 | Rcd→∃y(Rcy∧Qy) | I→ 4-9 | — |
| 11 | ∃y(Rcy∧Qy) | E∃ 3,10 | — |
| 12 | ∀x∃y(Rxy∧Qy) | I∀ 11 | — |

## V48 · Un objeto relacionado con todos y consigo mismo

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\exists x\,\forall y\,Rxy \vdash  \exists x\,Rxx
$$

1. Abrí ∀yRcy con c nueva. “Todos” incluye al propio c, por lo que E∀ permite Rcc.

2. Usá Rcc como instancia de Rxx e introducí ∃x. El nombre c debe desaparecer antes de E∃.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∃x∀yRxy | premisa | — |
| 2 | ∀yRcy | supuesto | 2 |
| 3 | Rcc | E∀ 2 | 2 |
| 4 | ∃xRxx | I∃ 3 | 2 |
| 5 | ∀yRcy→∃xRxx | I→ 2-4 | — |
| 6 | ∃xRxx | E∃ 1,5 | — |

## V49 · Convertir una incompatibilidad en condicional

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\neg \exists x\,(Px\land Qx) \vdash  \forall x\,(Px\to \neg Qx)
$$

1. Elegí c arbitraria y suponé Pc. Para negar Qc, abrí Qc.

2. La conjunción da la existencia prohibida. Cerrá Qc con I¬, luego Pc con I→ y finalmente aplicá I∀.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ¬∃x(Px∧Qx) | premisa | — |
| 2 | Pc | supuesto | 2 |
| 3 | Qc | supuesto | 2, 3 |
| 4 | Pc∧Qc | I∧ 2,3 | 2, 3 |
| 5 | ∃x(Px∧Qx) | I∃ 4 | 2, 3 |
| 6 | ⊥ | E¬ 1,5 | 2, 3 |
| 7 | ¬Qc | I¬ 3-6 | 2 |
| 8 | Pc→¬Qc | I→ 2-7 | — |
| 9 | ∀x(Px→¬Qx) | I∀ 8 | — |

## V50 · Eliminar un disyunto para cada individuo

**Enunciado:** Demuestre mediante deducción natural el siguiente argumento.

$$
\forall x\,(Px\lor Qx), \forall x\,\neg Px \vdash  \forall x\,Qx
$$

1. Instanciá ambas premisas en c arbitraria. La disyunción Pc∨Qc exige considerar los dos casos.

2. Si Pc, chocás con ¬Pc y obtenés Qc por EFSQ. Si Qc, reiterás Qc.

3. Cerrá ambos casos y aplicá E∨; después generalizá c.

| Línea | Fórmula | Regla y referencias | Abiertos |
| --- | --- | --- | --- |
| 1 | ∀x(Px∨Qx) | premisa | — |
| 2 | ∀x¬Px | premisa | — |
| 3 | Pc∨Qc | E∀ 1 | — |
| 4 | ¬Pc | E∀ 2 | — |
| 5 | Pc | supuesto | 5 |
| 6 | ⊥ | E¬ 4,5 | 5 |
| 7 | Qc | EFSQ 6 | 5 |
| 8 | Pc→Qc | I→ 5-7 | — |
| 9 | Qc | supuesto | 9 |
| 10 | Qc | Rep 9 | 9 |
| 11 | Qc→Qc | I→ 9-10 | — |
| 12 | Qc | E∨ 3,8,11 | — |
| 13 | ∀xQx | I∀ 12 | — |
