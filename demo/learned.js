function learnParallel(rows){
 const counts=new Map(),suffixes=new Map();
 const words=s=>[...s.toLocaleLowerCase("tr-TR").matchAll(/\p{L}+/gu)].map(m=>m[0]);
 for(const r of rows.filter(r=>r.split==="train")){
  const a=words(r.input),b=words(r.target);if(a.length!==b.length)continue;
  for(let i=0;i<a.length;i++){if(a[i]===b[i])continue;let m=counts.get(a[i])||new Map();m.set(b[i],(m.get(b[i])||0)+1);counts.set(a[i],m);
   // Restrict induction to the colloquial progressive marker, with preserved stem.
   const x=a[i].match(/^(\p{L}{2,}[ıiuü])(yom|yon|yoz)$/u);if(x&&b[i].startsWith(x[1])){
    const end=b[i].slice(x[1].length),key=x[2]+"|"+end;let forms=suffixes.get(key)||new Set();forms.add(a[i]);suffixes.set(key,forms);
   }
  }
 }
 const entries=[];for(const [form,m] of counts){const ranked=[...m].sort((a,b)=>b[1]-a[1]);if(ranked.length===1&&ranked[0][1]>=2)entries.push({id:"learned-"+form,form,target:ranked[0][0],region:"shared",provenance:"learned_parallel",auto:true,support:ranked[0][1]})}
 const suffix=[];for(const [key,forms] of suffixes){const [from,to]=key.split("|");if(forms.size>=5&&({yom:"yorum",yon:"yorsun",yoz:"yoruz"}[from]===to))suffix.push({from,to,support:forms.size})}
 return {entries,suffix};
}

function normalizeHybrid(raw,dict,lex,model,productive=false){
 const input=String(raw).normalize("NFC");
 if(input.length>5000)return {text:input,changes:[],uncertain:[],status:"input_too_long"};
 // Preserve URL/email/code spans; process independently to avoid rewriting identifiers.
 const protectedPattern=/https?:\/\/[^\s]+|www\.[^\s]+|[\p{L}\p{N}._%+-]+@[\p{L}\p{N}.-]+\.[\p{L}]{2,}|`[^`\n]*`/gu;
 const fold=s=>s.toLocaleLowerCase("tr-TR");
 const known=new Set(dict.map(r=>fold(r.form)));
 const merged=dict.concat(model.entries.filter(r=>!known.has(r.form)));
 const allowed=new Set(merged.map(r=>fold(r.form)));
 const allChanges=[],allUncertain=[];
 function part(s){
  const candidates=[];
  for(const m of s.matchAll(/\p{L}+/gu)){
   const w=fold(m[0]);if(allowed.has(w)||m[0]!==w)continue;
   const x=w.match(/^(\p{L}{2,}[ıiuü])(yom|yon|yoz)$/u);if(!x)continue;
   const rule=model.suffix.find(r=>r.from===x[2]);if(!rule)continue;
   const target=x[1]+rule.to;
   candidates.push({id:"productive-"+rule.from,form:w,target,region:"shared",provenance:"learned_suffix",auto:productive,support:rule.support});
  }
  // Context cues are explanations, not certainty. Lexical candidates stay unchanged.
  const res=standardize(s,merged.concat(candidates),lex);
  for(const u of res.uncertain){
   const t=fold(s);
   if(["çimmek","çimmeye","çimdim","çimiyom"].includes(fold(u.form))){
    if(/duş|banyo/u.test(t))u.context="Duş/banyo bağlamı yıkanma anlamını destekliyor.";
    else if(/deniz|havuz/u.test(t)){u.options=[...new Set([...u.options,"yüzmek"])];u.context="Deniz/havuz bağlamında yüzme anlamı da mümkün."}
   }
   if(fold(u.form)==="burma"){u.context=/musluk|su|lavabo/u.test(t)?"Su bağlamında musluk anlamı mümkün.":/bilezik|altın/u.test(t)?"Takı bağlamında standart biçim korunmalı.":"Bağlam yetersiz; otomatik değişiklik yapılmadı."}
  }
  allChanges.push(...res.changes);allUncertain.push(...res.uncertain);return res.text;
 }
 let out="",cursor=0;for(const m of input.matchAll(protectedPattern)){out+=part(input.slice(cursor,m.index))+m[0];cursor=m.index+m[0].length}out+=part(input.slice(cursor));
 return {text:out,changes:allChanges,uncertain:allUncertain,status:allUncertain.length?"review_needed":allChanges.length?"candidate_normalization":"no_known_change"};
}

function normalizationMetrics(rows,fn){
 let exact=0,changed=0,preserved=0,preservationN=0,uncertain=0;const errors=[];
 for(const r of rows){const p=fn(r.input);if(p.text===r.target)exact++;else errors.push({input:r.input,expected:r.target,actual:p.text});if(p.text!==r.input)changed++;if(r.input===r.target){preservationN++;if(p.text===r.input)preserved++}if(p.uncertain.length)uncertain++;}
 return {n:rows.length,exact,exactMatch:exact/rows.length,changed,unchangedCorrect:preserved,unchangedN:preservationN,review:uncertain,errors};
}
