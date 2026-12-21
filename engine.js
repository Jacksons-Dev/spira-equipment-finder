/* Browser equivalent of the local equipment search and reference scenario.
   All RNG arithmetic intentionally uses 32-bit integer operations. */
(function(root){
  'use strict';
  const POPULATION=4096, CONSTANTS={10:[0x4c302a37,0x7921],12:[0x464279a5,0xfb8d],13:[0x2fdb6f1d,0xb409]};
  const transform=x=>((x>>16)+(x<<16))|0;
  const abilityId=v=>(v>>>8)===0x80?v&255:null;
  const cmp=(a,b)=>a<b?-1:a>b?1:0;
  const key=(c,k,n,a)=>c+'|'+k+'|'+n+'|'+a.join(',');
  const slotsFor=(v,r)=>Math.min(4,Math.max(1,Math.floor((v+r-4)/4)));
  const rollsFor=(v,r)=>Math.max(0,Math.floor((v+r-4)/8));
  let population;
  function draws(){
    if(population)return population;
    population=[];
    for(let day=0;day<256;day++){
      let x=(Math.imul((Math.imul(day+1,0x420c56d7)+0x2e0a)|0,0x5d588b65)+0x3c35)|0;
      let state=transform(x),streams={};
      for(let i=0;i<14;i++){
        state=transform((Math.imul(state,0x5d588b65)+0x3c35)|0);
        if(!CONSTANTS[i])continue;
        let v=state&0x7fffffff,[m,c]=CONSTANTS[i],values=[];
        for(let j=0;j<({10:18,12:19,13:47})[i];j++){
          v=transform((Math.imul(v,m)^c)|0);values.push(v&0x7fffffff);
        }
        streams[i]=values;
      }
      for(let offset=0;offset<16;offset++)
        population.push([streams[10][offset+2],streams[12].slice(offset,offset+4),streams[13].slice(offset,offset+32)]);
    }
    return population;
  }
  function create(data){
    const gearName=o=>root.SpiraGearNames.nameFor(o.character,o.kind,o.slots,o.abilities);
    const abilityNames=data.abilities.map(a=>[a.id,a.name.toLowerCase().replace(/[^a-z0-9]/g,'')]);
    const groups=[];
    for(let a of data.abilities)groups[a.id]=a.group_id;
    const enemies=new Map(data.enemies.map(e=>[e.id,e]));
    const compatCache=new Map(),distCache=new Map();
    let scenario='';
    function compatible(pool,slot,roll){
      let cacheKey=slot+'/'+roll+'/'+pool.join(',');
      if(compatCache.has(cacheKey))return compatCache.get(cacheKey);
      let ids=pool.map(abilityId),initial=ids[0]===null?[]:[ids[0]];
      let slotSet=new Set(),rollSet=new Set();
      for(let r=0;r<8;r++){slotSet.add(slotsFor(slot,r));rollSet.add(rollsFor(roll,r))}
      let result=[];
      for(let n of slotSet){
        let states=new Map([[initial.join(','),initial]]);
        for(let count=0;count<=Math.max(...rollSet);count++){
          if(rollSet.has(count))for(let a of states.values())result.push([n,a]);
          let next=new Map();
          for(let a of states.values())for(let id of ids.slice(1)){
            let b=a;
            if(a.length<n&&id!==null&&!a.some(x=>groups[x]===groups[id]))b=[...a,id].sort((x,y)=>x-y);
            next.set(b.join(','),b);
          }
          states=next;
        }
      }
      if(compatCache.size>20000)compatCache.clear();
      compatCache.set(cacheKey,result);return result;
    }
    function candidates(e,owners){
      let result=[];
      for(let p of e.pools){
        if(!owners.has(p.character))continue;
        for(let [slots,abilities] of compatible(p.slots,e.slot_byte,e.roll_byte))
          result.push({character:p.character,kind:p.kind,slots,abilities,empty:slots-abilities.length});
      }
      return result;
    }
    function distribution(e,party,killer,override){
      let sc=party.join(',')+'/'+killer+'/'+override;
      if(sc!==scenario){distCache.clear();scenario=sc}
      if(distCache.has(e.id))return distCache.get(e.id);
      let owners=[...party];if(killer>=0)owners.push(killer,killer,killer);
      let pools=new Map(e.pools.map(p=>[p.character+'|'+p.kind,p.slots.map(abilityId)]));
      let counts=new Map();
      for(let [drop,types,abilities] of draws()){
        if(!e.drop_byte||(!override&&drop%255>=e.drop_byte))continue;
        let c=owners[types[0]%owners.length],kind=(types[1]&1)?'armour':'weapon';
        let n=slotsFor(e.slot_byte,types[2]&7),rolls=rollsFor(e.roll_byte,types[3]&7);
        let pool=pools.get(c+'|'+kind),a=pool[0]===null?[]:[pool[0]];
        for(let i=0;i<rolls&&a.length<n;i++){
          let id=pool[1+abilities[i]%7];
          if(id!==null&&!a.some(x=>groups[x]===groups[id]))a.push(id);
        }
        a.sort((x,y)=>x-y);
        let k=key(c,kind,n,a),entry=counts.get(k);
        if(entry)entry.count++;
        else counts.set(k,{character:c,kind,slots:n,abilities:a,empty:n-a.length,count:1});
      }
      let result=[...counts.values()];distCache.set(e.id,result);return result;
    }
    function parse(q){
      let party=[...new Set((q.getAll('party').length?q.getAll('party'):[0,1,2,3,4,5,6]).map(Number))].sort((a,b)=>a-b);
      let abilityText=(q.get('abilityText')??'').trim().toLowerCase().replace(/[^a-z0-9]/g,'');
      return {party,typedAbilities:abilityText?new Set(abilityNames.filter(([,n])=>n.includes(abilityText)).map(([id])=>id)):null,killer:Number(q.get('killer')??0),override:q.get('override')==='1',
        char:Number(q.get('character')??-1),kind:q.get('kind')??'either',
        slots:Number(q.get('slots')??-1),empty:Number(q.get('empty')??-1),
        gear:(q.get('gear')??'').trim().toLowerCase(),required:q.getAll('ability').map(Number),term:(q.get('q')??'').toLowerCase(),
        order:q.get('sort')??'name',include:q.get('include')==='1'};
    }
    function matches(o,f,checkCharacter=true){
      return (!checkCharacter||f.char===-1||o.character===f.char)&&
        (f.kind==='either'||o.kind===f.kind)&&(f.slots===-1||o.slots===f.slots)&&
        (f.empty===-1||o.empty===f.empty)&&f.required.every(a=>o.abilities.includes(a))&&
        (!f.gear||gearName(o).toLowerCase().includes(f.gear))&&
        (!f.typedAbilities||o.abilities.some(a=>f.typedAbilities.has(a)));
    }
    const percent=n=>n*100/POPULATION;
    function search(q){
      let f=parse(q),owners=new Set([...f.party,...(f.killer>=0?[f.killer]:[])]),result=[];
      for(let e of data.enemies){
        if(!e.drop_byte||(f.term&&!e.name.toLowerCase().includes(f.term)&&!String(e.id).includes(f.term)))continue;
        if(!candidates(e,owners).some(o=>matches(o,f)))continue;
        let counts=distribution(e,f.party,f.killer,f.override),base=0,any=0,selected=0,per=Array(7).fill(0);
        for(let o of counts){
          base+=o.count;
          if(matches(o,f,false)){
            any+=o.count;per[o.character]+=o.count;
            if(f.char===-1||o.character===f.char)selected+=o.count;
          }
        }
        if(!f.include&&selected===0)continue;
        result.push({id:e.id,name:e.name,zones:e.zones,drop_byte:e.drop_byte,
          base_percent:percent(base),any_percent:percent(any),matching_percent:percent(selected),
          character_percent:per.map(percent)});
      }
      result.sort((a,b)=>{
        if(f.order==='id')return a.id-b.id;
        if(f.order==='threshold')return b.drop_byte-a.drop_byte||cmp(a.name,b.name);
        if(f.order==='probability')return b.matching_percent-a.matching_percent||cmp(a.name,b.name);
        return cmp(a.name.toLowerCase(),b.name.toLowerCase())||a.id-b.id;
      });
      return result;
    }
    function outcomes(e,q){
      let f=parse(q),counts=distribution(e,f.party,f.killer,f.override);
      let total=counts.reduce((n,o)=>n+o.count,0);
      let rows=counts.filter(o=>matches(o,f)).map(o=>({...o,gear_name:gearName(o),percent:percent(o.count),of_drops:total?o.count*100/total:0}));
      rows.sort((a,b)=>b.count-a.count||a.character-b.character||cmp(a.kind,b.kind)||a.slots-b.slots||cmp(a.abilities.join(','),b.abilities.join(',')));
      let alternatives=[];
      if(f.include){
        let observed=new Set(counts.map(o=>key(o.character,o.kind,o.slots,o.abilities)));
        let owners=new Set([...f.party,...(f.killer>=0?[f.killer]:[])]);
        alternatives=candidates(e,owners).filter(o=>matches(o,f)&&!observed.has(key(o.character,o.kind,o.slots,o.abilities)));
      }
      return {available:true,denominator:POPULATION,drop_count:total,outcomes:rows,alternatives:alternatives.map(o=>({...o,gear_name:gearName(o)}))};
    }
    function enemy(e){
      return {...e,pools:e.pools.map(p=>({...p,slots:p.slots.map(raw=>({raw,ability:abilityId(raw)}))}))};
    }
    return {request(path){
      let url=new URL(path,'https://local.invalid'),p=url.pathname;
      if(p==='/api/meta')return {characters:data.characters,zones:data.zones,abilities:[...data.abilities].sort((a,b)=>cmp(a.name,b.name))};
      if(p==='/api/search')return search(url.searchParams);
      let m=p.match(/^\/api\/(enemy|outcomes)\/(\d+)$/);
      if(m){let e=enemies.get(Number(m[2]));if(!e)throw Error('Unknown enemy');
        return m[1]==='enemy'?enemy(e):outcomes(e,url.searchParams)}
      throw Error('Unknown request');
    }};
  }
  root.SpiraEngine={create};
})(globalThis);
