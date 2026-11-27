"""Compone las expresiones matemáticas del HTML; conserva el texto editorial fuente."""
import re
from bs4 import BeautifulSoup, NavigableString
from formato_formulas import latex_formula, tex_markup

# Evitar que una palabra castellana se interprete como un predicado ternario.
WORDS=set('Al Es Da Va Bajo Bien Brod Cada Como Con Dalo Dar De Deja Del Dice Dos Duke El En Esa Esas Ese Eso Esta Este Esto Gene Hay Juan Kent La Lane Las Leer Lo Los Luna Max Meta Moby Dick Fila Dado Dale Ana Ada Lila Ave Aves Nada No Para Paso Pero Por Que Ren Rep Rojo Roma Se Sea Ser Si Sin Sino Son Su Sus Toby Toda Todo Tres Tu Un Una Usar Vos Ya Yo'.split())
ATOM=r'(?<![A-Za-záéíóúñ])[A-Z][a-z₀₁₂₃₄₅₆₇₈₉0-9]{1,3}(?![A-Za-záéíóúñ])'
ATOM=r'(?![MECAB][0-9]{1,2}\b)'+'(?!(?:'+'|'.join(sorted(WORDS,key=len,reverse=True))+r')\b)'+ATOM
TOKEN=rf'(?:[IE][∀∃∧∨→¬]|Vₘ|{ATOM}|(?<![A-Za-záéíóúñ])[A-Za-zΓℕ](?![A-Za-záéíóúñ])|[0-9₀₁₂₃₄₅₆₇₈₉]+|[∀∃¬∧∨→↔⊢⊣⊨⊭⊥∈∉∅⊆≤≥≠↦]|[(){{}}\[\],=<>+·/′])'
RUN=re.compile(rf'{TOKEN}(?:[ \t]*{TOKEN})*')
MARK=re.compile(r'[∀∃¬∧∨→↔⊢⊣⊨⊭⊥∈∉∅⊆≤≥≠↦=<>+]|(?:I|g|f)\(|Vₘ|\[[a-z]/[a-z]\]')

def math_runs(text):
    # Separar conectores castellanos, incluso al principio o final del tramo.
    def fragment(start,end):
        while start<end and text[start] in ' ,\t':start+=1
        return re.compile(r'.+',re.S).match(text,start,end) if start<end else None
    operators='=<>+·/∈∉⊆≤≥≠↦∧∨→↔'
    for match in RUN.finditer(text):
        start=match.start()
        for join in re.finditer(r'(?<!\S)[yoae](?!\S)',match.group()):
            left=match.group()[:join.start()].rstrip()
            right=match.group()[join.end():].lstrip()
            if (not left or left[-1] not in operators) and (not right or right[0] not in operators):
                part=fragment(start,match.start()+join.start())
                if part:yield part
                start=match.start()+join.end()
        part=fragment(start,match.end())
        if part:yield part

def convert_chunk(text):
    text=re.sub(r'([∀∃][a-z])(?=[A-Z∀∃¬(])',r'\1 ',text)
    result=[];end=0
    for m in math_runs(text):
        raw=m.group().rstrip();suffix=''
        # Puntuación que pertenece a la oración, no a la expresión.
        while raw and raw[-1] in ',':suffix=raw[-1]+suffix;raw=raw[:-1].rstrip()
        if not raw or raw in {'Es','es','a','y','o'}:continue
        significant=bool(MARK.search(raw) or re.search(ATOM,raw))
        if not significant:continue
        result.append(text[end:m.start()]);result.append(('math',latex_formula(raw)));result.append(suffix)
        end=m.start()+len(m.group().rstrip())
    result.append(text[end:]);return result

def convert_text(text):
    if re.match(r'^(?:F(?:-base-\d+|\d+)|EV(?:-base|\d+)|(?:CL|CO|CM|DN)\d+)(?: · |$)',text):return [text]
    label=re.match(r"^((?:[FVLSMD][0-9][A-Za-z0-9ñ-]*|SV[0-9][a-z]*) · )",text)
    if label:return [label[1]]+convert_text(text[label.end():])
    # Las etiquetas de reglas no absorben artículos ni conjunciones de la prosa.
    result=[];end=0
    for m in re.finditer(r'(?<![A-Za-záéíóúñ])[IE][∀∃∧∨→¬]',text):
        result.extend(convert_chunk(text[end:m.start()]))
        result.append(('math',latex_formula(m.group())))
        end=m.end()
    result.extend(convert_chunk(text[end:]))
    return result

def typeset(soup):
    count=0
    for node in list(soup.find_all(string=True)):
        if not isinstance(node,NavigableString):continue
        if any(p.name in ('style','script','code','pre') or 'tex-math' in p.get('class',[]) for p in node.parents):continue
        pieces=convert_text(str(node))
        if not any(isinstance(x,tuple) for x in pieces):continue
        for piece in pieces:
            if isinstance(piece,tuple):
                fragment=BeautifulSoup(tex_markup(piece[1]),'html.parser')
                node.insert_before(fragment);count+=1
            elif piece:node.insert_before(NavigableString(piece))
        node.extract()
    # Impedir que los dos puntos de un diccionario o la puntuación queden solos.
    for formula in list(soup.select('.tex-math:not(.display)')):
        if formula.parent.get('class')==['math-punct']:continue
        tail=formula.next_sibling
        if isinstance(tail,NavigableString) and tail and str(tail)[0] in ',:;.!?':
            punct=re.match(r'[,;:.!?]+',str(tail))[0]
            wrapper=soup.new_tag('span',attrs={'class':'math-punct'})
            formula.wrap(wrapper);wrapper.append(punct)
            tail.replace_with(NavigableString(str(tail)[len(punct):]))
    return count

def typeset_trees(soup):
    for pre in list(soup.find_all('pre')):
        tree=soup.new_tag('div',attrs={'class':'syntax-tree'})
        for line in pre.get_text().splitlines():
            row=soup.new_tag('div',attrs={'class':'tree-row'})
            match=re.match(r'([│├└─ \t]*)(.*)',line)
            branch=soup.new_tag('span',attrs={'class':'tree-branch'})
            branch.string=match[1];row.append(branch)
            content=soup.new_tag('span',attrs={'class':'tree-content'})
            content.string=match[2];row.append(content);tree.append(row)
        pre.replace_with(tree)
    typeset(soup)
