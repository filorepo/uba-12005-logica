# Lógica: guía del segundo parcial de prácticos

## PDF para imprimir

**[Descargar la guía completa](../../../output/pdf/segundo_parcial_practicos_logica_2026.pdf)** · [HTML autónomo](../../../output/pdf/segundo_parcial_practicos_logica_2026.html).

**134 páginas A4.** El documento incluye enunciados, diccionarios, datos de los modelos y resoluciones paso a paso. El índice indica las páginas del cuadernillo; cada grupo conserva el número de ejercicio y la página de la guía original.

## Parte I: consulta breve

[Reglas y procedimientos para resolver ejercicios](cheatsheet.md): símbolos, formalización, sintaxis, deducción natural, evaluación de modelos, construcción de contramodelos y clasificación. Se conserva la parte inicial de la edición anterior.

## Parte II: guía de ejercicios aumentada

Los ejercicios siguen el orden del PDF original. Dentro de cada uno aparecen primero todos sus incisos resueltos y después los adicionales, numerados **extra-1), extra-2), …**. Hay **129 ejercicios adicionales**, distribuidos entre los grupos de la guía.

| Sección | Páginas de la guía original | Contenido |
| --- | --- | --- |
| [Introducción](aumentada_introduccion.md) | 17 | Reconocimiento de cuantificación |
| [Sintaxis](aumentada_sintaxis.md) | 17–19 | Fórmulas, preguntas conceptuales, sustitución, funciones y recursión |
| [Forma lógica](aumentada_formalizacion.md) | 20–22 | Formalización de enunciados, grupos y argumentos |
| [Verdad en un modelo](aumentada_modelos.md) | 22–25 | Evaluación, clasificación, satisfacibilidad y extensión de modelos |
| [Validez](aumentada_validez.md) | 25–26 | Consecuencia semántica, dominios vacíos y finitos |
| [Deducción natural](aumentada_deduccion.md) | 26 | Pruebas de fórmulas y argumentos |

Los cinco argumentos del ejercicio 6 de Forma lógica se demuestran en el ejercicio 2 de Deducción natural. Sus cuatro extras también se demuestran allí, conservando la misma numeración, el diccionario y la formalización.

## Fuente y mantenimiento

Fuente de las consignas y soluciones: [PDF original](../../../bibliografia/practica/guia_de_ejercicios.pdf) · <a class="ocr-md" href="../../../bibliografia/practica/guia_de_ejercicios.md"><img src="../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>. El cotejo se realizó contra el PDF. Se cubren los 25 grupos de enunciado fijo de predicados, incluidos los opcionales; se excluyen las actividades externas de TAUT.

Para regenerar: ejecutar `python3 -B generar_aumentada.py`, `python3 -B verificar.py`, `python3 -B exportar.py` y `python3 -B revisar_publicacion.py`; luego revisar las páginas renderizadas y la plataforma. `extras_ampliacion.py` contiene los nuevos adicionales; `aumentada_manifest.json` registra su distribución y las correspondencias entre argumentos y pruebas. Los bancos anteriores se conservan como fuentes editoriales. La lista de archivos que integra el PDF está en `publicacion_archivos.py`.
