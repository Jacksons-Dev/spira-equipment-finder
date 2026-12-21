(()=>{

  'use strict';

  const $=id=>document.getElementById(id);

  const storageKey='spira.capture.v1',target=5;

  let roster=[],counts={},strategies={},openZones=new Set(),openAdvice=new Set(),loaded=false,storageOK=true;

  const escape=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

  const value=id=>counts[id]||0;

  const zoneSum=z=>z.fiends.reduce((n,f)=>n+value(f.id),0);

  function save(){

    try{localStorage.setItem(storageKey,JSON.stringify(counts));storageOK=true}catch(e){storageOK=false}

    $('captureStorage').textContent=storageOK?'Progress is saved in this browser on this device.':'Browser storage is unavailable. Progress will last only while this page is open.';

  }

  function read(){

    try{

      let raw=JSON.parse(localStorage.getItem(storageKey)||'{}');

      if(!raw||typeof raw!=='object'||Array.isArray(raw))raw={};

      counts={};

      for(const z of roster)for(const f of z.fiends){

        let n=raw[f.id];if(Number.isInteger(n)&&n>0)counts[f.id]=Math.min(target,n);

      }

      storageOK=true;

    }catch(e){storageOK=false}

    $('captureStorage').textContent=storageOK?'Progress is saved in this browser on this device.':'Browser storage is unavailable. Progress will last only while this page is open.';

  }

  function render(){

    if(!loaded)return;

    openAdvice=new Set([...$('captureResults').querySelectorAll('.capture-advice[open]')].map(d=>d.dataset.fiend));

    const total=roster.reduce((n,z)=>n+zoneSum(z),0);

    const max=roster.reduce((n,z)=>n+z.fiends.length*target,0);

    const pct=max?Math.round(total*100/max):0;

    $('captureTotal').textContent=total+' / '+max;

    $('capturePercent').textContent=pct+'%';

    $('captureProgress').max=max;$('captureProgress').value=total;

    const term=$('captureSearch').value.trim().toLowerCase(),area=$('captureArea').value,hide=$('captureHide').checked;

    const groups=roster.filter(z=>!area||z.name===area).map(z=>({z,rows:z.fiends.filter(f=>

      f.name.toLowerCase().includes(term)&&(!hide||value(f.id)<target))})).filter(g=>g.rows.length);

    $('captureResults').innerHTML=groups.map(({z,rows})=>{

      const sum=zoneSum(z),limit=z.fiends.length*target,expanded=term||area||hide||openZones.has(z.name);

      return '<details class="capture-zone" data-area="'+escape(z.name)+'" '+(expanded?'open':'')+'><summary>'+

        '<span>'+escape(z.name)+'</span><small>'+sum+' / '+limit+'</small></summary>'+

        '<div class="capture-rows">'+rows.map(f=>{

          let n=value(f.id);

          const a=strategies[f.id];

          const highRisk=new Set(['malboro','chimera-brain','maelspike','behemoth-king','great-malboro','demonolith']);
          const advice=a?'<p>'+escape(a.summary)+'</p>'+
            (highRisk.has(f.id)?'<p class="capture-risk">High risk</p>':'')+
            (a.example?'<p class="capture-example"><b>Guide encounter</b> &middot; '+escape(a.example)+'</p>':'<p class="capture-example">Adapted from the guide\'s combat notes.</p>')+
            '<a href="https://www.supercheats.com/playstation2/walkthroughs/finalfantasyx-walkthrough20.txt" target="_blank" rel="noopener noreferrer">Zzanmato guide &middot; line '+a.sourceLine+'</a>':
            '<p>Capture advice has not been reviewed for this fiend yet.</p><a href="https://www.supercheats.com/playstation2/walkthroughs/finalfantasyx-walkthrough20.txt" target="_blank" rel="noopener noreferrer">Read the source guide</a>';
          return '<article class="capture-entry"><div class="capture-row '+(n===target?'complete':'')+'"><strong>'+escape(f.name)+'</strong>'+

            '<div class="capture-controls"><button type="button" data-id="'+f.id+'" data-step="-1" aria-label="Remove one '+escape(f.name)+' capture" '+(n===0?'disabled':'')+'>&minus;</button>'+

            '<span aria-label="'+n+' of '+target+' captures">'+n+' / '+target+'</span>'+

            '<button type="button" data-id="'+f.id+'" data-step="1" aria-label="Add one '+escape(f.name)+' capture" '+(n===target?'disabled':'')+'>+</button></div></div>'+

            '<details class="capture-advice" data-fiend="'+escape(f.id)+'" '+(openAdvice.has(f.id)?'open':'')+'><summary>Capture strategy'+(a?'':' &middot; Unreviewed')+'</summary><div>'+advice+'</div></details></article>';

        }).join('')+'</div></details>';

    }).join('')||'<div class="panel empty-state">No fiends match these filters.</div>';

  }

  function rememberOpen(){

    if($('captureSearch').value||$('captureArea').value||$('captureHide').checked)return;

    openZones=new Set([...$('captureResults').querySelectorAll('.capture-zone[open]')].map(d=>d.dataset.area));

  }

  $('captureResults').addEventListener('click',e=>{

    const b=e.target.closest('button[data-step]');if(!b||b.disabled)return;

    rememberOpen();

    let id=b.dataset.id,step=Number(b.dataset.step);

    if(!roster.some(z=>z.fiends.some(f=>f.id===id)))return;

    counts[id]=Math.max(0,Math.min(target,value(id)+step));save();render();

    const next=$('captureResults').querySelector('button[data-id="'+id+'"][data-step="'+step+'"]:not(:disabled)')||

      $('captureResults').querySelector('button[data-id="'+id+'"]:not(:disabled)');

    if(next)next.focus({preventScroll:true});

  });

  for(const id of ['captureSearch','captureArea','captureHide'])$(id).addEventListener('input',()=>{rememberOpen();render()});

  $('captureReset').onclick=()=>{

    if(!loaded||!confirm('Reset all capture counts in this browser?'))return;

    rememberOpen();counts={};save();render();

  };

  window.addEventListener('storage',e=>{if(e.key===storageKey||e.key===null){rememberOpen();read();render()}});

  function sync(){

    const active=location.hash==='#capture';

    $('capture').hidden=!active;

    $('capturetab').classList.toggle('active',active);

    if(active){

      $('equipment').hidden=true;$('steals').hidden=true;

      for(const id of ['eqtab','stealtab']){$(id).classList.remove('active');$(id).removeAttribute('aria-current')}

      $('capturetab').setAttribute('aria-current','page');$('breadcrumb').textContent='Capture Guide';

    }else $('capturetab').removeAttribute('aria-current');

  }

  $('capturetab').onclick=()=>{location.hash='capture';sync();window.scrollTo(0,0)};

  window.addEventListener('hashchange',sync);sync();

  fetch('data/capture-strategies.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(d=>{

    strategies=d;if(loaded)render();

  }).catch(()=>{});

  fetch('data/capture.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(d=>{

    roster=d.zones;loaded=true;read();openZones.add(roster[0].name);

    $('captureArea').innerHTML+=roster.map(z=>'<option value="'+escape(z.name)+'">'+escape(z.name)+'</option>').join('');

    render();

  }).catch(()=>{$('captureResults').textContent='Capture roster could not be loaded. Refresh to try again.'});

})();
