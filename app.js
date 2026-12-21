const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pct=v=>v==null?'Unavailable':Number(v.toFixed(4)).toString()+'%';
let chars=['Tidus','Yuna','Auron','Kimahri','Wakka','Lulu','Rikku'];
let abilities=new Map(),chosen=new Set(),zones=[],lastQuery='',request=0,refreshTimer;
const mobile=matchMedia('(max-width:720px)'),ZONE_PAGE=6;
let lastRows=[],zonePage=0,openZones=new Set([0]);
const an=id=>abilities.get(id)??('Ability '+id);
const normalizeAbility=v=>v.toLowerCase().replace(/[^a-z0-9]/g,'');
const get=localRequest;
function abilityList(){
  let term=normalizeAbility($('abilityFilter').value);
  $('abilities').innerHTML=[...abilities].filter(([id,n])=>n.trim()&&normalizeAbility(n).includes(term)).map(([id,n])=>
    '<label><input type="checkbox" data-ab="'+id+'" '+(chosen.has(id)?'checked':'')+'> '+esc(n)+'</label>').join('') ||
    '<div class="hint">No matching abilities</div>';
  $('selected').innerHTML=[...chosen].map(id=>'<span class="tag ability-chip">'+esc(an(id))+
    '<button type="button" class="remove-ability" data-remove="'+id+'" aria-label="Remove '+esc(an(id))+'">×</button></span>').join('')+
    (chosen.size?'<button type="button" id="clearAbilities" class="clear-abilities">Clear all</button>':'');
  $('mobileSelected').innerHTML=[...chosen].map(id=>'<span class="tag ability-chip">'+esc(an(id))+
    '<button type="button" class="remove-ability" data-remove="'+id+'" aria-label="Remove '+esc(an(id))+'">×</button></span>').join('');
}
$('mobileSelected').onclick=e=>{
  let remove=e.target.closest('[data-remove]');
  if(remove){chosen.delete(Number(remove.dataset.remove));abilityList();scheduleRefresh()}
};
$('selected').onclick=e=>{
  let remove=e.target.closest('[data-remove]');
  if(remove){chosen.delete(Number(remove.dataset.remove));abilityList();scheduleRefresh();return}
  if(e.target.closest('#clearAbilities')){chosen.clear();abilityList();scheduleRefresh()}
};
$('abilities').onchange=e=>{
  let id=Number(e.target.dataset.ab);
  e.target.checked?chosen.add(id):chosen.delete(id);
  $('abilityFilter').value='';
  abilityList();$('abilities').querySelector('[data-ab="'+id+'"]')?.focus();scheduleRefresh();
};
$('abilityFilter').oninput=()=>{abilityList();scheduleRefresh()};
$('abilityFilter').onkeydown=e=>{
  if(e.key!=='Enter')return;
  e.preventDefault();
  let term=normalizeAbility(e.target.value);
  let matches=[...abilities].filter(([id,n])=>normalizeAbility(n)===term);
  if(matches.length===1){chosen.add(matches[0][0]);e.target.value='';abilityList();scheduleRefresh()}
};
function query(){
  let p=new URLSearchParams();
  for(let k of ['q','gear','kind','character','slots','empty','sort','killer'])p.set(k,$(k).value);
  p.set('abilityText',$('abilityFilter').value);
  p.set('override',$('override').checked?'1':'0');
  p.set('include',$('include').checked?'1':'0');
  for(let a of chosen)p.append('ability',a);
  for(let e of $('party').querySelectorAll('input:checked'))p.append('party',e.value);
  return p;
}
async function run(){
  clearTimeout(refreshTimer);
  let p=query(),seq=++request;
  if(!$('party').querySelector('input:checked')){$('count').textContent='Select at least one party member';return}
  $('count').textContent='Searching...';
  try{
    let rows=await get('/api/search?'+p);
    if(seq!==request)return;
    lastQuery=p.toString();
    lastRows=rows;zonePage=0;openZones=new Set([0]);renderResults();
  }catch(e){if(seq===request)$('count').textContent=e.message}
}
function pageControls(id,page,total,change){
  let el=$(id);
  el.innerHTML=total>1?'<button type="button" data-step="-1" '+(page===0?'disabled':'')+'>Previous</button>'+
    '<span>Page '+(page+1)+' of '+total+'</span><button type="button" data-step="1" '+(page===total-1?'disabled':'')+'>Next</button>':'';
  el.onclick=e=>{let b=e.target.closest('[data-step]');if(b&&!b.disabled)change(page+Number(b.dataset.step))};
}
function farmingText(percent){
  const estimate=SpiraFarming.estimate(percent/100,Number($('farmingConfidence').value));
  if(!estimate)return 'Farming estimate unavailable';
  const average=Math.ceil(estimate.average).toLocaleString();
  const required=estimate.required.toLocaleString();
  const confidence=Math.round(Number($('farmingConfidence').value)*100);
  return 'Avg '+average+' kills | '+required+' kills for '+confidence+'%';
}
$('farmingConfidence').addEventListener('change',()=>{
  document.querySelectorAll('[data-farm-percent]').forEach(el=>{
    el.textContent=farmingText(Number(el.dataset.farmPercent));
  });
});
function renderResults(){
    let rows=lastRows;
    const enemyCard=r=>{
      let per=Object.entries(r.character_percent).filter(([,v])=>v>0).sort((a,b)=>b[1]-a[1])
        .map(([c,v])=>esc(chars[c])+' '+pct(v)).join(' · ');
      return '<details data-id="'+r.id+'"><summary><span class="enemy-name">'+esc(r.name)+
        ' <small class="enemy-id">#'+r.id+'</small></span><span class="result-metric">'+
        '<span>'+pct(r.matching_percent)+' <span class="metric-caption">per kill</span></span>'+
        '<span class="farm-estimate" data-farm-percent="'+r.matching_percent+'">'+farmingText(r.matching_percent)+'</span></span></summary>'+
        '<div class="sub"><span class="tag">Reference scenario</span><p>Any character '+pct(r.any_percent)+
        ' · Selected character '+pct(r.matching_percent)+' · Base drop '+pct(r.base_percent)+'</p>'+
        (per?'<p>'+per+'</p>':'')+'<div class="detail"></div></div></details>';
    };
    const groups=zones.map(z=>({name:z,rows:rows.filter(r=>r.zones.includes(z))}))
      .filter(g=>g.rows.length);
    const unassigned=rows.filter(r=>!r.zones.length);
    if(unassigned.length)groups.push({name:'Location unverified',rows:unassigned});
    $('count').textContent=rows.length+' matching enemies · '+groups.length+' sections';
    $('jumpZone').innerHTML='<option value="">Jump to zone</option>'+groups.map((g,i)=>
      '<option value="'+i+'">'+esc(g.name)+'</option>').join('');
    let visible=mobile.matches?groups.slice(zonePage*ZONE_PAGE,(zonePage+1)*ZONE_PAGE):groups;
    $('results').innerHTML=visible.map((g,i)=>{
      let index=mobile.matches?zonePage*ZONE_PAGE+i:i;
      return '<details class="zone" data-zone="'+index+'" '+(openZones.has(index)?'open':'')+'><summary>'+esc(g.name)+
      ' <small>· '+g.rows.length+' '+(g.rows.length===1?'enemy':'enemies')+'</small></summary>'+
      (g.name==='Location unverified'?'<p class="muted">No mapped positive-weight field encounter found. These may include scripted or test encounters.</p>':'')+
      '<div class="zone-enemies">'+g.rows.map(enemyCard).join('')+'</div></details>';
    }).join('') ||
      '<div class="panel empty-state">No enemies match these filters.</div>';
    $('expandZones').parentElement.hidden=!groups.length;
    pageControls('zonePages',zonePage,Math.ceil(groups.length/ZONE_PAGE),p=>{
      zonePage=p;renderResults();$('openFilters').scrollIntoView({block:'start'});
    });
}
$('jumpZone').onchange=e=>{
  if(e.target.value==='')return;
  let index=Number(e.target.value);zonePage=Math.floor(index/ZONE_PAGE);openZones.add(index);renderResults();
  let local=index%ZONE_PAGE;
  let target=$('results').querySelectorAll('.zone')[local];
  if(target)target.scrollIntoView({block:'start'});
  e.target.value='';
};
function scheduleRefresh(){
  clearTimeout(refreshTimer);
  ++request;
  $('count').textContent='Updating…';
  refreshTimer=setTimeout(run,250);
}
$('filters').onsubmit=e=>{e.preventDefault();run()};
$('q').addEventListener('input',scheduleRefresh);
$('gear').addEventListener('input',scheduleRefresh);
$('filters').addEventListener('change',e=>{
  if(e.target.matches('select, #party input, #override, #include'))scheduleRefresh();
});
async function detail(el){
  if(!el.open||el.dataset.loaded)return;
  el.dataset.loaded='1';let id=el.dataset.id,box=el.querySelector('.detail');
  box.textContent='Loading...';
  try{
    let data=await get('/api/outcomes/'+id+'?'+lastQuery);
    let r=await get('/api/enemy/'+id);
    let table=data.outcomes.map(o=>'<tr><td>'+esc(chars[o.character])+'</td><td>'+esc(o.gear_name)+'</td><td>'+esc(o.kind)+'</td><td>'+o.slots+
      '</td><td>'+esc(o.abilities.map(an).join(', ')||'No abilities')+
      (o.empty?' · '+o.empty+' empty':'')+'</td><td>'+pct(o.percent)+' <small>('+o.count+'/'+data.denominator+')</small></td><td>'+
      pct(o.of_drops)+'</td></tr>').join('');
    let alternatives=(data.alternatives||[]).map(o=>'<tr><td>'+esc(chars[o.character])+'</td><td>'+esc(o.gear_name)+'</td><td>'+esc(o.kind)+
      '</td><td>'+o.slots+'</td><td>'+esc(o.abilities.map(an).join(', ')||'No abilities')+
      (o.empty?' · '+o.empty+' empty':'')+'</td></tr>').join('');
    box.innerHTML='<h3>Complete equipment outcomes</h3><p class="muted">Percentages per kill in the reference scenario. '+
      'Each row includes all abilities on that piece of equipment.</p>'+
      (data.available?(table?'<div class="tablewrap"><table><thead><tr><th>Character</th><th>Gear name</th><th>Type</th><th>Slots</th><th>Abilities</th><th>Per kill</th><th>Of all drops</th></tr></thead><tbody>'+table+'</tbody></table></div>':
      '<p>No matching outcomes in this reference scenario. Other RNG histories may produce a match.</p>'):
      '<p>Select a killing character to calculate reference percentages.</p>')+
      (alternatives?'<details class="sub"><summary>Other pool-compatible combinations (unverified)</summary>'+
      '<p class="muted">These combinations were absent from the reference population. Reachability and probability remain unverified.</p>'+
      '<div class="tablewrap"><table><thead><tr><th>Character</th><th>Gear name</th><th>Type</th><th>Slots</th><th>Abilities</th></tr></thead><tbody>'+
      alternatives+'</tbody></table></div></details>':'')+
      '<details class="sub"><summary>Source and raw pools</summary><p>'+esc(r.source)+' · Text index '+r.text_index+
      '</p><p>Formation references '+esc(r.formations.join(', ')||'None')+
      '</p><div class="tablewrap"><table><thead><tr><th>Character</th><th>Type</th><th>Forced</th><th>Roll entries</th></tr></thead><tbody>'+
      r.pools.map(p=>'<tr><td>'+esc(chars[p.character])+'</td><td>'+esc(p.kind)+'</td><td>'+
      esc(p.slots[0].ability===null?'—':an(p.slots[0].ability))+'</td><td>'+
      esc(p.slots.slice(1).map(x=>x.ability===null?'—':an(x.ability)).join(', '))+'</td></tr>').join('')+
      '</tbody></table></div></details>';
    enhanceTables(box);
  }catch(e){box.textContent=e.message;delete el.dataset.loaded}
}
function enhanceTables(box){
  for(let table of box.querySelectorAll('table')){
    let labels=[...table.querySelectorAll('thead th')].map(h=>h.textContent);
    let rows=[...table.querySelectorAll('tbody tr')];
    for(let row of rows)[...row.cells].forEach((cell,i)=>{
      cell.dataset.label=labels[i]||'';
      let content=document.createElement('span');
      while(cell.firstChild)content.append(cell.firstChild);
      cell.append(content);
    });
    if(rows.length<=8)continue;
    let controls=document.createElement('div');
    controls.className='mobile-only mobile-pages';
    table.parentElement.after(controls);
    function show(page){
      rows.forEach((r,i)=>r.classList.toggle('mobile-row-hidden',Math.floor(i/8)!==page));
      let total=Math.ceil(rows.length/8);
      controls.innerHTML='<button type="button" data-step="-1" '+(page===0?'disabled':'')+'>Previous</button>'+
        '<span>Page '+(page+1)+' of '+total+'</span><button type="button" data-step="1" '+(page===total-1?'disabled':'')+'>Next</button>';
      controls.onclick=e=>{let b=e.target.closest('[data-step]');if(b&&!b.disabled)show(page+Number(b.dataset.step))};
    }
    show(0);
  }
}
document.addEventListener('toggle',e=>{if(e.target.matches('details[data-id]'))detail(e.target)},true);
document.addEventListener('toggle',e=>{
  if(e.target.isConnected&&e.target.matches('.zone')){
    let index=Number(e.target.dataset.zone);
    e.target.open?openZones.add(index):openZones.delete(index);
  }
},true);
$('expandZones').onclick=()=>{
  document.querySelectorAll('#results .zone').forEach(z=>{openZones.add(Number(z.dataset.zone));z.open=true});
};
$('collapseZones').onclick=()=>{
  openZones.clear();document.querySelectorAll('#results .zone').forEach(z=>z.open=false);
};
function filtersOpen(open){
  document.body.classList.toggle('filters-open',open);
  $('openFilters').setAttribute('aria-expanded',String(open));
  let panel=$('filterPanel');
  if(open){panel.setAttribute('role','dialog');panel.setAttribute('aria-modal','true');panel.setAttribute('aria-label','Search filters');$('closeFilters').focus()}
  else{panel.removeAttribute('role');panel.removeAttribute('aria-modal');panel.removeAttribute('aria-label');if(mobile.matches)$('openFilters').focus()}
}
$('openFilters').onclick=()=>filtersOpen(true);
$('closeFilters').onclick=$('showResults').onclick=()=>filtersOpen(false);
document.addEventListener('keydown',e=>{
  if(e.key==='Escape'&&document.body.classList.contains('filters-open'))filtersOpen(false);
  if(e.key==='Tab'&&document.body.classList.contains('filters-open')){
    let focusable=[...$('filterPanel').querySelectorAll('button:not(:disabled),input:not(:disabled),select:not(:disabled)')].filter(x=>x.getClientRects().length);
    if(e.shiftKey&&document.activeElement===focusable[0]){e.preventDefault();focusable.at(-1).focus()}
    else if(!e.shiftKey&&document.activeElement===focusable.at(-1)){e.preventDefault();focusable[0].focus()}
  }
});
mobile.addEventListener('change',()=>{
  filtersOpen(false);zonePage=0;renderResults();
});
$('eqtab').onclick=()=>window.scrollTo({top:0,behavior:'smooth'});
$('reset').onclick=()=>{HTMLFormElement.prototype.reset.call($('filters'));chosen.clear();abilityList();run()};
(async()=>{
  try{
    let m=await get('/api/meta');chars=m.characters;zones=m.zones;abilities=new Map(m.abilities.map(a=>[a.id,a.name]));
    abilityList();await run();
  }catch(e){
    $('connectionWarning').classList.remove('hidden');
    $('connectionWarning').textContent='The equipment data could not be loaded. Check your connection and refresh.';
  }
})();
