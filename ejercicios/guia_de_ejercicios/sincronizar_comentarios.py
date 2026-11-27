"""Publica fichas como comentarios del viewer sin reemplazar aportes del estudiante.

python3 ejercicios/guia_de_ejercicios/sincronizar_comentarios.py [--check]
Si una ficha generada fue editada desde el viewer, aborta sin escribir nada.
Resolver la diferencia manualmente; no hay opción --force que borre esa edición.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import re
import uuid

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SOURCE='bibliografia/practica/guia_de_ejercicios.md'
TARGET=ROOT/'.meta'/f'{SOURCE}.json'
MANIFEST=HERE/'comentarios_generados.json'
NAMESPACE=uuid.UUID('1536788f-f8f3-41ea-98d3-012005010054')

def sha(text):return hashlib.sha256(text.encode()).hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true');args=parser.parse_args()
    catalog=(HERE/'algoritmos.md').read_text()
    inventory=json.loads((HERE/'ejercicios.json').read_text())
    parts=re.split(r'^## ([\d.]+-[\da-z]+) \| ([^\n]+)\n',catalog,flags=re.M)
    fichas={parts[i]:(parts[i+1],parts[i+2].strip()) for i in range(1,len(parts),3)}
    assert list(fichas)==[e['id'] for e in inventory]
    data=json.loads(TARGET.read_text()) if TARGET.exists() else {'version':1,'source':SOURCE,'annotations':[]}
    assert data['source']==SOURCE
    old=json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    entries={a['id']:a for a in data['annotations']}
    now=datetime.now(timezone.utc).isoformat()
    manifest={}; changed=False; source=(ROOT/SOURCE).read_text()
    for ex in inventory:
        key=ex['id']; title,body=fichas[key]
        identifier=str(uuid.uuid5(NAMESPACE,key))
        # The exact heading is a stable, unique plain-text annotation anchor.
        assert source.count('### '+ex['title']+'\n')==1
        comment=body+'\n\n---\n\nApunte de estudio · '+ex['title']+' · '+title+'. [Catálogo completo](#/12005/ejercicios/guia_de_ejercicios/algoritmos.md) · [Fuente PDF](#/12005/bibliografia/practica/guia_de_ejercicios.pdf) · [Gamut: cap. 4](#/12005/bibliografia/teorico/gamut_introduccion_a_la_logica.md#capitulo-4) · [Erratas y convenciones](#/12005/ejercicios/guia_de_ejercicios/algoritmos.md#erratas-y-convenciones).'
        existing=entries.get(identifier)
        if existing and existing.get('comment')!=comment:
            if old.get(key,{}).get('sha256')!=sha(existing.get('comment','')):
                raise RuntimeError(f'Comentario {key} editado por el usuario; integrar manualmente. No se escribió ningún archivo.')
        if not existing:
            existing={'id':identifier,'type':'comment','quote':ex['title'],'prefix':'','suffix':'','created':now}
            data['annotations'].append(existing);changed=True
        if existing.get('comment')!=comment:
            existing.update(comment=comment,updated=now);changed=True
        assert existing['quote']==ex['title'],f'Ancla modificada por el usuario: {key}'
        manifest[key]={'id':identifier,'sha256':sha(comment)}
    if args.check:
        assert not changed,'Los comentarios no están sincronizados con el catálogo'
        assert manifest==old,'Manifest desactualizado'
        print('54 comentarios presentes y sincronizados; comprobación sin escritura.');return
    if changed:
        TARGET.parent.mkdir(parents=True,exist_ok=True)
        pending=TARGET.with_suffix('.json.pending')
        pending.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');pending.replace(TARGET)
    MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(f'54 fichas sincronizadas. Total de anotaciones: {len(data["annotations"])}. Sin borrar anotaciones ajenas.')

if __name__=='__main__':main()
