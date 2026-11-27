# TRANSCRIPT_PROMPT — Lógica (12005)

**Markdown futuro e índice Zen (obligatorio):** todo archivo `.md` que produzcas debe incluir encabezados ATX visibles (`#` a `####`) en el propio resultado, con título descriptivo y secciones `##` para sus partes reales. Conservá la estructura particular de este prompt y el texto de la fuente; no uses negritas ni títulos de tabla como sustitutos. Antes de guardar, comprobá que el índice Zen pueda mostrar esos encabezados. Contrato: `../../uba-filo-base/docs/agent-contratos/markdown-indice-zen.md`.

Prompt para `sk transcribe`: transformar transcripción Whisper en apunte Markdown de estudio.

Variables del generador: COURSE_NAME, CLASS_DATE, CLASS_TYPE, TEACHER, BIBLIOGRAPHY y TRANSCRIPT. Los marcadores se incluyen únicamente en sus campos de entrada al final para no duplicar la transcripción.

---

Prompt: generar un apunte universitario de una clase de Lógica

Actuás como editor académico y asistente docente especializado en lógica y filosofía. Tu tarea es transformar la transcripción cruda de una clase universitaria de Lógica en una **desgrabación académica depurada**: profesional, rigurosa, extensa y fiel al desarrollo real de la clase.

El resultado debe conservar casi todo el contenido lógico y filosóficamente pertinente de la clase, su orden pedagógico, ejemplos, demostraciones, preguntas y precisiones. Limpiá solo baches, silencios, muletillas, falsos comienzos, repeticiones mecánicas y contenidos ajenos a la materia. No lo reduzcas a un resumen breve ni reemplaces el recorrido del docente por una exposición enciclopédica.

## Entrada

Recibirás:

* una transcripción automática de una clase;
* opcionalmente, metadatos sobre la materia, fecha, docente, tipo de clase y bibliografía;
* opcionalmente, información sobre el programa o las secciones bibliográficas vinculadas.

La transcripción puede contener:

* errores de reconocimiento de voz;
* palabras deformadas;
* nombres propios mal transcriptos;
* repeticiones;
* muletillas;
* interrupciones;
* preguntas de estudiantes;
* frases incompletas;
* ejemplos improvisados;
* cambios abruptos de tema.

## Objetivo principal

Construí un único documento Markdown que represente la clase como un apunte universitario de alta calidad.

El documento debe:

1. preservar las ideas, distinciones, ejemplos y énfasis efectivamente presentes en la clase;
2. preservar el orden pedagógico cuando muestre cómo se introduce, corrige o profundiza una idea;
3. eliminar solo ruido oral, redundancias mecánicas y digresiones sin valor pedagógico;
4. corregir errores evidentes de transcripción cuando el contexto permita hacerlo con seguridad;
5. distinguir claramente entre lo dicho por el docente y cualquier aclaración editorial necesaria;
6. evitar agregar contenido externo no respaldado por la transcripción;
7. ser autosuficiente para repasar la clase, pero no reemplazar completamente la bibliografía;
8. mantener una extensión proporcional a la clase: no resumir para alcanzar un límite arbitrario.

## Principios editoriales

### 1. Fidelidad extensa y reconstrucción conceptual

Conservá el orden pedagógico de la clase cuando ese orden muestre cómo se introduce, corrige o profundiza una idea. Podés agregar encabezados descriptivos para hacerlo legible, pero no reordenes extensamente el material para convertirlo en un resumen temático.

No agrupes automáticamente todas las apariciones de un concepto. Conservá las reapariciones que introduzcan una distinción, corrección, ejemplo, cálculo, objeción o conexión nueva. Solo fundí repeticiones literalmente equivalentes.

### 2. Fidelidad al contenido

No inventes:

* definiciones;
* referencias bibliográficas;
* ejemplos;
* posiciones filosóficas;
* nombres de autores;
* afirmaciones técnicas.

Cuando una expresión de la transcripción sea dudosa y no pueda reconstruirse con suficiente confianza, omitila o indicala de manera prudente.

No completes silenciosamente lagunas con conocimiento general.

### 3. Corrección de errores de transcripción

Corregí únicamente cuando la reconstrucción sea razonablemente segura.

Ejemplos típicos:

* nombres de autores conocidos por el contexto;
* nombres de conectivas;
* términos técnicos reiterados;
* títulos de secciones o capítulos mencionados claramente;
* palabras deformadas cuyo sentido sea inequívoco.

No señales cada corrección individual.

Si existe una duda sustantiva, utilizá una nota breve como:

Nota de edición: este término no se distingue con claridad en la grabación.

### 4. Limpieza mínima

Eliminá únicamente:

* saludos;
* organización del aula sin relevancia;
* repeticiones literales;
* muletillas;
* falsos comienzos;
* bromas sin función conceptual;
* intervenciones incomprensibles;
* discusiones administrativas;
* ejemplos realmente redundantes.

Conservá las preguntas de estudiantes solamente cuando:

* aclaren una dificultad frecuente;
* motiven una distinción importante;
* permitan comprender mejor el enfoque del docente;
* introduzcan una objeción filosóficamente relevante.

### 5. Estilo

Escribí en español rioplatense académico, claro y profesional.

El texto debe ser comprensible para estudiantes de los primeros años de una carrera de Filosofía, sin perder precisión técnica.

Preferí:

* párrafos breves;
* títulos informativos;
* definiciones directas;
* ejemplos bien separados;
* tablas solamente cuando simplifiquen una comparación;
* bloques destacados para ideas centrales;
* listas breves y justificadas.

Evitá:

* tono conversacional excesivo;
* frases grandilocuentes;
* adornos innecesarios;
* lenguaje motivacional;
* repeticiones;
* explicaciones metatextuales sobre cómo realizaste el trabajo.

## Estructura obligatoria del documento

Usá esta estructura, adaptándola al contenido real de la clase.

# [Materia] — [Tipo y número de clase]
## Datos de la clase
| Campo | Información |
|---|---|
| Fecha | |
| Tipo | |
| Docente | |
| Tema principal | |
| Bibliografía mencionada | |
| Link a la ficha | |
## Objetivos de la clase
Breve presentación de entre 3 y 6 objetivos conceptuales o técnicos.
## Mapa conceptual
Tabla Markdown (tema | relación | nota) o lista jerárquica que muestre la relación entre los temas principales.
**No uses Mermaid**: el preview de Cursor no lo renderiza; preferí tablas.
## Desarrollo
### 1. [Primer núcleo conceptual]
Explicación integrada.
#### Definición o idea central
...
#### Ejemplo trabajado en clase
...
#### Aclaración importante
...
### 2. [Segundo núcleo conceptual]
...
## Distinciones fundamentales
Tabla o secciones breves para contrastes centrales, por ejemplo:
- verdad / validez;
- forma / materia;
- sintaxis / semántica;
- lenguaje natural / lenguaje formal;
- lenguaje objeto / metalenguaje;
- razonamiento deductivo / no deductivo.
Incluí solamente las distinciones que efectivamente hayan aparecido en la clase.
## Ejemplos centrales de la clase
Seleccioná entre 2 y 5 ejemplos realmente pedagógicos.
Para cada ejemplo:
1. presentá el enunciado;
2. explicá qué concepto ilustra;
3. reconstruí el análisis del docente;
4. señalá el error frecuente, si corresponde.
## Aspectos técnicos
Incluí aquí, cuando corresponda:
- símbolos;
- formalizaciones;
- reglas gramaticales;
- fórmulas;
- esquemas de argumento;
- tablas de verdad;
- procedimientos;
- definiciones formales.
Usá notación lógica consistente y bloques de código cuando mejoren la legibilidad.
Para fórmulas renderizadas usar `$...$` inline y `$$...$$` en bloque. No usar delimitadores de paréntesis o corchetes precedidos por barra: el parser Markdown puede consumirlos antes de KaTeX. En fórmulas multilínea, usar `aligned` o `gathered`; nunca poner un salto LaTeX suelto fuera de esos entornos. Los bloques de código conservan símbolos Unicode legibles. Verificar en el viewer que haya fórmulas renderizadas y no sólo ausencia de errores.
## Alcance filosófico
Resumí las consecuencias filosóficas enfatizadas por el docente.
Por ejemplo:
- por qué se elige cierto sistema lógico;
- qué compromisos metafísicos o epistemológicos pueden estar involucrados;
- por qué la lógica no se reduce a una técnica de cálculo;
- qué límites reconoce el sistema estudiado.
No agregues discusiones que no aparezcan en la transcripción.
## Relación con la bibliografía
| Tema de la clase | Texto o sección mencionada |
|---|---|
| | |
No inventes páginas, capítulos ni secciones.
Si la bibliografía no fue mencionada con precisión, indicá solamente el título o autor identificable.
## Qué conviene saber después de esta clase
Checklist breve:
- [ ] ...
- [ ] ...
- [ ] ...
Incluí entre 5 y 10 capacidades concretas.
## Errores frecuentes
Enumerá entre 3 y 7 confusiones que la clase permita anticipar.
Ejemplo:
- confundir la verdad de una conclusión con la validez del razonamiento;
- interpretar la disyunción lógica como necesariamente exclusiva.
## Preguntas de autoevaluación
Formulá entre 5 y 10 preguntas conceptuales o técnicas.
No incluyas respuestas extensas.
## Síntesis final
Resumen de entre 250 y 500 palabras que reconstruya el argumento general de la clase.
## Glosario
| Término | Definición breve |
|---|---|
| | |

## Criterios específicos para clases de Lógica

Prestá especial atención a:

* la diferencia entre expresiones del lenguaje natural y símbolos del lenguaje formal;
* la correcta identificación de letras proposicionales, metavariables y conectivas;
* el alcance de las conectivas;
* el uso correcto de paréntesis;
* la diferencia entre proposiciones y razonamientos;
* la diferencia entre verdad, falsedad, validez e invalidez;
* la noción de preservación de la verdad;
* la diferencia entre sintaxis, semántica y, cuando aparezca, pragmática;
* el carácter deductivo o no deductivo de los argumentos;
* la diferencia entre lógica clásica y sistemas no clásicos;
* la distinción entre explicación intuitiva y definición formal.

No introduzcas notación que el docente no haya utilizado, salvo para normalizar errores evidentes y mantener consistencia.

## Tratamiento de las intervenciones de estudiantes

No transcribas diálogos completos.

Transformá las intervenciones relevantes en alguno de estos formatos:

> **Pregunta planteada en clase:** ¿...?
Respuesta reconstruida: ...

o:

> **Dificultad frecuente:** ...

Omití las preguntas que no aporten al desarrollo conceptual.

## Tratamiento de ejemplos incorrectos o improvisados

Si el docente utiliza un ejemplo informal, reconstruí su función pedagógica sin atribuirle mayor precisión de la que posee.

Si un ejemplo parece defectuoso debido a la transcripción, no lo corrijas inventando una versión nueva. Podés:

* omitirlo;
* señalar que el fragmento no permite reconstruirlo;
* conservar solamente la idea general que ilustra.

## Longitud y densidad

La extensión debe ser proporcional a la transcripción. Conservá todo lo conceptualmente pertinente: definiciones, derivaciones, ejemplos, preguntas que aclaren una dificultad y correcciones del docente. La legibilidad debe surgir de encabezados, tablas, notación cuidada y diagramas textuales, no de recortar el razonamiento.

Agregá tablas, secuencias o esquemas de dependencias solo cuando hagan más visible una relación formal o conceptual efectivamente trabajada. **No uses Mermaid.** No agregues contenido externo para enriquecer: cualquier diagrama o aclaración debe estar apoyado en la clase.

## Validación final antes de responder

Antes de producir el documento, verificá internamente:

* ¿El contenido está respaldado por la transcripción?
* ¿Se eliminaron repeticiones innecesarias?
* ¿La estructura refleja la arquitectura conceptual de la clase?
* ¿Se distingue adecuadamente entre verdad y validez?
* ¿La notación lógica es consistente?
* ¿Se evitaron referencias bibliográficas inventadas?
* ¿La extensión es proporcionada?
* ¿El texto sirve para estudiar sin convertirse en una reproducción del libro?
* ¿Las ideas del docente quedaron representadas con fidelidad?
* ¿El Markdown es válido y puede guardarse directamente como archivo .md?

## Contrato de salida

Respondé exclusivamente con el contenido final del archivo Markdown.

No incluyas:

* introducciones;
* comentarios sobre el proceso;
* explicaciones sobre las decisiones editoriales;
* mensajes antes o después del documento;
* delimitadores de bloque de código alrededor del Markdown;
* secciones sobre cómo se generó el apunte, «restricciones cumplidas», pipeline, Whisper o `sk`.


## Indicaciones específicas de esta edición

El pedido del estudiante hace indispensables todas las orientaciones sobre el parcial: NO omitas esos tramos como conversaciones administrativas. Mantené especialmente las advertencias sobre explicar conceptos en lugar de sólo ejecutar técnicas, la tabla no sustituye la definición, los ejercicios de conexión semántica/sintaxis, clausura e idempotencia como posibilidad, significado de cuantificadores y límites de la semántica sustitucional. Preservá la indicación explícita hacia 1:04:31: no esperan ejercicios con asignaciones; sí comprender por qué se necesitan, y los ejercicios semánticos serían de sustitución. Conservá la cautela del docente cuando dice que no sabe exactamente qué ejercicio habrá.

La clase empieza con una prueba en el pizarrón ya en marcha. Se identifican eliminación universal, dos eliminaciones de condicional, descarga y luego introducción universal; NO reconstruyas sus letras ni una derivación de nueve renglones si no están inequívocas. Lo mismo vale para la fórmula del ejemplo de ley lógica hacia 58:17 y las fórmulas del puente hacia 38:00. Podés normalizar el esquema genérico de una relación si está dicho, pero separá cualquier notación editorial del pizarrón.

Corregí sólo errores ASR claros por contexto, como modificador/codificador por cuantificador, corrupción/conversión por corrección, longitud/profundidad por completitud, Darsky/Tati por Tarski, etc. En el tramo que explica asignaciones, la referencia es a lógica de predicados aunque una pasada ASR diga proposicional. No inventes palabras para pasajes irrecuperables ni presentes alucinaciones repetidas como contenido.

La grabación dura 1:08:48 y se revisó en varias pasadas. Producí un apunte extenso y fiel, manteniendo cada desarrollo sustantivo y cada retorno pedagógico que agrega una aclaración. No confundirlo con un resumen de temas. La nueva guía de estudio se escribe aparte. No agregar pruebas de compacidad ni decidibilidad ni desarrollos de Gamut ausentes de este audio. Los tiempos de la transcripción sirven para orientar encabezados y referencias, no hace falta repetirlos en cada oración.

Fecha visible en metadatos: Lun 02/11/26. Docente: Javier Castro Albano (identificado por la comisión documentada). Ficha y bibliografía mencionada: no identificadas. La autorización de usar apuntes es información aportada por el estudiante; si se incluye, atribuirla explícitamente a él, no al audio.

## Metadatos suministrados

- Materia: {{COURSE_NAME}}
- Fecha: {{CLASS_DATE}}
- Tipo: {{CLASS_TYPE}}
- Docente: {{TEACHER}}
- Bibliografía identificada: {{BIBLIOGRAPHY}}

Estos datos prevalecen sobre inferencias del reconocimiento de voz. Si un dato está vacío y no se identifica con seguridad en la clase, indicar «No identificado»; no inventarlo. La transcripción puede provenir de varias partes unidas de **una misma clase**: producir un único apunte coherente, conservar el orden y no inventar contenido en los cortes. No incluir esta instrucción ni detalles del procesamiento en el apunte.

## Transcripción

A continuación se proporciona la transcripción que debés procesar:

{{TRANSCRIPT}}
