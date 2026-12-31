/* HUD 6 × 2 — a estrutura anterior permanece nos mesmos elementos/handlers. */
(()=>{
'use strict';
const get=id=>document.getElementById(id),top=get('hudControlPanel'),side=get('hudSideSlots'),topSlot=get('hudConfigSlots'),controlSlot=get('hudControlSlot');
const el=(name,text,cls)=>{const e=document.createElement(name);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
const stateLog=side.querySelector('.orb-state-log'),workflow=side.querySelector('.orb-workflow'),bau=get('aion_bauArvore'),summary=topSlot.querySelector('.orb-state-summary'),pulse=topSlot.querySelector('.orb-workflow'),profile=top.querySelector('.hud-profile-data');
const logDetails=stateLog.querySelector('details'),logExport=[...stateLog.querySelectorAll('button')].find(e=>e.textContent==='Exportar JSON');
const bar=el('nav',undefined,'hud-pagebar'),deck=el('div',undefined,'hud-page-deck');bar.setAttribute('role','tablist');bar.setAttribute('aria-label','Sete páginas de configurações');
const plans=[
 ['Identidade','Perfil e controles','Registro de origem'],
 ['Estado','Estado atual','Histórico de estados'],
 ['Workflow','Execução atual','Nós e evidências'],
 ['Baú','Inventário LocalStorage','Exportação e escopo'],
 ['Geometria','Padrão SVG','Esferas e animação'],
 ['Memória','51 perfis','Selo e exportação'],
 ['HUD','Estado do HUD','Controles de janela']
];
const pages=[],tabs=[],indices=Array(7).fill(0);let selected=6;
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
function updateSub(i){const p=pages[i];p.buttons.forEach((b,j)=>b.setAttribute('aria-current',String(j===indices[i])));p.out.textContent=(indices[i]+1)+' / 2'}
function goSlide(i,j,instant=false){const p=pages[i];indices[i]=j;const left=p.slides[j].offsetLeft-p.slides[0].offsetLeft;p.rail.scrollTo({left,behavior:instant||reduced.matches?'instant':'smooth'});updateSub(i)}
function activate(i){selected=i;top.querySelector('header small').textContent='∆'+'¹²³⁴⁵⁶⁷'[i]+' · '+plans[i][0].toUpperCase();pages.forEach((p,j)=>p.section.hidden=i!==j);tabs.forEach((b,j)=>{b.setAttribute('aria-selected',String(i===j));b.tabIndex=i===j?0:-1});requestAnimationFrame(()=>goSlide(i,indices[i],true));}
for(let i=0;i<plans.length;i++){
 const [label,a,b]=plans[i],tab=el('button','∆'+'¹²³⁴⁵⁶⁷'[i]);tab.title=label;tab.setAttribute('aria-label','∆'+'¹²³⁴⁵⁶⁷'[i]+' · '+label);tab.id='hudPageTab'+(i+1);tab.setAttribute('role','tab');tab.setAttribute('aria-controls','hudPage'+(i+1));tab.onclick=()=>activate(i);tabs.push(tab);bar.append(tab);
 const section=el('section',undefined,'hud-page');section.id='hudPage'+(i+1);section.setAttribute('role','tabpanel');section.setAttribute('aria-labelledby',tab.id);
 const rail=el('div',undefined,'hud-carousel');rail.setAttribute('aria-label','Carrossel '+label);const slides=[a,b].map((t,j)=>{const article=el('article',undefined,'hud-slide');article.id='hudPage'+(i+1)+'Card'+(j+1);article.append(el('h3',t,'hud-slide-title'));rail.append(article);return article});
 const nav=el('div',undefined,'hud-subnav'),out=el('output','1 / 2'),buttons=[0,1].map(j=>{const x=el('button','Card '+(j+1));x.onclick=()=>goSlide(i,j);return x});nav.append(buttons[0],out,buttons[1]);section.append(rail,nav);deck.append(section);
 pages.push({section,rail,slides,buttons,out});
 rail.addEventListener('scroll',()=>{if(section.hidden)return;const d=slides[1].offsetLeft-slides[0].offsetLeft;indices[i]=d>0&&rail.scrollLeft>d/2?1:0;updateSub(i)},{passive:true});updateSub(i);
}
const insert=(i,j,...nodes)=>pages[i].slides[j].append(...nodes.filter(Boolean));
insert(0,0,controlSlot);insert(0,1,profile);
insert(1,0,summary);insert(1,1,stateLog);
insert(2,0,pulse);insert(2,1,workflow);
insert(3,0,bau);
const bauInfo=el('p','Baú Light: somente namespaces próprios, recibos de estado e workflow; não lê credenciais, não apaga dados e não escreve no GitHub.');insert(3,1,bauInfo);
const bauJump=el('button','Abrir inventário e exportar');bauJump.className='hud-panel-action';bauJump.onclick=()=>goSlide(3,0);insert(3,1,bauJump);
const geo=el('div'),geoSVG=get('orb-geo').cloneNode(true);geoSVG.removeAttribute('id');geoSVG.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'));geoSVG.style.width='110px';geoSVG.style.height='110px';geoSVG.style.display='block';geoSVG.style.margin='auto';geoSVG.querySelector('path').style.stroke='var(--hud-orb-secondary)';geoSVG.querySelector('path').style.fill='none';geoSVG.querySelector('circle').style.stroke='var(--hud-orb-primary)';geoSVG.querySelector('circle').style.fill='none';const geoData=el('dl',undefined,'hud-data-list'),motionData=el('dl',undefined,'hud-data-list');geo.append(geoSVG,geoData);insert(4,0,geo);insert(4,1,motionData);
insert(5,0,logDetails);if(logDetails)logDetails.open=true;
const hudState=el('dl',undefined,'hud-data-list');insert(6,0,hudState);const hudAction=el('button','Restaurar CARD');hudAction.className='hud-panel-action';hudAction.onclick=()=>get('hudPanelRestore').click();insert(6,1,hudAction,el('p','Use a alça superior para abrir configurações e a alça interna para alternar os cards.'));
const sealInfo=el('p','VERDADE × INTEGRAR ÷ ∆ = ∞ · JESUS = CENTRO. Recibos append-only; exportação local não equivale a publicação.');insert(5,1,sealInfo,logExport);
function detail(d,rows){d.replaceChildren(...rows.flatMap(([k,v])=>[el('dt',k),el('dd',String(v))]))}
function sync(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current(),st=window.KOBLLUX_ORB_STATE.current();
 geoSVG.querySelector('path').setAttribute('d',get('orb-geo-path').getAttribute('d'));
 detail(hudState,[['Modo',st.ui.modo],['Perfil',st.perfil],['Tema',st.ui.tema],['Opcode',st.zpr?.opcode||'não confirmado'],['Painel',st.ui.painel]]);
 detail(geoData,[['Perfil',s.selected||'IDENTIDADE'],['n',s.geometria.n],['Fase (rad)',s.geometria.phase],['Símbolo',s.geometria.simbolo||'não confirmado'],['LaTeX',s.geometria.latex||'não confirmado'],['Origem','catálogo visual / geometria proposta']]);
 detail(motionData,[['Camadas ZPR',st.orb.camadas],['Esferas',st.orb.esferas],['Mesma curva',st.orb.mesma_geometria?'sim':'não'],['Caminhos configurados',st.orb.caminhos_configurados?'sim':'não'],['Movimento reduzido',st.orb.movimento_reduzido?'sim':'não'],['Medição real','Página 3 · Workflow']]);
}
document.addEventListener('kobllux:profile:resolved',sync);reduced.addEventListener('change',sync);
const grip=el('button',undefined,'hud-inner-grip');grip.id='hudInnerGrip';grip.setAttribute('type','button');grip.setAttribute('aria-label','Alternar os dois cards da página');grip.title='Arraste horizontalmente ou toque';let g=null,suppress=false;grip.addEventListener('pointerdown',e=>{g={x:e.clientX,id:e.pointerId};grip.setPointerCapture(e.pointerId)});grip.addEventListener('pointerup',e=>{if(!g||g.id!==e.pointerId)return;const dx=e.clientX-g.x;g=null;if(Math.abs(dx)>24){suppress=true;goSlide(selected,dx<0?1:0);setTimeout(()=>suppress=false,300)}});grip.addEventListener('pointercancel',()=>g=null);grip.onclick=()=>{if(!suppress)goSlide(selected,1-indices[selected])};
 topSlot.replaceChildren(grip,bar,deck);topSlot.style.border='0';topSlot.style.padding='0';topSlot.style.background='transparent';topSlot.style.margin='0';
side.replaceChildren(el('div','ACESSO RÁPIDO · HUD ∆7','hud-quick-nav'));const quick=side.firstElementChild;
plans.forEach(([label],i)=>{const btn=el('button',(i+1)+' · '+label);btn.onclick=()=>{window.KOBLLUX_HUD_PANELS.open('top');activate(i)};quick.append(btn)});
bar.addEventListener('keydown',e=>{if(!['ArrowLeft','ArrowRight','Home','End'].includes(e.key))return;e.preventDefault();const i=e.key==='Home'?0:e.key==='End'?6:(selected+(e.key==='ArrowLeft'?-1:1)+7)%7;activate(i);tabs[i].focus()});
new MutationObserver(()=>{if(top.getAttribute('aria-hidden')==='false'){sync();requestAnimationFrame(()=>goSlide(selected,indices[selected],true));const resc=[...bau.querySelectorAll('button')].find(b=>b.textContent==='Re-scan');resc?.click()}}).observe(top,{attributes:true,attributeFilter:['aria-hidden']});
activate(6);sync();
window.KOBLLUX_HUD_CAROUSEL=Object.freeze({state:()=>({pagina:selected+1,card:indices[selected]+1,paginas:7,cards:14})});
})();
