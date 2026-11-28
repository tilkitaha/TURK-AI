function standardize(raw,entries,lexicon=[]){
 const text=String(raw).normalize("NFC");if(text.length>5000)return {text,changes:[],uncertain:[],status:"input_too_long"};
 const fold=s=>s.toLocaleLowerCase("tr-TR");const tokens=[...text.matchAll(/\p{L}+(?:['’]\p{L}+)*|\p{N}+|[^\s]/gu)];
 const byForm=new Map();for(const row of entries){let k=fold(row.form);if(!byForm.has(k))byForm.set(k,[]);byForm.get(k).push(row)}
 const maxWords=Math.max(1,...entries.map(r=>r.form.split(" ").length));let out="",cursor=0,changes=[],uncertain=[];
 for(let i=0;i<tokens.length;){let hit=null;
  for(let n=Math.min(maxWords,tokens.length-i);n>=1;n--){const start=tokens[i].index,end=tokens[i+n-1].index+tokens[i+n-1][0].length;const original=text.slice(start,end);const key=fold(original).replace(/\s+/g," ");const options=byForm.get(key);if(options){hit={n,start,end,original,options};break}}
  if(!hit){i++;continue}
  const targets=[...new Set(hit.options.map(r=>r.target))];const row=hit.options[0];
  if(targets.length!==1||hit.options.some(r=>!r.auto)){uncertain.push({form:hit.original,options:targets,reason:"Bağlam doğrulaması gerekli"});i+=hit.n;continue}
  let target=row.target;if(hit.original===hit.original.toLocaleUpperCase("tr-TR"))target=target.toLocaleUpperCase("tr-TR");else if(hit.original[0]===hit.original[0].toLocaleUpperCase("tr-TR"))target=target[0].toLocaleUpperCase("tr-TR")+target.slice(1);
  out+=text.slice(cursor,hit.start)+target;cursor=hit.end;changes.push({from:hit.original,to:target,rule:row.id,region:row.region,provenance:row.provenance});i+=hit.n;
 }
 out+=text.slice(cursor);
 const words=new Set(tokens.map(t=>fold(t[0])));for(const row of lexicon){if(words.has(fold(row.form))&&!byForm.has(fold(row.form))&&!uncertain.some(x=>fold(x.form)===fold(row.form))&&row.form!==row.gloss)uncertain.push({form:row.form,options:[...new Set(lexicon.filter(x=>x.form===row.form).map(x=>x.gloss))],reason:"Sözlük önerisi; otomatik çekim uygulanmadı"})}
 return {text:out,changes,uncertain,status:uncertain.length?"review_needed":changes.length?"candidate_normalization":"no_known_change"};
}
