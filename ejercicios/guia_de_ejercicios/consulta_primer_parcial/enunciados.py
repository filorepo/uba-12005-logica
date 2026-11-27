"""Integrate complete source questions without changing the approved solutions.

The authoritative transcription retains malformed expressions deliberately.
Page furniture and footnote markers are removed, not exercise restrictions.
This layer survives regeneration of the solution Markdown files.
"""
from pathlib import Path
import re, json, html
import markdown
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / 'bibliografia/practica/guia_de_ejercicios.md'
HEADERS = {
    '0.1-1':'e011','0.1-2':'e012','0.2-a':'e02',
    '1.1-1':'e111','1.1-2':'e112','1.2.1-1':'e121',
    **{f'1.2.2-{i}':f'e122{i}' for i in range(1,6)},
    **{f'1.3.1-{i}':f'e131{i}' for i in range(1,9)},
    **{f'1.3.2-{i}':f'e132{i}' for i in range(1,4)},
    **{f'1.4-{i}':f'e14{i}' for i in range(1,8)},
}
ACTIVITIES = {('1.3.1-1','o'):'taut-tablas',
              ('1.3.1-3','k'):'taut-validez',
              ('1.3.1-6','f'):'taut-valores'}
FOOTNOTES = {
    ('0.1-1','a'):[1],('0.1-1','b'):[2],('0.1-1','c'):[3],('0.1-1','d'):[4],
    ('0.1-2','a'):[5],('0.1-2','b'):[6],('0.1-2','c'):[7,8],
    ('0.1-2','d'):[9],('0.1-2','e'):[10],('0.1-2','f'):[11],
    ('0.1-2','g'):[12],('0.1-2','h'):[13,14,15],('0.1-2','i'):[16],
    ('1.2.1-1',None):[17],('1.3.2-1','a'):[18],
    ('1.4-4',None):[19],('1.4-6','a'):[20],('1.4-6','b'):[21],
}

def normalized(value):
    text = BeautifulSoup(markdown.markdown(value, extensions=['tables']), 'html.parser').get_text()
    return re.sub(r'\s+', '', html.unescape(text)).replace('–','-').replace('—','-').replace('‑','-')

def read_source():
    raw = SOURCE.read_text()
    notes = dict(re.findall(r'^\*\*Nota (\d+)\.\*\* (.*)$', raw, re.M))
    notes['9'] = 'Kant, Crítica de la Razón Pura.'
    notes['10'] = 'Kant, Crítica de la Razón Pura (ibidem).'
    # Repair the transcription's evident typographic slip in this explanatory note.
    notes['19'] = 'Escribimos ϕ ⊣⊢ ψ para indicar que existe una derivación de ψ a partir de ϕ y viceversa.'
    clean = re.sub(r'^\*\*Nota \d+\.\*\* .*$', '', raw, flags=re.M)
    clean = re.sub(r'<span id="pagina-\d+"></span>|<p class="ocr-page"[^\n]*</p>', '', clean)
    clean = re.sub(r'<details>.*?</details>', '', clean, flags=re.S)
    corpus = {}
    for key in HEADERS:
        block = clean.split(f'<span id="ej-{key}"></span>',1)[1].split('<span id="ej-',1)[0]
        block = re.split(r'^## ', block, maxsplit=1, flags=re.M)[0]
        block = re.sub(r'^### Ejercicio [^\n]+\n', '', block, flags=re.M).strip()
        parts = re.split(r'^\*\*([a-zñ]|\d+)\)\*\* ', block, flags=re.M)
        general = parts[0].strip()
        # The final b is a stray OCR glyph; the printed dictionary is unambiguous.
        if key == '1.2.2-2':
            general = 'Dado el siguiente diccionario:\n\np: Saco más de 4; q: Apruebo el examen.\n\nFormalice los siguientes enunciados.'
        items = {parts[i]: parts[i+1].strip() for i in range(1,len(parts),2)}
        def clean_refs(text, label):
            for n in FOOTNOTES.get((key,label),[]):
                text = re.sub(rf'(?<=[.?!;—]){n}(?!\d)', '', text)
            # Rejoin text split solely by original PDF pagination.
            if key in {'0.1-1','0.1-2'} and label is not None:
                return re.sub(r'\s+', ' ', text).strip()
            return re.sub(r'\n{3,}', '\n\n', text).strip()
        general = clean_refs(general, None)
        items = {label: clean_refs(text,label) for label,text in items.items()}
        corpus[key] = {'general':general,'items':items}
    return corpus, notes

def body(card):
    return '\n'.join(card['body'])

def put(card, text):
    card['body'] = text.splitlines()

def question(text, label=None):
    title = f'Enunciado {label})' if label else 'Consigna original'
    # Separate blocks preserve sensible page breaks for very long passages.
    return f'**{title}.** {text}\n\n'

def augment(cards):
    corpus, notes = read_source()
    # Give each lengthy philosophical passage its own local question + answer.
    expanded = []
    for card in cards:
        if card['id'] not in {'e011','e012a','e012b','e012c'}:
            expanded.append(card); continue
        chunks = re.split(r'(?=^\*\*[a-i] ·)', body(card), flags=re.M)
        if chunks[0].strip():
            put(card, chunks[0]); expanded.append(card)
        for chunk in chunks[1:]:
            label = re.match(r'\*\*([a-i])',chunk).group(1)
            prefix = '0.1.1' if card['id']=='e011' else '0.1.2'
            expanded.append({**card, 'id':f'{card["id"]}-texto-{label}',
                             'title':f'{prefix} {label} · Fragmento y resolución',
                             'body':chunk.splitlines()})
    cards = expanded
    by_id = {c['id']:c for c in cards}
    report = []
    for key, entry in corpus.items():
        header_id = HEADERS[key]
        header = by_id[header_id]
        group_cards = [c for c in cards if c['title'].startswith(key.replace('-','.'))]
        assert header in group_cards, (key,header_id)
        general = entry['general']
        put(header, question(general) + body(header))
        for n in FOOTNOTES.get((key,None),[]):
            put(header, question(general) + f'**Nota de la consigna.** {notes[str(n)]}\n\n' + body(header)[len(question(general)):])
        report.append({'exercise':key,'item':'consigna','card':header_id,'text':general})

        for label, original in entry['items'].items():
            item_notes = FOOTNOTES.get((key,label),[])
            note_text = ' '.join(notes[str(n)] for n in item_notes)
            candidates = group_cards
            if (key,label) in ACTIVITIES:
                candidates = [by_id[ACTIVITIES[key,label]]]
            # Full formula/enunciado already printed: retain, avoiding duplication.
            found = next((c for c in candidates if normalized(original) in normalized(body(c))),None)
            if found is not None:
                if note_text:
                    put(found, body(found)+f'\n\n**Nota de la consigna.** {note_text}')
                report.append({'exercise':key,'item':label,'card':found['id'],'text':original,'action':'already complete'})
                continue

            target = None
            # Replace the abbreviated question cells, preserving every solution cell.
            for c in candidates:
                pattern = rf'^(\|\s*){re.escape(label)}(?:[ .·/])[^|]*(\|.*)$'
                m = re.search(pattern,body(c),re.M)
                if m and key in {'0.2-a','1.1-1','1.1-2','1.3.1-2','1.3.1-4'}:
                    text = original
                    if key=='1.1-2' and label=='c':
                        text = f'**c / 3.** {original}<br>**d / 4.** {entry["items"]["d"]}'
                    elif key=='1.1-2':
                        text = f'**{label} / {"abcdefgh".index(label)+1}.** {text}'
                    else:
                        text = f'**{label}).** {text}'
                    text = text.replace('|','&#124;').replace('\n',' ')
                    put(c,body(c)[:m.start()]+'| '+text+' '+m.group(2)+body(c)[m.end():])
                    target=c; break
            if target is None and key != '1.4-5':
                # Existing answer labels are stable even for grouped solution cards.
                for c in candidates:
                    m = re.search(rf'^\*\*{re.escape(label)}[. ·]',body(c),re.M)
                    if m:
                        insertion = question(original,label)
                        if note_text:
                            insertion += f'**Fuente / nota.** {note_text}\n\n'
                        put(c,body(c)[:m.start()]+insertion+body(c)[m.start():])
                        target=c; break
            if target is None and key.startswith('1.4-'):
                n = key.rsplit('-',1)[1]
                ident = f'dn-{n}{label.replace("ñ","nn")}i' if n in {'1','3','4','5'} else f'e146{label}'
                target = by_id[ident]
                put(target, question(original,label)+(f'**Nota de la consigna.** {note_text}\n\n' if note_text else '')+body(target))
            if target is None and (key,label) in ACTIVITIES:
                target = candidates[0]
                put(target,question(original,label)+body(target))
            if target is None:
                raise ValueError(f'No local placement for {key} {label}: {original}')
            report.append({'exercise':key,'item':label,'card':target['id'],'text':original,'action':'completed'})

    # An index-independent audit makes omissions fail the build immediately.
    combined = normalized('\n\n'.join(body(c) for c in cards))
    for record in report:
        assert normalized(record['text']) in combined, record
    # 1.4.7 is one fixed question without a lettered subitem.
    fixed = 1 + sum(1 for r in report if r['item']!='consigna' and (r['exercise'],r['item']) not in ACTIVITIES)
    assert len(corpus)==29 and fixed==255, (len(corpus),fixed)
    assert all(normalized(notes[str(n)]) in combined for n in range(1,22))
    for c in cards:
        put(c,body(c).replace('Nº y afirmación abreviada','Nº y enunciado').replace('| Inciso y premisas |','| Inciso y enunciado |'))
    (HERE/'enunciados_verificados.json').write_text(json.dumps({
        'source':str(SOURCE),'groups':len(corpus),'fixed_items':fixed,
        'online_activities':4,'all_questions_present':True,'cards':len(cards),
        'notes':21,'records':report,
    },ensure_ascii=False,indent=2))
    return cards
