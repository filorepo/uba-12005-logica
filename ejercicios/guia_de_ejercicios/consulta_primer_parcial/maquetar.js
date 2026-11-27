async(page)=>{
await page.evaluate(async()=>{
 await document.fonts.ready;
 const source=document.getElementById('source'), blocks=[...source.children];
 const canonical=new Map(blocks.map(b=>[b.id,b.querySelector('.body').textContent.replace(/\s+/g,'')]));
 const pages=document.createElement('main');pages.id='pages';document.body.appendChild(pages);
 let current,ci=0,serial=0;
 function create(){
  current=document.createElement('section');current.className='page';
  current.innerHTML='<header class="page-header"><div class="brand">GUÍA RESUELTA / LÓGICA</div><div class="running"></div></header><div class="columns"><div class="column"></div><div class="column"></div></div><footer class="page-footer"><span>PRIMER PARCIAL &nbsp; / &nbsp; GUÍA ORIGINAL: PP. 3-16</span><span class="page-number"></span></footer>';
  pages.appendChild(current);ci=0;
 }
 const col=()=>current.querySelectorAll('.column')[ci];
 const next=()=>{if(ci===0)ci=1;else create()};
 const fits=b=>b.getBoundingClientRect().bottom<=col().getBoundingClientRect().bottom-1;
 create();
 for(const original of blocks){
  let block=original;
  for(let attempt=0;attempt<15;attempt++){
   const column=col(),had=column.children.length>0;column.appendChild(block);
   if(fits(block))break;
   block.remove();
   if(had&&(block.querySelector('table.proof')||block.querySelector('.syntax-tree'))){next();continue;}
   const available=column.getBoundingClientRect().bottom-(column.lastElementChild?.getBoundingClientRect().bottom||column.getBoundingClientRect().top)-16;
   if(had&&available<250){next();continue;}
   const body=block.querySelector('.body'),nodes=[...body.children];
   const frag=block.cloneNode(true),fb=frag.querySelector('.body');fb.replaceChildren();column.appendChild(frag);
   let n=0;
   for(const node of nodes){fb.appendChild(node.cloneNode(true));if(!fits(frag)){fb.lastElementChild.remove();break;}n++;}
   // A short lead-in remains with the table/proof that follows it.
   if(n>0&&fb.lastElementChild.tagName==='P'&&fb.lastElementChild.textContent.length<115&&n<nodes.length){fb.lastElementChild.remove();n--;}
   // Apply after the short-lead rule, which may itself move the first answer.
   while(n>0&&n<nodes.length&&/^(Enunciado |Consigna original\.|Fuente \/ nota\.|Nota de la consigna\.)/.test(fb.lastElementChild.textContent.trim())){fb.lastElementChild.remove();n--;}
   const remainingWords=nodes.slice(n).map(e=>e.textContent).join(' ').trim().split(/\s+/).length;
   if(n===0||n===nodes.length||(had&&(n<2||remainingWords<55||frag.getBoundingClientRect().height<220))){
    frag.remove();
    if(!had)throw new Error('Indivisible content exceeds column: '+block.id+' ('+nodes[0]?.tagName+')');
    next();continue;
   }
   nodes.slice(0,n).forEach(e=>e.remove());
   const origin=block.dataset.origin||block.id;block.dataset.origin=origin;block.id=origin+'-cont-'+(++serial);
   if(!block.querySelector('h2').textContent.endsWith(' · continuación'))block.querySelector('h2').textContent+=' · continuación';
   next();
   if(attempt===14)throw new Error('Too many fragments: '+origin);
  }
 }
 source.remove();
 const all=[...pages.children],idToPage={};
 for(const [i,p] of all.entries()){
  const cs=[...p.querySelectorAll('.card')];cs.forEach(c=>idToPage[c.id]=i+1);
  const a=cs[0].dataset.group,b=cs.at(-1).dataset.group;p.querySelector('.running').textContent=a===b?a:a+' / '+b;
  p.querySelector('.page-number').textContent=String(i+1).padStart(2,'0')+' / '+all.length;
 }
 for(const [id,text] of canonical){
  const actual=[...pages.querySelectorAll('article')].filter(b=>b.id===id||b.dataset.origin===id).map(b=>b.querySelector('.body').textContent).join('').replace(/\s+/g,'');
  if(actual!==text)throw new Error('Content changed in pagination: '+id);
 }
 document.querySelectorAll('[data-ref]').forEach(x=>x.textContent=idToPage[x.dataset.ref]||'ERROR');
 window.printReport={pages:all.length,cards:blocks.length,idToPage,contentPreserved:true};
});
return await page.evaluate(()=>window.printReport);
}
