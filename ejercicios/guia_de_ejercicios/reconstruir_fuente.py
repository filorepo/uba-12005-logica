"""Conversión local de la guía digital: sin OCR ni IA. No altera el PDF.

Usa el orden de lectura del contenido PDF, no columnas mezcladas. Las tablas
se reconstruyen y los diagramas se conservan además como imágenes del original.
No volver a ejecutar sobre una edición manual sin revisar el diff.
"""
from pathlib import Path
import subprocess
import re
import json
import unicodedata
import fitz

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / 'bibliografia/practica/guia_de_ejercicios.pdf'
MD = PDF.with_suffix('.md')
ASSETS = PDF.parent / '.assets/guia_de_ejercicios_revisada'

def clean(s):
    s = unicodedata.normalize('NFC', s.replace('ı\u0301', 'í'))
    s = s.replace('\x0f', '⊨').replace('a`', '⊣⊢').replace('`', '⊢')
    s = s.replace('L+\nPO', 'L⁺ₚₒ').replace('LPO', 'Lₚₒ')
    s = s.replace('®', '').replace('\x08', '✓').replace('\x1e', '')
    s = re.sub(r'([MDI])0\n(\d+)', r'\1′\2', s)
    s = re.sub(r'([MDI])0\n', r'\1′', s)
    s = re.sub(r'/\s*∈', '∉', s)
    s = re.sub(r'\b2n\b', '2ⁿ', s)
    s = re.sub(r'(?<=[a-záéíóúñ])\-\n(?=[a-záéíóúñ])', '', s)
    s = re.sub(r'(?<=\w)ﬁ', 'fi', s).replace('ﬂ', 'fl')
    atom=r'(?:[DINP]′?\d*(?:\([a-z]\))?|[a-z]|\d+|Sócrates|Platón|Aristóteles|Frege|Husserl|Russell|Wittgenstein)'
    s = re.sub(r'\bh('+atom+r'\s*,\s*'+atom+r')i', r'⟨\1⟩', s)
    s = re.sub(r'\bh(I′?\d*\([^\n)]+\),\s*I′?\d*\([^\n)]+\))i',r'⟨\1⟩',s)
    s = re.sub(r'D2\n(\d)', lambda m:'D'+m[1].translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉'))+'²',s)
    # Numeric suffixes are explicit indices, except valuation labels (superscripts).
    s = re.sub(r'([acDIMPRf]′?)(\d+)', lambda m: m[1]+m[2].translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')), s)
    s=s.replace('Rai+1ai','Ra<sub>i+1</sub>a<sub>i</sub>').replace('Raiai+1','Ra<sub>i</sub>a<sub>i+1</sub>')
    s=s.replace('Raiy','Ra<sub>i</sub>y').replace('Ryai','Rya<sub>i</sub>')
    s = re.sub(r'VM([₀-₉]*)(?:,g)?', lambda m:'V<sub>M'+m[1]+(',g' if ',g' in m[0] else '')+'</sub>',s)
    s = re.sub(r'V<sub>(M,g)</sub>(\[x/Quine\])',r'V<sub>\1\2</sub>',s)
    s = re.sub(r'\b([apAx])i\b', r'\1<sub>i</sub>',s)
    s = re.sub(r'\bV(\d+)', lambda m:'V'+m[1].translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),s)
    return s

SECTION = {
    'Reconocimiento de argumentos': ('0.1', 'Reconocimiento de argumentos'),
    'La noción de validez': ('0.2', 'La noción de validez'),
    'Sintaxis': None, 'Forma lógica': None, 'Introducción': None,
    'Teoría': ('1.3.1','Semántica proposicional: teoría'),
    'Metateoría': ('1.3.2','Semántica proposicional: metateoría'),
    'Verdad en un modelo': ('2.3.1','Verdad en un modelo'),
    'Validez': ('2.3.2','Validez en primer orden'),
    'Un sistema deductivo para L': ('1.4','Deducción natural proposicional'),
    'Un sistema deductivo para Lₚₒ': ('2.4','Deducción natural de primer orden'),
}
SUBSTITUTIONS = [
 ('Axb','Acb',True), ('∀xAx','∀xAc',False), ('∃xAx','∃xAx',True), ('Axx','Acc',True),
 ('¬∃x(Fx ∧ Gx) → Gx','¬∃x(Fx ∧ Gx) → Gc',True),
 ('Fx ∧ Gx → Gx','Fx ∧ Gx → Gc',False),
 ('∃x∃y(Fxy ∨ Fyx) ∨ ∀xFx','∃x∃y(Fxy ∨ Fyx) ∨ ∀xFx',True),
 ('∃x∃y(Fxy ∨ Fyx) ∨ ∀xFx','∃x∃y(Fay ∨ Fyxc) ∨ ∀xFx',False),
 ('∀x∀y(Axy → Ayx) ∧ ¬Fx','∀x∀y(Axy → Ayx) ∧ ¬Fc',True),
 ('Fcx','Fcc',True), ('∀xFx → Gcc','∀xFx → Gcc',True)]

def tree(formula, depth=0):
    """Árbol constructivo como lista anidada accesible, sin líneas de dibujo perdidas."""
    label=formula.strip(); s=label
    if s.startswith('('):
        level=0; closing=-1
        for i,c in enumerate(s):
            level+=(c=='(')-(c==')')
            if level==0: closing=i;break
        if closing==len(s)-1:s=s[1:-1]
    level=0; children=[]
    for i,c in enumerate(s):
        level+=(c=='(')-(c==')')
        if level==0 and c in '∧∨→↔':children=[s[:i],s[i+1:]];break
    if not children and s.startswith('¬'):children=[s[1:]]
    return '    '*depth+'- '+label+'\n'+''.join(tree(c,depth+1) for c in children)

def truth_table(cols, rows):
    """Mantiene cada valor original; bloques de columnas comparten número de fila."""
    def render(head,data):
        return '\n'.join(['| '+' | '.join(c.replace('|','&#124;') for c in head)+' |',
                          '| '+' | '.join(['---']*len(head))+' |']+
                         ['| '+' | '.join(row)+' |' for row in data])
    if len(cols)<=8:return render(cols,rows)
    blocks=[]
    for start in range(0,len(cols),7):
        end=min(start+7,len(cols))
        blocks.append(f'**Tabla · columnas {start+1}–{end} de {len(cols)}.** La misma fila corresponde a la misma valuación en todos los bloques.\n\n'+
                      render(['Fila']+cols[start:end],[[str(n)]+row[start:end] for n,row in enumerate(rows,1)]))
    return '\n\n'.join(blocks)

TREES = {
 29: [('¬p\n\np','¬p'), ('(p ∨ q)\n\np q','(p ∨ q)')],
 30: [('p ∨ (¬p → q)\n\np (¬p → q)\n\n¬p q\n\np','p ∨ (¬p → q)'),
      ('p ∨ ¬(p → q)\n\np ¬(p → q)\n\n(p → q)\n\np q','p ∨ ¬(p → q)'),
      ('¬¬¬¬p\n\n¬¬¬p\n\n¬¬p\n\n¬p\n\np','¬¬¬¬p')],
 31: [('¬¬¬(¬p ∧ ¬p)\n\n¬¬(¬p ∧ ¬p)\n\n¬(¬p ∧ ¬p)\n\n(¬p ∧ ¬p)\n\n¬p ¬p\n\np p','¬¬¬(¬p ∧ ¬p)'),
      ('¬((q ∧ (r ∨ ¬p)) → s)\n\n((q ∧ (r ∨ ¬p)) → s)\n\n(q ∧ (r ∨ ¬p)) s\n\nq (r ∨ ¬p)\n\nr ¬p\n\np','¬((q ∧ (r ∨ ¬p)) → s)')],
 32: [('¬(p ∨ (q → (r ∨ (s ∧ s))))\n\n(p ∨ (q → (r ∨ (s ∧ s))))\n\np (q → (r ∨ (s ∧ s)))\n\nq (r ∨ (s ∧ s))\n\nr (s ∧ s)\n\ns s','¬(p ∨ (q → (r ∨ (s ∧ s))))')]
}

def convert():
    raw = subprocess.check_output(['pdftotext','-raw',str(PDF),'-']).decode()
    pages = raw.split('\f')[:80]
    doc = fitz.open(PDF)
    ASSETS.mkdir(parents=True, exist_ok=True)
    # Structural originals: arrows, trees, tables and proof dependencies.
    structural = {16,19,22,23,29,30,31,32,62} | set(range(39,45)) | set(range(53,60)) | set(range(75,79))
    for n in sorted(structural):
        doc[n-1].get_pixmap(matrix=fitz.Matrix(2,2)).save(ASSETS / f'pagina-{n:02d}.png')
    out = ['# Lógica I · Guía de ejercicios',
      '**Fuente de cátedra:** [PDF original](guia_de_ejercicios.pdf). Transcripción revisada: 07/09/2026. Se conserva la notación y también las erratas del original, señaladas en el [catálogo didáctico](../../ejercicios/guia_de_ejercicios/algoritmos.md#erratas-y-convenciones).',
      '**Cómo estudiar:** cada encabezado «Ejercicio …» tiene un comentario con ficha rápida, procedimiento y ejemplo. También podés leer/copiar el [catálogo completo de procedimientos](../../ejercicios/guia_de_ejercicios/algoritmos.md). Las explicaciones son apuntes de estudio, no parte del documento de cátedra.',
      '**Notación recuperada:** ¬ negación · ∧ conjunción · ∨ disyunción · → condicional · ↔ bicondicional · ⊨ consecuencia semántica · ⊢ derivabilidad · ⊣⊢ derivabilidad en ambos sentidos · ⊥ absurdo · ∀ universal · ∃ existencial. «ϕ ⊨», sin fórmula a la derecha, significa que ϕ es insatisfacible; no es un símbolo faltante.',
      '[Consignas](#pagina-3) · [Soluciones originales](#pagina-27) · [Convenciones de cátedra](#pagina-79)']
    section=''; part='0'; solutions=False; exercises=[]
    for page,s in enumerate(pages,1):
        s=clean(s)
        s=re.sub(r'\n?'+str(page)+r'\s*$', '',s).strip()
        if page==1:
            s=s.replace('Lógica I\nGuía de Ejercicios\n','')
        if page==2:
            toc=[('Argumentos en el lenguaje natural',3),('Reconocimiento de argumentos',3),('La noción de validez',6),('Lógica proposicional · Introducción',7),('LP · Sintaxis',7),('LP · Forma lógica',8),('LP · Semántica',10),('LP · Teoría',11),('LP · Metateoría',13),('LP · Deducción natural',14),('Primer orden · Introducción y sintaxis',17),('LPO · Forma lógica',19),('LPO · Verdad en un modelo',22),('LPO · Validez',25),('LPO · Deducción natural',26),('Soluciones',27),('Guía para el docente',79),('Referencias',80)]
            out.append('<span id="pagina-2"></span>\n\n<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">2</strong></p>\n\n## Índice\n\n| Sección | Página del PDF |\n| --- | --- |\n'+'\n'.join(f'| [{title}](#pagina-{n}) | {n} |' for title,n in toc))
            continue
        if page==3:
            s=s.replace('—b—','—✎—').replace('——','—🚲—')
        # Replace garbled text emitted by vector arrows with explicit relation extensions.
        if page==22:
            s=re.sub(r'Socrates //.*?(?=\(1\))','',s,flags=re.S)
            s=re.sub(r'\n1 //.*?(?=\(1\))','\n',s,flags=re.S)
        if page==23:
            s=re.sub(r'\nFrege //.*?(?=\(1\))','\n{⟨Frege, Husserl⟩, ⟨Frege, Russell⟩, ⟨Frege, Wittgenstein⟩, ⟨Russell, Wittgenstein⟩, ⟨Wittgenstein, Wittgenstein⟩}\n',s,flags=re.S)
            s=re.sub(r'\nP₁\n.*?(?=\(1\))','\n{⟨P₁, P₂⟩, ⟨P₁, P₃⟩, ⟨P₃, P₁⟩, ⟨P₃, P₂⟩, ⟨P₃, P₃⟩}\n',s,flags=re.S)
        if page in (19,62):
            start=s.index('ϕ [c/x]ϕ'); end=s.index('\n5.',start)
            table='\n| ϕ | Sustitución propuesta'+(' | Correcta' if page==62 else '')+' |\n| --- | ---'+(' | ---' if page==62 else '')+' |\n'
            table+='\n'.join('| '+a+' | '+b+(' | '+('Sí' if c else 'No') if page==62 else '')+' |' for a,b,c in SUBSTITUTIONS)+'\n'
            s=s[:start]+table+s[end:]
        if page==16:
            a=s.index('Itonk:\n'); b=s.index('\n7.',a)
            s=s[:a]+'\n| Regla | Se parte de | Se obtiene |\n| --- | --- | --- |\n| Itonk | ϕ | ϕ tonk ψ |\n| Etonk | ϕ tonk ψ | ψ |\n'+s[b:]
        lines=s.splitlines(); result=[]; buf=[]
        def flush():
            if buf:
                result.append(' '.join(buf));buf.clear()
        i=0
        while i<len(lines):
            t=lines[i].strip(); i+=1
            if not t or t=='b': flush();continue
            t=re.sub(r'\s+b$', '',t)
            if t=='Soluciones': solutions=True;part='0'
            if t=='Lógica Proposicional': part='1'
            if t=='Lógica de Predicados de Primer Orden': part='2'
            if t in SECTION or t in ('Lógica Proposicional','Lógica de Predicados de Primer Orden','Argumentos en el lenguaje natural','Soluciones','Guía para el docente','Referencias') or t.startswith('El lenguaje ') or t.startswith('Una semántica para '):
                flush()
                value=SECTION.get(t)
                if t=='Introducción':value=(part+'.1', 'Introducción')
                if t=='Sintaxis':value=(part+'.2.1','Sintaxis')
                if t=='Forma lógica':value=(part+'.2.2','Forma lógica')
                if value: section=value[0]; title=value[0]+' · '+value[1]
                else:title=t
                result.append('## '+('Soluciones · ' if solutions and t!='Soluciones' else '')+title)
                continue
            if t.startswith('| '): flush();result.append(t);continue
            # Tables keep one column per original truth-value column.
            if i<len(lines) and re.fullmatch(r'[01](?:\s+[01])+',lines[i].strip()):
                rows=[]
                while i<len(lines) and re.fullmatch(r'[01](?:\s+[01])+',lines[i].strip()):
                    rows.append(lines[i].split());i+=1
                cols=t.split()
                if all(len(row)==len(cols) for row in rows):
                    flush();result.append(truth_table(cols,rows));continue
                raise ValueError(f'Tabla no reconstruida en página {page}: {t!r}, {len(cols)} columnas / {len(rows[0])} valores')
            m=re.match(r'^(\d+)\.\s+(.*)',t)
            if not solutions and page>=3 and (m or (section=='0.2' and t.startswith('a Un argumento'))):
                flush();num=m[1] if m else 'a';body=m[2] if m else t[2:]
                key=section+'-'+num
                # Page 24 has duplicated numbered subitems, not new exercises.
                if (not m or int(num)<=8) and not (section=='2.3.1' and page==24 and num in ('1','2','3','4') and not re.search(r'Para cada',body)):
                    title=f'Ejercicio {section}.{num}'
                    exercises.append({'id':key,'title':title,'page':page,'section':section})
                    result.append(f'<span id="ej-{key}"></span>\n\n### {title}')
                    buf.append(body);continue
            if re.match(r'^(?:\d+[.)]|[a-zñ]\)|\(\d+\)|[IVX]+\.|Premisa:|Conclusión:|[MD]′?[₀-₉]*\s*=|I′?[₀-₉]*\(|[pqrstuvw]:)',t):
                flush()
                # Bold labels avoid Markdown silently renumbering source incisos/steps.
                t=re.sub(r'^(\d+[.)]|[a-zñ]\)|\(\d+\)|[IVX]+\.)\s*',r'**\1** ',t)
                buf.append(t);continue
            if t.startswith(('♠','•')):flush();buf.append('- '+t[1:].strip());continue
            if re.match(r'^\d{1,2}[A-ZÁÉÍÓÚÑ]',t):flush();buf.append(re.sub(r'^(\d+)',r'**Nota \1.** ',t));continue
            # Isolated formulas should not join the adjacent prose or next formula.
            if re.search('[¬∧∨→↔∀∃⊨⊢⊥]',t) and not re.search(r'[A-Za-zÁÉÍÓÚáéíóúñ]{5,}',t):
                flush();result.append(t);continue
            buf.append(t)
        flush()
        content='\n\n'.join(result)
        for flattened, formula in TREES.get(page,[]):
            if flattened not in content:raise ValueError(f'Árbol no localizado: página {page}, {formula}')
            content=content.replace(flattened,tree(formula).rstrip(),1)
        # A formula may be line-wrapped before its rule or valuation argument.
        content=re.sub(r'\n\n(?=(?:I[→¬∧∨∀∃]|E[→¬∧∨∀∃]|DN|Rep)\s+\d)', ' ',content)
        content=content.replace('</sub>\n\n(', '</sub>(')
        content=re.sub(r'\s+(\(\d+\)) (?=[¬∀∃A-Z])',r'\n\n**\1** ',content)
        # Natural-deduction rows: retain original numbering and references.
        if page in set(range(53,60)) | set(range(75,79)):
            content=re.sub(r'(\*\*\d+\.\*\*) ([a-zñ])\) (\d+)\. ',r'\1\n\n**\2)**\n\n**\3.** ',content)
            content=re.sub(r'(\*\*[a-zñ]\)\*\*) (\d+)\. ',r'\1\n\n**\2.** ',content)
            content=re.sub(r'\b([IE]) +(?=[→¬∧∨∀∃])',r'\1',content)
            chunks=content.split('\n\n'); formatted=[]; rows=[]
            def proof_flush():
                if rows:
                    formatted.append('| Línea | Fórmula | Regla / referencia |\n| --- | --- | --- |\n'+'\n'.join(rows));rows.clear()
            for chunk in chunks:
                proof=re.fullmatch(r'\*\*(\d+)\.\*\* (.+?)\s+((?:premisa|supuesto|[IE][→¬∧∨∀∃]|EFSQ|DN|Rep).*)',chunk)
                if proof:
                    if rows and int(proof[1])<=int(rows[-1].split('|')[1]):proof_flush()
                    rows.append('| '+proof[1]+' | '+proof[2].replace('|','&#124;')+' | '+proof[3]+' |')
                else: proof_flush();formatted.append(chunk)
            proof_flush();content='\n\n'.join(formatted)
        content=re.sub(r'(?<=\|)\n\n(?=\|)', '\n', content)
        out.append(f'<span id="pagina-{page}"></span>\n\n<p class="ocr-page" style="text-align:right"><strong style="color:#0072bb">{page}</strong></p>\n\n'+content)
        if page in structural:
            out.append(f'<details>\n<summary>Ver disposición original de la página {page} (árboles, tablas o demostraciones)</summary>\n\n![Página {page} del PDF original](.assets/guia_de_ejercicios_revisada/pagina-{page:02d}.png)\n\n</details>')
    MD.write_text('\n'.join(line.rstrip() for line in '\n\n'.join(out).splitlines())+'\n',encoding='utf-8')
    Path(__file__).with_name('ejercicios.json').write_text(json.dumps(exercises,ensure_ascii=False,indent=2)+'\n')
    print('Páginas:',len(pages),'Ejercicios:',len(exercises))

if __name__=='__main__': convert()
