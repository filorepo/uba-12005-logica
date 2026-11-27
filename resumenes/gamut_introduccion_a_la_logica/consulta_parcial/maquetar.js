async (page) => {
await page.evaluate(async () => {
  await document.fonts.ready;
  const blocks=[...document.querySelectorAll('#source > .card')];
  const source=document.querySelector('#source');
  const pages=document.createElement('main');pages.id='pages';
  document.body.appendChild(pages);
  let current,colIndex=0;
  const createPage=()=>{
    const section=document.createElement('section');section.className='page';
    section.innerHTML='<header class="page-header"><div class="brand">GAMUT / LÓGICA</div><div class="running"></div></header><div class="columns"><div class="column"></div><div class="column"></div></div><footer class="page-footer"><span>CAPÍTULOS 1 · 2 · 4 &nbsp; / &nbsp; CONSULTA EN PAPEL</span><span class="page-number"></span></footer>';
    pages.appendChild(section);current=section;colIndex=0;
  };
  createPage();
  const queue=[...blocks];
  for(let bi=0;bi<queue.length;bi++){
    const block=queue[bi];
    let column=current.querySelectorAll('.column')[colIndex];
    column.appendChild(block);
    const overflow=()=>block.getBoundingClientRect().bottom > column.getBoundingClientRect().bottom-1;
    if(overflow()){
      block.remove();
      // Use the remaining space without splitting a paragraph, table, or proof.
      const body=block.querySelector('.body');
      const originalChildren=[...body.children];
      const available=column.getBoundingClientRect().bottom-(column.lastElementChild?.getBoundingClientRect().bottom||column.getBoundingClientRect().top)-16;
      if(available>=235 && originalChildren.length>=3){
        const fragment=block.cloneNode(true);fragment.querySelector('.body').replaceChildren();
        column.appendChild(fragment);
        const fragBody=fragment.querySelector('.body');
        let fitted=0;
        for(const child of originalChildren){
          fragBody.appendChild(child.cloneNode(true));
          if(fragment.getBoundingClientRect().bottom>column.getBoundingClientRect().bottom-1){fragBody.lastElementChild.remove();break;}
          fitted++;
        }
        // Don't leave a short introduction separated from its table or proof.
        if(fitted && fragBody.lastElementChild.tagName==='P' && fragBody.lastElementChild.textContent.length<95){fragBody.lastElementChild.remove();fitted--;}
        const isQuestion=/^[pb]\d/.test(block.id);
        const enoughAnswer=!isQuestion || (fitted>=2 && !/^Resolución[.:]?\s*$/.test(fragBody.lastElementChild?.textContent||''));
        const remainingWords=originalChildren.slice(fitted).map(e=>e.textContent).join(' ').trim().split(/\s+/).length;
        if(fitted>=2 && enoughAnswer && fitted<originalChildren.length && remainingWords>=55 && fragment.getBoundingClientRect().height>=220){
          originalChildren.slice(0,fitted).forEach(e=>e.remove());
          const origin=block.dataset.origin||block.id;block.dataset.origin=origin;
          block.id=origin+'-cont-'+bi;
          if(!block.querySelector('h2').textContent.endsWith(' · continuación'))block.querySelector('h2').textContent+=' · continuación';
          // The rest proceeds immediately in the next column.
        }else{fragment.remove();}
      }
      if(colIndex===0)colIndex=1;else createPage();
      column=current.querySelectorAll('.column')[colIndex];column.appendChild(block);
      if(overflow())throw new Error('Block too tall: '+block.id);
    }
  }
  source.remove();
  const pageList=[...pages.children];
  const idToPage={};
  for(const [i,p] of pageList.entries()){
    const cards=[...p.querySelectorAll('.card')];
    cards.forEach(c=>idToPage[c.id]=i+1);
    const first=cards[0].dataset.group, last=cards.at(-1).dataset.group;
    p.querySelector('.running').textContent=first===last?first:first+' / '+last;
    p.querySelector('.page-number').textContent=String(i+1).padStart(2,'0')+' / '+pageList.length;
  }
  document.querySelectorAll('[data-ref]').forEach(x=>x.textContent=idToPage[x.dataset.ref]||'ERROR');
  window.printReport={pages:pageList.length,idToPage,cards:blocks.length};
});
return await page.evaluate(()=>window.printReport);
}
