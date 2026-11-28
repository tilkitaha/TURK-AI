const fs=require('node:fs');
const path=require('node:path');
const assert=require('node:assert/strict');
const engine=fs.readFileSync(path.join(__dirname,'engine.js'),'utf8');
const api=new Function(engine+'\nreturn {normalize,analyze,fit,classify,metrics,tune,lookup,render}')();
const rows=JSON.parse(fs.readFileSync(path.join(__dirname,'../data/commands_v2.json'),'utf8'));
const lex=JSON.parse(fs.readFileSync(path.join(__dirname,'../data/lexicon_v2.json'),'utf8'));
const a=api.analyze;
const checks=[
['Turkish casing',()=>api.normalize('I İ')==='ı i'],
['colloquial command',()=>a('hele bi sesi kıs',true).intent==='volume_down'],
['negation',()=>a('hele bi sesi kısma',true).intent==='clarify'],
['invalid time',()=>a('25:90 alarm kur',true).intent==='clarify'],
['midnight',()=>a('00:00 alarm kur',true).slots.hour===0],
['coordination',()=>a('wifi aç ve kapat',true).intent==='clarify'],
['ambiguity',()=>a('wifi aç veya kapat',true).intent==='clarify'],
['time preservation',()=>a('hele bi 10:20 alarm kur',true).slots.minute===20],
['consent disabled',()=>api.render(a('8 alarm kur'),'friendly','en-US',false).includes('08:00')],
['locale formatting',()=>api.render(a('8 alarm kur'),'friendly','en-US',true).includes('8:00 AM')],
['deduplication',()=>new Set(rows.map(r=>api.normalize(r.text))).size===rows.length],
['regional lexical overlap',()=>api.lookup('çimmek',lex).length>1],
['source provenance',()=>lex.every(r=>Boolean(r.source)===(r.provenance==='documented_gloss'))],
['split-family separation',()=>[...new Set(rows.map(r=>r.family))].every(f=>new Set(rows.filter(r=>r.family===f).map(r=>r.split)).size===1)],
];
for(const [name,fn] of checks){assert.ok(fn(),name);console.log('PASS',name)}
const model=api.fit(rows),threshold=api.tune(rows,model),test=rows.filter(r=>r.split==='test');
console.log(JSON.stringify({threshold,results:{rules:api.metrics(test,s=>a(s)),regional:api.metrics(test,s=>a(s,true)),nearestNeighbor:api.metrics(test,s=>api.classify(s,model,threshold))}},null,2));
