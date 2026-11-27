# Tercera guía: resolver el parcial

**Formalización · Semántica · Deducción natural**

Un cuadernillo de consulta y ejemplos resueltos. Cada caso incluye los datos necesarios para usarlo por separado. Los códigos F, EV, CM, CL, CO y DN permiten encontrar la misma forma aunque cambien los nombres o las letras. El índice siguiente da las páginas de este PDF.

## Empezar por la consigna

| Si te piden… | Qué tenés que entregar | Dónde buscar |
| --- | --- | --- |
| Formalizar | Dominio, diccionario, premisas y conclusión separadas; todas las variables ligadas | Cheatsheet F; ejemplos F01–F28 |
| Evaluar en el modelo dado | V/1 o F/0, con testigo o contraejemplo y evaluación de las partes | Cheatsheet S; ejemplos EV01–EV20 |
| Primera verdadera y segunda falsa | **Un solo modelo completo**, seguido de las dos comprobaciones | Cheatsheet S; ejemplos CM01–CM28 |
| Un modelo V y otro F de una fórmula | Dos modelos, si existen; explicación general si alguno es imposible | CL01–CL12 |
| Todas verdaderas / alguna falsa | Un modelo común para el conjunto; para el otro basta que falle una | CO01–CO03 |
| Demostrar por DN | Líneas numeradas, fórmula, regla, referencias y descarga de supuestos | Cheatsheet DN; pruebas DN01–DN24 |

**Orden de resolución.** Leé todos los ejercicios. Empezá por el que puedas completar con seguridad. Si uno se traba, dejá escritos el diccionario, las condiciones V/F o las premisas y la meta; avanzá al siguiente y volvé. Reservá un tramo final para revisar negaciones, direcciones, constantes y supuestos abiertos. Los ejemplos son moldes: cambiá las letras de manera uniforme, pero compará primero la estructura y la consigna.

**Tres controles de entrega:** una formalización no necesita una prueba si no la piden; un modelo no está terminado hasta comprobar ambas fórmulas; una prueba no está terminada si la conclusión depende de un supuesto auxiliar sin descargar.

## Qué significan los signos

| Signo | Lectura y uso |
| --- | --- |
| ¬, ∧, ∨ | No; y; o inclusivo (pueden darse ambos) |
| →, ↔ | Si… entonces…; si y sólo si |
| ∀x, ∃x | Para todo individuo x; para al menos un individuo x |
| ⊥ | Contradicción: se obtuvo una fórmula y su negación |
| a, b, c; x, y, z | Constantes de individuo; variables |
| Px; Rxy; Txyz | Propiedad; relación de dos lugares; relación de tres lugares |
| D; I(P); I(R); I(a) | Dominio; objetos que tienen P; pares que tienen R; objeto nombrado por a |
| Γ ⊢ C; Γ ⊨ C | C es derivable de Γ; todo modelo de Γ hace verdadera C |
