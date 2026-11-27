"""Controles de herramientas locales y pruebas publicadas (sin dependencias externas).

No mide comprensión ni certifica toda la prosa. El comprobador de reglas cubre
las diez derivaciones sin supuestos de 1.4.1, leyendo sus tablas del catálogo.
"""
import json
import re


def paso_valido(rule, result, inputs):
    if rule == 'I∧':
        return len(inputs) == 2 and result == ('∧', *inputs)
    if rule == 'E∧':
        return len(inputs) == 1 and inputs[0][0] == '∧' and result in inputs[0][1:]
    if rule == 'I∨':
        return len(inputs) == 1 and result[0] == '∨' and inputs[0] in result[1:]
    if rule == 'E→':
        return len(inputs) == 2 and inputs[0] == ('→', inputs[1], result)
    if rule == 'E∨':
        return (len(inputs) == 3 and inputs[0][0] == '∨'
                and inputs[1] == ('→', inputs[0][1], result)
                and inputs[2] == ('→', inputs[0][2], result))
    if rule == 'DN':
        return len(inputs) == 1 and (inputs[0] == ('¬', ('¬', result))
                                    or result == ('¬', ('¬', inputs[0])))
    if rule == 'Rep':
        return inputs == [result]
    return False


def verificar(here, catalog, check, parse, evaluate, incisos):
    sections = dict(re.findall(r'^## ([\d.]+-[\da-z]+) \|[^\n]+\n(.*?)(?=^## |\Z)', catalog, re.M | re.S))
    audit = json.loads((here / 'autosuficiencia.json').read_text())
    check('Auditoría editorial: mismos 54 identificadores',
          [row['id'] for row in audit['ejercicios']], list(sections))
    for entry in audit['ejercicios']:
        key = entry['id']
        body = sections[key]
        check(f'{key}: herramientas presentes dentro de la ficha',
              all('#### ' + title in body for title in entry['herramientas_locales']))
        check(f'{key}: decisiones desarrolladas y marca de revisión',
              body.count('### Cómo decidir y avanzar') == 1
              and body.count('<!-- autosuficiencia-v2 -->') == 1)
    proofs = re.findall(r'^#### Inciso ([a-j])\n(.*?)(?=^#### Inciso |\Z)', sections['1.4-1'], re.M | re.S)
    check('1.4.1: diez derivaciones publicadas', [k for k, _ in proofs], list('abcdefghij'))
    source = incisos('1.4-1')
    for key, body in proofs:
        rows = re.findall(r'^\| (\d+) \| ([^|]+) \| ([^|]+) \|$', body, re.M)
        available, premises = [], []
        check(f'1.4.1.{key}: líneas consecutivas', [int(n) for n, _, _ in rows], list(range(1, len(rows) + 1)))
        for number, formula, reason in rows:
            result = parse(formula.strip())
            if reason.strip() == 'Premisa':
                check(f'1.4.1.{key}.{number}: premisas al comienzo', len(available), len(premises))
                premises.append(result)
            else:
                rule, raw_refs = reason.strip().split(' ', 1)
                refs = [int(r) for r in raw_refs.split(',')]
                check(f'1.4.1.{key}.{number}: referencias anteriores', all(1 <= r < int(number) for r in refs))
                check(f'1.4.1.{key}.{number}: aplicación {rule}', paso_valido(rule, result, [available[r - 1] for r in refs]))
            available.append(result)
        left, right = source[key].split('⊢')
        check(f'1.4.1.{key}: premisas coinciden con consigna', premises, [parse(p) for p in left.split(',')])
        check(f'1.4.1.{key}: conclusión coincide con consigna', available[-1], parse(right.strip()))
    # Casos negativos: el comprobador no debe aceptar errores habituales.
    p, q, r = map(parse, ['p', 'q', 'r'])
    check('Reglas: rechaza extraer de disyunción', paso_valido('E∧', p, [parse('p∨q')]), False)
    check('Reglas: rechaza afirmar consecuente', paso_valido('E→', p, [parse('p→q'), q]), False)
    check('Reglas: rechaza borrar negación simple', paso_valido('DN', p, [parse('¬p')]), False)
    check('Reglas: rechaza casos con metas diferentes', paso_valido('E∨', r, [parse('p∨q'), parse('p→r'), parse('q→p')]), False)

    # Banco editorial de modelos: comprobación contra las fórmulas originales.
    # No es una prueba de validez general ni un parser de prosa del catálogo.
    witnesses = {
        'a': (1, {'P': {1}, 'Q': set()}, {'P': set(), 'Q': set()}),
        'b': (1, {'P': {1}}, {'P': set()}),
        'c': (2, {'P': set()}, {'P': {1}}),
        'e': (1, {'P': set()}, {'P': {1}}),
        'f': (1, {'R': {(1, 1)}}, {'R': set()}),
        'g': (2, {'R': set()}, {'R': {(1, 2)}}),
        'i': (1, {'P': set(), 'Q': set(), 'M': set()}, {'P': {1}, 'Q': set(), 'M': set()}),
        'l': (2, {'R': set()}, {'R': {(1, 1), (2, 2)}}),
    }
    for key, (size, true_pred, false_pred) in witnesses.items():
        for expected, pred in [(True, true_pred), (False, false_pred)]:
            model = {'domain': list(range(1, size + 1)), 'names': {'a': 1, 'b': 1}, 'pred': pred}
            check(f'2.3.1.3.{key}: modelo publicado {expected}',
                  evaluate(parse(incisos('2.3.1-3')[key]), model=model), expected)


if __name__ == '__main__':
    from verificar_algoritmos import run
    run()
