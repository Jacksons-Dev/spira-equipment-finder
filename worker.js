importScripts('gear-names.js?v=2','engine.js?v=2');
const ready=fetch(new URL('data/equipment.json',self.location.href)).then(r=>{
  if(!r.ok)throw Error('Equipment data could not be loaded');
  return r.json();
}).then(data=>SpiraEngine.create(data));
self.onmessage=async e=>{
  const {id,path}=e.data;
  try{
    const engine=await ready;
    self.postMessage({id,result:engine.request(path)});
  }catch(error){
    self.postMessage({id,error:error.message||'Equipment search failed'});
  }
};
