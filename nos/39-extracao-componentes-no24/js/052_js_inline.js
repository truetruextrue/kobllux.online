/* Fluxo de observação — não é executor n8n e não inventa chamadas. */
(()=>{
'use strict';
const get=id=>document.getElementById(id),root=document.documentElement,card=get('mainCard'),orb=()=>get('avatarTarget').querySelector('.kbu-orb');
const prior=window.KOBLLUX_ORB_STATE, prefix='kobllux:orb-workflow:d7:run:',catalog=JSON.parse(get('orb-perfis').textContent).perfis;
const $=(tag,txt,cls)=>{const e=document.createElement(tag);if(txt!==undefined)e.textContent=txt;if(cls)e.className=cls;return e};
const box=$('section',undefined,'orb-workflow'),hint=$('p'),picker=$('select'),list=$('ol'),exportBtn=$('button','Exportar workflow JSON'),sampleBtn=$('button','Medir agora'),actions=$('div',undefined,'trace-actions');
picker.setAttribute('aria-label','Execuções do workflow');actions.append(sampleBtn,exportBtn);
box.append($('h3','RHEA · FLUXO OPERACIONAL ∆7'),$('p','Nós observados · entrada → saída · duração real de observação'),hint,picker,list,actions);get('hudSideSlots').append(box);
const summary=$('section',undefined,'orb-workflow'),sum=$('p');summary.append($('h3','PULSO · ESTADO DA EXECUÇÃO'),sum);get('hudConfigSlots').append(summary);
let records=[],volatile=new Map(),storageOK=true,serial=0,pending=null,lastSig='';
const uuid=()=>globalThis.crypto?.randomUUID?.()||Date.now().toString(36)+'-'+Math.random().toString(36).slice(2);
const now=()=>new Date().toISOString();
const getRecords=()=>{const m=new Map(volatile);try{for(let i=0;i<localStorage.length;i++){const key=localStorage.key(i);if(key?.startsWith(prefix)){const r=JSON.parse(localStorage.getItem(key));if(r?.schema==='kobllux.orb.workflow.v1')m.set(r.id,r)}}}catch{storageOK=false}return [...m.values()].sort((a,b)=>a.inicio.localeCompare(b.inicio)||a.id.localeCompare(b.id))};
const samples=()=>[...orb()?.querySelectorAll('.hud-profile-sphere')||[]].map(dot=>{const c=getComputedStyle(dot),r=dot.getBoundingClientRect();return{offset:c.offsetDistance,path_valido:c.offsetPath!=='none',animation:c.animationName,play_state:c.animationPlayState,periodo:c.animationDuration,pos:[+r.x.toFixed(3),+r.y.toFixed(3)]}});
function node(run,id,nome,entrada,fn){const t=performance.now(),started=now();let v;try{v=fn()}catch(e){v={estado:'ERRO',saida:{tipo:e.name}}}run.nos.push({id,nome,entrada,saida:v.saida,estado:v.estado,inicio:started,duracao_observacao_ms:+(performance.now()-t).toFixed(3),tipo:'observacao_local'});return v.saida}
function persist(run){run.fim=now();run.duracao_ms=+(performance.now()-run.t0).toFixed(3);delete run.t0;volatile.set(run.id,run);
try{localStorage.setItem(prefix+run.id,JSON.stringify(run));volatile.delete(run.id)}catch{storageOK=false}records=getRecords();render(run.id)}
function render(preferred){const old=preferred||picker.value;picker.replaceChildren(...records.slice(-100).reverse().map(r=>{const o=$('option',r.perfil+' · '+new Date(r.inicio).toLocaleTimeString('pt-BR')+' · '+r.evento);o.value=r.id;return o}));if(records.some(r=>r.id===old))picker.value=old;
const r=records.find(x=>x.id===picker.value)||records.at(-1);hint.textContent=(storageOK?'Local · append-only':'Storage indisponível ou cheio · exporte esta sessão')+' · '+records.length+' execuções';
if(!r){sum.textContent='Aguardando observação';return}sum.textContent=r.perfil+' · '+r.nos.length+' nós · '+r.nos.map(n=>n.estado).join(' → ');
list.replaceChildren(...r.nos.map(n=>{const li=$('li',undefined,n.estado==='ERRO'||n.estado==='DIVERGENTE'?'trace-error':''),d=$('details'),head=$('summary',n.id+' · '+n.nome),badge=$('span',n.estado+' · '+(n.duracao_observacao_ms??'—')+' ms de observação','trace-badge'),p=$('pre',JSON.stringify(n,null,2));head.append(badge);d.append(head,p);li.append(d);return li}))}
async function measure(why,force=false){
 const s=prior.current(), sig=JSON.stringify(s);if(!force&&sig===lastSig)return;lastSig=sig;const epoch=++serial;
 const run={schema:'kobllux.orb.workflow.v1',id:uuid(),inicio:now(),t0:performance.now(),evento:why,perfil:s.perfil,seed:s.seed,nos:[],origem:'KARD B · Memória Orb ∆7',lei:'VERDADE × INTEGRAR ÷ ∆ = ∞',centro:'JESUS'};
 node(run,'01','ENTRADA',{evento:why},()=>({estado:'OBSERVADO',saida:{perfil_selecionado:get('orbArch').value||null,modo:s.ui.modo,tema:s.ui.tema}}));
 const profile=catalog.find(p=>p.nome===s.perfil);
 node(run,'02','RESOLVER PERFIL',{perfil:s.perfil},()=>({estado:profile?'REGISTRO_LOCAL':'SEM_PERFIL_NO_CATALOGO',saida:{familia:profile?.familia||null,seed:s.seed,geometria:s.geometria,frequencia_catalogo:s.frequencia_catalogo,zpr:s.zpr,opcode_status:s.opcode_status}}));
 node(run,'03','COMPOSIÇÃO CSS',{cores:s.cores},()=>{const r=getComputedStyle(root);const a=r.getPropertyValue('--kob-voice-primary').trim(),b=r.getPropertyValue('--kob-voice-secondary').trim();return{estado:a===s.cores[2]&&b===s.cores[3]?'COERENTE':'DIVERGENTE',saida:{primaria:a,secundaria:b,variaveis:{n:r.getPropertyValue('--orb-n').trim(),fase:r.getPropertyValue('--orb-phase').trim()},card:getComputedStyle(card).backgroundImage,painel_superior:getComputedStyle(get('hudControlPanel')).backgroundImage,aside:getComputedStyle(get('hudSidePanel')).backgroundImage}}});
 node(run,'04','GEOMETRIA SVG',{n:s.geometria.n,fase:s.geometria.phase},()=>{const p=get('orb-geo-path').getAttribute('d'),match=[...document.querySelectorAll('.hud-orb-geometry path,#avatarTarget .hud-profile-trace path')].map(x=>x.getAttribute('d')===p);return{estado:p&&match.length===3&&match.every(Boolean)?'COERENTE':'DIVERGENTE',saida:{caracteres:p?.length??0,curva:p,espelhos:match,camadas:orb()?.querySelectorAll('.kbu-layer').length||0}}});
 const before=samples(),t=performance.now(),started=now();
 await new Promise(resolve=>setTimeout(resolve,160));
 const after=samples(),current=prior.current(),unchanged=epoch===serial&&JSON.stringify(current)===sig;
 let state='NAO_CONFIRMADO';
 if(!unchanged)state='INTERROMPIDO_POR_NOVO_ESTADO';else if(s.orb.movimento_reduzido)state='REDUZIDO_POR_PREFERENCIA';else if(before.length===3&&after.length===3&&after.every(x=>x.path_valido)&&after.every((x,i)=>x.offset!==before[i].offset))state='MOVIMENTO_OBSERVADO';else if(document.hidden)state='ABA_OCULTA';
 run.nos.push({id:'05',nome:'ANIMAÇÃO · 3 ESFERAS',entrada:{esferas:before.length},saida:{antes:before,depois:after,aba_visivel:!document.hidden,estado_manteve:unchanged},estado:state,inicio:started,duracao_observacao_ms:+(performance.now()-t).toFixed(3),tipo:'amostragem_local'});
 node(run,'06','BACKDROP NOVA',{identidade:s.perfil},()=>{const l=get('nova_particulas'),canvas=l?.querySelector('canvas');return{estado:!unchanged?'ESTADO_ALTERADO':canvas&&l.dataset.state==='active'?'CANVAS_ATIVO':s.orb.movimento_reduzido?'REDUZIDO_POR_PREFERENCIA':'SEM_CANVAS_ATIVO',saida:{motor:l?.dataset.state||null,canvas:!!canvas,dimensoes:canvas?[canvas.width,canvas.height]:null,background:getComputedStyle(get('rubiuno-backdrop')).backgroundImage}}});
 node(run,'07','HUD E PAINÉIS',{modo:s.ui},()=>({estado:unchanged?'OBSERVADO':'ESTADO_ALTERADO',saida:{modo_atual:prior.current().ui,cabeçalho:get('hudProfileRecord').textContent,topo:get('hudControlPanel').getAttribute('aria-hidden'),aside:get('hudSidePanel').getAttribute('aria-hidden')}}));
 node(run,'08','RECIBO DO ESTADO',{seed:s.seed,perfil:s.perfil},()=>{const receipts=prior.records().filter(x=>x.seed===s.seed&&x.perfil===s.perfil),r=receipts.at(-1);return{estado:r?'RECIBO_LOCAL_ENCONTRADO':'NAO_CONFIRMADO',saida:{recibo:r?.id||null,at:r?.at||null,total_perfil:receipts.length}}});
 if(globalThis.crypto?.subtle){try{const raw=new TextEncoder().encode(JSON.stringify(run.nos));run.sha256_nos=[...new Uint8Array(await crypto.subtle.digest('SHA-256',raw))].map(x=>x.toString(16).padStart(2,'0')).join('')}catch{run.sha256_nos=null}}else run.sha256_nos=null;
 persist(run);
}
function schedule(why){clearTimeout(pending);pending=setTimeout(()=>measure(why),80)}
document.addEventListener('kobllux:profile:resolved',()=>schedule('perfil resolvido'));
new MutationObserver(()=>schedule('modo')).observe(card,{attributes:true,attributeFilter:['class']});
new MutationObserver(()=>schedule('tema')).observe(root,{attributes:true,attributeFilter:['data-theme']});
for(const panel of [get('hudControlPanel'),get('hudSidePanel')])new MutationObserver(()=>schedule('painel')).observe(panel,{attributes:true,attributeFilter:['aria-hidden']});
matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change',()=>schedule('preferência de movimento'));
sampleBtn.onclick=()=>measure('medição solicitada',true);
picker.onchange=()=>render(picker.value);
exportBtn.onclick=()=>{const b=new Blob([JSON.stringify({schema:'kobllux.orb.workflow.export.v1',exportado_em:now(),execucoes:getRecords()},null,2)],{type:'application/json'}),u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download='KARD-ORB-WORKFLOW-D7.json';a.click();setTimeout(()=>URL.revokeObjectURL(u),500)};
window.addEventListener('storage',e=>{if(e.key?.startsWith(prefix)){records=getRecords();render()}});
records=getRecords();render();measure('inicialização',true);
window.KOBLLUX_ORB_WORKFLOW=Object.freeze({runs:()=>JSON.parse(JSON.stringify(getRecords()))});
})();
