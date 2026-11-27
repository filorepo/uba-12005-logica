from pathlib import Path
import hashlib
import json

import fitz
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PDF = ROOT / "output" / "pdf" / "seleccion_resuelta_lpo_para_parcial.pdf"
RENDER = ROOT / "tmp" / "pdfs" / "seleccion_lpo_parcial"
RENDER.mkdir(parents=True, exist_ok=True)

layout = json.loads((HERE / "maquetacion.json").read_text())
assert layout["matrix_tables"] == 0
assert not layout["horizontal_overflow"], layout["horizontal_overflow"]

doc = fitz.open(PDF)
assert len(doc) == layout["pages"]
assert len(doc) > 20
assert len(doc.get_toc()) == layout["outline"]

outside = []
replacement = []
for page_number, page in enumerate(doc, 1):
    for block in page.get_text("blocks"):
        x0, y0, x1, y1, text = block[:5]
        if x0 < -1 or y0 < -1 or x1 > page.rect.width + 1 or y1 > page.rect.height + 1:
            outside.append((page_number, text[:80]))
    text = page.get_text()
    if "�" in text or "\x00" in text:
        replacement.append(page_number)
assert not outside, outside[:10]
assert not replacement, replacement

required = [
    "Introducción · Ejercicio 1 · Página 17",
    "Forma lógica · Ejercicio 2 · Página 20",
    "Forma lógica · Ejercicio 3 · Página 20",
    "Forma lógica · Ejercicio 4 · Página 20–21",
    "Forma lógica · Ejercicio 6 · Páginas 21–22",
    "Verdad en un modelo · Ejercicio 1 · Páginas 22–23",
    "Verdad en un modelo · Ejercicio 2 · Páginas 23–24",
    "Verdad en un modelo · Ejercicio 3 · Página 24",
    "Verdad en un modelo · Ejercicio 4 · Página 24–25",
    "Validez · Ejercicio 1 · Página 25",
    "Deducción natural · Ejercicio 1 · Página 26",
    "Deducción natural · Ejercicio 2 · Página 26",
]
whole_text = "\n".join(page.get_text() for page in doc)
for title in required:
    assert title in whole_text, title

thumb_width, thumb_height = 210, 297
per_sheet = 12
contacts = []
for start in range(0, len(doc), per_sheet):
    count = min(per_sheet, len(doc) - start)
    canvas = Image.new("RGB", (thumb_width * 4, thumb_height * 3), "white")
    draw = ImageDraw.Draw(canvas)
    for offset in range(count):
        index = start + offset
        pix = doc[index].get_pixmap(matrix=fitz.Matrix(0.35, 0.35), alpha=False)
        image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        image.thumbnail((thumb_width - 8, thumb_height - 18))
        x = (offset % 4) * thumb_width + 4
        y = (offset // 4) * thumb_height + 15
        canvas.paste(image, (x, y))
        draw.text((x, 2 + (offset // 4) * thumb_height), str(index + 1), fill="black")
    path = RENDER / f"contacto_{start+1:03d}.png"
    canvas.save(path)
    contacts.append(str(path))

for page_number in sorted({1, 2, 3, len(doc), max(1, len(doc)//2)}):
    doc[page_number - 1].get_pixmap(matrix=fitz.Matrix(1.2, 1.2), alpha=False).save(RENDER / f"pagina_{page_number:03d}.png")

qa = {
    "pdf_sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
    "pages": len(doc),
    "outline_entries": len(doc.get_toc()),
    "model_diagrams": layout["diagrams"],
    "matrix_tables": layout["matrix_tables"],
    "math_nodes": layout["math_nodes"],
    "text_outside_page": outside,
    "replacement_glyph_pages": replacement,
    "contacts": contacts,
    "required_sections": required,
}
(HERE / "qa.json").write_text(json.dumps(qa, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: qa[k] for k in ["pages", "outline_entries", "model_diagrams", "matrix_tables", "text_outside_page", "replacement_glyph_pages"]}, ensure_ascii=False))
