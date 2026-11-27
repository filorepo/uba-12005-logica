"""Controles reproducibles, sin APIs: fórmulas leídas de la transcripción + ejemplos.

La enumeración finita NO es prueba de validez general en primer orden.
El módulo de autosuficiencia valida además las diez pruebas publicadas de 1.4.1
regla por regla; los restantes controles de deducciones son editoriales.
"""
from pathlib import Path
import itertools
import json
import re

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SOURCE=(ROOT/'bibliografia/practica/guia_de_ejercicios.md').read_text()
CATALOG=(HERE/'algoritmos.md').read_text()
CHECKS=[]

def check(name, actual, expected=True):
    assert actual==expected, f'{name}: {actual!r} != {expected!r}'
    CHECKS.append({'control':name,'resultado':actual})

def parse(text):
    tokens=re.findall(r'[a-z][₀-₉]*|[A-Z]|[ϕψχ]|[¬∧∨→↔∀∃⊥()]',text)
    compact=re.sub(r'\s','',text)
    assert ''.join(tokens)==compact, f'Tokens no reconocidos: {text}'
    pos=0
    def expr(minimum=0):
        nonlocal pos
        t=tokens[pos];pos+=1
        if t=='¬':node=('¬',expr(5))
        elif t in ('∀','∃'):
            var=tokens[pos];pos+=1;node=(t,var,expr(5))
        elif t=='(':
            node=expr();assert tokens[pos]==')',text;pos+=1
        elif t.isupper():
            args=[]
            while pos<len(tokens) and re.fullmatch(r'[a-z][₀-₉]*',tokens[pos]):args.append(tokens[pos]);pos+=1
            node=('atom',t,tuple(args))
        else:node=('prop',t)
        precedence={'↔':1,'→':2,'∨':3,'∧':4}
        while pos<len(tokens) and precedence.get(tokens[pos],-1)>=minimum:
            op=tokens[pos];p=precedence[op];pos+=1
            right=expr(p if op=='→' else p+1);node=(op,node,right)
        return node
    result=expr();assert pos==len(tokens),(text,tokens[pos:]);return result

def evaluate(node, values=None, model=None, assignment=None):
    values=values or {};assignment=assignment or {};op=node[0]
    if op=='prop':return False if node[1]=='⊥' else bool(values[node[1]])
    if op=='atom':
        args=tuple(assignment[t] if t in assignment else model['names'][t] for t in node[2])
        return (args[0] if len(args)==1 else args) in model['pred'][node[1]]
    if op in ('∀','∃'):
        results=[evaluate(node[2],values,model,{**assignment,node[1]:d}) for d in model['domain']]
        return all(results) if op=='∀' else any(results)
    a=evaluate(node[1],values,model,assignment)
    if op=='¬':return not a
    b=evaluate(node[2],values,model,assignment)
    return {'∧':a and b,'∨':a or b,'→':not a or b,'↔':a==b}[op]

def valuations(text):
    atoms=sorted(set(re.findall('[pqrstuwmϕψχ]',text)))
    return [dict(zip(atoms,row)) for row in itertools.product((True,False),repeat=len(atoms))]

def classify(formula):
    results=[evaluate(parse(formula),v) for v in valuations(formula)]
    return 'T' if all(results) else 'F' if not any(results) else 'C'

def valid(argument):
    left,right=argument.split('⊨')
    premises=[parse(s) for s in left.split(',') if s.strip()]
    conclusion=parse(right)
    return not any(all(evaluate(p,v) for p in premises) and not evaluate(conclusion,v) for v in valuations(argument))

def exercise(key):
    return SOURCE.split(f'<span id="ej-{key}"></span>',1)[1].split('<span id="ej-',1)[0].split('## Soluciones',1)[0]

def incisos(key):
    return dict(re.findall(r'^\*\*([a-zñ])\)\*\* ([^\n]+)',exercise(key),re.M))

def group(text,label):
    return text.split(f'**{label})**',1)[1].split('\n\n**',1)[0]

def numbered(text):
    return re.findall(r'^\*\*\(\d+\)\*\* ([^\n]+)',text,re.M)

def model_results(key,model_list):
    body=exercise(key)
    for label,model,expected in model_list:
        segment=body.split(f'**{label})**',1)[1]
        segment=re.split(r'\n\n\*\*[a-z]\)\*\*',segment)[0]
        formulas=numbered(segment)
        check(f'{key}.{label}: cantidad de fórmulas',len(formulas),len(expected))
        check(f'{key}.{label}: evaluación en modelo', [int(evaluate(parse(f),model=model)) for f in formulas],expected)

def run():
    inventory=json.loads((HERE/'ejercicios.json').read_text())
    ids=re.findall(r'^## ([\d.]+-[\da-z]+) \|',CATALOG,re.M)
    check('54 fichas, en el mismo orden que la fuente',ids,[i['id'] for i in inventory])
    check('Cantidad de ejercicios',len(ids),54)
    for key,body in zip(ids,re.split(r'^## [\d.]+-[\da-z]+ \|[^\n]+\n',CATALOG,flags=re.M)[1:]):
        check(f'{key}: ficha rápida al comienzo',body.lstrip().startswith('### Ficha rápida'))
    check('80 anclas de página',re.findall(r'id="pagina-(\d+)"',SOURCE),list(map(str,range(1,81))))
    check('Sin controles espurios',not re.search(r'[\x00-\x08\x0b-\x1f]',SOURCE))
    check('Símbolos de consecuencia y derivabilidad recuperados',all(c in SOURCE for c in '⊨⊢⊣⊥∀∃¬'))
    forms=incisos('1.3.1-1')
    check('1.3.1.1 a–ñ: clasificación', [classify(forms[k]) for k in 'abcdefghijklmnñ'],list('FCCFCCFTCTTCFCC'))
    check('1.3.1.3 a–j: validez', [valid(incisos('1.3.1-3')[k]) for k in 'abcdefghij'],[True,False,True,False,True,False,False,True,False,False])
    check('1.3.1.6 a–e: valuación', [int(evaluate(parse(incisos('1.3.1-6')[k]),{'p':1,'q':0,'r':1})) for k in 'abcde'],[1]*5)
    for k in 'abcdef':check(f'1.3.1.7.{k}: sin contraejemplos',valid(incisos('1.3.1-7')[k]))
    for key in ('1.4-1','1.4-3','1.4-4'):
        for label,line in incisos(key).items():
            # Only the formal part, excluding labels of derived rules.
            line=re.match(r'[pqrstuwmϕψχ¬∧∨→↔⊢⊣⊥(),\s]+',line)[0].strip()
            if '⊣⊢' in line:
                a,b=line.split('⊣⊢')
                check(f'{key}.{label}: ambas direcciones',valid(a+'⊨'+b) and valid(b+'⊨'+a))
            else:check(f'{key}.{label}: consecuencia semántica',valid(line.replace('⊢','⊨')))
    check('Ejemplo 1.2.2.5.a: contraejemplo',valid('(p∧q)→¬r,r⊨¬q'),False)
    v={'p':0,'q':1,'r':1}
    check('Ejemplo 1.2.2.5.a: valuación publicada',[evaluate(parse(f),v) for f in ['(p∧q)→¬r','r','¬q']],[True,True,False])
    for a,b in [('¬(p→¬q)','p∧q'),('¬(¬p∨¬q)∨¬(p∨q)','p↔q'),('¬(¬(p∧q)∧¬(p∧q))','p∧q'),('¬(p∧p)','¬p')]:
        check(f'Equivalencia: {a}',classify(f'({a})↔({b})'),'T')
    exactly='(p∧q∧¬r)∨(p∧¬q∧r)∨(¬p∧q∧r)'
    check('Exactamente dos: las 8 filas',[evaluate(parse(exactly),v)==(sum(v.values())==2) for v in valuations(exactly)],[True]*8)
    check('Contingencia con cuatro filas V',sum(evaluate(parse('p∧(q∨¬q)∧(r∨¬r)'),v) for v in valuations('pqr')),4)
    model_results('2.3.1-1',[
      ('a',{'domain':[1,2,3],'names':{'s':1,'p':2,'a':3},'pred':{'R':{(1,2),(2,3),(1,3),(3,3)}}},[1,1,1,1,1,1,0]),
      ('b',{'domain':[1,2,3],'names':{'a₁':1,'a₂':2,'a₃':3},'pred':{'P':{1,3},'R':{(1,2),(2,3),(3,3),(1,3)}}},[0,1,1,0,1,1,0,1]),
      ('c',{'domain':[1,2,3,4],'names':{'f':1,'h':2,'r':3,'t':4},'pred':{'P':{3,4},'Q':{2},'R':{(1,2),(1,3),(1,4),(3,4),(4,4)}}},[0,0,1,0,1,1,1,1])])
    model_results('2.3.1-2',[
      ('a',{'domain':[1,2,3],'names':{'a':1,'b':2,'c':3},'pred':{'P':{1},'R':{(1,2),(1,3),(3,1),(3,2),(3,3)}}},[1,0,1,1,1,1,0,1,0,0]),
      ('b',{'domain':[1,2],'names':{'a₁':1,'a₂':2},'pred':{'P':{1}}},[1]),
      ('c',{'domain':[3,4,5,6],'names':{'a':3,'b':4,'c':5,'d':6},'pred':{'P':{3,5},'R':{(a,b) for a in range(3,7) for b in range(3,7) if a<b}}},[0,1])])
    m={'domain':[1,2],'names':{},'pred':{'P':{1},'R':{(1,1),(2,2)}}}
    check('2.3.1.3.c: contramodelo',evaluate(parse('∃xPx→∀xPx'),model=m),False)
    check('2.3.1.3.l: contramodelo diagonal',evaluate(parse('∀y∃xRxy→∃x∀yRxy'),model=m),False)
    model_results('2.3.1-4',[
      ('b',{'domain':[1,2],'names':{'a':1},'pred':{'P':{1},'R':{(1,2)}}},[1,1,1]),
      ('c',{'domain':[1,2,3,4],'names':{'a':1,'b':2,'c':3,'d':4},'pred':{'P':{1,2,3},'R':{(1,2),(2,2),(3,3),(4,4)}}},[1,1,1,1])])
    check('Dominio vacío: universal no implica existencia',evaluate(parse('∀xPx→∃xPx'),model={'domain':[],'names':{},'pred':{'P':set()}}),False)
    missing=[]
    for path in [ROOT/'bibliografia/practica/guia_de_ejercicios.md',HERE/'algoritmos.md',HERE/'REVISION.md',HERE.parent/'README.md']:
        for link in re.findall(r'\]\(([^)]+)\)',path.read_text()):
            if link.startswith(('http:','https:','#')):continue
            target=link.split('#',1)[0]
            if target and not (path.parent/target).exists():missing.append((str(path.relative_to(ROOT)),target))
    check('Links locales de fuente, catálogo, revisión e índice',missing,[])
    from verificar_autosuficiencia import verificar
    verificar(HERE, CATALOG, check, parse, evaluate, incisos)
    output={'controles_aprobados':len(CHECKS),'alcance':'Tablas, modelos y ejemplos indicados; herramientas locales de 54 fichas; diez pruebas publicadas de 1.4.1 verificadas regla por regla. No certifica toda LPO ni la suficiencia didáctica de la prosa.', 'controles':CHECKS}
    (HERE/'verificacion.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(CHECKS)} controles aprobados.')

if __name__=='__main__':run()
