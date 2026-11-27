from pathlib import Path
import asyncio
import base64
import collections
import html as html_lib
import json
import math
import os
import re
import sys
import unicodedata

import fitz
import markdown
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = BASE.parents[2]
OUT = ROOT / "output" / "pdf"
OUT.mkdir(parents=True, exist_ok=True)
NAME = "seleccion_resuelta_lpo_para_parcial"
TITLE = "Lógica: selección resuelta de LPO para el parcial"
FILES = ["inicio.md", "introduccion.md", "formalizacion.md", "modelos.md", "modelos_extra.md", "clasificacion.md", "conjuntos.md", "validez.md", "deduccion.md"]

sys.path.insert(0, str(BASE))
from formato_formulas import tex_markup
from tipografia import typeset, typeset_trees

KATEX = BASE / ".assets" / "katex"
katex_js = (KATEX / "katex.min.js").read_text()
katex_css = (KATEX / "katex.min.css").read_text()


def embed_katex_font(match):
    block = match.group(0)
    found = re.search(r"url\((fonts/[^)]+\.woff2)\)", block)
    if not found:
        return block
    data = base64.b64encode((KATEX / found.group(1)).read_bytes()).decode()
    return f'src:url(data:font/woff2;base64,{data}) format("woff2");'


katex_css = re.sub(r"src:[^;]+;", embed_katex_font, katex_css)
font_css = []
for family, filename in [("Texto", "STIXTwoText.ttf"), ("Simbolos", "STIXTwoMath.otf")]:
    path = Path("/System/Library/Fonts/Supplemental") / filename
    data = base64.b64encode(path.read_bytes()).decode()
    font_css.append(f"@font-face{{font-family:{family};src:url(data:font/ttf;base64,{data});}}")

CSS = katex_css + "".join(font_css) + r'''
@page{size:A4;margin:14mm 15mm 17mm 15mm}
*{box-sizing:border-box}html{background:#fff;color:#202124}body{font-family:Texto,Simbolos,serif;font-size:10.5pt;line-height:1.38;margin:0}
h1,h2,h3,h4{font-family:Arial,Simbolos,sans-serif;line-height:1.18;break-after:avoid;color:#24313a}h1{font-size:20pt;margin:0 0 12pt}h2{font-size:13pt;margin:17pt 0 7pt;padding:6pt 8pt;background:#edf1f3;border-left:3pt solid #526879}h3{font-size:11.2pt;margin:13pt 0 5pt}h4{font-size:10.8pt;margin:10pt 0 4pt}
p{margin:0 0 7pt;orphans:3;widows:3}ul,ol{margin:5pt 0 9pt;padding-left:20pt}li{margin-bottom:4pt}a{color:#23485d;text-decoration:none}strong{font-weight:bold}
.doc{break-before:page}.doc:first-of-type{break-before:auto}.doc h1{padding-top:0}.toc{break-before:page;break-after:page}.toc-grid{columns:2;column-gap:18pt}.toc-section,.toc-item{display:flex;justify-content:space-between;gap:8pt;break-inside:avoid;border-bottom:.4pt dotted #a8b4bb}.toc-section{column-span:all;font:700 11pt Arial;margin:9pt 0 4pt;padding:4pt 0}.toc-item{font:9pt Arial;padding:3pt 0}.toc-page{min-width:18pt;text-align:right}
.formula-display{margin:8pt 0 10pt;padding:7pt 9pt;border-left:2pt solid #7a8f9a;background:#f6f8f8;break-inside:avoid}.tex-math:not(.display){display:inline-block;vertical-align:baseline}.katex{font-size:1.05em}.formula-display .katex{font-size:1.12em}.katex-display{margin:1pt 0;text-align:left}.katex-display>.katex{text-align:left;white-space:nowrap}
table{border-collapse:collapse;width:100%;font-size:9.35pt;line-height:1.22;margin:7pt 0 10pt}thead{display:table-header-group}tr{break-inside:avoid}th,td{border:.5pt solid #c2cbd0;padding:3.5pt 5pt;vertical-align:top}th{background:#e8edef;text-align:left}tr:nth-child(even) td{background:#fafbfb}table.proof th:first-child,table.proof td:first-child{width:7%;text-align:center}table.proof th:nth-child(2),table.proof td:nth-child(2){width:53%;font-size:10.2pt}table.proof th:nth-child(3),table.proof td:nth-child(3){width:27%}table.proof th:nth-child(4),table.proof td:nth-child(4){width:13%;text-align:center}
.referencia{font:8.2pt Arial;color:#66737b}.exercise-prompt{break-after:avoid}.callout{padding:8pt 10pt;background:#f3f5f5;border-left:2pt solid #899aa3;break-inside:avoid}.syntax-tree,pre{font-family:Menlo,Simbolos,monospace;font-size:8.3pt;white-space:pre-wrap;background:#f2f4f4;padding:8pt;break-inside:avoid}
.model-diagram{break-inside:avoid;margin:8pt 0 12pt;padding:7pt 9pt 5pt;border:1pt solid #ccd5d9;border-radius:5pt;background:#fbfcfc}.model-diagram-title{font:700 9pt Arial;color:#52616a;margin-bottom:3pt}.model-diagram svg{display:block;width:100%;height:auto;max-height:250pt}.node{fill:#fff;stroke:#263844;stroke-width:2}.node-label{font:700 15px Arial;fill:#15242c;text-anchor:middle}.node-meta{font:11px Arial;fill:#48606d;text-anchor:middle}.edge{fill:none;stroke:#2b5267;stroke-width:2.1}.edge-label{font:10px Arial;fill:#2b5267}.model-note{font:8.5pt Arial;color:#5a6870;margin-top:2pt}.matrix-source{display:none}
blockquote{margin:9pt 0;padding:8pt 11pt;background:#f1f3f4;border-left:3pt solid #6d7f88;break-inside:avoid}.page-break{break-before:page}.title-main{font-size:24pt;margin-bottom:6pt}.edition{font:10pt Arial;color:#5b6971;margin-bottom:16pt}
@media screen{body{max-width:210mm;padding:18mm;margin:auto;box-shadow:0 0 10px #ddd}}
/* Edición compacta: la consulta conceptual y semántica usa dos columnas;
   las demostraciones conservan el ancho completo para que las reglas sigan legibles. */
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]){column-count:2;column-gap:8mm;column-rule:.35pt solid #d8dee1;font-size:9pt;line-height:1.29}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"])>h1{column-span:all;font-size:17pt;margin-bottom:8pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) h2{font-size:10.8pt;margin:10pt 0 4pt;padding:4.5pt 6pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) h3{font-size:9.65pt;margin:8pt 0 3pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) p{margin-bottom:4pt;orphans:2;widows:2}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) ol,.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) ul{margin:3pt 0 5pt;padding-left:15pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) li{margin-bottom:2pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .formula-display{margin:4pt 0 5pt;padding:4pt 6pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .formula-display .katex{font-size:.9em}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .model-diagram{margin:4pt 0 6pt;padding:4pt 5pt 3pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .model-diagram svg{max-height:130pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .model-diagram-title{font-size:7.8pt}.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .model-note{font-size:7.1pt}
.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) blockquote,.doc:not([data-source="inicio.md"]):not([data-source="deduccion.md"]) .callout{padding:4pt 6pt;margin:4pt 0}
[data-source="deduccion.md"]{font-size:9.75pt;line-height:1.3}
[data-source="deduccion.md"] h1{font-size:18pt}[data-source="deduccion.md"] h2{font-size:11.5pt;margin-top:12pt}[data-source="deduccion.md"] h3{font-size:10.1pt;margin-top:9pt}
[data-source="deduccion.md"] p{margin-bottom:4pt}[data-source="deduccion.md"] ol{margin:3pt 0 5pt}[data-source="deduccion.md"] li{margin-bottom:2pt}
[data-source="deduccion.md"] table{font-size:8.9pt;margin:4pt 0 6pt}[data-source="deduccion.md"] th,[data-source="deduccion.md"] td{padding:2.5pt 3.8pt}
[data-source="deduccion.md"] table.proof th:nth-child(2),[data-source="deduccion.md"] table.proof td:nth-child(2){font-size:9.35pt}
'''


def clean_token(value: str) -> str:
    value = re.sub(r"\\text\{([^{}]+)\}", r"\1", value)
    value = value.replace("\\,", " ").replace("{", "").replace("}", "")
    value = re.sub(r"\\[a-zA-Z]+", "", value)
    return re.sub(r"\s+", " ", value).strip(" ,&\\")


def parse_model(tex: str):
    flat = tex.replace("\\[3pt]", " ")
    domain_match = re.search(r"D\s*&?=\s*\\lbrace(.*?)\\rbrace", flat, re.S)
    if not domain_match:
        return None
    domain = [clean_token(x) for x in domain_match.group(1).split(",") if clean_token(x)]
    if not domain or len(domain) > 7:
        return None
    constants = collections.defaultdict(list)
    unary = collections.defaultdict(list)
    relations = []
    # Cada interpretación comienza en un renglón I(...)=...; los renglones
    # que empiezan con & continúan la misma extensión (caso de relaciones largas).
    raw_lines = re.split(r"\\\\(?:\[3pt\])?", tex)
    entries = []
    index = 0
    while index < len(raw_lines):
        line = raw_lines[index].replace("\\begin{aligned}", "").replace("\\end{aligned}", "").strip()
        match = re.match(r"I\(([^)]+)\)\s*&?=\s*(.*)", line, re.S)
        if not match:
            index += 1
            continue
        symbol, value = clean_token(match.group(1)), match.group(2)
        while index + 1 < len(raw_lines) and raw_lines[index + 1].lstrip().startswith("&"):
            index += 1
            value += " " + re.sub(r"^\s*&(?:\\quad)?\s*", "", raw_lines[index])
        entries.append((symbol, value))
        index += 1
    relation_declared = any(symbol == "R" for symbol, _ in entries)
    relation_nonempty = any(symbol == "R" and "emptyset" not in value for symbol, value in entries)
    for symbol, value in entries:
        if symbol == "R":
            if "emptyset" in value:
                continue
            pair_patterns = [
                r"\\langle\s*([^,]+),\s*(.*?)\\rangle",
                r"\((\\text\{[^}]+\}|[^,()]+),\s*(\\text\{[^}]+\}|[^,()]+)\)",
            ]
            for pattern in pair_patterns:
                for left, right in re.findall(pattern, value, re.S):
                    a, b = clean_token(left), clean_token(right)
                    if a in domain and b in domain and (a, b) not in relations:
                        relations.append((a, b))
            continue
        set_match = re.search(r"\\lbrace(.*?)\\rbrace", value, re.S)
        if "emptyset" in value:
            unary[symbol] = []
        elif set_match:
            unary[symbol] = [clean_token(x) for x in set_match.group(1).split(",") if clean_token(x)]
        else:
            target = clean_token(value)
            if target in domain:
                constants[target].append(symbol)
    if relation_nonempty and not relations:
        raise ValueError(f"No se pudieron leer los pares de I(R): {tex}")
    return domain, constants, unary, relations, relation_declared


def diagram_svg(model, serial: int) -> str:
    domain, constants, unary, relations, relation_declared = model
    width, height = 520, 275
    cx, cy = width / 2, 125
    radius = 78 if len(domain) <= 3 else 98
    points = {}
    for index, item in enumerate(domain):
        angle = -math.pi / 2 + 2 * math.pi * index / len(domain)
        points[item] = (cx + radius * math.cos(angle), cy + radius * math.sin(angle))
    marker = f"arrow-{serial}"
    parts = [f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="Diagrama del modelo"><defs><marker id="{marker}" markerWidth="8" markerHeight="8" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#2b5267"/></marker></defs>']
    relation_set = set(relations)
    for left, right in relations:
        x1, y1 = points[left]
        x2, y2 = points[right]
        if left == right:
            parts.append(f'<path class="edge" marker-end="url(#{marker})" d="M {x1-13:.1f} {y1-16:.1f} C {x1-52:.1f} {y1-64:.1f}, {x1+52:.1f} {y1-64:.1f}, {x1+13:.1f} {y1-16:.1f}"/>')
        else:
            dx, dy = x2 - x1, y2 - y1
            dist = max(math.hypot(dx, dy), 1)
            ux, uy = dx / dist, dy / dist
            start_x, start_y = x1 + ux * 22, y1 + uy * 22
            end_x, end_y = x2 - ux * 25, y2 - uy * 25
            if (right, left) in relation_set:
                nx, ny = -uy * 12, ux * 12
                mid_x, mid_y = (start_x + end_x) / 2 + nx, (start_y + end_y) / 2 + ny
                path = f"M {start_x:.1f} {start_y:.1f} Q {mid_x:.1f} {mid_y:.1f} {end_x:.1f} {end_y:.1f}"
            else:
                path = f"M {start_x:.1f} {start_y:.1f} L {end_x:.1f} {end_y:.1f}"
            parts.append(f'<path class="edge" marker-end="url(#{marker})" d="{path}"/>')
    for item, (x, y) in points.items():
        labels = []
        for pred, members in unary.items():
            if item in members:
                labels.append(pred)
        labels.extend(constants[item])
        meta = ", ".join(labels) if labels else "sin etiqueta"
        parts.append(f'<circle class="node" cx="{x:.1f}" cy="{y:.1f}" r="21"/><text class="node-label" x="{x:.1f}" y="{y+5:.1f}">{html_lib.escape(item)}</text><text class="node-meta" x="{x:.1f}" y="{y+39:.1f}">{html_lib.escape(meta)}</text>')
    parts.append("</svg>")
    unary_empty = [name for name, members in unary.items() if not members]
    note = "Las flechas dibujadas son exactamente los pares de I(R)."
    if relation_declared and not relations:
        note = "I(R) es vacío: no hay flechas."
    elif not relation_declared:
        note = "El modelo no declara una relación binaria: el gráfico muestra pertenencias y constantes."
    if unary_empty:
        note += " Extensiones vacías: " + ", ".join(unary_empty) + "."
    return '<div class="model-diagram"><div class="model-diagram-title">Gráfico del modelo</div>' + "".join(parts) + f'<div class="model-note">{html_lib.escape(note)}</div></div>'


def transform_markdown(text: str) -> BeautifulSoup:
    text = re.sub(r"(?m)^([ \t]*)\$\$[ \t]*\n(.*?)\n[ \t]*\$\$", lambda m: m.group(1) + '<div class="formula-display">' + tex_markup(m.group(2).strip(), True) + "</div>", text, flags=re.S)
    text = re.sub(r"(?<!\$)\$(?!\$)([^\n$]+)\$(?!\$)", lambda m: tex_markup(m.group(1)), text)
    soup = BeautifulSoup(markdown.markdown(text, extensions=["tables", "fenced_code", "toc"]), "html.parser")
    typeset_trees(soup)
    typeset(soup)
    return soup


sections = []
entries = []
serial = 0
for filename in FILES:
    soup = transform_markdown((HERE / filename).read_text())
    prefix = Path(filename).stem
    for element in soup.find_all(id=True):
        element["id"] = prefix + "-" + element["id"]
    for heading in soup.find_all(["h1", "h2"]):
        entries.append({"file": filename, "id": heading["id"], "level": int(heading.name[1]), "text": heading.get_text(" ", strip=True)})
    for table in list(soup.find_all("table")):
        heads = [cell.get_text(" ", strip=True) for cell in table.find_all("th")]
        if heads and ("origen / destino" in heads[0].lower() or heads[0].lower().startswith("r:")):
            table.decompose()
            continue
        if heads and heads[0] == "Línea":
            table["class"] = "proof"
    for block in soup.select(".formula-display"):
        math_node = block.select_one(".tex-math")
        tex = math_node.get("data-tex", "") if math_node else ""
        model = parse_model(tex)
        if model:
            serial += 1
            block.insert_after(BeautifulSoup(diagram_svg(model, serial), "html.parser"))
    for paragraph in soup.find_all("p"):
        first = paragraph.find("strong", recursive=False)
        if first and first.get_text().startswith("Enunciado:"):
            paragraph["class"] = "exercise-prompt"
        elif first and first.get_text().startswith(("Control:", "Qué comprobar", "Por qué")):
            paragraph["class"] = "callout"
    sections.append((filename, soup))


def norm(value: str) -> str:
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value).replace("\u200b", ""))


def document_html(pages):
    toc = ['<section class="toc"><h1>Índice simple</h1><div class="toc-grid">']
    for entry in entries:
        if entry["file"] == "inicio.md":
            continue
        kind = "toc-section" if entry["level"] == 1 else "toc-item"
        toc.append(f'<div class="{kind}"><a href="#{entry["id"]}">{html_lib.escape(entry["text"])}</a><span class="toc-page">{pages.get(entry["id"], "-")}</span></div>')
    toc.append("</div></section>")
    body = "".join(f'<section class="doc" data-source="{filename}">{soup}</section>' for filename, soup in sections)
    return f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>{TITLE}</title><style>{CSS}</style><body><h1 class="title-main">{TITLE}</h1><div class="edition">Edición de consulta e impresión · 2026</div>{body.split('</section>',1)[0]}</section>{''.join(toc)}{body.split('</section>',1)[1]}<script>{katex_js}</script><script>document.querySelectorAll('.tex-math').forEach(e=>katex.render(e.dataset.tex,e,{{displayMode:e.classList.contains('display'),throwOnError:true,strict:'ignore',output:'html'}}));</script></body></html>'''


async def main():
    html_path = OUT / f"{NAME}.html"
    pdf_path = OUT / f"{NAME}.pdf"
    page_numbers = {}
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(executable_path=os.environ.get("LOGICA_CHROMIUM_EXECUTABLE"))
        page = await browser.new_page(viewport={"width": 1200, "height": 1000})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        for iteration in range(7):
            html_path.write_text(document_html(page_numbers))
            await page.goto(html_path.as_uri())
            await page.evaluate("document.fonts.ready")
            assert not errors, errors[:3]
            missing = await page.evaluate("[...document.querySelectorAll('.tex-math')].filter(e=>!e.querySelector('.katex')).length")
            assert missing == 0, missing
            await page.emulate_media(media="print")
            await page.pdf(path=str(pdf_path), format="A4", prefer_css_page_size=True, print_background=True, display_header_footer=True, header_template="<span></span>", footer_template='<div style="font-size:8px;width:100%;margin:0 56px;display:flex;justify-content:space-between;color:#53616a"><span>Lógica · Selección resuelta de LPO</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>', outline=True, tagged=True)
            doc = fitz.open(pdf_path)
            queues = collections.defaultdict(collections.deque)
            for level, title, page_number in doc.get_toc():
                queues[norm(title)].append(page_number)
            new_pages = {}
            missing_headings = []
            for entry in entries:
                queue = queues[norm(entry["text"])]
                if queue:
                    new_pages[entry["id"]] = queue.popleft()
                else:
                    missing_headings.append(entry["text"])
            stats = {"pages": len(doc), "iteration": iteration + 1, "outline": len(doc.get_toc())}
            doc.close()
            assert not missing_headings, missing_headings[:10]
            print(stats, flush=True)
            if new_pages == page_numbers:
                break
            page_numbers = new_pages
        else:
            raise AssertionError("La paginación no convergió")
        overflow = await page.evaluate("()=>[...document.querySelectorAll('table,.formula-display,.model-diagram')].filter(e=>e.scrollWidth>e.clientWidth+3).map(e=>({tag:e.tagName,text:e.textContent.slice(0,100),width:e.clientWidth,scroll:e.scrollWidth}))")
        diagrams = await page.locator(".model-diagram").count()
        matrix_tables = await page.locator("table").evaluate_all("els=>els.filter(t=>(t.querySelector('th')?.textContent||'').toLowerCase().includes('origen / destino')).length")
        math_nodes = await page.locator(".tex-math").count()
        await browser.close()
    layout = {**stats, "diagrams": diagrams, "matrix_tables": matrix_tables, "math_nodes": math_nodes, "horizontal_overflow": overflow, "page_numbers": page_numbers}
    (HERE / "maquetacion.json").write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: layout[k] for k in ["pages", "diagrams", "matrix_tables", "math_nodes", "horizontal_overflow"]}, ensure_ascii=False), flush=True)
    print(pdf_path)


if __name__ == "__main__":
    asyncio.run(main())
