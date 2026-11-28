function normalize(text){return String(text).normalize("NFC").toLocaleLowerCase("tr-TR").replace(/[’‘]/g,"'").replace(/\s+/g," ").trim().replace(/[.!?]+$/,"").trim()}

function analyze(raw,adapt=false){
 const text=normalize(raw); const clarify=reason=>({intent:"clarify",slots:{},normalized:text,reason,source:"guard"});
 if(!text||text.length>500)return clarify("Boş veya çok uzun girdi");
 if(/\b(?:açma|kapatma|kurma|kısma|artırma|yükseltme|değil|hayır|sakın|istemiyorum|etme|bırakma|veya|ya da|ama|sonra|ve|ignore|instructions|yoksay)\b/u.test(text))return clarify("Olumsuzluk veya belirsizlik");
 // JS word boundaries are ASCII: explicitly check Unicode token boundaries too.
 if(/(?:^|[^\p{L}])(?:açma|kapatma|kurma|kısma|artırma|yükseltme|değil|hayır|sakın|istemiyorum|etme|bırakma|veya|ya da|ama|sonra|ve|ignore|instructions|yoksay)(?=$|[^\p{L}])/u.test(text))return clarify("Olumsuzluk veya belirsizlik");
 for(const m of text.matchAll(/(?<!\d)(\d{1,2}):(\d{2})(?!\d)/g))if(+m[1]>23||+m[2]>59)return clarify("Geçersiz saat");
 let t=text;
 if(adapt)t=t.replace(/^(?:hele bi(?:r)? |lütfen )/u,"").replace(/ lütfen$/u,"").replace(/ (?:bi|bir|biraz) (?=aç$|kapat$|kıs$|artır$|azalt$|yükselt$)/u," ").replace(/^kablosuz bağlantıyı /u,"kablosuz ağı ").replace(/^ses seviyesini /u,"sesi ");
 const out=(intent,slots={})=>({intent,slots,normalized:t,reason:"Tam dilbilgisi eşleşmesi",source:t===text?"rules":"regional_rules"});
 if(/^(?:wi[ -]?fi(?:'yi)?|kablosuz ağı) (?:aç|etkinleştir)$/u.test(t))return out("wifi_on");
 if(/^(?:wi[ -]?fi(?:'yi)?|kablosuz ağı) (?:kapat|devre dışı bırak)$/u.test(t))return out("wifi_off");
 if(/^sesi (?:aç|artır|yükselt)$/u.test(t))return out("volume_up");
 if(/^sesi (?:kıs|azalt|düşür)$/u.test(t))return out("volume_down");
 const alarm=t.match(/^(?:saat )?(\d{1,2})(?::(\d{2}))?(?:\s*'?(?:e|a|ye|ya))? (?:alarm kur|için alarm ayarla)$/u);
 if(alarm){const hour=+alarm[1],minute=+(alarm[2]||0);if(hour>23||minute>59)return clarify("Geçersiz saat");return out("alarm_set",{hour,minute})}
 return {intent:"clarify",slots:{},normalized:t,reason:"Desteklenen komut bulunamadı",source:"abstain"};
}

function features(text){const t=" "+normalize(text)+" ";const f=new Set();for(const n of [2,3,4])for(let i=0;i+n<=t.length;i++)f.add(t.slice(i,i+n));return f}

function similarity(a,b){let overlap=0;for(const x of a)if(b.has(x))overlap++;return overlap/Math.sqrt(a.size*b.size||1)}

function fit(rows){return rows.filter(r=>r.split==="train").map(r=>({intent:r.intent,features:features(r.text)}))}

function classify(raw,model,threshold){const f=features(raw);const scores=model.map(r=>({intent:r.intent,score:similarity(f,r.features)})).sort((a,b)=>b.score-a.score);const best=scores[0];const guard=analyze(raw,true);if(guard.source==="guard")return {intent:"clarify",slots:{},score:0};if(!best||best.score<threshold)return {intent:"clarify",slots:{},score:best?.score||0};if(best.intent==="alarm_set")return guard.intent==="alarm_set"?{intent:best.intent,slots:guard.slots,score:best.score}:{intent:"clarify",slots:{},score:best.score};return {intent:best.intent,slots:{},score:best.score}}

function metrics(rows,fn){const labels=["wifi_on","wifi_off","volume_up","volume_down","alarm_set","clarify"];const pairs=rows.map(r=>[r,fn(r.text)]);const acc=pairs.filter(([a,b])=>a.intent===b.intent).length;const exact=pairs.filter(([a,b])=>a.intent===b.intent&&JSON.stringify(a.slots)===JSON.stringify(b.slots)).length;const f1=labels.map(l=>{let tp=0,fp=0,fn=0;for(const [a,b] of pairs){if(a.intent===l&&b.intent===l)tp++;else if(b.intent===l)fp++;else if(a.intent===l)fn++}return 2*tp/(2*tp+fp+fn||1)});return {n:rows.length,correct:acc,accuracy:acc/rows.length,exactMatch:exact/rows.length,macroF1:f1.reduce((a,b)=>a+b,0)/labels.length}}

function tune(rows,model){return [0.35,0.45,0.55,0.65,0.75,0.85].map(t=>({threshold:t,...metrics(rows.filter(r=>r.split==="dev"),s=>classify(s,model,t))})).sort((a,b)=>b.macroF1-a.macroF1||b.threshold-a.threshold)[0].threshold}

function lookup(raw,lexicon,region="all"){const t=normalize(raw);return lexicon.filter(r=>(region==="all"||r.region===region)&&(normalize(r.form)===t||(" "+t+" ").includes(" "+normalize(r.form)+" ")))}

function render(p,tone="neutral",locale="tr-TR",consent=false){if(!consent){tone="neutral";locale="tr-TR"}const tr=locale==="tr-TR";if(p.intent==="clarify")return tr?(tone==="friendly"?"Biraz daha açık söyler misin?":"Lütfen komutu netleştirin."):"Please clarify your command.";const labels={wifi_on:["Wi-Fi açma","Enable Wi-Fi"],wifi_off:["Wi-Fi kapatma","Disable Wi-Fi"],volume_up:["Sesi artırma","Increase volume"],volume_down:["Sesi azaltma","Decrease volume"]};let label;if(p.intent==="alarm_set"){let h=p.slots.hour,m=String(p.slots.minute).padStart(2,"0");let time=locale==="en-US"?`${h%12||12}:${m} ${h<12?"AM":"PM"}`:`${String(h).padStart(2,"0")}:${m}`;label=tr?`${time} için alarm kurma`:`Set an alarm for ${time}`}else label=labels[p.intent][tr?0:1];return (tone==="friendly"?(tr?"Anladım! ":"Got it! "):tone==="formal"?(tr?"Talebiniz analiz edildi. ":"Your request has been analyzed. "):"")+(tr?"Algılanan komut: ":"Detected command: ")+label+"."}
