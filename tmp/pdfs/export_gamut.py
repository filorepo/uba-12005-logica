import json, re, html, hashlib
from pathlib import Path
import markdown

root=Path(__file__).resolve().parents[2]
sources=[root/'bibliografia/teorico'/f'gamut_cap{i:02}.md' for i in range(1,8)]
metadata=[root/'.meta/bibliografia/teorico'/f'gamut_cap{i:02}.md.json' for i in range(1,8)]
text='\n'.join(p.read_text() for p in sources)
comments=[a for path in metadata for a in json.loads(path.read_text())['annotations'] if a['type']=='comment']
# Anchors occur in the book's table of contents as well: use the body occurrence.
for a in comments:
    hits=list(re.finditer(re.escape(a['quote'].strip()),text))
    assert hits, a['id']
    a['position']=hits[-1].start()
comments.sort(key=lambda a:a['position'])
out=root/'output/pdf'
out.mkdir(parents=True,exist_ok=True)
parts=[]
for i,a in enumerate(comments,1):
    maths=[]
    def stash(m):
        maths.append(m.group())
        return f'MATHPLACEHOLDER{len(maths)-1}END'
    # Protect math from Markdown escaping, especially backslash delimiters.
    body=re.sub(r'\$\$[\s\S]*?\$\$|\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|(?<!\$)\$(?!\$)[^\n$]+\$',stash,a['comment'])
    body=markdown.markdown(body,extensions=['tables','fenced_code','sane_lists'])
    for j,m in enumerate(maths): body=body.replace(f'MATHPLACEHOLDER{j}END',html.escape(m))
    parts.append(f'<section id="comment-{i}"><div class="eyebrow">COMENTARIO {i:02d} / {len(comments)}</div><div class="anchor">{html.escape(a["quote"].strip())}</div>{body}</section>')
toc=''.join(f'<li><a href="#comment-{i}">{html.escape(a["quote"].strip())}</a></li>' for i,a in enumerate(comments,1))
css='''
@page{size:A4;margin:18mm 18mm 20mm}*{box-sizing:border-box}
body{font-family:Arial,"Arial Unicode MS",sans-serif;color:#202b36;font-size:10.5pt;line-height:1.48;margin:0}
.cover{break-after:page;padding-top:25mm}.cover h1{font-size:30pt;color:#143a48}.cover p{font-size:12pt}.toc{font-size:10pt;line-height:1.75;padding-left:20px}
section{break-before:page}.eyebrow{font-size:9pt;letter-spacing:1.5px;color:#527681}.anchor{font-size:11pt;border-bottom:2px solid #527681;padding:7px 0 12px;margin-bottom:18px}
h1{font-size:17pt}h2{font-size:14pt}h3{font-size:12pt}h4,h5,h6{font-size:11pt}h1,h2,h3,h4,h5,h6{color:#143a48;line-height:1.25;break-after:avoid;margin:18px 0 8px}
p{margin:8px 0;orphans:3;widows:3}li{margin:4px 0}a{color:#195c74;text-decoration:none}hr{border:0;border-top:1px solid #d6e0e4;margin:16px 0}
blockquote{margin:10px 0;padding:4px 12px;border-left:3px solid #739da5;background:#f2f6f7;break-inside:avoid}
table{border-collapse:collapse;width:100%;font-size:9.2pt;margin:12px 0;table-layout:auto}th,td{border:1px solid #cbd8de;padding:6px 8px;text-align:left}th{background:#e6eef1;color:#143a48}thead{display:table-header-group}tr{break-inside:avoid}
pre{font-family:"Menlo",monospace;font-size:9pt;line-height:1.38;background:#f4f6f7;border:1px solid #dce3e6;border-radius:4px;padding:10px;white-space:pre;break-inside:avoid;margin:12px 0}code{font-family:"Menlo",monospace;font-size:.92em}pre code{font-size:inherit}
.katex{font-size:1.05em}.katex-display{margin:12px 0;break-inside:avoid}
'''
page='<!doctype html><html lang="es"><meta charset="utf-8"><title>Gamut - Comentarios de estudio</title><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"><style>'+css+'</style><body><div class="cover"><div class="eyebrow">LÓGICA · UBA · APUNTES PERSONALES</div><h1>Gamut<br>Comentarios de estudio</h1><p>Introducción a la lógica</p><p>19 comentarios completos, en el orden del documento.<br>Compilación del 17 de septiembre de 2026.</p><h2>Contenido</h2><ol class="toc">'+toc+'</ol></div>'+''.join(parts)+'''<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script><script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script><script>
window.mathErrors=[];
renderMathInElement(document.body,{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false},{left:'$',right:'$',display:false}],throwOnError:false,errorCallback:(m)=>mathErrors.push(m)});
window.ready=true;
</script></body></html>'''
(root/'tmp/pdfs/gamut.html').write_text(page)
(out/'gamut_comentarios.md').write_text('# Gamut — Comentarios de estudio\n\n'+'\n\n---\n\n'.join(a['comment'] for a in comments))
(root/'tmp/pdfs/manifest.json').write_text(json.dumps({'count':len(comments),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'metadata_sha256':hashlib.sha256(meta.read_bytes()).hexdigest(),'comments':[{'id':a['id'],'quote':a['quote'],'position':a['position']} for a in comments]},ensure_ascii=False,indent=2))
print('Exported',len(comments),'comments')
