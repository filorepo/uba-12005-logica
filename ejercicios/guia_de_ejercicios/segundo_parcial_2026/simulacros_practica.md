# Dos simulacros para resolver en papel

## Condiciones de práctica

Son ejercicios nuevos de entrenamiento. Cada simulacro propone **60 minutos orientativos**: 15 para formalización, 20 para semántica, 20 para deducción y 5 para revisión. No es la duración oficial del parcial. Si necesitás más tiempo, registralo y terminá: interesa distinguir una dificultad conceptual de una dificultad de velocidad.

Resolvé todas las consignas del simulacro elegido en hojas aparte. No consultes el solucionario hasta terminarlo. Si usás apuntes, indicá qué sección consultaste. La distribución didáctica es formalización 3 puntos, semántica 3 y deducción 4; no reproduce ni confirma los puntajes docentes ni estima tu nota futura. En el parcial real rigen sus consignas y alternativas.

## Simulacro A

### A1. Formalizar un argumento completo

Todo investigador argentino consultó a Eva o a Noé. Por lo tanto, algún investigador argentino consultó a Noé, puesto que Ada es una investigadora argentina que no consultó a Eva.

Indicá dominio y diccionario; distinguí las premisas y la conclusión en castellano y después formalizalas. No se pide demostrar el argumento. Escribí por qué «investigador argentino» requiere conservar dos propiedades del mismo individuo.

### A2. Semántica: evaluar y construir

**A2a. Evaluación.** Sea M con D={1,2,3}, I(a)=1, I(P)={1,3}, I(Q)={2} e I(R)={(1,2),(2,2),(3,1)}. R es binario. Calculá 0 o 1 para cada fórmula, justificando las conectivas y los cuantificadores; no alcanza con el resultado.

- A=∀x(Px→∃y(Qy∧Rxy)).
- B=∃x(Px∧Rxa).

**A2b. Construcción.** Construí un único modelo N donde C=∀x(Px→Qx) sea verdadera y E=∃x(Px∧¬Qx) sea falsa. Declaralo completo para este lenguaje, que sólo contiene P y Q. Verificá ambas fórmulas. Podés elegir un dominio pequeño.

### A3. Deducción natural

**A3a. Sin supuestos auxiliares.** Demostrá ∀x(Px→Qx), Pa ⊢ ∃xQx.

**A3b. Con eliminación del existencial.** Demostrá ∀x(Px→Qx), ∃x(Px∧Rx) ⊢ ∃x(Qx∧Rx). Aquí R es unario. Numerá líneas, indicá reglas y referencias y registrá supuestos abiertos. Usá la presentación de E∃ con cierre condicional de la guía. Al finalizar, señalá la línea que descarga el supuesto y la que aplica E∃.

## Simulacro B

### B1. Formalizar con una relación ternaria

Todo bibliotecario recomienda algún libro a Ana. Por lo tanto, alguien recomienda a Ana un libro que no leyó, puesto que Bruno es bibliotecario y no leyó ningún libro.

Indicá un dominio que admita todos los objetos mencionados y un diccionario con predicados distintos para «ser bibliotecario», «ser libro», «leer» y «recomendar». En la relación ternaria fijá este orden: quien recomienda, lo recomendado, destinatario. Separá premisas y conclusión. En la conclusión, «que no leyó» se refiere a quien recomienda.

### B2. Semántica y alcance de la negación

**B2a. Evaluación.** Sea M con D={1,2}, I(P)={1} e I(R)={2}. R es unario. Calculá y justificá los valores de A=∀x(¬Px→Rx) y B=∃x(Px∧¬Rx).

**B2b. Construcción.** Construí un único modelo N donde A′=∀x(Px→¬Rx) sea verdadera y B′=∃x(¬Px∧Rx) sea falsa. Declaralo completo y verificá las dos fórmulas. Explicá qué cambió al pasar de A,B a A′,B′: no supongas equivalencia por el parecido visual.

### B3. Deducción natural

**B3a. Universal a partir de leyes generales.** Demostrá ∀xPx∧∀xQx ⊢ ∀x(Px∧Qx). No abras supuestos auxiliares. Explicá por qué el parámetro elegido permite I∀.

**B3b. Un testigo y dos condicionales.** Demostrá ∀x(Px→Qx), ∀x(Qx→Rx), ∃xPx ⊢ ∃xRx. R es unario. Indicá reglas, referencias, supuestos y los dos pasos finales del cierre de E∃. No agregues la existencia como si fuera una instancia particular incondicionada.

## Registro antes de abrir las soluciones

| Consigna | Tiempo aproximado | ¿Consulté? ¿Qué? | Paso que no pude justificar | Confianza de 1 a 5 |
| --- | --- | --- | --- | --- |
| Formalización | | | | |
| Evaluación | | | | |
| Construcción | | | | |
| Deducción breve | | | | |
| Deducción con E∃ | | | | |

Terminá el simulacro antes de abrir [las soluciones y la pauta de autocorrección](soluciones_simulacros.md). Una respuesta distinta puede ser correcta: compará su significado y sus reglas, no sólo su apariencia.
