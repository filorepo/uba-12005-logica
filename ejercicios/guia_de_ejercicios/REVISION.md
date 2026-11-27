# Revisión de la guía · 07/09/2026

## Segunda edición: autosuficiencia de los 54 comentarios

La revisión de la primera edición mostró una insuficiencia didáctica real: varias fichas nombraban reglas o técnicas sin enseñarlas. El caso 1.4.1 ofrecía un recordatorio útil sólo para quien ya dominaba la deducción natural. Pasar controles de validez e inventario no había detectado ese problema.

Se revisaron y actualizaron **los 54 comentarios**, no sólo el ejemplo señalado. [Matriz por ejercicio](autosuficiencia.json): carencia detectada y herramientas incorporadas. Cada ficha conserva el recordatorio inicial y agrega herramientas locales, una sección **Cómo decidir y avanzar**, condiciones de aplicación y desarrollos concretos. Se repiten herramientas entre fichas para permitir consulta independiente junto con la consigna; no es necesario recuperar reglas indispensables de otra ficha. Los enlaces a PDF y Gamut quedan como cotejo y ampliación.

Cambios por familia:

- Argumentos: premisa, conclusión, apoyo tácito, validez/verdad y construcción de contraejemplos.
- LP: gramática, tablas completas de conectivas, alcance, diccionarios, métodos de búsqueda y obligaciones de prueba metateórica.
- Deducción: esquemas de reglas, cómo elegir el siguiente paso, accesibilidad y descarga de supuestos, restricciones de sistemas. **1.4.1 incluye las diez derivaciones completas**, no sólo g.
- Primer orden: dominio, diccionario cotejado con el enunciado, aridad, variables, sustitución y captura, interpretación de modelos, testigos y parámetros arbitrarios. Se incluyen los cinco argumentos completos de 2.2.2.6 también dentro de 2.4.2, para no depender del salto entre fichas.
- Modelos: certificados concretos y verificaciones de todas las condiciones; explicaciones generales separadas de comprobaciones finitas. Las erratas que afectan una resolución se explican dentro de la ficha correspondiente.

El catálogo es la fuente canónica; no depende de un generador de texto nuevo ni de includes externos. Actualizados el prompt editorial, AGENTS y los índices con una prueba de autosuficiencia de seis preguntas, sin un límite artificial de palabras.

### Controles de esta edición

- **383 controles reproducibles** en [verificacion.json](verificacion.json). Se conservan los controles anteriores y se agregan presencia local de herramientas para las 54 fichas, lectura de las diez tablas de 1.4.1 y comprobación de premisas, conclusión, referencias anteriores y aplicación exacta de cada regla.
- El comprobador incluye casos negativos: rechaza extraer una conjunción de una disyunción, afirmar el consecuente, borrar una negación simple y resolver casos con metas diferentes.
- Verificados los dos modelos publicados para cada uno de los ocho casos contingentes de 2.3.1.3 contra las fórmulas de la fuente. Esto no prueba validez general de LPO.
- Comparación de las anotaciones antes/después: mismos 54 IDs, anclas, fechas de creación y propiedades distintas del cuerpo y fecha de actualización; cambiaron los 54 cuerpos. Sincronización con detección de ediciones del estudiante y comprobación `--check`.
- Viewer real en sesión aislada de Playwright: 54 marcas de comentario; 1.4.1 muestra las once tablas (reglas y diez derivaciones), y su cuerpo respondió al scroll de rueda. Catálogo con **109 expresiones KaTeX y 0 errores**, inspeccionado en oscuro y zen/fullscreen. A **390 px**, documento de 390 px y ninguna tabla con desborde horizontal. El comentario 2.4.2 en esa pantalla tiene cuerpo de 331 px sin desborde, conserva el final y contiene reglas cuantificacionales y diccionarios. Capturas de esta edición: `output/playwright/autosuficiencia-*.png`.
- Ajuste editorial para pantallas estrechas: encabezados de las tablas básicas abreviados a «Regla / Datos / Resultado», con nombres y signos explicados antes; los cinco argumentos extensos se presentan en bloques de diccionario/premisas/conclusión, no en cuatro columnas apretadas. El popup de 1.4.1 también se comprobó en zen sin desborde ni errores matemáticos. Si la guía ya estaba abierta antes de sincronizar, recargarla para obtener el nuevo contenido de las anotaciones.
- PDF original sin cambios, con el SHA-256 indicado más abajo. No se volvió a convertir la fuente ni se modificaron las resoluciones personales, el código del viewer o los audios.

**Límite:** la revisión editorial cubre las 54 fichas, pero el comprobador de reglas automatizado sólo certifica las diez derivaciones sin supuestos de 1.4.1. Las demás deducciones, restricciones de parámetros, traducciones y explicaciones generales requieren juicio editorial; no se presenta el conteo de controles como garantía de comprensión o ausencia absoluta de errores.

## Resultado y alcance

- [Transcripción](../../bibliografia/practica/guia_de_ejercicios.md): las **80 páginas**, consignas, soluciones originales, convenciones y referencias. Se recuperaron acentos, conectivas, ⊨/⊢, índices, pares ordenados, tablas y estructura de las demostraciones.
- [Catálogo didáctico](algoritmos.md): **54 fichas**, una por ejercicio numerado, incluidos los opcionales y TAUT. Cada ficha comienza con una ayuda rápida y desarrolla un procedimiento, ejemplos y controles. Los incisos comparten ficha, con variantes; no se presenta cada inciso como una nueva consigna independiente.
- **54 comentarios** en los encabezados de la guía, persistidos en `.meta/bibliografia/practica/guia_de_ejercicios.md.json`. El catálogo es su fuente editorial y puede copiarse completo.
- [Resoluciones anteriores](resolucion.md) y sus comentarios: sin modificaciones.
- Fuente PDF conservada byte a byte. SHA-256: `8a697352f69092ed1995e34c75366beef2ed3916ea507a7fa8fbeba1b75e934a`.

## Decisiones de transcripción

El PDF es digital; se utilizó extracción nativa en orden de lectura y cotejo con la disposición visual, no OCR de una imagen ni generación de texto por IA. La antigua conversión había perdido símbolos semánticos y mezclado tablas y líneas.

Las tablas anchas se dividen en bloques de hasta siete columnas originales, con un número de fila común: no se eliminan valores ni se cambia el orden. Los árboles proposicionales se representan con listas anidadas. Las derivaciones se presentan con línea, fórmula y regla/referencia; cuando reinicia la numeración se abre otra tabla. Los supuestos se identifican por su rótulo y las reglas de descarga; para ver las barras y la disposición tipográfica exacta, se conserva una imagen del original en las páginas estructurales.

Las imágenes de cotejo están en `bibliografia/practica/.assets/guia_de_ejercicios_revisada/`. Las 80 anclas `pagina-N` y marcadores OCR mantienen la navegación por página. Las referencias bibliográficas originales se conservan.

No se corrigen silenciosamente las erratas del solucionario ni las fórmulas deliberadamente mal formadas de los ejercicios de sintaxis. Consultar [erratas y convenciones](algoritmos.md#erratas-y-convenciones): incluye diferencias de lectura de «a menos que», referencias de prueba equivocadas, rótulos desfasados y salvedades de semántica/modelos.

## Verificación de la primera edición (histórico)

La primera edición pasó **136 controles** estructurales, de enlaces y lógicos. [El informe reproducible actual](verificacion.json) los conserva y agrega los controles de la segunda edición descritos arriba.

- Coincidencia de inventario, 54 fichas y orden; ficha rápida al inicio; 80 páginas; ausencia de caracteres de control espurios.
- Clasificación por todas las valuaciones de las 15 fórmulas de §1.3.1.1; diez pruebas de validez de §1.3.1.3; cinco valores de §1.3.1.6; seis consecuencias de §1.3.1.7.
- Verificación semántica de los argumentos de deducción proposicional §§1.4.1, 1.4.3 y 1.4.4, incluidas ambas direcciones de ⊣⊢. Revisión editorial de las técnicas y ejemplos de prueba: reglas básicas, dependencias de supuestos y frescura de parámetros.
- Ejemplos de equivalencia, NAND, exactamente dos letras verdaderas, conteo de filas, contraejemplos y modelos finitos de §§2.3.1.1–2; modelos publicados de satisfacibilidad y contramodelos; caso de dominio vacío.
- Cotejo visual de tablas, árboles, gráficos de relaciones y demostraciones con el PDF. Las flechas de los gráficos se transcribieron como extensiones explícitas, incluido el bucle de P₃.
- Viewer real con Playwright aislado: 54 marcas de comentario, apertura de un comentario por click, lectura de su contenido, **0 errores KaTeX**, catálogo con 114 expresiones KaTeX, lectura en claro, oscuro y zen. Fuente y catálogo sin desborde horizontal a **390 px** tras dividir las tablas anchas. La fuente muestra **124 tablas** luego de separar bloques y demostraciones.
- Sincronización idempotente y `git diff --check`. No se hicieron llamadas pagas a APIs, no se modificó código del viewer ni se regeneró audio.

Capturas de inspección: `output/playwright/` en la raíz de la materia (comentario, catálogo oscuro, zen y pantalla estrecha).

### Límites de los controles

Los resultados anteriores no son una certificación automática del solucionario original completo. Una tabla de verdad demuestra consecuencia semántica, pero no valida referencias ni restricciones de una derivación. Comprobar un conjunto de modelos finitos no demuestra validez general en LPO; las demostraciones generales y traducciones requieren revisión conceptual. Se mantienen expresas las convenciones y ambigüedades, y no se promete una receta terminante para toda búsqueda de prueba en primer orden.

## Cómo actualizar

1. Leer [prompt editorial](../../prompts/GUIA_ALGORITMOS_PROMPT.md), AGENTS y esta revisión.
2. Si cambia el PDF, identificar su versión/hash y cotejar páginas. `reconstruir_fuente.py` está adaptado a **este PDF**: no usarlo a ciegas para otro documento ni sobre ediciones manuales sin revisar antes el diff.
3. Editar `algoritmos.md` manteniendo `## ID | Título` e identificadores del inventario. Aplicar la prueba editorial de autosuficiencia del prompt a cada ficha afectada y actualizar `autosuficiencia.json`. Actualizar los controles junto con cualquier ejemplo/resultado modificado; las expectativas del script son explícitas, no un corrector de prosa arbitraria. `verificar_autosuficiencia.py` se ejecuta integrado en el validador principal.
4. Ejecutar desde la raíz de la materia:

```sh
python3 ejercicios/guia_de_ejercicios/verificar_algoritmos.py
python3 ejercicios/guia_de_ejercicios/sincronizar_comentarios.py
python3 ejercicios/guia_de_ejercicios/sincronizar_comentarios.py --check
git diff --check
```

5. Revisar el viewer, comentarios y links en escritorio, zen y pantalla estrecha; actualizar este informe e índices si cambia la cobertura.

La sincronización conserva IDs y fechas de creación. Si detecta que un comentario generado fue editado por el estudiante, aborta **antes de escribir**: conciliar esa edición, no reemplazar el hash para forzar una sobrescritura. Las anotaciones ajenas a este catálogo nunca se borran. `--check` no escribe. `resolucion.md` sigue siendo el espacio de resolución personal.

Para reconstruir únicamente la transcripción, se requieren `pdftotext` y PyMuPDF:

```sh
python3 ejercicios/guia_de_ejercicios/reconstruir_fuente.py
```

La conversión regenera el MD de fuente, las imágenes estructurales y `ejercicios.json`, **no** las explicaciones. La calidad editorial no se reemplaza ejecutando este comando.


## Solucionario imprimible del primer parcial · 19/09/2026

Se agregó un [compañero de consulta en papel](consulta_primer_parcial/README.md), limitado a los 29 grupos de las páginas 3–16, incluidos los opcionales: 255 incisos fijos y 20 ejemplos propios para las cuatro actividades de TAUT. Incluye todas las respuestas, diez árboles completos, tablas con todas las filas, procedimientos y formatos de respuesta, contraejemplos y 58 demostraciones (502 líneas verificadas). No se modificaron la fuente, el catálogo, los comentarios sincronizados ni la resolución personal.

La revisión adicional detectó y corrigió en el imprimible referencias de 1.4.1 c; 1.4.3 j; 1.4.4 c, i, r, s; y 1.4.6 b. Se completó la dirección inversa de la asociatividad de 1.4.4 c. Detalle reproducible en `consulta_primer_parcial/correcciones_pruebas.json`, controles en `verificacion.json`, cobertura y auditoría editorial en `cobertura.json`, y maquetación en `maquetacion.json`. Las pruebas semánticas universales y las interpretaciones del castellano se revisaron editorialmente: los controles finitos no sustituyen esa justificación.

### Enunciados completos en el imprimible · 19/09/2026

Se incorporaron los textos íntegros de los fragmentos filosóficos, todas las consignas generales y los enunciados que estaban abreviados; también los datos, restricciones, instrucciones de las cuatro actividades de TAUT y 21 notas de la fuente. Se conservaron las soluciones aprobadas y los enunciados ya completos. La integración reproducible está en `consulta_primer_parcial/enunciados.py`, con auditoría en `enunciados_verificados.json`. Se actualizaron índice y paginación: 51 páginas A4, dos columnas, 181 tarjetas, sin desbordes ni enunciados aislados al final de columna. Se inspeccionaron las páginas renderizadas y ampliaciones de las tablas y pasajes agregados. Las 58 pruebas / 502 líneas y los 32 controles semánticos siguen pasando.

## Segundo parcial práctico: métodos y revisión integral · 6/11/2026

Se revisó el cuadernillo derivado de las consignas de LPO (fuente pp. 17–26; soluciones pp. 60–78). Se corrigieron la asignación fuera del dominio en la explicación inicial y la interpretación ausente de a en la variante M07. El índice distingue ahora destinos únicos aun si los títulos coinciden.

La edición incluye dieciséis métodos con procedimiento, razones, ejemplos y desafíos; trece análisis sintácticos y once sustituciones oficiales; y un simulacro integrador con autocorrección. Los bancos conservan 50 formalizaciones, 25 demostraciones y 33 evaluaciones oficiales, más variantes. Cada ejercicio o grupo remite al método y a la página final. Se unificó la composición de fórmulas, reglas, modelos y árboles con KaTeX, y se corrigió el tratamiento de espacios, subíndices y notación de sustitución en Markdown.

Los controles verifican 44 tablas / 439 líneas de prueba, 129 casos semánticos y cuatro rechazos de pruebas inválidas; la publicación verifica fórmulas, enlaces, referencias impresas y límites de página. Informes en `segundo_parcial_2026/{verificacion,maquetacion,qa_publicacion,revision_didactica}.json`. El PDF tiene 138 páginas A4. La cobertura no implica que todos los opcionales entren al examen ni garantiza una calificación. No se modificaron las fuentes bibliográficas ni los comentarios o avances personales.

## Segundo parcial práctico: consulta breve y 80 variantes · 8/11/2026

Se regeneró el [imprimible](segundo_parcial_2026/README.md) en dos partes: consulta inicial de cinco páginas y catálogo con todos los ejercicios de enunciado fijo de los 25 grupos de predicados (fuente pp. 17–26), sin TAUT. Se completaron los ejercicios antes tratados sólo mediante resúmenes: modelos numéricos, clasificación de doce fórmulas, tres conjuntos, extensiones, objetos sin nombre, nueve pruebas de consecuencia, dominios vacíos e infinitos, preguntas de lenguaje y cinco definiciones recursivas. Los cinco argumentos naturales se formalizan y demuestran juntos. Las 80 variantes se distribuyen en 25 formalizaciones, 25 deducciones, 25 problemas semánticos y 5 de sintaxis.

La edición tiene 132 páginas A4, índice con destinos únicos, identificación por ejercicio y referencias a la página original. Las 51 tablas publicadas contienen 487 líneas verificadas; se verifican además 99 casos semánticos concretos y la cobertura V01–V80. La validación histórica y sus cuatro pruebas negativas siguen pasando. La auditoría de publicación comprueba las fórmulas de las tablas en el PDF, el índice y los límites de página; se revisaron las imágenes de todas las páginas y ampliaciones de fórmulas, tablas, modelos y árboles. Los registros vigentes están en `verificacion_edicion.json`, `maquetacion.json`, `qa_publicacion.json` y `revision_didactica.json` dentro de `segundo_parcial_2026/`. No se modificaron la guía original, la resolución personal ni las anotaciones.

## Reorganización del cuadernillo de LPO — 9/11/2026

Se conservó sin cambios la consulta inicial y se reorganizó la segunda parte en los 25 grupos numerados de las páginas 17–26 del PDF original. Cada grupo reúne primero sus incisos y luego los adicionales `extra-1)`, `extra-2)`, etc. Se conservaron las 80 variantes y se añadieron 49, con especial ampliación de los ejercicios indicados por el usuario; todos los grupos tienen al menos dos extras. Los cinco argumentos de Forma lógica 6 y los cuatro adicionales tienen sus pruebas correspondientes en Deducción natural 2, con diccionario y fórmulas cotejados automáticamente.

Publicación: [guía aumentada](segundo_parcial_2026/README.md) · [PDF de 134 páginas](../../output/pdf/segundo_parcial_practicos_logica_2026.pdf). El índice reúne los grupos con sus páginas del cuadernillo. Se verificaron las 55 tablas de deducción publicadas (534 líneas), 109 casos semánticos, el orden, la numeración de extras, los enlaces internos y la presencia de las fórmulas en el PDF. Revisión visual de las 134 páginas mediante planchas y de páginas representativas en detalle, sin desbordes ni separación forzada de un ejercicio por página. La consulta inicial conserva el mismo texto en sus cinco páginas. Se actualizaron los índices de la plataforma sin tocar fuentes bibliográficas, resoluciones personales ni anotaciones.

## Ampliación con ejercicios típicos de parcial — 9/11/2026

Se añadió al final del [cuadernillo](segundo_parcial_2026/README.md) el bloque [Ejercicios típicos de parcial](segundo_parcial_2026/tipicos_indice.md). Conserva el cheatsheet inicial y todos los ejercicios previos; traslada completos los ejercicios 3 y 4 de modelos, con sus extras anteriores, al nuevo bloque. Las consignas se cotejaron con el PDF original, páginas 24–25, y sus soluciones 72–73. Se añadieron 150 ejercicios: 25 de formalización, 25 modelos de tres evaluaciones, 25 de clasificación, 25 de satisfacibilidad de conjuntos y 50 de construcción de un único modelo con valores V/F. El índice local tiene 181 casos y 188 referencias con páginas calculadas durante la exportación.

El modelo de EJ1P.png se transcribió y verificó visualmente: sus resultados son F/V/V. La E∃ de la docente se contrastó con Gamut §4.3.6, páginas impresas 152–153: instancia universal en 3, supuesto en 4, cierre I→ en 7 y E∃ en 8. Se explica por qué a puede aparecer en la línea derivada 3, por qué no se concluye Ba y por qué no se generaliza desde el supuesto Aa. Los dos ejemplos tienen tablas completas con supuestos abiertos.

[PDF final de 287 páginas](../../output/pdf/segundo_parcial_practicos_logica_2026.pdf), bloque nuevo desde la página 122. Verificados 281 casos semánticos nuevos contra los datos publicados, 57 tablas de deducción en el documento (549 líneas), preservación de los 25 grupos y 80 variantes originales, numeración adicional, enlaces del índice y páginas impresas. La revisión visual incluye planchas de todas las páginas nuevas y páginas representativas a mayor resolución. Las clasificaciones generales llevan argumento conceptual; la búsqueda finita no se presenta como prueba de validez universal. Fuentes y controles en `fuentes_tipicos.json`, `verificacion_tipicos.json`, `qa_publicacion.json` y `revision_didactica.json`. No se modificaron fuentes bibliográficas, resoluciones personales ni datos de estudio.
