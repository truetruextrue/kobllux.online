/* ∆7 · extensões do HUD, IDs e eventos próprios. */
(()=>{'use strict';
const $=id=>document.getElementById(id),card=$('mainCard'),pull=$('hudPullHandle'),menu=$('hudMenuBtn'),top=$('hudControlPanel'),side=$('hudSidePanel'),scrim=$('hudPanelScrim'),controls=$('orb-component-controls'),slot=$('hudControlSlot');
const originalParent=controls.parentNode, next=controls.nextSibling;let active=null,gesture=null,suppressUntil=0;
function isHeader(){return card.classList.contains('hud')&&!card.classList.contains('kard-bottom')}
function setOpen(panel,open){panel.setAttribute('aria-hidden',String(!open));panel.inert=!open}
function updateMode(){const hud=isHeader();document.body.classList.toggle('hud-panel-mode',hud);
 if(hud&&controls.parentNode!==slot)slot.appendChild(controls);
 if(!hud&&controls.parentNode===slot){originalParent.insertBefore(controls,next?.parentNode===originalParent?next:null);close(false)}
}
function close(restore=true){const previous=active;active=null;setOpen(top,false);setOpen(side,false);pull.setAttribute('aria-expanded','false');menu.setAttribute('aria-expanded','false');scrim.hidden=true;top.style.removeProperty('transform');top.classList.remove('dragging');if(restore)(previous==='top'?pull:menu)?.focus()}
function show(which,focus=true){if(!isHeader())return;active=which;setOpen(top,which==='top');setOpen(side,which==='side');pull.setAttribute('aria-expanded',String(which==='top'));menu.setAttribute('aria-expanded',String(which==='side'));scrim.hidden=false;if(focus) (which==='top'?$('hudPanelClose'):$('hudSideClose')).focus()}
function toggle(which){if(active===which)close();else show(which)}
function down(e){if(!isHeader()||e.button!==0)return;e.preventDefault();e.stopPropagation();const closing=active==='top';gesture={id:e.pointerId,start:e.clientY,closing,target:e.currentTarget};e.currentTarget.setPointerCapture(e.pointerId)}
function move(e){if(!gesture||gesture.id!==e.pointerId)return;const dy=e.clientY-gesture.start;if(Math.abs(dy)<8)return;e.preventDefault();gesture.moved=true;
 if(!gesture.closing&&dy>0){show('top',false);top.classList.add('dragging');const h=top.getBoundingClientRect().height;top.style.transform='translate(-50%,'+Math.min(0,dy-h)+'px)'}
 else if(gesture.closing&&dy<0){top.classList.add('dragging');top.style.transform='translate(-50%,'+dy+'px)'}
}
function finish(e,cancel=false){if(!gesture||gesture.id!==e.pointerId)return;const g=gesture;gesture=null;const dy=e.clientY-g.start;top.classList.remove('dragging');top.style.removeProperty('transform');try{g.target.releasePointerCapture(e.pointerId)}catch{}
 if(g.moved){suppressUntil=performance.now()+350;if(cancel){if(g.closing)show('top',false);else close(false);return} if(g.closing){if(dy< -42)close();else show('top',false)}else if(dy>42)show('top');else close(false)}
}
for(const el of [pull,$('hudPanelGrip')]){el.addEventListener('pointerdown',down);el.addEventListener('pointermove',move);el.addEventListener('pointerup',e=>finish(e));el.addEventListener('pointercancel',e=>finish(e,true));el.addEventListener('click',e=>{e.stopPropagation();if(performance.now()<suppressUntil)return;if(el===pull)toggle('top');else close()});el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.stopPropagation();if(el===pull)toggle('top');else close()}})}
menu.setAttribute('aria-controls','hudSidePanel');menu.setAttribute('aria-expanded','false');menu.setAttribute('aria-label','Abrir painel lateral direito');
const originalMenu=menu.onclick;menu.onclick=e=>{e.stopPropagation();if(isHeader())toggle('side');else originalMenu?.call(menu,e)};
$('hudPanelClose').onclick=()=>close();$('hudSideClose').onclick=()=>close();scrim.onclick=()=>close();
$('hudPanelRestore').onclick=()=>{close(false);window.setMode('card')};
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&active){e.stopPropagation();close()}});
new MutationObserver(updateMode).observe(card,{attributes:true,attributeFilter:['class']});updateMode();
window.KOBLLUX_HUD_PANELS=Object.freeze({state:()=>({active,hud:isHeader()}),open:show,close});
})();
