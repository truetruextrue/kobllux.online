/* §J6 aion_bauLite · adaptação append-only da origem ZPR v18. Apenas namespaces próprios. */
(()=>{
'use strict';
const parent=document.getElementById('hudSideSlots'),container=document.createElement('section');container.id='aion_bauArvore';
parent.append(container);
const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
const root=el('div',undefined,'kblx_bauRoot'),app=el('div',undefined,'kblx_bauCard'),hdr=el('div',undefined,'kblx_bauHdr'),actions=el('div',undefined,'kblx_bauAcoes');
const scan=el('button','Re-scan'),exp=el('button','Exportar Baú'),meta=el('p',undefined,'kblx_bauMeta'),search=el('input'),filter=el('select'),list=el('div',undefined,'kblx_bauLista'),more=el('button','Mais 20'),storageStatus=el('p',undefined,'kblx_bauMeta');
search.type='search';search.placeholder='Buscar perfil, recibo ou ID';search.setAttribute('aria-label','Buscar no Baú Light');filter.setAttribute('aria-label','Tipo de registro do Baú Light');
for(const [v,l] of [['all','Todos'],['estado','Estados'],['workflow','Workflows']]){const o=el('option',l);o.value=v;filter.append(o)}
actions.append(scan,exp);hdr.append(el('div','◆ aion_bauLite · LocalStorage','kblx_bauTitulo'),actions);app.append(hdr,el('p','Somente leitura · recibos próprios do Orb. Não lê ou altera chaves de autenticação, Vault ou outras aplicações.','kblx_bauMeta'),search,filter,meta,storageStatus,list,more);root.append(app);container.append(root);
const enc=new TextEncoder();const ns={estado:'kobllux:orb-state:d7:record:',workflow:'kobllux:orb-workflow:d7:run:'};
const bytes=x=>enc.encode(x).length;
const prettyBytes=n=>n>=1024?(n/1024).toFixed(2)+' KiB':n+' B';
let entries=[],limit=20;
function safeList(){const records=[...window.KOBLLUX_ORB_STATE.records().map(v=>({type:'estado',v})),...window.KOBLLUX_ORB_WORKFLOW.runs().map(v=>({type:'workflow',v}))];
 return records.map(({type,v})=>{const key=ns[type]+v.id;let persisted=null,status='EM_MEMORIA';try{
 const raw=localStorage.getItem(key);if(raw!==null){persisted=bytes(raw);status='LOCALSTORAGE'} }catch{status='STORAGE_INDISPONIVEL'}
 return {key,type,persisted,bytes_json:bytes(JSON.stringify(v)),status,profile:v.perfil,id:v.id,at:v.at||v.inicio,record:v};
 }).sort((a,b)=>String(b.at).localeCompare(String(a.at)));
}
function render(){entries=safeList();const q=search.value.trim().toLocaleLowerCase('pt-BR'),rows=entries.filter(r=>(filter.value==='all'||r.type===filter.value)&&[r.key,r.profile,r.id].join(' ').toLocaleLowerCase('pt-BR').includes(q));
const measured=entries.reduce((n,x)=>n+(x.persisted??0),0),saved=entries.filter(x=>x.status==='LOCALSTORAGE').length;
meta.textContent=rows.length+' / '+entries.length+' registros · '+prettyBytes(measured)+' (UTF-8 dos valores persistidos; não é quota)';
storageStatus.textContent=saved+' persistidos · '+(entries.length-saved)+' em memória ou sem confirmação de storage';
list.replaceChildren(...rows.slice(0,limit).map(r=>{const item=el('div',undefined,'kblx_bauItem'),d=el('details'),head=el('summary',r.profile+' · '+r.type),info=el('div',r.status+' · '+prettyBytes(r.bytes_json)+' · '+new Date(r.at).toLocaleString('pt-BR'),'kblx_bauType'),key=el('div',r.key,'kblx_bauKey'),val=el('pre',undefined,'kblx_bauVal');
d.addEventListener('toggle',()=>{if(d.open)val.textContent=JSON.stringify(r.record,null,2)});d.append(head,info,key,val);item.append(d);return item}));
more.hidden=rows.length<=limit;}
scan.onclick=()=>{limit=20;render()};search.oninput=filter.onchange=()=>{limit=20;render()};more.onclick=()=>{limit+=20;render()};
exp.onclick=()=>{const payload={schema:'kobllux.aion_bauLite.orb.v1',origem:'ZPR v18 · §J6 · adaptação somente leitura',exportado_em:new Date().toISOString(),entradas:safeList()},b=new Blob([JSON.stringify(payload,null,2)],{type:'application/json'}),url=URL.createObjectURL(b),a=el('a');a.href=url;a.download='AION-BAU-LIGHT-ORB-D7.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),800)};
new MutationObserver(()=>{if(document.getElementById('hudSidePanel').getAttribute('aria-hidden')==='false')render()}).observe(document.getElementById('hudSidePanel'),{attributes:true,attributeFilter:['aria-hidden']});
window.addEventListener('storage',e=>{if(e.key&&(e.key.startsWith(ns.estado)||e.key.startsWith(ns.workflow)))render()});
render();window.KOBLLUX_BAU_LIGHT=Object.freeze({inventory:()=>JSON.parse(JSON.stringify(safeList().map(({record,...meta})=>meta)))});
})();
