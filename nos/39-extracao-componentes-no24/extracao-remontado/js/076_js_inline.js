/* ∆7 · pipeline local de voz: DETECTAR → INTEGRAR → EXPANDIR → SELAR.
   O motor Mônada continua único proprietário do speechSynthesis. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.KOB_VOICE_ORB_BRIDGE=api})(globalThis,()=>{
'use strict';
const norm=s=>String(s??'').normalize('NFKC').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toUpperCase().trim();
const safeLang=s=>{const p=String(s||'pt-BR').replace(/_/g,'-');try{return Intl.getCanonicalLocales(p)[0]}catch{return 'pt-BR'}};
const path=(n,phase,size=100)=>Array.from({length:361},(_,i)=>{const t=i*Math.PI/180,r=.43*size*Math.cos(n*t);return (i?'L':'M')+(size/2+r*Math.cos(t+phase)).toFixed(3)+' '+(size/2+r*Math.sin(t+phase)).toFixed(3)}).join(' ');
function resolve(arch,profiles,voices){
 const p=profiles.find(x=>norm(x.nome)===norm(arch))||null;
 const v=voices.find(x=>norm(x.name)===norm(arch)||norm(x.id)===norm(arch))||null;
 return {arch:String(arch),catalog:p?{nome:p.nome,n:p.n,phase:p.fase_proposta_rad,frequency:p.frequencia_registro,colors:p.cores_propostas,geometry_provenance:'proposta no catálogo de 51'}:null,voice:v?{name:v.name,requested:v.voice,lang:safeLang(v.speechLang||v.lang),rate:v.rate,pitch:v.pitch}:null};
}
function create({now=()=>Date.now(),id=()=>globalThis.crypto.randomUUID(),persist=()=>false,observe=()=>{},preview=()=>{}}={}){
 let active=null,last=null;
 function seal(run){const r={...run,at:new Date(now()).toISOString()};r.persisted=false;try{r.persisted=persist(r)===true}catch{};last=r;observe(r);return r}
 function start(total){if(active)finish('interrompido');active={id:id(),total,started:now(),completed:0,events:[],current:null};return active.id}
 function event(kind,detail={}){
  if(!active)return;const d={kind,at:new Date(now()).toISOString(),...detail};
  if(active.events.length<1000)active.events.push(d);else active.truncated=true;
  if(kind==='request'){active.current={...detail,observedStart:false};preview('request',detail)}
  else if(kind==='start'&&active.current){active.current.observedStart=true;preview('start',detail)}
  else if(kind==='end'&&active.current?.observedStart){active.completed++;preview('end',detail)}
  else if(kind==='pause'||kind==='resume'||kind==='error'||kind==='retry')preview(kind,detail);
  observe({id:active.id,total:active.total,completed:active.completed,event:d,live:true});
 }
 function finish(state){if(!active)return last;const a=active;active=null;preview('finish',{state});return seal({schema:'kobllux.voice.orb.receipt.d7',id:a.id,state:state==='ended'&&a.completed===a.total?'eventos-TTS-confirmados':state==='ended'?'incompleto':state,total:a.total,completed:a.completed,duration_ms:now()-a.started,events:a.events,truncated:!!a.truncated,audio_audibility:'não verificada pelo navegador'});}
 return Object.freeze({start,event,finish,last:()=>last});
}
return Object.freeze({norm,safeLang,path,resolve,create});
});
