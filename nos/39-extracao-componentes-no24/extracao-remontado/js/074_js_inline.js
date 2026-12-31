/* Um único listener delega feedback de interação, sem prometer conclusão de ações assíncronas. */
(()=>{'use strict';
const root=document.createElement('div');root.id='d7GlobalToasts';root.setAttribute('aria-live','polite');document.body.append(root);
let seq=0,last={text:'',at:0};
function toast(text){text=String(text||'').trim().slice(0,180);if(!text)return;const now=Date.now();if(last.text===text&&now-last.at<650)return;last={text,at:now};const d=document.createElement('div');d.className='d7-toast';d.textContent=text;root.append(d);while(root.children.length>3)root.firstElementChild.remove();setTimeout(()=>d.remove(),2400)}
window.KOB_D7_TOAST=toast;
function label(b){return (b.getAttribute('aria-label')||b.title||b.textContent||b.id||'Controle').replace(/\s+/g,' ').trim().slice(0,75)}
document.addEventListener('click',e=>{const b=e.target.closest('button,[role="button"],input[type="button"],input[type="submit"],summary');if(!b||b.disabled||b.getAttribute('aria-disabled')==='true')return;const name=label(b);const token=++seq;
 if(/copiar|copy/i.test(name)){toast('Copiar · solicitado');return}
 toast(name+' · acionado');
},{capture:true});
document.addEventListener('change',e=>{const b=e.target;if(b.matches('select,input[type="checkbox"],input[type="radio"]'))toast((b.getAttribute('aria-label')||b.labels?.[0]?.textContent?.trim()||b.id||'Seleção')+' · alterado')},true);
const original=document.getElementById('nv-toast');if(original)new MutationObserver(()=>{if(original.classList.contains('show')&&original.textContent)toast(original.textContent)}).observe(original,{attributes:true,childList:true,subtree:true,characterData:true});
})();
