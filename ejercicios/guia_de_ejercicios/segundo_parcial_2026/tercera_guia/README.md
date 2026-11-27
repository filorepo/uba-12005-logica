# Tercera guía práctica de ejercicios

**[PDF listo para imprimir: 65 páginas](../../../../output/pdf/tercera_guia_ejercicios_parcial_logica_2026.pdf)** · [HTML autónomo](../../../../output/pdf/tercera_guia_ejercicios_parcial_logica_2026.html).

Guía independiente para usar como único material de consulta: formalización, semántica y deducción natural, con cheatsheets, procedimientos por variante, índice de casos con páginas reales y 115 casos resueltos. Contiene 28 formalizaciones, 20 evaluaciones, 28 pedidos de construcción V/F (incluidos cinco imposibles con su explicación), los 12 incisos de clasificación del repaso, 3 conjuntos y 24 pruebas de DN. El molde de E∃ aparece también en la consulta inicial.

## Consulta e impresión

A4, tamaño real, doble faz por borde largo: 33 hojas. Los casos del banco se mantienen completos en una misma página; los datos no requieren abrir otro archivo. Las tablas extensas de consulta pueden continuar con sus encabezados repetidos. El índice inicial ocupa las páginas 2–3.

| Bloque | Página inicial |
| --- | --- |
| [Cheatsheet completo de formalización](consulta_formalizacion.md) | 4 |
| [Cheatsheet S: evaluar y construir modelos](consulta_semantica.md) | 9 |
| [Cheatsheet DN: reglas, supuestos y estrategia](consulta_deduccion.md) | 12 |
| [Formalización: 28 casos resueltos](formalizacion.md) | 15 |
| [Semántica: 20 evaluaciones paso a paso](evaluacion.md) | 25 |
| [Construcción: 28 pedidos de primera V y segunda F](construccion.md) | 33 |
| [Clasificación y conjuntos: variantes del repaso](clasificacion.md) | 44 |
| [Deducción natural: 24 pruebas completas](deduccion.md) | 54 |

Para estudiar antes del parcial, resolvé un caso de cada forma sin mirar su resolución y después cotejá el procedimiento. Si hay un error, elegí una variante del mismo patrón. Durante la consulta, buscá por el giro del castellano, el orden de los cuantificadores o la regla final; el cambio de nombres no cambia el método.

## Fuentes y decisiones

Se cotejaron las nueve imágenes aportadas para el repaso y las tres fotografías originales de la conversación de Chrome. La primera fotografía pide ∀x(¬Px→Rx) verdadera y ∃x(Px∧Rx) falsa; la segunda contiene una respuesta para otra pareja con negaciones distintas. Se conservaron ambas variantes y se explicó la diferencia. La reconstrucción de Voltaire se formaliza fielmente aunque sus premisas no garanticen su conclusión; no se agregan premisas para repararla. El ejemplo de Bruno desarrolla un enunciado a partir de la estructura de una respuesta manuscrita, con filósofo e italiano separados en el diccionario.

La captura de Aristóteles y Bacon no interpreta P. EV20 completa P=∅ de manera explícita y muestra que el condicional es verdadero para cualquier P. Se emplea E∃ con I→ previo, según la respuesta manuscrita y Gamut, §4.3.6, pp. impresas 152–153. Los ejercicios de clasificación y conjuntos se cotejaron con la guía oficial, páginas 24–25. No se infieren futuras consignas, puntajes, notas ni fechas a partir de estas fuentes.

- [Examen 2024, Comisión 1: PDF](../../../../examenes/segundo_parcial/repaso_animales_moby_dick_2024_com1.pdf) · [transcripción manual](../../../../examenes/segundo_parcial/repaso_animales_moby_dick_2024_com1.md).
- [Reconstrucción manuscrita: PDF](../../../../examenes/segundo_parcial/reconstruccion_parcial_voltaire_sin_fecha.pdf) · [transcripción manual](../../../../examenes/segundo_parcial/reconstruccion_parcial_voltaire_sin_fecha.md).
- [Respuestas manuscritas: PDF](../../../../examenes/segundo_parcial/resolucion_manuscrita_bruno_modelos_deduccion_sin_fecha.pdf) · [transcripción manual](../../../../examenes/segundo_parcial/resolucion_manuscrita_bruno_modelos_deduccion_sin_fecha.md).
- Guía oficial: [PDF](../../../../bibliografia/practica/guia_de_ejercicios.pdf) · <a class="ocr-md" href="../../../../bibliografia/practica/guia_de_ejercicios.md"><img src="../../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>.
- Gamut: [PDF](../../../../bibliografia/teorico/gamut_introduccion_a_la_logica.pdf) · <a class="ocr-md" href="../../../../bibliografia/teorico/gamut_introduccion_a_la_logica.md"><img src="../../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>.

La copia de las fotografías es íntegra y sin pérdida. El OCR auxiliar no pudo ejecutarse porque falta `marker_single`; las transcripciones se hicieron manualmente y se cotejaron con cada imagen, sin presentarlas como salidas OCR. El acceso al viewer local fue denegado en esta sesión; no se intentó eludir esa decisión. La verificación visual corresponde al HTML autónomo exportado y al PDF local. [Procedencia y límites](fuentes.json).

## Mantenimiento y verificación

Los cheatsheets son fuentes editoriales Markdown. Los bancos se generan desde `datos_formalizacion.py`, `datos_semantica.py` y `datos_deduccion.py` mediante `generar.py`. Después ejecutar `exportar.py` y `revisar.py`, con las dependencias Python de la publicación y un Chromium local aislado. El exportador no importa ni regenera las otras dos ediciones.

`revisar.py` lee las fórmulas, valores, modelos y pruebas realmente publicados. Verifica 25 tablas de DN (178 líneas, contando el molde), 102 evaluaciones de fórmulas en sus modelos, cierre y aridad de 27 formalizaciones sin identidad, destinos y páginas del índice, glifos y límites físicos. La formalización con identidad y la correspondencia entre castellano y fórmulas requieren cotejo editorial. Una búsqueda finita no demuestra validez general: los casos lógicamente imposibles llevan explicaciones generales revisadas.

Informes: [manifest](manifest.json), [autosuficiencia por caso](autosuficiencia.json), [paginación](maquetacion.json) y [QA del PDF](qa.json). Los hashes de los informes deben corresponder al PDF entregado. No sincronizar estas respuestas con anotaciones ni avances personales. Conservar las ediciones anteriores como materiales separados.
