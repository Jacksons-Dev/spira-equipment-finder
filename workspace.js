
(()=>{
 const entries={equipment:['eqtab','Equipment'],steals:['stealtab','Steal Finder'],capture:['capturetab','Capture Guide'],guide:['guidetab','Challenge Guide']};
 const frame=document.getElementById('guideFrame');
 const positions={};let active=null,guideY=0,ready=false;
 const sections=document.getElementById('guideSections');
 function select(){
  const next=Object.hasOwn(entries,location.hash.slice(1))?location.hash.slice(1):'equipment';
  if(next===active)return;
  if(active){positions[active]=window.scrollY;if(active==='guide'&&ready)guideY=frame.contentWindow.scrollY;}
  active=next;
  for(const [id,[button,label]] of Object.entries(entries)){
   document.getElementById(id).hidden=id!==active;
   const control=document.getElementById(button);
   control.classList.toggle('active',id===active);
   if(id===active)control.setAttribute('aria-current','page');else control.removeAttribute('aria-current');
  }
  document.body.classList.toggle('guide-active',active==='guide');
  sections.hidden=active!=='guide';
  document.getElementById('breadcrumb').textContent=entries[active][1];
  if(active==='guide'&&!frame.getAttribute('src'))frame.src='challenge-guide/';
  requestAnimationFrame(()=>{
   window.scrollTo({top:positions[active]||0,behavior:'instant'});
   if(active==='guide'&&ready)frame.contentWindow.scrollTo({top:guideY,behavior:'instant'});
  });
 }
 frame.addEventListener('load',()=>{
  const doc=frame.contentDocument;
  const style=doc.createElement('style');
  style.textContent='html{scroll-behavior:auto!important}body.guide-site header,body.guide-site aside,body.guide-site .mobile-nav{display:none!important}body.guide-site .layout{display:block!important;max-width:none}body.guide-site main{padding:24px clamp(18px,3vw,42px)}body.guide-site main>section{max-width:1100px;margin-left:auto;margin-right:auto}body.guide-site.zone-reading #foreword,body.guide-site.zone-reading #contents,body.guide-site.zone-reading #challenge,body.guide-site.zone-reading #characters,body.guide-site.zone-reading #equipment,body.guide-site.zone-reading #credits,body.guide-site.zone-reading #changelog{display:none!important}body.guide-site #walkthrough>h2,body.guide-site #walkthrough>p,body.guide-site .walkthrough-pagination{display:none!important}';
  doc.head.append(style);
  const source=doc.querySelector('aside nav>ul');
  const nav=document.getElementById('guideZoneNav');
  if(source){
   nav.replaceChildren(source.cloneNode(true));
   nav.querySelectorAll('[id]').forEach(el=>el.removeAttribute('id'));
   nav.querySelectorAll('a').forEach(link=>{
    link.removeAttribute('aria-current');
    link.addEventListener('click',event=>{
     event.preventDefault();
     const target=link.getAttribute('href')==='#walkthrough'?'#zone-1':link.getAttribute('href');
     frame.contentWindow.history.replaceState(null,'',target);
     frame.contentWindow.dispatchEvent(new Event('guide-section-change'));
     if(window.matchMedia('(max-width: 800px)').matches)sections.open=false;

    });
   });
  }
  const page=frame.contentWindow;
  const main=doc.querySelector('main');
  const walkthrough=doc.getElementById('walkthrough');
  const zones=[...walkthrough.querySelectorAll('.walkthrough-page')];
  const references=[...main.querySelectorAll(':scope > section')].filter(el=>el.id!=='walkthrough');
  const title=i=>zones[i].querySelector('h3').textContent;
  const makePager=()=>{const bar=doc.createElement('nav');bar.className='zone-jump';bar.setAttribute('aria-label','Walkthrough zone navigation');bar.innerHTML='<a class="zone-back" href="#walkthrough">← Previous</a><span class="zone-position"></span><a class="zone-forward" href="#walkthrough">Next →</a>';return bar;};
  zones.forEach(zone=>{zone.insertBefore(makePager(),zone.firstChild);zone.append(makePager());});
  const navLink=hash=>nav.querySelector('a[href="'+hash+'"]');
  const updateZone=()=>{
   if(page.location.hash==='#walkthrough'){page.location.hash='#zone-1';return;}
   const hash=page.location.hash||'#foreword';
   const i=zones.findIndex(zone=>'#'+zone.id===hash);
   const reference=references.find(section=>'#'+section.id===hash);
   references.forEach(section=>{section.hidden=section!==reference;});
   walkthrough.hidden=i<0;
   if(i>=0){
    zones.forEach((zone,n)=>{zone.hidden=n!==i;});
    zones[i].querySelectorAll('.zone-jump').forEach(bar=>{
     const back=bar.querySelector('.zone-back'),forward=bar.querySelector('.zone-forward');
     back.href=i?'#'+zones[i-1].id:'#'+zones[i].id;
     forward.href=i<zones.length-1?'#'+zones[i+1].id:'#'+zones[i].id;
     back.textContent=i?'← Previous · '+title(i-1):'← Previous';
     forward.textContent=i<zones.length-1?'Next · '+title(i+1)+' →':'Next →';
     back.hidden=i===0;forward.hidden=i===zones.length-1;
     bar.querySelector('.zone-position').textContent='Zone '+(i+1)+' of '+zones.length;
    });
   }
   nav.querySelectorAll('a').forEach(a=>a.removeAttribute('aria-current'));
   const current=navLink(hash);if(current){current.setAttribute('aria-current','location');current.scrollIntoView({block:'nearest'});}
   page.scrollTo({top:0,behavior:'instant'});
  };
  doc.addEventListener('click',event=>{
   const link=event.target.closest('.zone-jump a');
   if(!link)return;
   event.preventDefault();
   const target=link.getAttribute('href');
   if(page.location.hash===target)return;
   page.history.replaceState(null,'',target);
   updateZone();
  });
  page.addEventListener('hashchange',updateZone);
  page.addEventListener('guide-section-change',updateZone);
  updateZone();
  sections.open=!window.matchMedia('(max-width: 800px)').matches;ready=true;frame.style.visibility='visible';
 });
 for(const [id,[button]] of Object.entries(entries)){
  document.getElementById(button).onclick=()=>{if(location.hash!=='#'+id)location.hash=id;else select();};
 }
 window.addEventListener('hashchange',select);
 select();
})();
