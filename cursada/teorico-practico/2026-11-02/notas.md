# Notas — Teórico-práctico del 2/11/2026

Clase: teórico-práctico · Javier Castro Albano · Repaso y orientaciones para el parcial de teóricos del 4/11.

Apunte: [desgrabación depurada](teorico-practico_repaso_segundo_parcial.md) · [desgrabado con tiempos](teorico-practico_repaso_segundo_parcial.txt) · [audio unido](teorico-practico_repaso_segundo_parcial.m4a). Ficha: TBD. Se conserva la grabación de la clase como recurso audiovisual.

## De qué se trató

La clase conecta las herramientas de deducción y semántica con la explicación de validez, prueba y preservación de verdad. Revisa lenguaje objeto y metalenguaje, las propiedades de consecuencia, corrección y completitud, consistencia y leyes lógicas. El cierre destaca por qué la semántica sustitucional necesita objetos nombrados y por qué las asignaciones permiten una semántica general de predicados.

## Ideas en two-liners

| Idea | Recordatorio |
| --- | --- |
| Justificar, además de calcular | La tabla muestra casos; la definición de validez explica el criterio. |
| Puentes | Semántica → sintaxis: completitud. Sintaxis → semántica: corrección. Explicar cada paso. |
| Dos transitividades | Distinguir un esquema con condicionales de la propiedad de la relación de consecuencia. |
| Monotonía y clausura | Agregar premisas conserva consecuencias clásicas; entender definiciones e idempotencia. |
| Asignaciones | El docente orienta los ejercicios semánticos hacia sustitución; exige comprender por qué ésta no alcanza en general. |

## Recursos para el parcial

- [Extra exhaustivo de esta clase](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/extra_clase_0211.md).
- [Cuadernillo imprimible integrado](../../../output/pdf/cuadernillo_segundo_parcial_teorico_2026.pdf) · [presentación y acceso a sus fuentes](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/cuadernillo.md).
- [Guía integral basada en el repaso de Barrio](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/guia.md) · [práctica con soluciones](../../../resumenes/gamut_introduccion_a_la_logica/parcial_teorico_2026/practica.md).

## Procedencia y límites de la grabación

Se unieron, en ese orden, `parte1.m4a` (14:36.864), `parte2.m4a` (51:16.864) y `parte3.m4a` (02:54.464), recibidas en Downloads/0211. El audio canónico dura **1:08:48.192**, exactamente la suma, y conserva AAC mono a 48 kHz sin recomprimir. Las copias originales están en `originales/`; los hashes y controles, en `.asr/`. La duración corresponde al material recibido, no certifica la duración total del encuentro ni recupera lo que pudiera faltar entre cortes.

Transcripción principal con Whisper large-v3 acelerado tras interrumpir la pasada en CPU de `sk`; contraste completo con large-v3-turbo y revisión adicional de diez intervalos con audio normalizado sólo para diagnóstico. Se usó `sk transcribe --enrich-only` para el apunte. El contraste con un servicio externo produjo errores y fue descartado como fuente. Se revisaron principio, uniones, tramos intermedios y final; los bucles de reconocimiento no se trataron como contenido docente.

La grabación comienza con una prueba ya en marcha y no permite identificar literalmente todas las fórmulas del pizarrón. La fórmula usada alrededor de 58:17 tampoco es inequívoca. El intercambio organizativo de 1:08:15 hasta el final es poco claro: no se infiere de él una regla concreta del examen. Estas limitaciones se señalan en el apunte y los ejemplos nuevos del extra se identifican como elaboración didáctica.

## Notas adicionales

El estudiante confirmó el 2/11 que en el parcial de teóricos del miércoles 4/11 se pueden usar apuntes; por eso se preparó el cuadernillo. Es una información aportada por el estudiante, no una cita atribuida al cierre poco claro del audio. Espacio para dudas personales: registrar el concepto y el paso que todavía cuesta justificar.
