# Segundo parcial de prácticos de Lógica: guía y cuadernillo de consulta

**Formalización, deducción natural y modelos de primer orden.**

## Documento para imprimir

**[Abrir el cuadernillo PDF completo](../../../output/pdf/segundo_parcial_practicos_logica_2026.pdf)** · [HTML autónomo](../../../output/pdf/segundo_parcial_practicos_logica_2026.html).

**138 páginas A4**, con índice y enlaces internos. Imprimir a doble faz, una página por cara, para conservar la legibilidad de fórmulas y tablas.

El PDF contiene todas las partes siguientes, en el mismo orden. No hace falta imprimirlas por separado.

## Contenido

| Recurso | Para qué sirve |
| --- | --- |
| [Cómo usar el cuadernillo](inicio.md) | Recorrido sugerido, cobertura y convenciones |
| [Taller de 16 métodos](metodos.md) | Cómo reconocer y resolver cada tipo, con ejemplos completos y desafíos |
| [Guía didáctica desde cero](guia.md) | Explicación progresiva: lenguaje, formalización, demostraciones y modelos, con ejemplos iniciales |
| [Consulta rápida de procedimientos](consulta_rapida.md) | Recordar qué hacer y qué comprobar al resolver cada tipo de ejercicio |
| [50 formalizaciones resueltas](formalizaciones_resueltas.md) | 50 enunciados de la guía y una variante, con diccionario y resolución paso a paso |
| [Banco de demostraciones oficiales](demostraciones.md) | 25 demostraciones de la guía y ocho variantes, con las reglas de cada paso |
| [33 evaluaciones de modelos del PDF](modelos_resueltos.md) | 33 evaluaciones de la guía y ocho variantes, con los datos del modelo separados de la resolución |
| [Sintaxis oficial completa](sintaxis_oficial.md) | Trece análisis, once sustituciones y preguntas de lenguaje |
| [Sintaxis: ejercicios resueltos](sintaxis_resuelta.md) | Árboles, variables libres, sustitución y aridad |
| [Entrenamiento y dos simulacros resueltos](practica.md) | 12 grupos de entrenamiento y dos simulacros de tres preguntas con claves explicadas |

| [Simulacro integrador](simulacro_integrador.md) | Cuatro problemas con claves separadas y criterios de autocorrección |

## Regeneración y controles

Ejecutar `python3 -B verificar.py`, `python3 -B exportar.py` y `python3 -B revisar_publicacion.py`, en ese orden. La exportación usa un Chromium aislado y fuentes embebidas; no necesita navegar la aplicación. El control revisa enlaces, destinos y números impresos, fórmulas de pruebas y límites de página. Inspeccionar también las imágenes en `output/playwright/logica_segundo_practico_2026/` antes de publicar.

Mantener bases y taller antes de los bancos; cada consigna debe enlazar su método. Los números de página se generan a partir de destinos únicos del PDF, nunca por el texto del título. No fijarlos a mano. La tipografía matemática debe abarcar también prosa, modelos y árboles, preservando los espacios y las conjunciones del castellano. Las fórmulas intencionalmente mal formadas se conservan cuando son parte de una consigna.

Los informes `verificacion.json`, `maquetacion.json`, `qa_publicacion.json` y `revision_didactica.json` registran la edición. Los controles finitos no certifican los argumentos sobre dominios infinitos ni predicen una nota de examen.

## Guía de ejercicios

[Consignas, PDF pp. 17–26](../../../bibliografia/practica/guia_de_ejercicios.pdf#page=17) · [Soluciones, PDF pp. 60–78](../../../bibliografia/practica/guia_de_ejercicios.pdf#page=60) · <a class="ocr-md" href="../../../bibliografia/practica/guia_de_ejercicios.md"><img src="../../../assets/ai-sparkle.svg" alt="" width="14" height="14"> MD</a>.

