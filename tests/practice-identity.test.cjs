const test=require('node:test');const assert=require('node:assert/strict');
const Identity=require('../assets/practice-identity.js');const Store=require('../assets/study-store.js');
const manifest=require('../data/practice-identities.json');
function memory(initial={}){const values=new Map(Object.entries(initial));return {getItem:k=>values.get(k)||null,setItem:(k,v)=>values.set(k,String(v))};}
function aliases(){const result={};Object.entries(manifest.lectures).forEach(([lecture,rows])=>rows.forEach(row=>(row.legacy_ids||[]).forEach(id=>result[lecture+'/'+id]=lecture+'/'+row.id)));return result;}
function proofs(){const result={};Object.entries(manifest.lectures).forEach(([lecture,rows])=>rows.forEach(row=>Object.entries(row.legacy_prompts||{}).forEach(([id,prompt])=>result[lecture+'/'+id]=prompt)));return result;}
test('inserting a question before old questions preserves their IDs and current display order',()=>{
 const first={id:'question-1',prompt:'old first'},second={id:'question-2',prompt:'old second'},inserted={id:'question-3',prompt:'new question'};
 const rows=[inserted,first,second];
 assert.equal(Identity.resolve(rows,' old  first ').id,'question-1');
 assert.equal(Identity.resolve(rows,'old second').id,'question-2');
 assert.equal(Identity.locate({questions:{'1/one':rows}},'1/one/question-1').number,2);
 assert.equal(Identity.resolve(rows,'unregistered'),null);
 assert.equal(Identity.resolve([...rows,{id:'question-4',prompt:'old first'}],'old first'),null);
});
test('HEAD-verified legacy record is copied, retained, backed up and import/export round-trips',()=>{
 const lecture='29428/digital-orientation',row=manifest.lectures[lecture].find(row=>(row.legacy_ids||[]).includes('practice-1'));
 assert(row,'must use an actual HEAD-confirmed course question');
 const legacy=lecture+'/practice-1',stable=lecture+'/'+row.id;
 const original=JSON.stringify({schema:'lut-learning',version:1,lectures:{},practice:{[legacy]:{status:'wrong',bookmarked:true,prompt:row.legacy_prompts['practice-1'],updatedAt:10}}});
 const storage=memory({[Store.key]:original}),store=Store.create(storage,{practiceAliases:aliases(),practiceProofs:proofs(),now:()=>20});
 assert.equal(store.read().practice[stable].status,'wrong');assert.equal(storage.getItem(Store.key),original,'reading must not overwrite source');
 store.setPractice(stable,{status:'done'});
 assert.equal(storage.getItem(Store.migrationBackupKey),original);
 assert.equal(store.read().practice[legacy].status,'wrong');assert.equal(store.read().practice[stable].status,'done');
 const exported=store.exportData(),target=Store.create(memory(),{practiceAliases:aliases(),practiceProofs:proofs()});target.importData(exported);
 assert.equal(target.read().practice[stable].status,'done');assert.equal(target.read().practice[legacy].status,'wrong');
 store.setPractice(stable,{status:'retry'});assert.equal(storage.getItem(Store.migrationBackupKey),original,'backup is immutable');
});
test('unconfirmed legacy mappings remain readable and exportable without guessing',()=>{
 const legacy='30352/ch12-not-open/practice-1';assert.equal(aliases()[legacy],undefined);
 const storage=memory(),store=Store.create(storage,{practiceAliases:aliases(),practiceProofs:proofs()});
 store.importData(JSON.stringify({schema:'lut-learning',version:1,lectures:{},practice:{[legacy]:{status:'wrong',bookmarked:true,prompt:'Old integer-part question',updatedAt:10}}}));
 assert.equal(store.read().practice[legacy].status,'wrong');
 assert.equal(store.read().practice['30352/ch12-not-open/question-1'],undefined);
 assert(JSON.parse(store.exportData()).practice[legacy]);
});
test('newer imported legacy data updates only its confirmed stable counterpart',()=>{
 const source='1/one/practice-2',target='1/one/question-7';const store=Store.create(memory(),{practiceAliases:{[source]:target},practiceProofs:{[source]:'old'},now:()=>50});
 store.setPractice(target,{status:'done'});
 store.importData(JSON.stringify({schema:'lut-learning',version:1,lectures:{},practice:{[source]:{status:'wrong',bookmarked:true,prompt:'old',updatedAt:100}}}));
 assert.equal(store.read().practice[target].status,'wrong');assert.equal(store.read().practice[source].status,'wrong');
});
test('backup failure prevents overwriting original records',()=>{
 const original=JSON.stringify({schema:'lut-learning',version:1,lectures:{},practice:{}}),storage=memory({[Store.key]:original});
 const set=storage.setItem;storage.setItem=(key,value)=>{if(key===Store.migrationBackupKey)throw Error('quota');set(key,value);};
 const store=Store.create(storage);assert.equal(store.setPractice('1/one/question-1',{status:'wrong'}).persisted,false);
 assert.equal(storage.getItem(Store.key),original);assert.equal(store.read().practice['1/one/question-1'].status,'wrong');
});

test('same legacy ID with a different historic prompt is retained but never guessed',()=>{
 const legacy='1/one/practice-1',stable='1/one/question-1';
 const store=Store.create(memory(),{practiceAliases:{[legacy]:stable},practiceProofs:{[legacy]:'verified HEAD prompt'}});
 store.importData(JSON.stringify({schema:'lut-learning',version:1,lectures:{},practice:{[legacy]:{status:'wrong',bookmarked:true,prompt:'a different old question',updatedAt:99}}}));
 assert.equal(store.read().practice[stable],undefined);assert.equal(store.read().practice[legacy].prompt,'a different old question');
});

test('retaining old and new records does not make a valid exported backup unimportable at the old 2MB limit',()=>{
 const practice={};for(let n=1;n<=900;n++){for(const kind of ['practice','question'])practice['1/one/'+kind+'-'+n]={status:'wrong',bookmarked:true,prompt:'x'.repeat(1200),updatedAt:n};}
 const input=JSON.stringify({schema:'lut-learning',version:1,lectures:{},practice});assert(input.length>2000000);
 const store=Store.create(memory());store.importData(input);const target=Store.create(memory());target.importData(store.exportData());
 assert.equal(Object.keys(target.read().practice).length,1800);
});
