(()=>{
  const el=id=>document.getElementById(id);
  const escape=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const guide='https://www.supercheats.com/playstation2/walkthroughs/finalfantasyx-walkthrough20.txt';
  const notes={
    'Zu':{risk:'High risk without preparation',text:'Zzanmato suggests reducing Zu’s attack power, slowing it and applying Poison before repeated steals. Watch its Sonic Boom and defend when needed.'},
    'Iron Giant':{risk:'Preparation advised',text:'Reduce its attack power and slow it before keeping Rikku in to steal. Heal between turns and watch for Reaper.'},
    'Larva':{risk:'Preparation advised',text:'Prefer an encounter with two Larvas. Protect against lightning and isolate one target before repeated steals.'},
    'Qactuar':{risk:'High risk',text:'Steal briefly with Rikku and revive if needed. Finish the encounter before the party is overwhelmed.'},
    'Gold Element':{risk:'Preparation advised',text:'Remove other threats first. Lightning protection can help Rikku survive the elemental attacks.'},
    'Aerouge':{risk:'Preparation advised',text:'Remove other threats first and use lightning protection while stealing.'},
    'Kusariqqu':{risk:'High risk',text:'Keep Rikku out of the active party when the enemy acts. Its slow turns allow a quick switch in to steal and back out.'},
    'Wasp':{risk:'Lower risk in suggested encounter',text:'The guide favors the encounter with two Wasps and a Xiphos. Remove the Xiphos, then steal from the Wasps and heal as needed.'},
    'Nebiros':{risk:'High risk',text:'The guide suggests disabling accompanying enemies first. Keep Rikku healthy and avoid putting the Nebiros to sleep if a hit could defeat it.'}
  };
  let data=null;
  function tab(steals,changeHash=true){
    el('equipment').hidden=steals;el('steals').hidden=!steals;
    for(const [id,active] of [['eqtab',!steals],['stealtab',steals]]){
      el(id).classList.toggle('active',active);
      if(active)el(id).setAttribute('aria-current','page');else el(id).removeAttribute('aria-current');
    }
    el('breadcrumb').textContent=steals?'Steal Finder':'Equipment';
    if(changeHash)location.hash=steals?'steals':'equipment';
    window.scrollTo(0,0);
    if(steals&&data)render();
  }
  el('stealFilterToggle').onclick=()=>{
    let open=el('stealFilterToggle').getAttribute('aria-expanded')!=='true';
    el('stealFilterToggle').setAttribute('aria-expanded',String(open));
    el('stealFilterPanel').classList.toggle('mobile-open',open);
  };
  el('stealtab').onclick=()=>tab(true);
  el('eqtab').addEventListener('click',()=>tab(false));
  window.addEventListener('hashchange',()=>tab(location.hash==='#steals',false));
  function render(){
    if(!data)return;
    let term=el('stealItem').value.trim().toLowerCase(), enemy=el('stealEnemy').value.trim().toLowerCase();
    let zone=el('stealZone').value,slot=el('stealSlot').value;
    let matches=data.enemies.filter(r=>r.name.toLowerCase().includes(enemy)&&
      (slot==='either'?['normal','rare']:[slot]).some(k=>r[k].item.toLowerCase().includes(term)));
    let groups=data.zones.map(z=>({zone:z,rows:matches.filter(r=>r.encounters.some(e=>e.zone===z))})).filter(g=>g.rows.length);
    let unknown=matches.filter(r=>!r.encounters.length);
    if(unknown.length)groups.push({zone:'Location unverified',rows:unknown});
    if(zone)groups=groups.filter(g=>g.zone===zone);
    const unique=new Set(groups.flatMap(g=>g.rows.map(r=>r.id)));
    el('stealCount').textContent=unique.size+' enemies · '+groups.length+' zones';
    el('stealResults').innerHTML=groups.map((g,i)=>'<details class="steal-zone" '+(i===0?'open':'')+'><summary>'+escape(g.zone)+' <small>'+g.rows.length+' enemies</small></summary>'+
      g.rows.map(r=>{
        let note=notes[r.name], encounters=r.encounters.filter(e=>e.zone===g.zone);
        let slotText=k=>escape(r[k].item)+' ×'+r[k].quantity;
        return '<details class="steal-enemy"><summary><strong>'+escape(r.name)+'</strong><span class="steal-slots">'+
          '<span>Normal · '+slotText('normal')+'</span><span>Rare · '+slotText('rare')+'</span></span></summary><div class="steal-body">'+
          '<h3>General enemy notes</h3>'+(note?'<div class="steal-note"><p class="steal-risk">'+escape(note.risk)+'</p><p>'+escape(note.text)+'</p><p><a href="'+guide+'" target="_blank" rel="noopener">Zzanmato’s guide ↗</a></p></div>':
          '<p>Strategy not yet documented for this enemy.</p>')+
          '<h3>Steal mechanics</h3><p>Standard · 87.5% normal / 12.5% rare on success. Pickpocket · 50% each. Master Thief · rare slot.</p>'+
          '<h3>Recorded encounters</h3><p>Field table associations in this zone. Weights are within each encounter table group.</p><div class="encounter-list">'+
          (encounters.map(e=>{
            let plan=stealStrategyIndex.get(stealSignature(e.members));
            let related=plan?null:relatedStealStrategy(r.name,e.members);
            return '<details class="encounter-card"><summary><span>'+escape(e.members.join(' + '))+
              '</span><small>'+escape(e.formation)+' · '+e.weight+'/'+e.total+'</small></summary>'+
              (plan?'<div class="steal-note"><p>'+escape(plan.summary)+'</p><p><a href="'+guide+'" target="_blank" rel="noopener">Zzanmato’s guide ↗</a> · '+escape(g.zone)+'</p></div>':
              (related?'<div class="steal-note"><p>Related guide advice · different party: '+escape(related.party)+'</p><p>'+escape(related.summary)+'</p><p>Check whether this applies to the current formation. <a href="'+guide+'" target="_blank" rel="noopener">Guide ↗</a></p></div>':'<p>No matching encounter-specific advice reviewed yet.</p>'))+'</details>';
          }).join('')||'<p>No mapped field encounters.</p>')+
          '</div></div></details>';
      }).join('')+'</details>').join('')||'<div class="panel empty-state">No matching steal sources.</div>';
  }
  for(const id of ['stealItem','stealEnemy','stealZone','stealSlot'])el(id).addEventListener('input',render);
  el('stealReset').onclick=()=>{el('stealItem').value='';el('stealEnemy').value='';el('stealZone').value='';el('stealSlot').value='either';render()};
  fetch('data/steals.json').then(r=>{if(!r.ok)throw Error();return r.json()}).then(d=>{
    data=d;
    el('stealItems').innerHTML=[...new Set(d.enemies.flatMap(r=>[r.normal.item,r.rare.item]))].sort().map(n=>'<option value="'+escape(n)+'"></option>').join('');
    el('stealZone').innerHTML+=d.zones.map(z=>'<option>'+escape(z)+'</option>').join('');
    render();
  }).catch(()=>{el('stealResults').textContent='Could not load steal data. Refresh the page to retry.'});
  tab(location.hash==='#steals',false);
})();
