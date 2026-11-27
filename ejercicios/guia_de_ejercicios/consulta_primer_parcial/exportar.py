from pathlib import Path
import subprocess,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];OUT=ROOT/'output/pdf'
CLI=Path.home()/'.codex/skills/playwright/scripts/playwright_cli.sh'
def run(code):
 r=subprocess.run([str(CLI),'-s=guia-parcial','run-code',code],capture_output=True,text=True,check=True)
 if '### Error' in r.stdout:raise RuntimeError(r.stdout[:1200])
 return json.loads(r.stdout.split('### Result\n',1)[1].split('\n### Ran Playwright code',1)[0].strip())
markup=run('async(page)=>await page.content()');assert '<main id="pages">' in markup
(OUT/'guia_primer_parcial_resuelta.html').write_text(markup)
r=run('''async(page)=>await page.evaluate(()=>({
 pages:document.querySelectorAll('.page').length,
 cards:[...document.querySelectorAll('article')].filter(a=>!a.dataset.origin).length,
 overflowingColumns:[...document.querySelectorAll('.column')].filter(c=>c.lastElementChild&&c.lastElementChild.getBoundingClientRect().bottom>c.getBoundingClientRect().bottom+1).length,
 overflowingTables:[...document.querySelectorAll('table')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.closest('article').id),
 missingRefs:[...document.querySelectorAll('[data-ref]')].filter(e=>e.textContent==='ERROR'||!document.getElementById(e.dataset.ref)).length,
 proofTables:document.querySelectorAll('table.proof').length,
 pageReferences:Object.fromEntries([...document.querySelectorAll('article')].map(a=>[a.id,[...document.querySelectorAll('.page')].indexOf(a.closest('.page'))+1]))
}))''')
assert r['cards']>=167 and r['proofTables']==58,r
assert not r['overflowingColumns'] and not r['overflowingTables'] and not r['missingRefs'],r
(HERE/'maquetacion.json').write_text(json.dumps(r,ensure_ascii=False,indent=2))
run('async(page)=>{await page.pdf({path:'+json.dumps(str(OUT/'guia_primer_parcial_resuelta.pdf'))+',format:"A4",preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});return true;}')
print({k:v for k,v in r.items() if k!='pageReferences'})
