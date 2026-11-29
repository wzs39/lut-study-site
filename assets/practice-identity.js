(function(root,factory){
  var api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.LUTPracticeIdentity=api;
})(typeof globalThis!=='undefined'?globalThis:this,function(){
  'use strict';
  function normalize(value){return String(value||'').replace(/\s+/g,' ').trim();}
  function resolve(rows,prompt,explicit){
    var normalized=normalize(prompt);
    var matches=(rows||[]).filter(function(row){return row.prompt===normalized&&(!explicit||row.id===explicit);});
    return matches.length===1?matches[0]:null;
  }
  function locate(registry,id){
    var parts=id.split('/'),lecture=parts.slice(0,2).join('/');
    var rows=registry&&registry.questions&&registry.questions[lecture]||[];
    var index=rows.findIndex(function(row){return row.id===parts[2];});
    return index<0?null:{row:rows[index],number:index+1};
  }
  return {normalize:normalize,resolve:resolve,locate:locate};
});
