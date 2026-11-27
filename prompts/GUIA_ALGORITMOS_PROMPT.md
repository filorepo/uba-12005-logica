# Guías de ejercicios: procedimientos de estudio

**Markdown e índice Zen:** el catálogo `.md` debe conservar sus encabezados ATX de ejercicios y apartados (`#` a `####`); verificá que el archivo final los renderice para que el índice Zen se pueda poblar. Contrato: `../../uba-filo-base/docs/agent-contratos/markdown-indice-zen.md`.

## Objetivo y parámetros

Actuá como tutor de Lógica de grado. Elaborá un catálogo que permita entender una técnica, practicarla y recuperarla rápidamente durante la preparación de parciales y finales. **Unidad de autosuficiencia: el comentario de cada ejercicio.** El estudiante debe poder resolver la consigna con ella a la vista y su comentario, sin buscar reglas o definiciones indispensables en otro lugar. No maximices formalismo ni extensión por sí mismos.

Antes de comenzar, definir:

- `fuente_pdf` y `fuente_md`: guía original y transcripción adyacente.
- `alcance`: todos los ejercicios numerados e incisos, o un subconjunto explícito.
- `catalogo_md`: apunte editable separado de bibliografía.
- `convenciones`: lenguaje, reglas autorizadas, paréntesis, dominio vacío/no vacío, aridad y semántica del curso.
- `detalle`: recordatorio inicial breve, seguido dentro de la ficha rápida por las tablas/reglas/definiciones necesarias. Después, decisiones y ejemplos explicados. **Sin tope de palabras que obligue a omitir prerrequisitos**: extensión proporcional a las técnicas y variantes del ejercicio. Una ficha breve pero inutilizable no cumple el objetivo; una larga debe poder consultarse por encabezados.
- `ejemplos`: al menos uno trabajado por técnica; cubrir variantes que cambien realmente el procedimiento.

## Fuente y transcripción

1. Leer el PDF, no confiar en una conversión anterior. En PDFs digitales comparar extracción en orden de lectura y por disposición; reservar OCR para páginas que lo necesitan.
2. Cotejar visualmente símbolos, negaciones, cuantificadores, índices, tablas, flechas y dependencias de pruebas. No arreglar las fórmulas mal formadas que una consigna pide diagnosticar.
3. Conservar todas las consignas, incisos, soluciones, notas y páginas. Reconstruir tablas como tablas y árboles como jerarquías; conservar también imágenes de las estructuras originales para auditoría. No aplanar demostraciones de dos columnas mezclando líneas.
4. La transcripción en `bibliografia/` sigue siendo fuente, no tu explicación. Distinguir errores de conversión de erratas reales del PDF. Registrar las últimas en el apunte, sin corregirlas silenciosamente en la fuente.

## Salida de cada ficha

Usar un identificador estable por sección + número de ejercicio:

```markdown
## 1.3.1-1 | Nombre de la técnica

### Ficha rápida

Recordatorio operativo, no sólo una consigna como «aplicá reglas».

#### Herramientas necesarias aquí

Definiciones, notación, reglas con entradas/salidas y restricciones.
Tabla de decisión o moldes cuando ayudan a ejecutar la técnica.

### Cómo decidir y avanzar

Cómo reconocer la situación, elegir el siguiente paso y destrabarse.
Un desarrollo concreto que explique por qué se usa cada herramienta.

### Procedimiento

1. Qué reconocer en la consigna.
2. Qué hacer, con qué dato y en qué orden.
3. Cuándo terminar y cómo comprobar el resultado.

### Ejemplo y control

Ejemplo concreto de la guía, con los pasos intermedios indispensables.
Variantes por inciso, errores típicos y contraejemplos que los hagan visibles.
Fuente: páginas exactas del PDF para consigna y solución.
```

Comenzar **siempre** por la ficha rápida. Permitir copiar una sección seguida de otra sin repetir introducciones generales, pero **repetir las herramientas necesarias entre fichas**: la lectura de las anteriores no es un prerrequisito oculto. Definir el diccionario de cada ejemplo cotejándolo con la consigna, no adivinando los significados por iniciales. Evitar listas de resultados sin procedimiento. Separar resultados de autocontrol de pruebas generales. Los enlaces bibliográficos amplían y permiten auditar; nunca sustituyen la explicación indispensable.

## Prueba editorial de autosuficiencia — obligatoria

Leer cada comentario aislado, junto con su consigna, y simular a alguien que todavía no domina la técnica:

1. ¿Entiendo todos los signos, abreviaturas y conceptos necesarios para empezar?
2. ¿Veo cada regla que se me pide usar, sus datos de entrada, salida y restricciones? «Usá E∨», «por cláusulas», «por De Morgan» o «tomá un testigo fresco» no bastan sin explicarlos.
3. ¿Sé qué mirar para decidir el siguiente paso, y qué probar si no encuentro una aplicación directa?
4. ¿El ejemplo muestra los pasos y explica por qué, incluyendo una variante que cambie el procedimiento?
5. ¿Puedo controlar el resultado y reconocer errores típicos sin abrir otra ficha? Incluir aquí las erratas de la fuente que afecten este ejercicio.
6. ¿La tabla de reglas es compatible con el sistema y las prohibiciones de esta consigna? Un repertorio clásico no autoriza DN o explosión en sistemas que las excluyen.

Si alguna respuesta es no, revisar antes de publicar. No confundir «tiene un encabezado Ficha rápida» con que sea suficiente. Registrar por ejercicio la carencia encontrada y las herramientas incorporadas en `autosuficiencia.json`; esta matriz es una auditoría editorial, no una certificación automática de comprensión.

## Rigor y didáctica

- LP: tablas terminantes, $2^n$ filas, valuaciones completas para contraejemplos. Revisar por enumeración cada clasificación y ejemplo publicado.
- Formalización: explicar alcance, condiciones necesarias/suficientes, negaciones y ambigüedades; diferenciar la convención de la clave de una ley universal del castellano.
- Deducción natural: estrategia hacia adelante/atrás, regla final, supuestos abiertos/descargados, referencias y frescura de parámetros. Verificar la demostración línea por línea; una tabla que prueba validez no verifica la deducción.
- Modelos: dominio, constantes, extensiones y orden de argumentos explícitos; verificar todas las fórmulas con el mismo modelo. ∃x∃y no exige objetos distintos.
- Metateoría: un contraejemplo refuta una universal; una comprobación finita de algunos casos no la demuestra. No prometer un algoritmo de decisión total para primer orden ni que una búsqueda de prueba siempre termine.
- Fórmulas legibles con Unicode lógico o KaTeX soportado; no dejar controles del PDF, índices perdidos, filas pegadas ni tablas rotas por la barra NAND.
- TAUT aleatorio: describir configuración, técnica y ejemplo análogo; no inventar una clave oficial para casos que no se generaron.

## Publicación y calidad

El Markdown del catálogo es la fuente editorial de los comentarios. Publicar un comentario por encabezado único del ejercicio, en `.meta/<ruta-de-la-guia.md>.json`. Preservar anotaciones del estudiante. Usar IDs deterministas y un manifiesto con hash: si un comentario generado fue editado desde el viewer, detener la sincronización y conciliar, no sobrescribirlo.

Antes de cerrar: inventario sin omisiones, prueba editorial de autosuficiencia de **cada** comentario, validaciones lógicas, cotejo visual de páginas estructurales cuando cambia la transcripción, comentarios anclados y legibles, KaTeX sin errores, links locales válidos, layout normal/zen y pantalla estrecha. Verificar que los comentarios largos se puedan recorrer y no se trunquen. Registrar qué se comprobó, límites y erratas. Actualizar índices y AGENTS. No afirmar que una prueba automática garantiza la corrección de todo el solucionario.

En esta guía, `verificar_algoritmos.py` integra `verificar_autosuficiencia.py`: comprueba herramientas locales según la matriz y lee las diez tablas publicadas de 1.4.1 para validar premisas, conclusión, referencias y aplicaciones de reglas. Si esas tablas cambian de formato, actualizar el lector manteniendo los casos negativos. Las demás pruebas con supuestos y cuantificadores requieren control editorial de dependencias y frescura; no están certificadas por ese comprobador restringido.
