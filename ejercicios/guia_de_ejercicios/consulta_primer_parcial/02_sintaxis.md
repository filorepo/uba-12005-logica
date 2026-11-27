## Lenguaje proposicional · guía pp. 7–8
### e111 | 1.1.1 · Conectivas veritativo-funcionales | Guía p. 7 · clave p. 29

**Procedimiento.** Identificar las oraciones componentes → preguntar si la verdad del compuesto queda fijada sólo por sus valores → aislar cada operación veritativo-funcional. Una expresión no pasa la prueba sólo por conectar dos fragmentos.

**Herramientas.** ¬ invierte 1/0; ∧ exige dos 1; ∨ al menos un 1; → sólo da 0 con antecedente 1 y consecuente 0; ↔ da 1 con valores iguales. Si dos casos tienen iguales valores de las partes pero distinto valor del compuesto, éste no es veritativo-funcional. Las creencias, conocimientos, posibilidades y causas requieren algo más que los valores actuales.

| Inciso | Respuesta |
|---|---|
| a · José piensa… | No: que la oración incrustada sea verdadera no determina qué piensa José. |
| b · Puede concebir… | No: concebibilidad, no función de verdad. |
| c · Sabe… | No: saber exige más que verdad de lo sabido; verdad no implica conocimiento. |
| d · Ni amigos ni enemigos | Sí: `¬A∧¬E`; negación y conjunción. |
| e · Es lógicamente posible… | No se analiza como conectiva veritativo-funcional de LP. |
| f · Necesariamente… | No: la necesidad no depende sólo del valor actual. |
| g · Invadió debido a… | No: causalidad, aunque ambas afirmaciones sean verdaderas. |
| h · Ganará únicamente si vuelve Bielsa | Sí: `G→B`. |
| i · Si Hitler hubiera sido juzgado… | La clave lo trata como material `J→N`. En la lectura contrafáctica habitual **no** es veritativo-funcional. Explicitar esta distinción. |
| j · Conjunción verdadera cuando y sólo cuando… | Sí: bicondicional entre la verdad de la conjunción y la verdad de sus conyuntos. |

**Respuesta precisa:** nombrar la expresión y la conectiva, o explicar qué información adicional requiere. No contar una mera mención de «conjunción» como aplicación de ∧ al nivel de la oración completa.

### e112 | 1.1.2 · Autorreferencia y bivalencia | Guía p. 7 · a–h corresponden a oraciones 1–8

**Procedimiento.** Llamar `xᵢ` al valor de la oración i → traducir su afirmación en una ecuación → probar xᵢ=1 y xᵢ=0 → aceptar un valor sólo si satisface simultáneamente lo que la oración dice de sí misma. En pares autorreferentes resolver ambas ecuaciones juntas.

**Cláusulas necesarias:** negación invierte el valor; `x∧1=x`, `x∧0=0`, `x∨0=x`, `x∨1=1`; `x→y` es 0 sólo para x=1,y=0. `2+2=4` vale 1 y `2+2=5` vale 0.

| Inciso | Ecuación y resultado |
|---|---|
| a / 1 | `x₁=¬x₁∧1=¬x₁`. Ningún valor bivalente consistente. |
| b / 2 | `x₂=¬x₂∨0=¬x₂`. Ninguno. |
| c / 3 y d / 4 | `x₃=¬x₄`, `x₄=x₃`; sustituyendo, `x₃=¬x₃`. No hay asignación conjunta. |
| e / 5 | `x₅=(x₅→¬x₅)`. Si x₅=1, el condicional vale 0; si x₅=0, vale 1. Ninguno. |
| f / 6 | Afirma que ninguna de 1–6 es verdadera, incluida ella misma. No existe una valuación bivalente global que respete las condiciones de 1–6. No atribuirle un valor consistente. |
| g / 7 | `x₇=¬x₇∧0=0`. Sí: falsa, pues con x₇=0 el compuesto sigue valiendo 0. |
| h / 8 | `x₈=¬x₈∨1=1`. Sí: verdadera, pues con x₈=1 el compuesto sigue valiendo 1. |

**Qué escribir y qué evitar.** Para a–e, mostrar que cada candidato obliga al contrario. Para f, aclarar que las oraciones anteriores ya impiden una asignación global: no es lícito tratarlas como falsas sólo porque no pudimos darles valor. Para g–h, mostrar el punto fijo. «No hay valor bivalente consistente» no introduce por sí mismo un tercer valor ni clasifica la oración como una contradicción de LP ordinaria.

### e121 | 1.2.1.1 · Fbf y árbol constructivo | Guía pp. 7–8 · gramática estricta de la consigna

**Procedimiento.** (1) Identificar si es una letra. (2) Si empieza por ¬, quitar **esa** negación y analizar el resto. (3) Si es binaria, identificar dos fbf con una sola conectiva principal y los paréntesis requeridos. (4) Repetir hasta letras. (5) Dibujar cada aplicación de regla; no omitir negaciones consecutivas.

**Gramática.** Cada letra `p,q,…` es fbf. Si A lo es, `¬A` lo es. Si A y B lo son, `(A∧B)`, `(A∨B)`, `(A→B)` y `(A↔B)` lo son. Nada más es fbf. **Sólo** pueden omitirse los paréntesis externos de la fórmula completa cuando su conectiva principal es binaria. No hay una regla «si A es fbf, (A) también lo es».

**Árbol y respuesta.** Nodos = subfórmulas; hijos = componentes inmediatos. Una negación tiene un hijo; una binaria, dos; una letra es hoja. Repetir hojas cuando una letra aparece dos veces. Para no-fbf: señalar el defecto exacto, sin reparar silenciosamente. La equivalencia semántica no autoriza a suprimir paréntesis sintácticos.

| Inciso | Expresión y decisión |
|---|---|
| a | `p`: **sí**, letra. |
| b | `(p)`: **no**, paréntesis no introducidos por regla binaria. |
| c | `¬p`: **sí**. |
| d | `¬(p)`: **no**, su parte `(p)` no es fbf. |
| e | `(p∨q)`: **sí**. |
| f | `p∨p`: **sí**, omisión externa permitida. |
| g | `(p∨q∨r)`: **no**, falta agrupación de una de las dos operaciones binarias. |
| h | `p∨(¬p→q)`: **sí**. |
| i | `p∨(¬(p→q))`: **no**, los paréntesis alrededor de `¬(p→q)` no provienen de una regla. |
| j | `p∨¬(p→q)`: **sí**. |
| k | `¬¬¬¬p`: **sí**, cuatro aplicaciones de negación. |
| l | `¬¬¬(¬p∧¬p)`: **sí**. |
| m | `(r↔(q∧(r∨p))`: **no**, falta cierre. |
| n | `¬((q∧(r∨¬p))→s)`: **sí**. |
| ñ | `¬(p∨(q→(r∨(s∧s))))`: **sí**. |

**Trampa de h/i/j.** En h, los paréntesis rodean una fórmula cuya principal es →: son necesarios dentro de ∨. En i, rodean una negación: sobran bajo esta gramática. En j se conservan los paréntesis de `p→q`, que fijan el alcance de ¬. Un editor de calculadora puede tolerar i; esta consigna no.
