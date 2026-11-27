# Solucionario de consulta - primer parcial

[PDF listo para imprimir](../../../output/pdf/guia_primer_parcial_resuelta.pdf) · [HTML autónomo](../../../output/pdf/guia_primer_parcial_resuelta.html).

51 páginas A4, dos columnas: 26 hojas a doble faz, borde largo, tamaño real/100 %. El HTML contiene las fuentes tipográficas y la paginación definitiva; no requiere conexión. La revisión conserva el diseño del apunte GAMUT, con texto de 9,3 pt y fórmulas ampliadas.

## Cobertura

Incluye los enunciados completos, las consignas generales, los datos, las restricciones y las 21 notas de la fuente junto a las resoluciones; no requiere consultar la guía original.

Los 29 grupos de la guía hasta la página 16: 255 incisos fijos, diez árboles de fbf, todas las tablas de verdad y consecuencias, 50 derivaciones de los ejercicios fijos, tres pruebas sobre sistemas y cinco deducciones propias de práctica. Las cuatro actividades de TAUT incluyen cinco ejemplos propios cada una (20 en total). No se generaron ejercicios en la web ni se atribuyeron respuestas a una sesión aleatoria inexistente.

Fuente: [PDF](../../../bibliografia/practica/guia_de_ejercicios.pdf) y [transcripción cotejada](../../../bibliografia/practica/guia_de_ejercicios.md). El PDF enviado en Downloads coincide por SHA-256 con el del repositorio: `8a697352f69092ed1995e34c75366beef2ed3916ea507a7fa8fbeba1b75e934a`. Consignas pp. 3-16; contraste con soluciones pp. 27-60. El catálogo `../algoritmos.md` sirvió de base procedimental; no se modificó ni se sincronizaron comentarios.

## Fuentes editables y regeneración

Los archivos `00_*.md` a `08_*.md` constituyen el documento. Formalización, tablas, pruebas y práctica tienen generadores específicos; editar esos generadores para conservar los cambios al regenerar. Los demás Markdown se editan directamente. `02_arboles.md` contiene árboles completos como listas HTML anidadas, con cada nodo rotulado por su subfórmula.

1. `generar_formalizacion.py`, `generar_tablas.py`, `generar_pruebas.py`, `redactar_pruebas.py`, `generar_practica.py`: regeneran los bloques correspondientes. `logica.py` contiene parser, evaluación y acceso a las consignas.
2. `verificar_publicacion.py`: lee los bloques publicados; verifica 58 pruebas / 502 líneas, scopes, descargas y reglas permitidas, además de 32 comprobaciones semánticas adicionales. `generar_pruebas.py` incorpora cuatro controles negativos para errores de referencia y fórmula.
3. `construir.py` integra `enunciados.py`, que recupera las consignas completas de la transcripción y conserva los enunciados que ya estaban íntegros. Verifica 29 consignas generales, 255 preguntas fijas (1.4.7 no tiene letra) y las cuatro actividades de TAUT. Luego produce `tmp/pdfs/guia_parcial/sin_paginar.html`, con fuentes incrustadas y 181 tarjetas.
4. Servir el repositorio por HTTP local. Abrir el HTML en la sesión Playwright CLI `guia-parcial`; ejecutar `run-code --filename …/maquetar.js`. La paginación verifica conservación literal de los cuerpos, evita cortar tablas, árboles y pruebas, y resuelve las referencias del índice.
5. `exportar.py`: valida desbordes y referencias; exporta HTML estático y PDF. `qa_pdf.py`: verifica geometría y extracción y produce imágenes para inspección visual. No considerar final una nueva exportación sin revisar sus imágenes.

No se modificaron los originales, `resolucion.md`, el compendio anterior ni las anotaciones personales.

## Verificaciones y límites

- [Enunciados verificados](enunciados_verificados.json): cotejo del texto completo con la fuente, incluidas notas y restricciones; control de presencia en el HTML final.
- [Cobertura y auditoría editorial](cobertura.json): los 29 grupos, incisos y herramientas locales.
- [Pruebas verificadas](verificacion.json): referencias, accesibilidad, descarga de supuestos, reglas y restricciones. Se cotejan premisas y metas con las consignas de los ejercicios fijos.
- [Correcciones de la clave](correcciones_pruebas.json): siete líneas corregidas en las derivaciones fijas. Además se corrigió Rep 1 en 1.4.6 b y se desarrolló la vuelta de 1.4.4 c.
- [Maquetación](maquetacion.json): 51 páginas, 181 tarjetas, 58 tablas de prueba, cero tablas/columnas desbordadas y cero referencias faltantes.
- [QA del PDF](qa_pdf.json): A4 con tolerancia de redondeo de Chromium, sin caracteres de reemplazo ni texto fuera de márgenes; se inspeccionaron visualmente las 51 páginas y ampliaciones de fórmulas, árboles y pruebas.

Los controles finitos comprueban resultados proposicionales concretos, no prueban por sí mismos los metateoremas universales ni la adecuación de una lectura del castellano. Esos contenidos tienen revisión y justificaciones editoriales explícitas. Se distinguen las convenciones oficiales de lecturas alternativas en los contrafácticos, «siempre y cuando», «a menos que» y argumentos con premisas tácitas. El material es de estudio, no un solucionario oficial de la cátedra.
