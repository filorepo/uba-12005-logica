// Offline browser rendering: deterministic pages, indexed headings and PDF.
const fs=require('fs'), path=require('path');
const {chromium}=require('/Users/jcancela/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=path.resolve(__dirname,'../../../..'), tmp=path.join(root,'tmp/pdfs/segundo_parcial'), out=path.join(root,'output/pdf');
(async()=>{
 const browser=await chromium.launch({headless:true,channel:'chrome'});
 const page=await browser.newPage({viewport:{width:1200,height:1200}});
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto('file://'+path.join(tmp,'master.html'));await page.evaluate(()=>document.fonts.ready);
 if(errors.length)throw Error(errors.join('\n'));
 const report=await page.evaluate(()=>{
  const source=document.querySelector('#source'), originals=[...source.children], chapters=originals.map(e=>({id:e.id,title:e.querySelector('h2').textContent,group:e.dataset.group}));
  const fingerprint=e=>e.textContent.replace(/\s+/g,'');
  const canonical=new Map(originals.map(e=>[e.id,fingerprint(e.querySelector('.body'))]));
  const pages=document.createElement('main');pages.id='pages';document.body.append(pages);
  let current,serial=0;
  function create(label){
   const p=document.createElement('section');p.className='page';p.innerHTML='<header class="page-header"><b>LÓGICA · PARCIAL TEÓRICO</b><span></span></header><div class="content"></div><footer class="page-footer"><span>4 NOV 2026 · APUNTES DE CONSULTA</span><b class="number"></b></footer>';
   p.querySelector('header span').textContent=label;pages.append(p);current=p;return p.querySelector('.content');
  }
  let cover=create('Cuadernillo de consulta');cover.classList.add('cover');cover.innerHTML='<div class="kicker">Universidad de Buenos Aires · Lógica 12005</div><h1>Definiciones,<br>pruebas y<br>contramodelos.</h1><div class="subtitle">Cuadernillo para el parcial teórico</div><div class="edition">Miércoles 4 de noviembre de 2026<br>Integra los repasos del 28/10 y del 2/11</div><p><b>Contenido:</b> consulta rápida, extra exhaustivo de la clase de Castro Albano, guía integral basada en Barrio y Gamut, y práctica con soluciones.</p><p>Las indicaciones nuevas del 2/11 están reunidas en la parte B. La parte C conserva íntegramente la guía de estudio previa, incluida su ampliación de menor prioridad.</p><div class="navigation">Primero: buscá el tema en el índice.<br>Después: identificá si la consigna pide definición, prueba general, deducción o contraejemplo.</div><p class="small" style="margin-top:9mm">Uso de apuntes autorizado según confirmación del estudiante del 2/11. Los ejemplos propios son herramientas didácticas; no se presentan como preguntas anticipadas del examen.</p><p class="small">Impresión: A4, tamaño real (100 %), doble faz por borde largo. Los márgenes alternados dejan espacio para encuadernar.</p>';
  const tocPages=[];
  for(let i=0;i<chapters.length;i+=20){const c=create('Índice de consulta');c.innerHTML='<h2>Índice'+(i?' · continuación':'')+'</h2>';tocPages.push(c);for(const ch of chapters.slice(i,i+20)){const row=document.createElement('div');row.className='toc-row';row.innerHTML='<a></a><b data-ref="'+ch.id+'">00</b>';row.querySelector('a').href='#'+ch.id;row.querySelector('a').textContent=ch.group[0]+' · '+ch.title;c.append(row);}}
  const fit=e=>e.getBoundingClientRect().bottom<=current.querySelector('.content').getBoundingClientRect().bottom-2;
  let previousGroup='';
  for(const original of originals){
   let block=original;
   let content=current.querySelector('.content');
   const available=content.getBoundingClientRect().bottom-(content.lastElementChild?.getBoundingClientRect().bottom||content.getBoundingClientRect().top);
   if(previousGroup!==block.dataset.group||available<250)content=create(block.dataset.group);
   previousGroup=block.dataset.group;
   for(let attempt=0;attempt<100;attempt++){
    const occupied=content.children.length>0;
    content.append(block);
    // Shrink only overwide display equations, leaving body type unchanged.
    block.querySelectorAll('.math[data-display="1"]').forEach(e=>{let w=e.querySelector('.katex-html')?.getBoundingClientRect().width||0;if(w>e.clientWidth)e.style.fontSize=(100*e.clientWidth/w*.97)+'%';});
    if(fit(block))break;
    const body=block.querySelector('.body'),nodes=[...body.children];block.remove();
    const fragment=block.cloneNode(true), fb=fragment.querySelector('.body');fb.replaceChildren();content.append(fragment);
    let n=0;
    for(const node of nodes){fb.append(node.cloneNode(true));if(!fit(fragment)){fb.lastElementChild.remove();break;}n++;}
    while(n>0&&/^H[1-4]$/.test(fb.lastElementChild.tagName)){fb.lastElementChild.remove();n--;}
    // If a table is taller than an empty page, split it only between rows.
    if(n===0&&occupied){fragment.remove();content=create(block.dataset.group);continue;}
    if(n===0&&nodes[0]?.tagName==='TABLE'){
     const table=nodes[0], rows=[...table.querySelectorAll('tbody tr')];
     const part=table.cloneNode(true);part.querySelector('tbody').replaceChildren();fb.append(part);let used=0;
     for(const row of rows){part.querySelector('tbody').append(row.cloneNode(true));if(!fit(fragment)){part.querySelector('tbody').lastElementChild.remove();break;}used++;}
     if(!used)throw Error('Fila demasiado alta: '+block.id);
     rows.slice(0,used).forEach(e=>e.remove());
     table.querySelector('thead')?.setAttribute('data-repeat','1');
     if(!table.querySelector('tbody').children.length){table.remove();}
    }else{
     if(!n)throw Error('Bloque indivisible demasiado alto: '+block.id+' '+nodes[0]?.tagName);
     nodes.slice(0,n).forEach(e=>e.remove());
    }
    const origin=block.dataset.origin||block.id;block.dataset.origin=origin;block.id=origin+'-cont-'+(++serial);
    const h=block.querySelector('h2');if(!h.querySelector('.continuation'))h.innerHTML+='<span class="continuation"> · continuación</span>';
    content=create(block.dataset.group);
    if(attempt===99)throw Error('Demasiados fragmentos');
   }
  }
  source.remove();
  const all=[...pages.children], idToPage={}, headingPages=[];
  all.forEach((p,i)=>{p.querySelector('.number').textContent=(i+1)+' / '+all.length;p.querySelectorAll('[id]').forEach(e=>idToPage[e.id]=i+1);p.querySelectorAll('h2,h3').forEach(e=>headingPages.push({page:i+1,title:e.textContent}));});
  document.querySelectorAll('[data-ref]').forEach(e=>e.textContent=idToPage[e.dataset.ref]||'ERROR');
  for(const [id,expected] of canonical){
   const fragments=[...pages.querySelectorAll('.chapter')].filter(e=>e.id===id||e.dataset.origin===id);
   const actual=fragments.map(e=>{const b=e.querySelector('.body').cloneNode(true);b.querySelectorAll('[data-repeat]').forEach(n=>n.remove());return fingerprint(b)}).join('');
   if(actual!==expected)throw Error('Contenido modificado al paginar: '+id);
  }
  const overflows=[];
  all.forEach((p,i)=>{const c=p.querySelector('.content'),b=c.getBoundingClientRect();if(c.lastElementChild?.getBoundingClientRect().bottom>b.bottom+1)overflows.push({page:i+1,type:'vertical'});c.querySelectorAll('table,.math').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>b.right+2)overflows.push({page:i+1,type:'horizontal',text:e.textContent.slice(0,80)});});});
  return {pages:all.length,chapters:chapters.length,idToPage,headingPages,contentPreserved:true,overflows};
 });
 if(report.overflows.length)throw Error(JSON.stringify(report.overflows));
 fs.mkdirSync(out,{recursive:true});
 fs.writeFileSync(path.join(out,'cuadernillo_segundo_parcial_teorico_2026.html'),await page.content());
 await page.pdf({path:path.join(out,'cuadernillo_segundo_parcial_teorico_2026.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true,outline:true});
 fs.writeFileSync(path.join(tmp,'maquetacion.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify({pages:report.pages,chapters:report.chapters,contentPreserved:report.contentPreserved}));await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
