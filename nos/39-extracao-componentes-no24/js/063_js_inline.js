
/* ∆NÚCLEO: marker-driven narration. Original text remains immutable. */
(function(root){
'use strict';
const known=['KOBLLUX','KODUX','BLLUE','ATLAS','NOVA','VITALIS','PULSE','ARTEMIS','SERENA','KAOS','GENUS','LUMINE','SOLUS','RHEA','AION','HORUS','HANNAH','HANAH','META_LUX','KWAN_KOBLLUX','FIT LUX','INFODOSE','DUAL APP'];
const aliases={'HÓRUS':'HORUS','META LUX':'META_LUX','CHAT GPT':'CHAT GPT','CHATGPT':'CHAT GPT'};
function normalize(s){return s.normalize('NFKC').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toUpperCase().trim()}
function route(s){const n=normalize(s);return aliases[n]||n}
function parse(raw,active='KOBLLUX',profiles=known){
  let arch=route(active),speaker=arch,origin='perfil ativo',buffer=[],out=[],start=1,fenced=false;
  const allowed=new Set([...known,...profiles].map(route));
  const lines=String(raw).replace(/^\uFEFF/,'').split(/\r?\n/);
  function flush(end){let text=buffer.join('\n').trim();if(text)out.push({speaker,arch,origin,startLine:start,endLine:end,text});buffer=[]}
  for(let i=0;i<lines.length;i++){
    const line=lines[i],l=line.trim();if(/^\x60{3}|^~{3}/.test(l)){fenced=!fenced;continue}if(fenced)continue;
    if(/^_{3,}$/.test(l))continue;
    let m=l.match(/^(?:💧|🗣️?|🗯️?)\s*[—–-]\s*(?:VOZ\s+)?(BLLUE|CHAT\s*GPT|KOBLLUX)\s*(?:DIZ|FALA|❄️?)?\s*:\s*(.*)$/iu);
    let rest='';
    if(m){rest=m[2];}
    else {
      const p=l.match(/^(?:#{1,6}\s*|[-*>]\s*|\*\*)?(?:\[)?([\p{L}\p{N}_Φ€ .-]{1,42})(?:\])?(?:\*\*)?\s*(?:[:·—]|$)\s*(.*)$/u);
      if(p&&allowed.has(route(p[1]))&&(l.includes(':')||l.includes('·')||l.includes('—')||l.startsWith('['))){m=p;rest=p[2]}
    }
    if(m){flush(i);speaker=route(m[1]);arch=speaker==='CHAT GPT'?'KOBLLUX':speaker;origin='marcação explícita';start=i+1;if(rest)buffer.push(rest);continue}
    if(/^\s*<\/?(?:script|style)\b/i.test(l))continue;
    let cleaned=line.replace(/^\s*🗯️?\s*[—–-]\s*/u,'').replace(/<[^>]*>/g,' ').replace(/\[([^\]]+)\]\([^)]*\)/g,'$1');
    if(cleaned.trim()){if(!buffer.length&&origin==='perfil ativo')start=i+1;buffer.push(cleaned)}
    else if(buffer.length)buffer.push('');
  }
  flush(lines.length);
  return out;
}
function speakable(text,max=220){
  let s=String(text).replace(/[#*_\x60]/g,'').normalize('NFKC').replace(/\s+/g,' ').trim(),out=[];
  while(s.length>max){let at=s.lastIndexOf(' ',max);if(at<=0)at=max;out.push(s.slice(0,at));s=s.slice(at).trim()}if(s)out.push(s);return out;
}
const api={parse,speakable};if(typeof module==='object'&&module.exports)module.exports=api;else root.KOBLLUX_NARRACAO_NUCLEO=Object.freeze(api);
})(typeof window==='object'?window:globalThis);

