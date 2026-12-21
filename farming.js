(function(root){
  'use strict';
  function estimate(probability,confidence){
    if(!Number.isFinite(probability)||probability<0||probability>1||
       !Number.isFinite(confidence)||confidence<=0||confidence>=1)return null;
    if(probability===0)return null;
    if(probability===1)return {average:1,required:1};
    return {average:1/probability,required:Math.max(1,Math.ceil(Math.log1p(-confidence)/Math.log1p(-probability)))};
  }
  const api={estimate};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;
  else root.SpiraFarming=api;
})(globalThis);
