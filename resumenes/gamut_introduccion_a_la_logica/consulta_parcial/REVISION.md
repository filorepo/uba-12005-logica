# Notas de consulta GAMUT: revisión del 19/09/2026

Entrega: [HTML autónomo](../../../output/pdf/gamut_notas_parcial_optimizadas.html) · [PDF](../../../output/pdf/gamut_notas_parcial_optimizadas.pdf).

## Fuentes y criterio

- Documento base: `resumen_definiciones_logica_CHEATSHEET_REVISADO_v2.html`, aportado por el usuario. El original se conservó sin modificaciones.
- Fuente principal: [GAMUT, PDF](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf) y capítulos [1](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-1), [2](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-2), [3](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-3) y [4](../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-4). Se contrastaron los pasajes de teoremas y reglas; se inspeccionaron páginas del PDF en los lugares donde el OCR dañaba fórmulas, tablas o exponentes.
- El banco rotulado «parciales anteriores» del documento base contiene 24 consignas sin identificación documental de examen, fecha o cátedra. Se conservaron como B01–B24, con esta procedencia explícita. No se atribuyeron frecuencias ni probabilidades empíricas.
- Las 50 preguntas adicionales triviales fueron reemplazadas por 50 problemas originales P01–P50: consignas con varios incisos, pruebas generales, casos semánticos, deducciones, restricciones de cuantificación y metateoría. Las respuestas explicitan justificaciones, no sólo resultados.

## Cobertura editorial

| Apartado del libro | Localizadores de contenido |
|---|---|
| 1.1 | fundamentos |
| 1.2–1.3 | fundamentos, significado |
| 1.4 | historia |
| 1.5.1–1.5.3 | sigloxx |
| 1.6 | lenguaje |
| 2.1–2.2 | conectivas, traduccion |
| 2.3, Definición 1 | sintaxis |
| 2.4 | funciones |
| 2.5, T1–T4 | semantica, c2t1, leyes, tautologias |
| 2.6, T5 | funciones, c2t5, cadenas |
| 2.7 | subordinantes |
| 4.1–4.2.1, Definiciones 1–3 | consecuencia, modelos, propiedades |
| 4.2.2, T1–T13 | c4t1, c4t5, c4t8, c4t11 |
| 4.3.1–4.3.5 | deduccion, reglaslp, negacion, estrategia |
| 4.3.6 | cuantificadores |
| 4.3.7, i*–vii* | metareglas |
| 4.4, T14–T18 y Definición 4 | correccion, consistencia |
| Otros resultados de 4.4 | metalogi, metateoremas |

Se incluyeron los **5 teoremas numerados de C2 y los 18 de C4**, con formulaciones y restricciones; no se sustituyeron por una lista de títulos. La numeración se cotejó automáticamente. Se agregaron los prerrequisitos de predicados indispensables para que las reglas y teoremas del capítulo 4 se puedan consultar de modo independiente. La cobertura es una síntesis conceptual: no reproduce todos los ejemplos ni resuelve todos los ejercicios del libro.

## Correcciones principales

- Restitución de C4.T1 y T2: teorema semántico de deducción, condicionales anidados y conjunción de premisas. El original dejaba uno vacío y describía otro como una relación imprecisa con el bicondicional.
- Enunciados separados y precisos de C4.T4–T13; distinción entre oraciones, fórmulas abiertas, clausura universal y sustitución de términos.
- Recuperación de E∃ y de las condiciones completas de I∀ y E∃; presentación del formato de Gamut y su relación con subpruebas.
- Diferenciación entre corrección, completitud deductiva, completitud funcional, completitud de teorías y decidibilidad.
- Número de funciones de verdad: `2^(2^n)`, distinto de las `2^n` filas de una tabla. Tabla NOR reparada frente al OCR defectuoso.
- Desarrollo de §2.7 mediante categorías sintácticas, tipos de funciones y aplicación sucesiva.
- Capítulo 1 completado con historia y discusión de lenguaje natural, ausentes en el documento base.
- Eliminación de residuos de Markdown, «text», comentarios sobre supuesta conveniencia de incluir temas y etiquetas de prioridad sin evidencia.

## Comprobaciones realizadas

- `verificar.py`: **12 bloques de derivación, 112 líneas**. Verifica reglas, accesibilidad de supuestos, descargas, instancias y condiciones de parámetros en las pruebas publicadas.
- **29 comprobaciones semánticas**: tabla publicada de P09 leída del Markdown; FND/FNC y simplificación de P14; cierre exacto de seis funciones de P16; contraejemplos y modelos de varios problemas; controles finitos de LPO. Resultados en [verificacion.json](verificacion.json).
- HTML: 50 IDs de problemas nuevos y 24 de consignas originales; 116 bloques de contenido preservados al paginar. Comparación del texto completo de cada bloque original con sus fragmentos paginados, sin pérdida ni duplicación.
- PDF: **29 páginas A4**. Comprobación geométrica de los textos dentro de márgenes; ninguna columna o tabla desbordada; ninguna referencia de página inexistente; sin caracteres de sustitución Unicode.
- Revisión visual mediante contacto de todas las páginas y ampliaciones de tablas, pruebas, primera y última página. Deducciones convertidas en tablas con símbolos matemáticos legibles y columnas de número, fórmula y justificación.
- HTML estático con fuentes incrustadas, sin dependencia de CDN, servidor, recursos externos ni JavaScript para visualizar el contenido; únicamente el botón de imprimir ejecuta `window.print()`.

Los controles automatizados validan los casos y derivaciones indicados; no constituyen una certificación formal de toda la exposición ni una predicción de consignas futuras. Los resultados generales e históricos tuvieron revisión editorial contra las secciones correspondientes.

## Diseño e impresión

Dos columnas, cuerpo de 9,3 pt, margen interior de página de 10 mm, cabeceras corridas, numeración y localizadores de página. Fondos claros y texto oscuro; la información no depende del color. Tablas y demostraciones no se parten; los cortes de texto incluyen «continuación». El PDF equivale a **15 hojas a doble faz**, con el último reverso libre.

Imprimir A4 a 100 %, una página del documento por cara, doble faz por borde largo. En HTML, desactivar encabezados/pies añadidos por el navegador. El PDF fija directamente la paginación revisada.

## Archivos editables y reconstrucción

- `contenido.md`: teoría.
- `banco_original.md`: 24 consignas conservadas y sus respuestas.
- `banco_nuevo.md`: 50 problemas y soluciones.
- `construir.py`: genera el HTML preliminar y convierte pruebas a tablas.
- `maquetar.js`: se ejecuta con `playwright-cli run-code --filename`, sobre el HTML preliminar servido localmente; pagina y resuelve referencias.
- `exportar.py`: guarda el HTML paginado de la sesión `gamut-notas` y su PDF.
- `verificar.py`: controles de contenido; no depende del navegador.

El índice de resúmenes enlaza la entrega. Los archivos temporales de renderizado y las imágenes de control se eliminaron después de la revisión.
