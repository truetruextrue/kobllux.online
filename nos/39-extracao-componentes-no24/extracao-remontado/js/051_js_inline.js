/* UNO: observação; DUO: correlação fonte/estado; TRINITY: recibo local. */
(()=>{
'use strict';
const get=id=>document.getElementById(id),root=document.documentElement;
const catalog=JSON.parse(get('orb-perfis').textContent).perfis, prefix='kobllux:orb-state:d7:record:';
const card=get('mainCard'), top=get('hudControlPanel'), side=get('hudSidePanel');
const sideSlot=get('hudSideSlots'),topSlot=get('hudConfigSlots');
sideSlot.replaceChildren();topSlot.replaceChildren();
const el=(name,text,cls)=>{const e=document.createElement(name);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
const box=el('div',undefined,'orb-state-log'),summary=el('div',undefined,'orb-state-summary');
const status=el('output'),overview=el('output'),topStatus=el('output'),list=el('ol'),profiles=el('ul'),filter=el('select'),label=el('label','Filtrar histórico'),more=el('button','Mais 30'),save=el('button','Exportar JSON'),details=el('details');
for(const [value,label] of [['*','Todos os registros'],['@current','Perfil ativo'],...catalog.map(p=>[p.nome,p.nome])]){const o=el('option',label);o.value=value;filter.append(o)}
label.append(filter);details.append(el('summary','Estado dos 51 perfis'),profiles);box.append(el('h3','ATLAS · MEMÓRIA DE ESTADO ∆7'),status,overview,label,list,more,details,save);sideSlot.append(box);
summary.append(el('h3','ESTADO ATUAL · RECIBO LOCAL'),topStatus);topSlot.append(summary);
let records=[],last='',limit=30,storageOK=true,queued=false,reason='inicialização';
const volatile=new Map();
function load(){const map=new Map(volatile);try{for(let i=0;i<localStorage.length;i++){const key=localStorage.key(i);if(!key?.startsWith(prefix))continue;const r=JSON.parse(localStorage.getItem(key));if(r?.id&&r?.schema==='kobllux.orb.state.v1')map.set(r.id,r)}}catch{storageOK=false}records=[...map.values()].sort((a,b)=>a.at.localeCompare(b.at)||a.id.localeCompare(b.id))}
function uuid(){return globalThis.crypto?.randomUUID?.()||Date.now().toString(36)+'-'+Math.random().toString(36).slice(2)}
function snap(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current(),orb=get('avatarTarget').querySelector('.kbu-orb'),path=get('orb-geo-path').getAttribute('d');
 const spheres=[...orb?.querySelectorAll('.hud-profile-sphere')||[]];
 const profile=s.selected||'IDENTIDADE';
 return {perfil:profile,seed:s.seed,geometria:s.geometria,cores:s.colors.slice(),frequencia_catalogo:s.frequencia_registro,
  zpr:s.zpr?{opcode:s.zpr.opcode,hz:s.zpr.hz,chain:s.zpr.chain}:null,
  opcode_status:s.zpr?'REGISTRO_ZPR':'NAO_CONFIRMADO',
  ui:{modo:card.classList.contains('kard-bottom')?'BOTTOM':card.classList.contains('hud')?'HUD':card.classList.contains('orb')?'ORB':card.classList.contains('closed')?'COMPACTO':'CARD',tema:root.dataset.theme,painel:window.KOBLLUX_HUD_PANELS.state().active||'nenhum'},
  orb:{camadas:orb?.querySelectorAll('.kbu-layer').length||0,esferas:spheres.length,
   mesma_geometria:orb?.querySelector('.hud-profile-trace path')?.getAttribute('d')===path,
   caminhos_configurados:spheres.every(x=>!!x.style.offsetPath)&&spheres.length===3,
   movimento_reduzido:matchMedia('(prefers-reduced-motion: reduce)').matches},
  fonte:{catalogo:'orb-perfis · 51 perfis; 52º não confirmado',motor:'ZPR v18 + esqueleto ∆7'},
  estado:'OBSERVADO_LOCALMENTE'};
}
function capture(why){const state=snap(),key=JSON.stringify(state);if(key===last)return;last=key;
 const record={schema:'kobllux.orb.state.v1',id:uuid(),at:new Date().toISOString(),evento:why,...state};
 volatile.set(record.id,record);try{localStorage.setItem(prefix+record.id,JSON.stringify(record));volatile.delete(record.id)}catch{storageOK=false}
 load();render();
}
function schedule(why){reason=why;if(queued)return;queued=true;queueMicrotask(()=>{queued=false;capture(reason)})}
function fmt(r){return r.perfil+' · '+(r.zpr?.opcode||'opcode não confirmado')+' · '+r.frequencia_catalogo+' · n='+r.geometria.n}
function render(){
 const s=snap();status.textContent=storageOK?'Memória local append-only · '+records.length+' registros':'Armazenamento indisponível ou cheio · registros em memória/exportáveis';
 overview.textContent='Ativo: '+fmt(s)+' · '+s.ui.modo+' · '+s.ui.tema;
 const latest=records.filter(r=>r.perfil===s.perfil).at(-1);
 topStatus.textContent=fmt(s)+' | '+s.ui.modo+' | '+(latest?new Date(latest.at).toLocaleString('pt-BR'):'sem recibo')+' | '+s.orb.esferas+' esferas';
 const f=filter.value,seen=records.filter(r=>f==='*'||r.perfil===(f==='@current'?s.perfil:f)).slice().reverse();
 list.replaceChildren(...seen.slice(0,limit).map(r=>{const li=el('li');const t=el('time',new Date(r.at).toLocaleString('pt-BR'));t.dateTime=r.at;li.append(el('strong',fmt(r)),t,el('span',r.evento+' · '+r.ui.modo+' / '+r.ui.painel+' · '+r.ui.tema+' · seed '+r.seed));return li}));
 more.hidden=seen.length<=limit;
 const map=new Map();for(const r of records)map.set(r.perfil,r);
 profiles.replaceChildren(...catalog.map(p=>{const r=map.get(p.nome),li=el('li');li.append(el('span',p.nome),el('small',r?(r.zpr?.opcode||'sem opcode')+' · '+(p.nome===s.perfil?'ATIVO':'OBSERVADO'):'NÃO OBSERVADO'));return li}));
}
filter.onchange=()=>{limit=30;render()};more.onclick=()=>{limit+=30;render()};
save.onclick=()=>{load();const payload={schema:'kobllux.orb.state.export.v1',exportado_em:new Date().toISOString(),registros:records};const blob=new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='KARD-ORB-ESTADOS-D7.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),500)};
document.addEventListener('kobllux:profile:resolved',()=>schedule('perfil resolvido'));
new MutationObserver(()=>schedule('modo do card')).observe(card,{attributes:true,attributeFilter:['class']});
new MutationObserver(()=>schedule('tema')).observe(root,{attributes:true,attributeFilter:['data-theme']});
for(const panel of [top,side])new MutationObserver(()=>schedule('painel')).observe(panel,{attributes:true,attributeFilter:['aria-hidden']});
matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',()=>schedule('preferência de movimento'));
window.addEventListener('storage',e=>{if(e.key?.startsWith(prefix)){load();render()}});
load();capture('inicialização');
window.KOBLLUX_ORB_STATE=Object.freeze({current:snap,records:()=>{load();return JSON.parse(JSON.stringify(records))}});
})();
