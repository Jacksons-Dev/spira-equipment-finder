/* Local request adapter. The worker keeps calculations off the UI thread. */
const localRequest=(()=>{
  let worker,sequence=0,pending=new Map(),failure;
  try{
    worker=new Worker(new URL('worker.js?v=2',document.baseURI));
    worker.onmessage=({data})=>{
      let p=pending.get(data.id);
      if(!p)return;
      pending.delete(data.id);
      data.error?p.reject(Error(data.error)):p.resolve(data.result);
    };
    worker.onerror=()=>{
      failure=Error('The equipment calculation worker could not start');
      for(let p of pending.values())p.reject(failure);
      pending.clear();
    };
  }catch(e){failure=e}
  return path=>new Promise((resolve,reject)=>{
    if(failure){reject(failure);return}
    let id=++sequence;pending.set(id,{resolve,reject});
    worker.postMessage({id,path});
  });
})();
