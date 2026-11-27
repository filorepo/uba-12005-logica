"""Export the already paginated playwright-cli session to standalone HTML/PDF."""
from pathlib import Path
import subprocess,json

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[2]
OUT=REPO/'output/pdf'
TMP=REPO/'tmp/pdfs/gamut_revision'
CLI=Path.home()/'.codex/skills/playwright/scripts/playwright_cli.sh'
def run(code):
    r=subprocess.run([str(CLI),'-s=gamut-notas','run-code',code],capture_output=True,text=True,check=True)
    if '### Error' in r.stdout:raise RuntimeError(r.stdout[:1000])
    payload=r.stdout.split('### Result\n',1)[1].split('\n### Ran Playwright code',1)[0].strip()
    return json.loads(payload)

markup=run('async (page) => await page.content()')
assert '<main id="pages">' in markup and '<main id="source">' not in markup
(OUT/'gamut_notas_parcial_optimizadas.html').write_text(markup)
report=run('''async (page) => await page.evaluate(()=>({
 pages:document.querySelectorAll('.page').length,
 original:[...document.querySelectorAll('article[id]')].filter(a=>/^b\\d{2}$/.test(a.id)).length,
 questions:[...document.querySelectorAll('article[id]')].filter(a=>/^p\\d{2}$/.test(a.id)).length,
 overflowingColumns:[...document.querySelectorAll('.column')].filter(c=>c.lastElementChild&&c.lastElementChild.getBoundingClientRect().bottom>c.getBoundingClientRect().bottom+1).length,
 overflowingTables:[...document.querySelectorAll('table')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.closest('.card').id),
 missingRefs:[...document.querySelectorAll('[data-ref]')].filter(e=>!document.getElementById(e.dataset.ref)||e.textContent==='ERROR').length,
 pageReferences:Object.fromEntries([...document.querySelectorAll('article[id]')].map(e=>[e.id,[...document.querySelectorAll('.page')].indexOf(e.closest('.page'))+1]))
}))''')
assert report['questions']==50 and report['original']==24
assert not report['overflowingColumns'] and not report['overflowingTables'] and not report['missingRefs'],report
(TMP/'layout.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='pageReferences'},ensure_ascii=False))
print('HTML:',OUT/'gamut_notas_parcial_optimizadas.html')
pdf_path=json.dumps(str(OUT/'gamut_notas_parcial_optimizadas.pdf'))
run('async (page) => { await page.pdf({path:'+pdf_path+',format:"A4",preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false}); return {exported:true}; }')
print('PDF:',OUT/'gamut_notas_parcial_optimizadas.pdf')
