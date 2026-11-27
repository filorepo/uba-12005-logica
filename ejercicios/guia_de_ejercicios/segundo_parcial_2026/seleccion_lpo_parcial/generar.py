from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent


def between(text: str, start: str, end: str | None = None) -> str:
    begin = text.index(start)
    finish = text.index(end, begin) if end else len(text)
    return text[begin:finish].strip() + "\n"


def read(name: str) -> str:
    return (BASE / name).read_text()


intro = read("aumentada_introduccion.md").rstrip() + r'''

<span data-extra="SEL-I1-3"></span>

### extra-3) Nadie: negación existencial

**Enunciado:** Indique si contiene cuantificación: «Ningún pasajero llegó tarde».

1. «Ningún» recorre la clase de pasajeros y excluye que alguno haya llegado tarde.

2. Sí contiene cuantificación. Puede parafrasearse «no existe un pasajero que llegó tarde» o «todo pasajero no llegó tarde».

<span data-extra="SEL-I1-4"></span>

### extra-4) Cada: universal explícita

**Enunciado:** Indique si contiene cuantificación: «Cada estudiante entregó un trabajo».

1. «Cada estudiante» introduce una cuantificación universal sobre estudiantes.

2. «Un trabajo» introduce además una existencia que puede depender del estudiante. Sí contiene cuantificación universal y existencial.

<span data-extra="SEL-I1-5"></span>

### extra-5) Dos nombres propios

**Enunciado:** Indique si contiene cuantificación: «Martín llamó a Julia».

1. Martín y Julia son nombres propios; la oración afirma una relación entre dos individuos determinados.

2. No contiene cuantificación en la lectura usual del ejercicio.

<span data-extra="SEL-I1-6"></span>

### extra-6) Casi todos

**Enunciado:** Indique si contiene cuantificación: «Casi todos los alumnos aprobaron».

1. «Casi todos» cuantifica sobre los alumnos, aunque no sea uno de los dos cuantificadores básicos de LPO.

2. Sí contiene cuantificación. Con sólo ∀ y ∃ no puede expresarse exactamente «casi todos» sin recursos adicionales.

<span data-extra="SEL-I1-7"></span>

### extra-7) Exactamente uno

**Enunciado:** Indique si contiene cuantificación: «Exactamente una persona resolvió el ejercicio».

1. La oración afirma existencia y unicidad: hay una persona que lo resolvió y ninguna otra distinta lo hizo.

2. Sí contiene cuantificación. La palabra «exactamente» agrega una condición de unicidad.

<span data-extra="SEL-I1-8"></span>

### extra-8) Universal implícita

**Enunciado:** Indique si contiene cuantificación: «Quien estudia con constancia mejora».

1. La oración no habla de una persona nombrada: generaliza sobre cualquiera que estudie con constancia.

2. Sí contiene una cuantificación universal implícita: para toda persona, si estudia con constancia, mejora.

<span data-extra="SEL-I1-9"></span>

### extra-9) Dos cuantificadores y una negación

**Enunciado:** Indique si contiene cuantificación: «Nadie llamó a todos los profesores».

1. «Nadie» niega que exista una persona con cierta propiedad; «todos los profesores» cuantifica universalmente dentro de esa propiedad.

2. Sí contiene dos cuantificaciones. No significa que ningún profesor haya recibido llamadas.

<span data-extra="SEL-I1-10"></span>

### extra-10) Una descripción singular

**Enunciado:** Indique si contiene cuantificación: «El número dos es par».

1. «El número dos» identifica un objeto determinado y no recorre una clase de objetos.

2. No contiene cuantificación en la lectura usual del ejercicio.
'''

formal = read("aumentada_formalizacion.md")
formal = "# Formalización en LPO\n\n" + between(formal, "## Forma lógica · Ejercicio 2", "## Forma lógica · Ejercicio 5") + "\n" + between(formal, "## Forma lógica · Ejercicio 6", "## Forma lógica · Ejercicio 7")

models = read("aumentada_modelos.md")
models = "# Evaluación en modelos\n\n" + between(models, "## Verdad en un modelo · Ejercicio 1", "## Verdad en un modelo · Ejercicio 5")

evaluation = read("tipicos_evaluacion.md")
evaluation = "# Diez modelos adicionales de nivel parcial\n\n" + between(evaluation, "## Leer el modelo antes de calcular", "### EV11")

classification = read("tipicos_clasificacion.md")
sets = read("tipicos_conjuntos.md")

validity = read("aumentada_validez.md")
validity = "# Validez semántica\n\n" + between(validity, "## Validez · Ejercicio 1", "## Validez · Ejercicio 2")

deduction = read("aumentada_deduccion.md")
dn1 = between(deduction, "## Deducción natural · Ejercicio 1", "### extra-21)")
dn2 = between(deduction, "## Deducción natural · Ejercicio 2", "### extra-1) Demostrar un argumento")
deduction = "# Deducción natural\n\n" + dn1 + "\n" + dn2

start = r'''# Selección resuelta de LPO para el parcial

Cuadernillo autónomo basado en los ejercicios pedidos de las páginas 17 a 26 de la guía de LPO. Incluye todos los incisos oficiales seleccionados y variantes resueltas de dificultad plausible para el parcial.

## Cómo usar el cuadernillo

El índice remite a cada bloque. En formalización, escribí primero dominio y diccionario; en semántica, leé las flechas desde el primer argumento hacia el segundo; en validez, buscá un contramodelo antes de intentar una prueba general; en deducción natural, anotá los supuestos abiertos y la regla que permitirá descargarlos.

Los modelos relacionales se presentan con nodos y flechas. Una flecha de 1 a 2 representa el par ordenado ⟨1,2⟩. Un lazo representa ⟨1,1⟩. Las etiquetas bajo cada nodo indican propiedades unarias y constantes cuando están declaradas.

## Cobertura

- Página 17, ejercicio 1 completo y 10 variantes adicionales.
- Página 20, ejercicios 2, 3 y 4 completos, con variantes.
- Páginas 21–22, ejercicio 6 completo, con variantes.
- Páginas 22–24, ejercicios 1 y 2 de evaluación, más diez modelos adicionales resueltos.
- Páginas 24–25, ejercicios 3 y 4 completos, con todos los modelos y variantes publicados en esta selección.
- Página 25, ejercicio 1 de validez completo, con nueve variantes adicionales.
- Página 26, ejercicio 1 completo y veinte pruebas adicionales; ejercicio 2 completo.
'''

files = {
    "inicio.md": start,
    "introduccion.md": intro,
    "formalizacion.md": formal,
    "modelos.md": models,
    "modelos_extra.md": evaluation,
    "clasificacion.md": classification,
    "conjuntos.md": sets,
    "validez.md": validity,
    "deduccion.md": deduction,
}

for name, content in files.items():
    (HERE / name).write_text(content.rstrip() + "\n")

print({name: content.count("\n### ") for name, content in files.items()})
