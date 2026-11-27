# AGENTS.md — Lógica (12005)

Instrucciones mínimas para agentes que operan en este repositorio.

**Todo Markdown futuro:** al generar o regenerar cualquier archivo `.md`, aplicar el [contrato de encabezados para el índice Zen](../uba-filo-base/docs/agent-contratos/markdown-indice-zen.md). El resultado debe contener encabezados ATX reales (`#` a `####`) que describan sus partes; en documentos extensos, usar secciones `##` y subsecciones cuando correspondan. No hace falta adaptar los Markdown existentes salvo pedido expreso.

**Viewer compartido y autores:** para actualizar funciones, estilos, audio, prompts o fichas globales, leer [AGENTS troncal](../uba-filo-base/AGENTS.md#mantenimiento-de-las-funciones-del-viewer) y [mantenimiento vigente](../uba-filo-base/docs/agent-contratos/mantenimiento-viewer.md). Las fichas se agregan/actualizan en `uba-filo-base/carrera/autores/` siguiendo [el procedimiento](../uba-filo-base/carrera/autores/README.md#agregar-o-actualizar-una-ficha), con revisión, respaldo y fuentes; no duplicarlas en libros ni en esta materia. Conservar el comportamiento vigente de audio, búsqueda y UX; los planes de incrementos son antecedentes históricos.

**Enriquecer un artículo o libro MD:** seguir [`../uba-filo-base/docs/agent-contratos/enriquecer-fuente.md`](../uba-filo-base/docs/agent-contratos/enriquecer-fuente.md). «Enriquecer» incluye OCR cotejado, resaltados pertinentes, comentarios Markdown estructurados y desarrollados (resumen en el título, tablas/esquemas e imágenes verificadas cuando ayuden) y conceptos breves anclados a uno–cinco párrafos; guardar en `.meta/` y verificar en el viewer.

- **Formato visible de fechas:** toda columna Markdown de fecha —encabezada `Fecha`, `Fecha ...`, `Inicio` o equivalente— usa exclusivamente `DDD DD/MM/AA` en español (por ejemplo, `Jue 08/10/26`), sin horarios anexos; los rangos llevan el día de la semana en ambos extremos. Excepciones técnicas: `cursada/README.md` y `examenes/fechas.md` conservan ISO `YYYY-MM-DD` porque el viewer los parsea.

## Qué es este repo

Repositorio personal de cursada de **Lógica** (FI UBA, código 12005). No es el campus ni el sitio oficial de la cátedra: es el espacio de trabajo del estudiante.

## Antes de editar

1. Leer `README.md` (datos, comisiones, evaluación). Cronograma → [`CRONOGRAMA.md`](CRONOGRAMA.md). TPs → [`tps/README.md`](tps/README.md). Calificaciones → [`CALIFICACIONES.md`](CALIFICACIONES.md). Bibliografía del programa → [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md).
2. Si el usuario pregunta **qué hay que hacer**, **qué está pendiente** o el estado de tareas de la materia: leer y actualizar [`TODO.md`](TODO.md).
3. Usar `administracion/programa/programa_2026.pdf` como fuente de verdad del programa y la bibliografía oficial (2ºc 2026). El archivo `programa_2025.pdf` es solo referencia histórica.
4. No inventar fechas de parciales, requisitos de promoción ni comisiones: si no está en el repo o el usuario no lo dijo, marcar `TBD` en [`examenes/fechas.md`](examenes/fechas.md) (y el volcado humano en `CRONOGRAMA.md`).
5. Preferir PDFs/MD en `bibliografia/{teorico,practica}/` (incl. `externos/`) frente a copias en My Drive. Links **(externo)**: `bibliografia/{teorico,practica}/externos/<autor>/`. No usar paths absolutos `/Users/…`.

## Dónde va cada cosa

| Tipo de archivo | Carpeta |
| --- | --- |
| Pendientes / TODO de la materia | [`TODO.md`](TODO.md) — `[ ]` por hacer · `[/]` en progreso · `[x]` completo (badge viewer = en progreso) |
| Datos / evaluación / comisiones | [`README.md`](README.md) |
| Horario, fechas, clases (teórico/práctico) | [`CRONOGRAMA.md`](CRONOGRAMA.md) |
| Listado bibliográfico del programa | [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md) |
| Programa oficial | `administracion/programa/` |
| Cronograma (PDF) | `administracion/cronograma.pdf` |
| Inscripción / trámites | `administracion/inscripcion/` |
| Apuntes / desgrabado / lecture de una clase | `cursada/<tipo>/<YYYY-MM-DD>/<tipo>_<tema>.{md,txt,mp4,vtt}` + `notas.md` corto |
| Índice de clases | [`cursada/README.md`](cursada/README.md) · atajo **CURSADA** |
| Prompt de enriquecimiento (`sk transcribe`) | `prompts/TRANSCRIPT_PROMPT.md` |
| Prompt de resumen (`sk summary`) | `prompts/SUMMARY_PROMPT.md` |
| Prompt de QA de subtítulos | `uba-filo-base/prompts/LECTURE_SUBTITLES_QA_PROMPT.md` (compartido por todas las materias) |
| Preguntas de estudio / niveles / rúbrica | [`prompts/study_questions.json`](prompts/study_questions.json) · contrato `uba-filo-base/docs/agent-contratos/study-progress.md` |
| Prompts de generación del viewer (6 ítems) | [`prompts/viewer_generate.json`](prompts/viewer_generate.json) |
| PDFs / guías / bibliografía de la cursada | `bibliografia/` |
| Exámenes de ejemplo | `examenes/<instancia>/<stem>.{pdf,md}` (p. ej. `primer_parcial/`) · contrato `uba-filo-base/docs/agent-contratos/examenes-ejemplo.md` |
| Fechas de evaluación (parseable) | [`examenes/fechas.md`](examenes/fechas.md) |
| Resúmenes (raíz estándar) | `resumenes/` |
| Resúmenes por libro/ficha | `resumenes/<nombre_archivo_libro_snake>/` |
| TPs | [`tps/`](tps/) · índice [`tps/README.md`](tps/README.md) |
| Entrega de TP | `tps/<nn>_<slug>/entrega.md` o `consigna_NN.md` (copia de la plantilla) |
| EJERCICIOS | [`ejercicios/<stem_guia>/resolucion.md`](ejercicios/README.md) · índice [`ejercicios/README.md`](ejercicios/README.md) |
| Calificaciones | [`CALIFICACIONES.md`](CALIFICACIONES.md) |
| Anotaciones del viewer (highlight / comentario) | `.meta/<ruta-del-md>.json` (espejo desde la raíz; no modifica el archivo) |

## Resúmenes de bibliografía

- Carpeta raíz **siempre** `resumenes/` (todas las materias).
- Estructura: `resumenes/<nombre_archivo_libro>/archivo.md`  
  Ej.: `resumenes/gamut_introduccion_a_la_logica/gamut_cap01.md`
- Perfil: **`logica`**. Contrato: `uba-filo-base/docs/agent-contratos/resumenes-bib.md` · plantilla `templates/TEMPLATE_RESUMEN_BIB.md`.
- Preferir PDFs de `bibliografia/` de este repo. **Tutor de clase** (4 niveles, **formas/estructuras CENTRAL**, trampas). Cabecera sin YAML; loci en el mismo resumen (no `anclas.md`). KaTeX; skill `uba-filo-resumen-bib`.
- CLI preferida: `sk summary PATH` (OpenAI vía sk). Prompt: [`prompts/SUMMARY_PROMPT.md`](prompts/SUMMARY_PROMPT.md) + `--instruction`. Salida default: `resumenes/<stem>/<slug>.md`. Skill: `sk-summary`.

## Desgrabaciones (`sk transcribe`)

- CLI: repo `~/Documents/personal/sk` → comando `sk transcribe`.
- Prompt editorial: [`prompts/TRANSCRIPT_PROMPT.md`](prompts/TRANSCRIPT_PROMPT.md) (no embeberlo en este AGENTS).
- Estructura del apunte = la del prompt (no hay `TEMPLATE_CLASE.md`).
- Naming: `<tipo>_<tema>.{txt,md,mp4,vtt}` (la fecha va en la carpeta).
- Por clase: `cursada/<tipo>/<YYYY-MM-DD>/` con `.txt` (crudo), `.md` (apunte), `.mp4` (lecture, si aplica) y `.vtt` homónimo.
- Inferencia materia/tipo: fecha/hora del audio + calendario en `uba-filo-base/README.md`.
- Skill Cursor: `sk-transcribe` / `sk-lecture`.
- **Grabaciones en partes:** si pertenecen a la misma fecha/tipo, son una única clase. Unir en orden antes de transcribir, conservar originales y verificar duración; generar un audio canónico y un único conjunto de artefactos. Registrar partes/duraciones en `notas.md` e indexar sólo el audio unido. Seguir el contrato compartido de apuntes, sección «Grabaciones cortadas». Respetar el pedido de no generar lecture cuando se indique.
- **Política editorial por defecto:** el apunte debe ser una **desgrabación académica depurada**, no un resumen breve. Conservar el orden pedagógico, las explicaciones, ejemplos, preguntas y precisiones técnicas relevantes; limpiar solo muletillas, silencios, falsos comienzos, repeticiones mecánicas e información ajena a la clase. El detalle y la extensión son proporcionales a la transcripción.

## Convenciones

- Artefactos de clase **solo** en `cursada/<tipo>/<YYYY-MM-DD>/<tipo>_<tema>.*`. Preferir `sk transcribe` / `sk lecture`. Contrato: `uba-filo-base/docs/agent-contratos/apuntes-clase.md`.
- [`cursada/README.md`](cursada/README.md) es **solo el índice** (tablas Por fecha / Por tipo). No explicar el scaffold ahí. Convención:

```text
cursada/<tipo>/<YYYY-MM-DD>/
  <tipo>_<tema>.{txt,md,mp4,vtt}
  notas.md          # suplemento corto: se crea junto con el apunte
  .gitkeep          # si la fecha todavía no tiene material
```

`notas.md` no se crea vacío. Plantilla: `uba-filo-base/templates/TEMPLATE_NOTAS_CLASE.md`. Al agregar una clase: fila en Por fecha y en la tabla del tipo. Carpetas de fecha para todo el cuatrimestre; índice y viewer solo listan las que tienen contenido.
- Al crear un apunte de clase: **siempre** `notas.md` corto (de qué se trató + two-liners + links + espacio libre; cabecera con **ficha** o `TBD`) **y** fila en [`cursada/README.md`](cursada/README.md) (**Por fecha** y **Por tipo**). Si [`CRONOGRAMA.md`](CRONOGRAMA.md) tiene fila de esa fecha, linkear el apunte. No esperar “actualizá refs / README”.
- **No** crear `notas.md` vacío. Si la fecha no tiene contenido, dejar la carpeta (`.gitkeep` si hace falta); el viewer no muestra carpetas vacías.
- **Lectures y subtítulos:** cada MP4 —incluida cada `_parteN`— debe llevar un VTT homónimo generado desde el video final. No usar `--no-subtitles` salvo pedido explícito. Antes de cerrar, ejecutar el gate técnico y el QA lingüístico conservador de `uba-filo-base/docs/agent-contratos/apuntes-clase.md` con `uba-filo-base/prompts/LECTURE_SUBTITLES_QA_PROMPT.md`; revisar conectivas, fórmulas, símbolos y vocabulario técnico contra el apunte, sin reescribir la oralidad ni modificar timestamps.
- **No** usar `notas.md` como segundo apunte ni como resumen-bib; no reescribir notas legacy largas salvo pedido.
- En apuntes: **tablas** para mapas/relaciones; **no Mermaid** (Cursor preview no lo renderiza). Ver `prompts/TRANSCRIPT_PROMPT.md`.
- En resúmenes-bib: imagen pedagógica en `resumenes/<stem>/assets/` (o Commons) cuando aporte; ver `resumenes-bib.md`.
- PDFs de cátedra / bibliografía **solo** en `bibliografia/` (`practica/` · `teorico/`; índice `bibliografia/README.md`). No hay carpetas `material/` bajo `cursada/`.
- **`bibliografia/` = fuentes originales.** `sk ocr` deja `libro.md` **al lado** de `libro.pdf` (campus); imágenes en `.assets/<stem>/`. Libros de biblioteca personal: `bibliografia/{practica,teorico}/externos/<autor>/<stem>.md` + `.assets/<stem>/`. `sk summary` / `say` / `lecture` van en `resumenes/<stem>/`. Al citar una fuente con OCR: PDF + MD (`<a class="ocr-md">` + `assets/ai-sparkle.svg`).
- Al cambiar el cronograma oficial: actualizar [`CRONOGRAMA.md`](CRONOGRAMA.md) (y el PDF en `administracion/` si aplica).
- Al cambiar bibliografía del programa: actualizar [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md) + índice `bibliografia/README.md` (distinguir por unidad / general).
- Preferir editar Markdown existente antes de crear archivos nuevos sueltos en la raíz.
- **Trabajos prácticos (entrega).** Plantilla canónica: `uba-filo-base/templates/TEMPLATE_TP.md`. Override local, si hace falta: `templates/TEMPLATE_TP.md` (este repo). Al **agregar un TP**: copiar la plantilla vigente a `tps/<nn>_<slug>/entrega.md` (o `consigna_NN.md` si hay varias entregas); completar carátula (DNI 30926897); **sin links a archivos del repo** (el MD se exporta a PDF); no redactar «Respuestas» salvo pedido; linkear esa copia en [`tps/README.md`](tps/README.md) **y** en `tps/<nn>_<slug>/README.md`.
- **Anotaciones del viewer:** resaltado/comentario de un `.md` viven en `.meta/<ruta-relativa>.json`. No marcar el Markdown fuente; no borrar `.meta/` sin pedido.
- **Generar (viewer):** al seleccionar texto, el spark abre **6** prompts de [`prompts/viewer_generate.json`](prompts/viewer_generate.json), incluido «Explicación extendida» (título + prompt + selección + documento abierto → OpenAI → nota sin encabezados; no se guarda en el repo salvo «Agregar como comentario»). Contrato: `uba-filo-base/docs/agent-contratos/viewer-generate.md`. Atajo **RESÚMENES** del menú → [`resumenes/README.md`](resumenes/README.md). Atajo **CURSADA** → [`cursada/README.md`](cursada/README.md) + calendario HOME (`#/12005/__cursada__`).
- **Menú del viewer:** una sola lista de atajos (sin bloque de carpetas): HOME, PROGRESO, TODO, README, CRONOGRAMA, CURSADA, TPs, EJERCICIOS, RESÚMENES, EXAMENES, BIBLIOGRAFIA, ADMINISTRACION, PROMPTS, ARCHIVOS (árbol; colapsado por default).
- **Práctica / simulador de examen:** botón 🧠 o atajo `\`; el programa más reciente delimita los temas y puede sumarse un archivo/libro y un enfoque. Los Markdown de exámenes reales se incluyen automáticamente para calibrar formato y dificultad. `default_complexity` debe representar el **Nivel parcial**. La corrección se calibra a una resolución manuscrita de tiempo limitado: la solución ideal orienta, pero no exige explicitar pasos rutinarios ni perfección editorial; las notas altas deben ser factiblemente alcanzables. Cada examen nuevo obliga a contrastar y, si aporta evidencia, ajustar niveles, ejercicios, exigencia técnica y rúbrica en [`prompts/study_questions.json`](prompts/study_questions.json), sin copiar preguntas. Historial en `.meta/study_progress.json` y dashboard **PROGRESO**. No borrar el historial ni exponer la solución ideal antes de evaluar. Contrato: `uba-filo-base/docs/agent-contratos/study-progress.md`.
- **Exámenes de ejemplo:** guardar fuente y transcripción con el mismo stem en `examenes/<primer_parcial|segundo_parcial|recuperatorio|final|otra_instancia>/`. Si llega una imagen, convertirla completa a PDF; transcribir con `uba-filo-base/prompts/EXAMPLE_EXAM_PROMPT.md`, sin resolver consignas. El viewer los descubre automáticamente y el MD admite comentarios. No registrar exámenes históricos en `examenes/fechas.md`.
- **Fichas de clase (viewer HOME):** si la cátedra entrega fichas, `bibliografia/` con stem `ficha_de_clase_<slug>` (PDF + OCR MD) y `- Ficha de clase: …` en [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md). El HOME las lista después de Exámenes solo si hay alguna.
- **EJERCICIOS (viewer):** esta materia **sí** tiene la sección. Como `resumenes/`: `ejercicios/<stem_guia>/resolucion.md` (un MD editable por guía, cabecera con Fuente → PDF+MD). Índice [`ejercicios/README.md`](ejercicios/README.md). Guía oficial: [PDF](bibliografia/practica/guia_de_ejercicios.pdf) · <a class="ocr-md" href="bibliografia/practica/guia_de_ejercicios.md"><img src="assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a> (en `bibliografia/`, no copiar a `ejercicios/`). Allowlist: `EJERCICIOS_REPOS` en `uba-filo-base/viewer/static/app.js`.

## Guía de ejercicios: transcripción y catálogo didáctico

- Prompt editorial configurable: [`prompts/GUIA_ALGORITMOS_PROMPT.md`](prompts/GUIA_ALGORITMOS_PROMPT.md). Leerlo antes de ampliar o regenerar las explicaciones.
- Fuente: `bibliografia/practica/guia_de_ejercicios.{pdf,md}`. Catálogo canónico: `ejercicios/guia_de_ejercicios/algoritmos.md`; no sobrescribir `resolucion.md` ni sus comentarios personales.
- Hay **54 grupos numerados**, con incisos, incluidos TAUT y opcionales. IDs y páginas en `ejercicios/guia_de_ejercicios/ejercicios.json`. Cada ficha empieza con **Ficha rápida**, seguida de procedimiento y ejemplos/controles. Anclar el comentario al encabezado único `Ejercicio …` de la fuente.
- **Cada comentario es autosuficiente junto con su consigna:** incluir localmente definiciones, notación, reglas con restricciones, decisiones y ejemplos desarrollados. No presuponer otras fichas ni remitir a Gamut para enseñar una regla indispensable. Repetir herramientas entre fichas está permitido y es necesario para lectura independiente. Mantener recordatorio inicial breve, pero no recortar contenidos para cumplir un límite de palabras. Hacer la prueba editorial de seis preguntas del prompt y actualizar `ejercicios/guia_de_ejercicios/autosuficiencia.json` por ejercicio; los encabezados por sí solos no garantizan suficiencia.
- Conversor local `reconstruir_fuente.py`: sólo para este PDF digital; requiere `pdftotext` y PyMuPDF. Verificar el hash y revisar el diff antes de volver a ejecutarlo: puede sustituir ediciones manuales del MD. Conserva páginas, notación y erratas originales; imágenes de cotejo en `.assets/guia_de_ejercicios_revisada/`. No usar OCR sobre esta fuente digital nítida.
- Después de editar el catálogo: ejecutar `verificar_algoritmos.py`, revisar ejemplos y demostraciones, y luego `sincronizar_comentarios.py`. `--check` verifica sin escribir. La sincronización usa IDs estables + `comentarios_generados.json`; aborta ante una edición del usuario y no borra anotaciones ajenas. No resolver ese bloqueo forzando hashes: conciliar el contenido con el usuario.
- El validador comprueba resultados concretos por enumeración e integra `verificar_autosuficiencia.py`: herramientas locales de 54 fichas y **diez pruebas publicadas de 1.4.1 leídas del Markdown**, regla por regla, con casos negativos. No demuestra toda validez de LPO ni certifica las otras deducciones o la calidad didáctica. Revisar editorialmente supuestos y parámetros de las demás pruebas. Conservar advertencias de erratas y convenciones dentro de la ficha afectada; no hacer de una clave discutible una regla general.
- Al cerrar: actualizar [`REVISION.md`](ejercicios/guia_de_ejercicios/REVISION.md), comprobar comentarios, links, símbolos y layout en el viewer, y actualizar `ejercicios/README.md` si cambia la cobertura. No regenerar cachés de audio ni borrar datos de estudio como efecto lateral.

- **Solucionario imprimible del primer parcial (pp. 3–16):** fuentes y constructores en `ejercicios/guia_de_ejercicios/consulta_primer_parcial/`; PDF y HTML en `output/pdf/guia_primer_parcial_resuelta.{pdf,html}`. Es un compañero del catálogo, no su sustituto. Mantener cobertura de 29 grupos / 255 incisos fijos y 20 ejemplos propios para los generadores de TAUT. Antes de exportar, ejecutar `generar_pruebas.py`, `redactar_pruebas.py` y `verificar_publicacion.py`; el último lee las 58 pruebas publicadas y verifica reglas, referencias y descarga de supuestos. Integrar los enunciados completos mediante `enunciados.py` y comprobar `enunciados_verificados.json`; no volver a abreviar los textos, datos ni restricciones de las consignas. Rehacer paginación y revisión visual al cambiar texto. No sincronizar comentarios ni alterar resoluciones personales por cambios exclusivos de este imprimible.

## Qué no hacer

- No borrar PDFs de bibliografía o programa sin pedido explícito.
- No borrar `.meta/` (anotaciones del viewer) sin pedido explícito.
- No mezclar apuntes de otras materias (Historia Antigua, Fundamentos) en este repo.
- No asumir que el programa PDF corresponde al cuatrimestre actual sin verificar el encabezado del documento.

## Cuadernillo del segundo parcial práctico (edición 9/11/2026)

Fuentes en `ejercicios/guia_de_ejercicios/segundo_parcial_2026/`; salida en `output/pdf/segundo_parcial_practicos_logica_2026.{pdf,html}`. La edición impresa tiene una consulta breve inicial (`cheatsheet.md`, conservar sin cambios salvo pedido) y una guía aumentada de los 25 grupos fijos de LPO (PDF pp. 17–26). Respetar el orden de la fuente: introducción, sintaxis, forma lógica, modelos, validez y deducción. Dentro de cada ejercicio colocar todos los incisos originales y luego sus extras, numerados localmente `extra-1)`, `extra-2)`, etc.; no separar oficiales y variantes en bancos impresos. Se integran las 80 variantes anteriores y 49 adicionales, 129 en total. La lista canónica de archivos exportados está en `publicacion_archivos.py`; conservar los materiales anteriores como fuentes editoriales. Excluir TAUT. Cada ejercicio incluye enunciado, datos y resolución; el encabezado de grupo identifica página y número original. No agregar cronogramas ni relatos de procedencia a la impresión.

Los cinco argumentos de Forma lógica, ejercicio 6, se formalizan allí y se demuestran en Deducción natural, ejercicio 2. Sus cuatro extras siguen la misma correspondencia de número, enunciado, diccionario, premisas y conclusión; repetir los datos completos en las pruebas para que puedan leerse de forma independiente.

Ejecutar `generar_aumentada.py`, `verificar.py`, `exportar.py` y `revisar_publicacion.py`, y revisar las páginas renderizadas y la plataforma. Editar el generador y `extras_ampliacion.py` antes de regenerar los archivos `aumentada_*.md`; `aumentada_manifest.json` registra la cobertura. `verificar_edicion.py` controla las pruebas publicadas, el orden, la numeración local y las correspondencias. `generar_variantes.py` conserva los datos editoriales de las 80 variantes originales. Mantener índices y páginas automáticas con destinos únicos. Verificar que todos los encabezados de grupo lleguen al HTML, incluso después de tablas. No forzar una página por ejercicio. Preservar condiciones de I∀ y E∃, modelos completos y asignaciones dentro del dominio. Usar composición matemática consistente, con definiciones extensas en bloques alineados; revisar espacios y sustituciones que Markdown podría interpretar como enlaces. Los informes de QA deben corresponder al hash del PDF entregado. No sincronizar comentarios ni alterar fuentes, resoluciones o avances personales como efecto lateral. La revisión debe usar un navegador aislado sin interferir con el viewer compartido.

### Bloque final: ejercicios típicos de parcial (repaso del 9/11/2026)

La organización anterior tiene una excepción pedida por el usuario: los ejercicios 3 y 4 de Verdad en un modelo, páginas 24–25, se trasladan completos, con sus extras previos, al bloque final `Ejercicios típicos de parcial`. No duplicarlos en la parte anterior ni eliminarlos. `generar_aumentada.py` reconstruye la base y llama a `generar_tipicos.py`, que realiza el traslado. La fuente editorial nueva es `tipicos_datos.py`. Hay 150 ejercicios nuevos: 25 de formalización, 25 de evaluación con tres fórmulas cada uno, 25 adicionales a modelos 3, 25 a modelos 4 y 50 de construcción conjunta (primera fórmula V, segunda F). Se conservan los 129 extras anteriores: 279 adicionales en total. Los ejemplos de referencia y las dos pruebas del repaso se cuentan aparte.

`tipicos_indice.md` debe indexar los 181 casos del bloque, incluidos los originales trasladados y sus extras. Los enlaces `page-ref` reciben páginas reales al exportar; comprobar destinos y números en el PDF. Los códigos F, EV, CL, CO, CM y DN se preservan como texto, sin convertirlos en fórmulas. Los nuevos extras de modelos 3 llevan números 7–31 y los de modelos 4, 6–30. Mantener el flujo continuo de páginas y los datos completos de cada modelo.

La imagen de referencia se conserva en `.assets/EJ1P.png`; el modelo tiene D={1,2,3}, P={2}, R={(1,1),(1,2),(1,3),(3,2)}, con valores F/V/V para sus tres fórmulas. La prueba de E∃ sigue Gamut §4.3.6: Aa→Ba puede derivarse por E∀ antes del supuesto Aa; se descarga Aa con I→ y luego se aplica E∃ a la existencia y al condicional. No presentar Aa como consecuencia incondicionada de ∃xAx. Explicar las restricciones sobre la constante y la diferencia entre líneas derivadas y supuestos abiertos. El menor énfasis anunciado en negaciones no autoriza a excluir los ejercicios anteriores.

`verificar.py` integra `verificar_tipicos.py`, que comprueba los modelos publicados, 281 evaluaciones concretas, la cobertura, las referencias del índice y las dos pruebas de clase (15 líneas). No confundir búsqueda finita con una prueba de validez universal: las clasificaciones imposibles llevan justificación conceptual explícita. `fuentes_tipicos.json` conserva las referencias verificadas y el alcance del feedback. Actualizar los informes con el hash de la entrega; no modificar el cheatsheet ni datos personales como efecto lateral.

### Preparación priorizada para el 18/11/2026

La actualización pedida el 14/11 agrega `formalizacion_cheatsheet.md`, `preparacion_parcial.md`, `simulacros_practica.md` y `soluciones_simulacros.md`. El cheatsheet completo de formalización abre ambas ediciones e incluye conectivas, cuantificadores, «sólo», condiciones, negación, relaciones y referencia, con identidad sólo cuando el lenguaje la admite. Van en la edición completa; `exportar.py --foco` publica además `output/pdf/preparacion_parcial_logica_18nov2026.{pdf,html}`. Mantener soluciones separadas de consignas, sin mostrarlas antes del intento. `publicacion_archivos.py` contiene `FILES` y `FOCUS_FILES`; sus generadores deben preservar ambas listas. `verificar_preparacion.py` controla las nuevas pruebas publicadas y ejemplos semánticos concretos; los informes deben incluir los hashes de las entregas. La propuesta diaria y la procedencia quedan en README, fuera de la impresión. Las correcciones solicitadas al cheatsheet precisan la sustitución y la descarga I→ seguida de E∃; no deshacerlas al regenerar. El relato de compañeras orienta la práctica, pero no confirma puntajes, alternativas ni futuras consignas. La fecha 18/11 es una reprogramación personal informada por el estudiante, no un cambio general de la cursada.

## Tercera guía autónoma de ejercicios del segundo parcial

La tercera edición vive en `ejercicios/guia_de_ejercicios/segundo_parcial_2026/tercera_guia/`; salida `output/pdf/tercera_guia_ejercicios_parcial_logica_2026.{pdf,html}`. Fue pedida como único material impreso para el parcial: tres tipos (formalización, semántica y DN), cheatsheets y 115 casos. Preservar los dos PDF anteriores. Editar los datos de los bancos, ejecutar `generar.py`, `exportar.py` y `revisar.py`; cotejar el PDF renderizado y actualizar páginas/índices si cambian. Las pruebas usan I→ previo a E∃; los supuestos abiertos se muestran por línea. No separar un caso del banco entre páginas ni reducir la letra para forzar un número de páginas. No trasladar soluciones a anotaciones o progresos personales. `fuentes.json` distingue las tres fotos originales de Chrome, las nueve capturas del repaso, los enunciados adaptados, los datos completados editorialmente y los límites de OCR/viewer. Los tres exámenes/fotografías incorporados están en `examenes/segundo_parcial/`, con originales íntegros, PDF y transcripciones manuales cotejadas; el OCR auxiliar está pendiente por falta de `marker_single`. Se revisó la calibración de `prompts/study_questions.json` sin cambiar fechas ni notas.

## Selección compacta de LPO para el parcial

La selección vive en `ejercicios/guia_de_ejercicios/segundo_parcial_2026/seleccion_lpo_parcial/`; salida `output/pdf/seleccion_resuelta_lpo_para_parcial.{pdf,html}`. Debe conservar los grupos solicitados de las páginas 17–26, sus 249 ejercicios o casos principales y los gráficos de modelos, con un máximo de 120 páginas. Formalización, semántica y validez usan dos columnas; deducción natural conserva ancho completo. Los ejemplos relacionales se dibujan como nodos y flechas, no como matrices tabulares. Ejecutar `generar.py`, `exportar.py` y `revisar.py`; el QA debe registrar cero tablas matriciales, cero desbordes y el hash del PDF entregado. Preservar las otras ediciones.
