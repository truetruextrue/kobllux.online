(()=>{'use strict';
const get=id=>document.getElementById(id),root=document.documentElement,card=get('mainCard'),chat=get('kchatNative'),panel=window.KOBLLUX_HUD_PANELS,side=get('hudSideSlots');
const btn=document.createElement('button');btn.type='button';btn.id='kchatAsideToggle';btn.textContent='KChat · Abrir conversa';side.querySelector('.hud-quick-nav').prepend(btn);
function show(){window.KOBLLUX_MIND_LIBRARY?.hide();panel.close(false);chat.hidden=false;btn.textContent='KChat · Fechar conversa';}
function close(){chat.hidden=true;btn.textContent='KChat · Abrir conversa';}
btn.onclick=()=>{if(chat.hidden)show();else{close();panel.close(false)}};
window.KOBLLUX_KCHAT_OPEN=show;window.KOBLLUX_KCHAT_CLOSE=close;
new MutationObserver(()=>{if(!card.classList.contains('hud')||card.classList.contains('kard-bottom'))close()}).observe(card,{attributes:true,attributeFilter:['class']});
get('hudPage7Card1').append(get('drawerProfile'));
get('hudPage7Card2').append(get('drawerSettings'));
get('hudPage6Card2').append(get('btnCrystallize'),get('drawerDeck'));
get('kchatControlsStaging').remove();
function jump(page,num){panel.open('top');get('hudPageTab'+page).click();requestAnimationFrame(()=>{get('hudPage'+page).querySelectorAll('.hud-subnav button')[num-1]?.click()})}
window.KOBLLUX_KCHAT_NAV=id=>{if(id==='drawerDeck')jump(6,2);else if(id==='drawerProfile')jump(7,1);else if(id==='drawerSettings')jump(7,2)};
const shortcut=(text,id)=>{const b=document.createElement('button');b.type='button';b.textContent=text;b.onclick=()=>window.KOBLLUX_KCHAT_NAV(id);side.querySelector('.hud-quick-nav').append(b)};
shortcut('KChat · Cockpit solar','drawerProfile');shortcut('KChat · Configuração neural','drawerSettings');shortcut('KChat · Memória cristalizada','drawerDeck');
// Native custom CSS is scoped to chat only; no external URLs/imports, no raw global style injection.
window.applyKChatCustomCSS=css=>{const style=get('custom-styles');style.textContent='';if(!css)return; if(/@|url\s*\(|[<>]|\\/i.test(css)||css.length>20000)return;try{const sheet=new CSSStyleSheet();sheet.replaceSync(css);let rules=[];for(const r of sheet.cssRules){if(r.type!==1)return;const selectors=r.selectorText.split(',').map(x=>x.trim());if(selectors.some(x=>!x||/[:][a-z-]+\(/i.test(x)||/[#]kchatNative\b/i.test(x)))return;rules.push(selectors.map(x=>'#kchatNative '+x).join(',')+'{'+r.style.cssText+'}')}style.textContent=rules.join('\n')}catch{}};
})();
