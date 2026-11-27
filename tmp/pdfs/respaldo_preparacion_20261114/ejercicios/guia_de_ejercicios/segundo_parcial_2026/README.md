# Lógica: guía del segundo parcial de prácticos

## PDF para imprimir

**[Descargar la guía completa](../../../output/pdf/segundo_parcial_practicos_logica_2026.pdf)** · [HTML autónomo](../../../output/pdf/segundo_parcial_practicos_logica_2026.html).

**287 páginas A4. El bloque final empieza en la página 122.** El documento incluye enunciados completos, diccionarios, datos de los modelos y resoluciones paso a paso. La consulta inicial se conserva. La parte final, **Ejercicios típicos de parcial**, tiene su propio índice con páginas del PDF para localizar rápidamente cada tipo de problema.

## Ejercicios típicos de parcial

**[Abrir el índice del bloque final](tipicos_indice.md).** Hay **150 ejercicios nuevos**, además de los ejemplos de referencia y de los ejercicios 3 y 4 de modelos trasladados desde la parte anterior.

| Contenido | Resoluciones |
| --- | --- |
| Formalización de argumentos | [Dos ejemplos de referencia y 25 nuevos](tipicos_formalizacion.md) |
| Evaluación de valores de verdad | [Ejercicio de la imagen y 25 modelos con tres fórmulas cada uno](tipicos_evaluacion.md) |
| Modelo verdadero, modelo falso y clasificación | [Ejercicio 3, página 24: todos sus incisos, extras previos y 25 nuevos](tipicos_clasificacion.md) |
| Modelos comunes y satisfacibilidad | [Ejercicio 4, páginas 24–25: todos sus incisos, extras previos y 25 nuevos](tipicos_conjuntos.md) |
| Primera fórmula verdadera y segunda falsa | [50 construcciones de un único modelo, verificadas paso a paso](tipicos_construccion.md) |
| Deducción natural | [Las dos pruebas del repaso y explicación de E∃, los supuestos y la constante auxiliar](tipicos_deduccion.md) |

Los ejercicios 3 y 4 de modelos aparecen una sola vez en el PDF, dentro del bloque final. Sus extras conservan la numeración previa: los nuevos son extra-7) a extra-31) en el ejercicio 3 y extra-6) a extra-30) en el ejercicio 4. Los códigos CL y CO permiten ubicarlos sin confundirlos con otros ejercicios.

## Consulta inicial y guía aumentada

[Reglas y procedimientos para resolver ejercicios](cheatsheet.md): símbolos, formalización, sintaxis, deducción natural, evaluación, construcción de modelos y clasificación.

| Sección | Contenido |
| --- | --- |
| [Introducción](aumentada_introduccion.md) | Reconocimiento de cuantificación |
| [Sintaxis](aumentada_sintaxis.md) | Fórmulas, preguntas conceptuales, sustitución, funciones y recursión |
| [Forma lógica](aumentada_formalizacion.md) | Formalización de enunciados, grupos y argumentos |
| [Verdad en un modelo](aumentada_modelos.md) | Ejercicios 1, 2, 5 y 6; los ejercicios 3 y 4 están en el bloque final |
| [Validez](aumentada_validez.md) | Consecuencia semántica, dominios vacíos y finitos |
| [Deducción natural](aumentada_deduccion.md) | Pruebas de fórmulas y argumentos |

Se conservan los 129 adicionales anteriores. Con los 150 nuevos, hay **279 ejercicios adicionales**, además de los originales de la guía. Los cinco argumentos del ejercicio 6 de Forma lógica y sus cuatro extras mantienen sus demostraciones correspondientes en el ejercicio 2 de Deducción natural.

## Fuente y mantenimiento

Fuente de las consignas y soluciones: [PDF original](../../../bibliografia/practica/guia_de_ejercicios.pdf) · <a class="ocr-md" href="../../../bibliografia/practica/guia_de_ejercicios.md"><img src="../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>. Los ejercicios de modelos 3 y 4 se cotejaron con las páginas 24–25 y las soluciones 72–73 del PDF. La explicación de E∃ se contrastó con Gamut, §4.3.6, páginas impresas 152–153. Se conservan los 25 grupos fijos de predicados, incluidos los opcionales; se excluyen las actividades externas de TAUT.

Para regenerar: ejecutar `python3 -B generar_aumentada.py`, `python3 -B verificar.py`, `python3 -B exportar.py` y `python3 -B revisar_publicacion.py`; luego revisar las páginas renderizadas y la plataforma. `generar_aumentada.py` llama a `generar_tipicos.py`, que traslada los grupos y construye el bloque final desde `tipicos_datos.py`. `verificar_tipicos.py` comprueba datos publicados, modelos, cobertura, índice y las dos pruebas del repaso. Los bancos anteriores se conservan como fuentes editoriales. La lista de archivos exportados está en `publicacion_archivos.py`.
