"""Controla las pruebas publicadas y los modelos concretos de la preparación.

Reutiliza el verificador de reglas; no califica al estudiante ni predice un examen.
"""
from pathlib import Path
import hashlib
import json
from verificar import tables, validate, parse, ev

HERE = Path(__file__).resolve().parent
FILES = ['formalizacion_cheatsheet.md', 'preparacion_parcial.md', 'simulacros_practica.md', 'soluciones_simulacros.md']


def run():
    report = {'files': {}, 'proofs': [], 'semantic_cases': []}
    texts = {name: (HERE / name).read_text() for name in FILES}
    for name, text in texts.items():
        report['files'][name] = hashlib.sha256(text.encode()).hexdigest()
        for title, rows in tables(text):
            report['proofs'].append({'file': name, 'title': title, 'lines': validate(rows)})
    assert len(report['proofs']) == 6
    # Controla paréntesis y sintaxis de las fórmulas cuantificadas en las tablas
    # rápidas. Identidad, funciones y metavariables quedan fuera del parser LPO.
    formula_count = 0
    for line in texts['formalizacion_cheatsheet.md'].splitlines():
        if not line.startswith('|'):
            continue
        cells = [cell.strip() for cell in line.strip('|').split('|')]
        for cell in cells:
            if not any(c in cell for c in '∀∃∧∨→↔¬'):
                continue
            if any(word in cell for word in [' ', ':', ';', '«']):
                continue
            assert cell.count('(') == cell.count(')'), ('Paréntesis', cell)
            if ('∀' in cell or '∃' in cell) and not any(c in cell for c in '=≠') and 'A' not in cell:
                parse(cell)
                formula_count += 1
    report['cheatsheet_quantified_formulas_parsed'] = formula_count

    def check(label, formula, domain, interpretation, expected, published=True):
        if published:
            assert formula in '\n'.join(texts.values()), ('Fórmula no publicada', formula)
        actual = int(ev(parse(formula), domain, interpretation))
        assert actual == expected, (label, formula, actual, expected)
        report['semantic_cases'].append({'label': label, 'formula': formula, 'value': actual})

    for label, d, i, pairs in [
        ('Cuantificadores y parejas', [1, 2], {'R': {(1, 1), (2, 2)}}, [('∀x∃yRxy', 1), ('∃y∀xRxy', 0)]),
        ('Entrada y A2b', [1, 2], {'P': {1}, 'Q': {1}}, [('∀x(Px→Qx)', 1), ('∃x(Px∧¬Qx)', 0)]),
        ('A2b alternativa', [1], {'P': set(), 'Q': set()}, [('∀x(Px→Qx)', 1), ('∃x(Px∧¬Qx)', 0)]),
        ('Construcción con negaciones', [1], {'P': set(), 'R': {1}}, [('∀x(¬Px→Rx)', 1), ('∃x(Px∧¬Rx)', 0), ('∀x(Px→¬Rx)', 1), ('∃x(¬Px∧Rx)', 1)]),
        ('B2b', [1], {'P': {1}, 'R': set()}, [('∀x(Px→¬Rx)', 1), ('∃x(¬Px∧Rx)', 0)]),
        ('B2a y control de B2b', [1, 2], {'P': {1}, 'R': {2}}, [('∀x(¬Px→Rx)', 1), ('∃x(Px∧¬Rx)', 1), ('∀x(Px→¬Rx)', 1), ('∃x(¬Px∧Rx)', 1)]),
        ('Atajo I∀ inválido', [1, 2], {'a': 1, 'P': {1}}, [('Pa', 1), ('∀xPx', 0)]),
        ('Atajo E∃ inválido', [1, 2], {'a': 2, 'P': {1}}, [('∃xPx', 1), ('Pa', 0)]),
        ('A2a', [1, 2, 3], {'a': 1, 'P': {1, 3}, 'Q': {2}, 'R': {(1, 2), (2, 2), (3, 1)}}, [('∀x(Px→∃y(Qy∧Rxy))', 0), ('∃x(Px∧Rxa)', 1)]),
    ]:
        for formula, expected in pairs:
            check(label, formula, d, i, expected)

    # Lee también las tablas de formalización (dos premisas y conclusión) desde
    # el Markdown y controla su sintaxis. La fidelidad al castellano se revisa
    # editorialmente; este paso no certifica el significado de una traducción.
    import re
    for name in ['preparacion_parcial.md', 'soluciones_simulacros.md']:
        triples = re.findall(r'\| P1 \| (.+?) \|\n\| P2 \| (.+?) \|\n\| C \| (.+?) \|', texts[name])
        for triple in triples:
            for formula in triple:
                parse(formula)
    report['limits'] = [
        'Se validan seis pruebas publicadas, referencias, descarga y condiciones de parámetros.',
        'Se comprueban 22 evaluaciones en modelos concretos; no se decide la validez general de LPO.',
        'La fidelidad de las formalizaciones al castellano y las estrategias didácticas requieren revisión editorial.',
        'No se infiere aprendizaje, calificación docente ni probabilidad de aprobar.'
    ]
    assert len(report['semantic_cases']) == 22
    (HERE / 'verificacion_preparacion.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'proofs': len(report['proofs']), 'lines': sum(p['lines'] for p in report['proofs']), 'semantic_cases': len(report['semantic_cases'])}))


if __name__ == '__main__':
    run()
