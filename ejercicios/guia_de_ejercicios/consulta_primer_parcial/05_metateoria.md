## Metateoría · guía pp. 13–14
### e1321 | 1.3.2.1 · Demostrar metateoremas | Guía pp. 13–14 · quince demostraciones

**Procedimiento.** (1) Traducir cada ⊨ a «para toda valuación…». (2) Separar hipótesis y tesis. (3) Tomar una V arbitraria. (4) Aplicar cláusulas hasta obtener la tesis. (5) Generalizar. En «sii», probar ida y vuelta. No reemplazar ϕ,ψ por p,q particulares: son fórmulas arbitrarias.

**Diccionario local.** `⊨A`: V(A)=1 para toda V. `A⊨`: V(A)=0 para toda V, convención de la guía. `A⊨B`: toda V con A=1 tiene B=1. Equivalencia: V(A)=V(B) para toda V. Contingencia: existe V con valor 1 y existe W con valor 0. `Γ` es un conjunto; todas sus fórmulas deben ser verdaderas simultáneamente.

**Cláusulas necesarias.** ¬ invierte; ∧ vale 1 sii ambos componentes 1; ∨ vale 0 sii ambos 0; → vale 0 sii antecedente 1 y consecuente 0; ↔ vale 1 sii los valores coinciden. «Sii» es «si y sólo si»: dos implicaciones en el metalenguaje.

**Formato.** Enunciar el metateorema; suponer sus hipótesis; escribir «Sea V arbitraria…» y explicar cada valor forzado. Cerrar con la tesis exacta. Una tabla de dos letras arbitrarias puede resumir funciones, pero probar algunos ejemplos concretos no establece el resultado para todas las fórmulas.

### e1321a | 1.3.2.1 · a–e | Contradicciones y tautologías

**a. Si `ϕ⊨` y `ψ⊨`, son equivalentes.** Sea V arbitraria. Por ambas hipótesis, V(ϕ)=0=V(ψ). Como esto vale para toda V, coinciden siempre y son lógicamente equivalentes.

**b. Si `ϕ⊨` o `ψ⊨`, entonces `ϕ∧ψ⊨`.** Si ϕ es contradictoria, para toda V su valor es 0 y el de ϕ∧ψ también. Si la contradictoria es ψ, ocurre lo mismo por el otro conyunto. En cualquiera de los dos casos, la conjunción es contradictoria. No se necesita que lo sean ambos conyuntos.

**c. `⊨ϕ` y `⊨ψ` sii `⊨ϕ∧ψ`.** Ida: toda V da 1 a ambos, luego a su conjunción. Vuelta: si toda V da 1 a la conjunción, por la cláusula de ∧ toda V da 1 a cada componente; por tanto ambos son tautológicos.

**d. Si `⊨ϕ`, entonces `¬ϕ∧¬ψ⊨`.** Para toda V, ϕ=1; así ¬ϕ=0 y la conjunción es 0, cualquiera sea ψ. La tesis es contradicción, no tautología: importa el lado del símbolo que está vacío.

**e. Si `ϕ∨(ψ∨χ)⊨`, entonces `ϕ⊨`, `ψ⊨` y `χ⊨`.** Para V arbitraria la disyunción vale 0. Ello exige ϕ=0 y ψ∨χ=0; a su vez, ψ=χ=0. Como V fue arbitraria, cada fórmula es contradictoria.

### e1321b | 1.3.2.1 · f–j | Condiciones forzadas en toda valuación

**f. Si `ϕ⊨` y `⊨ϕ∨ψ`, entonces `⊨ψ`.** Para V arbitraria, ϕ=0 y ϕ∨ψ=1. Por la cláusula de ∨, ψ=1. Vale para toda V.

**g. Si `ϕ⊨` y `⊨ψ`, entonces `⊨¬ϕ∧ψ`.** Para toda V, ϕ=0 y ψ=1. Entonces ¬ϕ=1 y la conjunción 1.

**h. Si `ϕ→ψ⊨`, entonces `⊨ψ→ϕ`.** Para cada V, el primer condicional vale 0, de modo que ϕ=1 y ψ=0. Su converso ψ→ϕ vale 0→1=1. Como V es arbitraria, es tautológico. La hipótesis es **mucho más fuerte** que decir que ϕ→ψ es falso en una sola fila.

**i. Si `ϕ⊨` y `⊨ψ`, entonces `⊨ϕ→ψ`.** En toda V, antecedente 0 y consecuente 1; el condicional vale 1. De hecho, cualquiera de esas dos hipótesis por separado bastaría.

**j. Si `⊨χ`, entonces `⊨ϕ→(ψ∨χ)`.** Para toda V, χ=1 y por tanto ψ∨χ=1. Un condicional con consecuente 1 vale 1, sea cual sea ϕ.

### e1321c | 1.3.2.1 · k–ñ | Consecuencia, equivalencia y contingencia

**k. `⊨ϕ→ψ` sii `ϕ⊨ψ`.** Ida: sea V con ϕ=1; como el condicional es tautológico, ψ no puede valer 0. Luego ψ=1. Vuelta: sea V cualquiera. Si ϕ=0, el condicional vale 1; si ϕ=1, la consecuencia asumida exige ψ=1 y el condicional también vale 1. Así es tautológico.

**l. Si `⊨ψ`, entonces `ϕ⊨(ψ∨χ)`.** Sea V con ϕ=1. Por tautologicidad de ψ, ψ=1; por ∨, ψ∨χ=1. No es necesario que ϕ tenga modelos: si no los tiene, la consecuencia también vale.

**m. Si `ϕ∨ψ⊨ϕ`, entonces `ψ⊨ϕ`.** Sea V con ψ=1. Entonces ϕ∨ψ=1; la hipótesis de consecuencia exige ϕ=1. Ésa es exactamente la condición de ψ⊨ϕ.

**n. Si `⊨ψ` y `⊨¬ϕ→¬ψ`, entonces `⊨ϕ`.** Para V arbitraria, ψ=1, por tanto ¬ψ=0. El condicional ¬ϕ→¬ψ vale 1 y tiene consecuente 0, así que ¬ϕ=0 y ϕ=1. Vale en toda V.

**ñ. Si ϕ es contingente y `⊨ϕ↔ψ`, ψ es contingente.** Existen V con ϕ=1 y W con ϕ=0. La tautologicidad del bicondicional garantiza coincidencia de valores en ambas: V(ψ)=1 y W(ψ)=0. Por tanto ψ tiene ambos valores. No usar la misma valuación para los dos testigos incompatibles.

### e1322 | 1.3.2.2 · Refutar un metateorema | Guía p. 14 · tres contraejemplos

**Procedimiento.** Leer «si H, entonces T» → elegir fórmulas que hagan verdaderas **todas** las hipótesis H → demostrar que T falla. Si H habla de tautologías, una sola valuación favorable no basta para verificar H. Una valuación puede refutar una tautología, pero el contraejemplo al metateorema incluye primero una **sustitución de fórmulas**.

**Herramientas.** ⊨A = A siempre 1; A⊨ = A siempre 0; contingencia = algún 1 y algún 0; equivalencia = coincidencia en todas las valuaciones. A→B sólo falla 1→0; A↔B vale 1 cuando coinciden. Una disyunción metateórica «X o Y» es falsa sólo si fallan ambos miembros.

**a. «Si `⊨ϕ↔ψ`, entonces `⊨ϕ` y `⊨ψ`»: falso.** Elegir ϕ=p y ψ=p. La hipótesis es verdadera porque p↔p es T. Las conclusiones son falsas porque p=0 en alguna valuación. Ser equivalentes no implica ser tautologías.

**b. «Si `⊨ψ→ϕ`, entonces `ψ⊨` o `⊨ϕ`»: falso.** Elegir ψ=p y ϕ=p. p→p es T; p no es K (p=1 es testigo) y no es T (p=0 es testigo). Así son falsas **ambas** alternativas del consecuente. No basta con refutar sólo una.

**c. «Si ψ es contingente, ϕ→ψ es contingente»: falso.** Elegir ψ=p y ϕ=p. ψ admite 1 y 0, pero p→p siempre vale 1. El antecedente de la afirmación metateórica es verdadero y su conclusión falsa.

**Formato breve suficiente:** «Tómense… La hipótesis se cumple porque… La conclusión no, pues…». Los mismos ejemplos sirven aquí por razones distintas; no escribir sólo «contraejemplo: p».

### e1323 | 1.3.2.3 · Verdadero/falso metateórico | Guía p. 14

**Procedimiento.** Si parece V, probar para fórmulas/valuaciones arbitrarias. Si parece F, elegir una sustitución que cumpla las hipótesis y viole la tesis. Para «existe», alcanza construir; para «todas», un contraejemplo refuta.

**Herramientas.** Tautología = siempre 1; contradicción = siempre 0; contingencia = algunos 1 y algunos 0. Γ⊨ϕ exige preservar 1 desde **todas** las premisas. Equivalencia exige igualdad de columnas en todas las valuaciones. No confundir «hay infinitas fórmulas» con «hay infinitas clases de equivalencia».

**a. Dos contingencias implican disyunción contingente: F.** ϕ=p, ψ=¬p: ambas C, pero p∨¬p es T.

**b. Dos contingencias implican conjunción contingente: F.** Mismo par; p∧¬p es K.

**c. Si `⊨ϕ∧¬ψ`, entonces ϕ→ψ es C: F.** La hipótesis obliga a que ϕ sea T y ψ sea K; entonces ϕ→ψ es K. Contraejemplo concreto: ϕ=p∨¬p y ψ=p∧¬p. La hipótesis se cumple y el condicional nunca vale 1.

**d. Si `ψ⊨ϕ`, entonces `ϕ∨ψ⊨ϕ`: V.** Sea V con la disyunción verdadera. Si ϕ=1, listo. Si ψ=1, la consecuencia asumida exige ϕ=1. En todo caso la conclusión es verdadera.

**e. ϕ puede ser T: V.** Instanciar ϕ=p→p. «Puede» pide una posibilidad, no que toda fórmula sea T.

**f. ϕ→ϕ puede no ser T: F.** En toda V, antecedente y consecuente coinciden; jamás se da 1→0. Es T para cualquier ϕ, incluso si ϕ es K.

### e1323b | 1.3.2.3 · g–m | Cuantificación metateórica y vocabulario infinito

**g. Si `⊨(ϕ↔ψ)↔χ`, todos los valores son iguales: F.** Elegir ϕ=p, ψ=p y χ=q∨¬q. El bicondicional exterior compara dos T, así que es T. Pero una V con p=0,q=0 da ϕ=ψ=0 y χ=1. Lo que la hipótesis obliga es **V(χ)=V(ϕ↔ψ)**, no V(χ)=V(ϕ).

**h. Si `Γ⊨ϕ` y `ϕ⊨ψ`, entonces `Γ⊨ψ`: V.** Toda V que satisface Γ hace ϕ verdadera por la primera hipótesis y ψ verdadera por la segunda. Es transitividad de consecuencia; también vale si Γ no tiene modelos.

**i. Todas las tautologías son equivalentes: V.** Todas tienen valor 1 en toda valuación; por ello sus valores coinciden siempre.

**j. Todas las contingencias son equivalentes: F.** p y ¬p son C y difieren en toda valuación. Compartir clasificación no equivale a compartir columna.

**k. Infinitas contingencias no equivalentes entre sí: V, en L con infinitas letras.** La familia p₁,p₂,p₃,… es de contingencias. Para i≠j, elegir V(pᵢ)=1 y V(pⱼ)=0 muestra que no son equivalentes. Con un vocabulario fijo de n letras sólo hay `2^(2ⁿ)` funciones de verdad: ese caso distinto no tiene infinitas clases.

**l. Existe una V que hace verdaderas todas las letras: V.** Definir V(pᵢ)=1 para cada letra y extender recursivamente por las cláusulas. No hay incompatibilidad entre letras distintas.

**m. Existe una V que hace verdaderas todas las fórmulas: F.** Debería hacer verdaderas p y ¬p. La cláusula de negación lo impide. La valuación de l hace falsas todas las negaciones de letras, entre muchas otras fórmulas.
