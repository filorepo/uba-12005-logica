# Lógica: guía del segundo parcial de prácticos

## PDF para imprimir

**[Descargar la guía completa](../../../output/pdf/segundo_parcial_practicos_logica_2026.pdf)** · [HTML autónomo](../../../output/pdf/segundo_parcial_practicos_logica_2026.html).

**132 páginas A4.** El documento contiene los enunciados, diccionarios, datos de los modelos y resoluciones; no requiere llevar la guía original. Tiene índice con páginas e identificadores para cada ejercicio.

## Parte I: consulta breve

[Reglas y procedimientos para resolver ejercicios](cheatsheet.md): símbolos, formalización, sintaxis, deducción natural, evaluación de modelos, construcción de contramodelos y clasificación. Incluye las restricciones de los cuantificadores y un ejemplo completo de prueba.

## Parte II: ejercicios resueltos

| Tema | Ejercicios de la guía | Ejercicios adicionales |
| --- | --- | --- |
| Formalización | [50 enunciados y el argumento sobre colores](oficial_formalizacion.md) | [V01–V25: 25 variantes](variantes_formalizacion.md) |
| Deducción natural | [Todas las pruebas y cinco argumentos formalizados](oficial_deduccion.md) | [V26–V50: 25 variantes](variantes_deduccion.md) |
| Modelos y validez | [Evaluaciones, construcción, clasificación y pruebas semánticas](oficial_modelos.md) | [V51–V75: 25 variantes](variantes_modelos.md) |
| Lenguaje y sintaxis | [Cuantificación, árboles, variables, sustitución, funciones y recursión](oficial_sintaxis.md) | [V76–V80: 5 variantes](variantes_sintaxis.md) |

Se cubren los 25 grupos con ejercicios de enunciado fijo de predicados de las páginas 17–26 del PDF, incluidos los opcionales. Las actividades externas de TAUT permanecen excluidas. Las **80 variantes** se basan en las operaciones y dificultades de la guía; no son enunciados confirmados del parcial. Los cinco argumentos de las páginas 21–22 se formalizan y demuestran juntos en el banco de deducción.

## Fuente y mantenimiento

Fuente de las consignas y soluciones: [PDF original](../../../bibliografia/practica/guia_de_ejercicios.pdf) · <a class="ocr-md" href="../../../bibliografia/practica/guia_de_ejercicios.md"><img src="../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>. El cotejo se realizó contra el PDF.

Para publicar: ejecutar `python3 -B verificar.py`, `python3 -B exportar.py` y `python3 -B revisar_publicacion.py`; luego revisar las páginas renderizadas. `verificar_edicion.py` comprueba la cobertura y el contenido de esta edición. `generar_variantes.py` regenera las 80 variantes desde sus datos editoriales. Los archivos enumerados en `publicacion_archivos.py` son los que integra el PDF. Las explicaciones y simulacros de la edición anterior se conservan en la plataforma, pero no forman parte de este imprimible.
