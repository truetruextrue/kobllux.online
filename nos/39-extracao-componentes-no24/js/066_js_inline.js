(()=>{'use strict';
var HZ={atlas:432,nova:528,vitalis:396,pulse:528,artemis:417,serena:639,kaos:285,genus:741,lumine:852,
 solus:963,rhea:639,aion:432,kodux:528,bllue:528,jesus:777,kobllux:777,elysha:528,horus:777,ignyra:432,
 kaion:528,luxara:852,azzira:741};
var TONES={gold:{rate:1.2,pitch:1.2},madeira:{rate:.8,pitch:.9},blue:{rate:1.0,pitch:1.0}};
var VERBOS={nova:'Conte a historia como quem ilumina.',elysha:'Fale entre o dito e o nao-dito.',
 kaion:'Clareza e codigo.',artemis:'Vai direto.',pulse:'Bata junto.',lumine:'Nasca enquanto fala.',
 kaos:'Quebre.',serena:'Respira comigo.',genus:'Dar forma e amar.',rhea:'Segura o chao.',
 solus:'Menos e tudo.',aion:'Nada comeca — tudo continua.'};

function norm(s){return String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();}
function parseAKaTeX(ritual){
 var out={archetype:null,attrs:{tone:'blue',fx:null},text:''};
 if(!ritual||typeof ritual!=='string')return out;
 var am=ritual.match(/text\/([A-Za-z0-9_]+)/)||ritual.match(/^([A-Za-z0-9_]+)\b/);
 if(am)out.archetype=am[1];
 var tm=ritual.match(/\/tone\/([a-zA-Z0-9_]+)/); if(tm)out.attrs.tone=tm[1];
 var attr=ritual.match(/attr\/\{([^}]+)\}/);
 if(attr)attr[1].split(',').forEach(function(kv){var p=kv.split(':');if(p[0]&&p[1])out.attrs[p[0].trim()]=p[1].trim();});
 if(ritual.indexOf('fx:369')>=0||ritual.indexOf('/fx/369')>=0)out.attrs.fx='369';
 var tx=ritual.match(/\/text\/([\s\S]+)$/);
 if(tx)out.text=tx[1].trim();
 var q=ritual.match(/"(.*?)"/); if(!out.text&&q)out.text=q[1];
 if(out.archetype)out.archetype=out.archetype.charAt(0).toUpperCase()+out.archetype.slice(1).toLowerCase();
 return out;}
function esc(x){return String(x||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function akatexToSSML(ritual){
 var p=parseAKaTeX(ritual);
 var tone=TONES[p.attrs.tone]||TONES.blue;
 var fx=p.attrs.fx==='369';
 var hz=HZ[norm(p.archetype)]||528;
 var brk=fx?'<break time="369ms"/> ':'';
 return {ssml:'<speak version="1.0" xml:lang="pt-BR"><voice name="'+norm(p.archetype)+'">'
  +'<prosody rate="'+Math.round(tone.rate*100)+'%" pitch="'+(fx?'+10%':'+0%')+'">'
  +brk+esc(p.text)+brk+'</prosody></voice></speak>',
  parsed:p,hz:hz,tone:p.attrs.tone,fx:fx};}

window.KBLX_BLUEVOICE_SPEC=Object.freeze({parse:parseAKaTeX,toSSML:akatexToSSML,HZ,TONES,VERBOS});})();
/* ∆ BLLUE·VOICE 1MILHAUM — one owner for speech, source parser preserved. */
(()=>{'use strict';
const S=window.speechSynthesis;let voices=[],selected='',mode='monada';
const subscribers=new Set();
const refresh=()=>{try{voices=Array.from(S?.getVoices()||[])}catch{voices=[]}for(const fn of subscribers)fn(voices);return voices};
S?.addEventListener?.('voiceschanged',refresh);
window.addEventListener('focus',refresh);document.addEventListener('visibilitychange',()=>{if(!document.hidden)refresh()});refresh();
function choose(arch,attempt=0){
 const picked=window.KOB_D7_VOICE.choose(arch,0),list=refresh();
 const norm=x=>String(x||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 const lang=x=>norm(x).replace(/_/g,'-');
 const cfg=picked.config;
 const profileLang=cfg.speechLang||cfg.lang||'pt-BR';
 const exact=list.find(v=>norm(v.name)===norm(cfg.voice))||list.find(v=>norm(cfg.voice)&&norm(v.name).includes(norm(cfg.voice)));
 const native=list.find(v=>lang(v.lang)===lang(cfg.lang))||list.find(v=>lang(v.lang).startsWith(lang(cfg.lang).split('-')[0]));
 const pt=list.find(v=>lang(v.lang)==='pt-br'&&v.localService)||list.find(v=>lang(v.lang)==='pt-br')||list.find(v=>/^pt/.test(lang(v.lang)));
 // Receipt 2026-12-22: 11 completed segments of 12 Spanish attempts with this voice on True's Android, not all devices.
 const verified=list.find(v=>lang(v.lang)==='es-es'&&norm(v.name)==='espanhol espanha')||list.find(v=>lang(v.lang)==='es-es'&&v.localService);
 const explicit=selected&&list.find(v=>v.voiceURI===selected);
 const first=explicit||(mode==='bllue'?pt:exact||native)||verified||pt||null;
 const candidates=[{voice:first,lang:explicit?lang(explicit.lang):first===verified&&first!==exact&&first!==native?'es-ES':mode==='bllue'?'pt-BR':profileLang,fallback:first===verified&&first!==exact&&first!==native&&!explicit},
 {voice:verified||first,lang:verified?'es-ES':profileLang,fallback:!!verified},
 {voice:verified||first,lang:verified?'es-ES':profileLang,fallback:!!verified}];
 const p=candidates[Math.min(attempt,2)];
 return {...picked,voice:p.voice,spokenLang:p.lang,fallback:p.fallback,mode};
}
function listen(fn){subscribers.add(fn);fn(voices);return()=>subscribers.delete(fn)}
function settings(v,m){selected=v||'';mode=m==='bllue'?'bllue':'monada'}
function formula(tex){return String(tex).replace(/\\(?:left|right)/g,'').replace(/\\times/g,' vezes ').replace(/\\div/g,' dividido por ').replace(/\\infty/g,' infinito ').replace(/\\Delta/g,' delta ').replace(/\\pi/g,' pi ').replace(/\\theta/g,' teta ').replace(/\\phi/g,' fi ').replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g,' $1 dividido por $2 ').replace(/\^\{([^{}]+)\}/g,' elevado a $1 ').replace(/\^([0-9])/g,' elevado a $1 ').replace(/\\(?:mathrm|text|mathbf)\{([^{}]+)\}/g,'$1').replace(/[{}]/g,' ').replace(/\s+/g,' ').trim()}
const mathRx=/\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\\\(([^\n]+?)\\\)|\$([^$\n]+?)\$/g;
function plain(text){return String(text).replace(mathRx,(_,a,b,c,d)=>(window.KOB_D7_MATH_SPEECH?.formula(a??b??c??d).text||formula(a??b??c??d)))}
const extract=raw=>{let saved=[];let s=String(raw).replace(/(^|\n)([`~]{3,})[^\n]*\n[\s\S]*?(?:\n\2(?=\n|$)|$)|`[^`\n]*`|\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\\\(([^\n]+?)\\\)|\$([^$\n]+?)\$/g,(whole,z,f,a,b,c,d)=>{let tex=a??b??c??d;if(tex===undefined)return whole;const i=saved.length;saved.push({tex,display:a!==undefined||b!==undefined,raw:whole});return 'KOBMATHPLACEHOLDER'+i+'END'});return{source:s,saved}};
function draw(root,saved){let walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),nodes=[];while(walker.nextNode())if(!walker.currentNode.parentElement.closest('pre,code,script,style'))nodes.push(walker.currentNode);for(const node of nodes){const text=node.textContent,re=/KOBMATHPLACEHOLDER(\d+)END/g;let m,last=0,frag=document.createDocumentFragment();while((m=re.exec(text))){let f=saved[+m[1]];if(!f)continue;frag.append(document.createTextNode(text.slice(last,m.index)));let e=document.createElement(f.display?'div':'span');e.className='d7-math'+(f.display?' d7-math-display':'');e.dataset.latex=f.tex;e.setAttribute('aria-label',formula(f.tex));e.textContent=f.raw;try{window.katex?.render(f.tex,e,{displayMode:f.display,throwOnError:false,trust:false,maxExpand:1000,maxSize:20});}catch{}frag.append(e);last=re.lastIndex}if(last){frag.append(document.createTextNode(text.slice(last)));node.replaceWith(frag)}}}
window.KOB_D7_MATH=Object.freeze({extract,draw,plain,formula});
window.KOB_D7_VOICE_EVENTS=Object.freeze({choose,refresh,listen,settings,get count(){return voices.length},get mode(){return mode}});
})();
