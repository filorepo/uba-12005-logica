from pathlib import Path
import fitz,json,re
from PIL import Image,ImageDraw
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];OUT=ROOT/'tmp/pdfs/guia_parcial';OUT.mkdir(parents=True,exist_ok=True)
p=ROOT/'output/pdf/guia_primer_parcial_resuelta.pdf';d=fitz.open(p);issues=[]
for i,page in enumerate(d):
 # Chromium rounds the A4 media box by a fraction of a point.
 if abs(page.rect.width-595.276)>.5 or abs(page.rect.height-841.89)>.5:issues.append((i+1,'size'))
 text=page.get_text()
 if '\ufffd' in text or '\u25a0' in text:issues.append((i+1,'replacement glyph'))
 for block in page.get_text('dict')['blocks']:
  for line in block.get('lines',[]):
   for s in line['spans']:
    x0,y0,x1,y1=s['bbox']
    if x0<24 or x1>page.rect.width-24 or y0<20 or y1>page.rect.height-18:issues.append((i+1,'outside',s['text']))
for start in range(0,len(d),9):
 sheet=Image.new('RGB',(1290,1830),'#ddd');draw=ImageDraw.Draw(sheet)
 for k,n in enumerate(range(start,min(start+9,len(d)))):
  pix=d[n].get_pixmap(matrix=fitz.Matrix(.7,.7));im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.thumbnail((420,588));x=k%3*430;y=k//3*610;sheet.paste(im,(x,y+18));draw.text((x+6,y+2),f'Página {n+1}',fill='black')
 sheet.save(OUT/f'qa-{start+1:02}.png')
refs=json.loads((HERE/'maquetacion.json').read_text())['pageReferences']
for key in ['portada','indice1','arbol-nn','e1224-r1','t-m-2','t-nn-2','dn-4si','e146b','taut-dn-5']:
 n=refs[key]-1;d[n].get_pixmap(matrix=fitz.Matrix(1.6,1.6)).save(OUT/f'qa-{key}.png')
assert not issues,issues
r={'pages':len(d),'A4_tolerance_points':0.5,'media_box_points':[d[0].rect.width,d[0].rect.height],'outside_spans':issues,'no_replacement_glyphs':True,'visual_review':'pending'}
(HERE/'qa_pdf.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print(r)
