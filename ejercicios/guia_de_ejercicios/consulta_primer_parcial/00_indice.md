## Índice · páginas de este solucionario
### indice1 | Localizar el ejercicio · primera parte | Los números de la guía se conservan

| Ejercicio y técnica | Pág. |
|---|---|
| 0.1.1 · Reconocimiento de argumentos | @e011 |
| 0.1.2 · Reconstrucción y validez informal | @e012 |
| 0.2.a · Verdad, validez y solidez | @e02 |
| 1.1.1 · Conectivas veritativo-funcionales | @e111 |
| 1.1.2 · Autorreferencia y bivalencia | @e112 |
| 1.2.1.1 · Fbf y árboles | @e121 |
| Árboles complejos n y ñ | @arbol-n |
| 1.2.2.1 · Enunciados simples y compuestos | @e1221 |
| 1.2.2.2 · Sólo si, necesario, suficiente | @e1222 |
| 1.2.2.3 · Condicionales anidados | @e1223 |
| 1.2.2.4 · Trampas del castellano | @e1224 |
| 1.2.2.5 · Argumentos formalizados | @e1225 |
| 1.3.1.1 · Tablas y clasificación | @e1311 |
| 1.3.1.2 · Construir con restricciones | @e1312 |
| 1.3.1.3 · Validez con tablas | @e1313 |

**Buscar un caso difícil.** Las tablas y demostraciones tienen encabezados con el inciso original. Los árboles incluyen cada negación y cada aparición de letra. Los rótulos «ida» y «vuelta» identifican las dos pruebas de una equivalencia; la segunda vuelve a empezar en la línea 1.

### indice2 | Localizar el ejercicio · segunda parte | Semántica, metateoría y deducción

| Ejercicio y técnica | Pág. |
|---|---|
| 1.3.1.4 · Elegir una consecuencia | @e1314 |
| 1.3.1.5 · Diseñar fórmulas por sus valores | @e1315 |
| 1.3.1.6 · Valuación dada | @e1316 |
| 1.3.1.7 · Prueba mediante cláusulas | @e1317 |
| 1.3.1.8 · NAND | @e1318 |
| 1.3.2.1 · Demostrar metateoremas | @e1321 |
| 1.3.2.2 · Refutar metateoremas | @e1322 |
| 1.3.2.3 · V/F metateórico | @e1323 |
| 1.4.1 · Deducciones sin supuestos | @e141 |
| 1.4.2 · Cinco deducciones de práctica | @e142 |
| 1.4.3 · Reglas básicas y supuestos | @e143 |
| 1.4.4 · Pruebas intermedias y difíciles | @e144 |
| 1.4.4 r–s · Los últimos problemas | @dn-4ri |
| 1.4.5 · Restricciones de reglas | @e145 |
| 1.4.6 · Sistemas y tonk | @e146 |
| 1.4.7 · Incompletitud relativa | @e147 |
| TAUT · Cinco tablas adicionales | @taut-tablas |
| TAUT · Cinco argumentos con tablas | @taut-validez |
| TAUT · Cinco valuaciones dadas | @taut-valores |

### estrategia-dn | Deducción natural · decidir el próximo paso | Guía de búsqueda antes de abrir supuestos

| Lo que ves | Próximo paso útil |
|---|---|
| Meta A∧B | Dividir en dos metas; obtener A y B; I∧. |
| Meta A→B | Suponer A, buscar B; I→ descarga el bloque. |
| Meta ¬A | Suponer A, buscar una pareja C y ¬C; E¬ da ⊥; I¬. |
| Meta A∨B | Intentar obtener uno de los disyuntos y usar I∨. Si no hay vía directa, mirar casos o contradicción clásica. |
| Premisa A∧B | E∧ permite separar sus partes inmediatas. |
| Premisa A→B | Buscar A. Si A es compleja, construirla completa antes de E→. |
| Premisa A∨B | Para una meta C, construir A→C y B→C y aplicar E∨ a las tres fórmulas. |
| Meta positiva sin camino | En clásica, suponer su negación; llegar a ⊥; I¬ produce doble negación; DN. |
| Premisas con contradicción | E¬ da ⊥; EFSQ da la meta si el sistema permite explosión. |
| ⊣⊢ | Hacer dos pruebas independientes, intercambiando premisa y conclusión. |

**Regla de acceso.** Las líneas de un supuesto sólo sirven mientras su bloque está abierto; las de un bloque exterior abierto sí pueden usarse dentro. I→ e I¬ cierran el bloque más interno. EFSQ no cierra nada por sí sola. No concluir «entonces C» fuera del supuesto que permitió obtenerla.

**Si te trabás.** Escribir qué entradas pide la regla que produciría la meta. Revisar conjunciones sin extraer y condicionales sin activar. Si falta un antecedente condicional como A→B, construirlo con un bloque, aunque no haya una premisa A. No agregar fórmulas al azar ni usar una regla derivada cuando la consigna exige básicas.

**Ejemplo de planificación.** En 1.4.4 q, la premisa principal espera r→¬w. Hay ¬w∧p, de donde se obtiene ¬w. Se puede suponer r, obtener ¬w y cerrar r→¬w. No es necesario demostrar r fuera de ese supuesto.
