/* Livro Vivo · estrutura de leitura derivada de Beauty/Mônada 49/68; DOM nativo, ações explícitas. */
(()=>{'use strict';
const el=(tag,txt,cls)=>{const n=document.createElement(tag);if(txt!==undefined)n.textContent=txt;if(cls)n.className=cls;return n};
const toast=t=>window.KOB_D7_TOAST?.(t);const esc=t=>{const d=el('span',t);return d.innerHTML};
const fullHTML=s=>/^\s*(?:<!doctype\s+html|<html\b)/i.test(s);
const SAFE={USE_PROFILES:{html:true},FORBID_TAGS:['script','style','iframe','form','input','button','img','video','audio','object','embed','a','link','meta','base'],FORBID_ATTR:['style','src','srcset','id','name'],ALLOW_DATA_ATTR:false};
function clean(raw){if(!window.DOMPurify)return esc(raw).replace(/\n/g,'<br>');let source;
 if(fullHTML(raw)){const doc=new DOMParser().parseFromString(raw,'text/html');source=(doc.querySelector('main')||doc.body).innerHTML}
 else if(window.marked)source=marked.parse(raw);else return esc(raw).replace(/\n/g,'<br>');
 return DOMPurify.sanitize(source,SAFE)
}
function callouts(root){for(const p of root.querySelectorAll('p')){if(p.closest('pre,code'))continue;const t=p.textContent;const m=t.match(/^\s*(?:::([a-z]+)|::\.|\?)\s+/i);if(!m)continue;const k=m[1]?.toLowerCase()|| (t.trim().startsWith('?')?'question':'aside');if(!['info','warn','tip','note','success','danger','aside','question'].includes(k))continue;const first=p.firstChild;if(first?.nodeType===3)first.textContent=first.textContent.replace(/^\s*(?:::([a-z]+)|::\.|\?)\s+/i,'');else continue;p.classList.add('callout',k)}}
function blockText(n){const q=n.cloneNode(true);q.querySelectorAll('button,[data-book-tools],script,style,input').forEach(x=>x.remove());return q.textContent.trim()}
function button(t,fn){const b=el('button',t,'d7-book-pill');b.type='button';b.setAttribute('data-book-tools','');b.onclick=fn;return b}
async function copy(s){try{await navigator.clipboard.writeText(s);toast('Copiado')}catch{toast('Falha ao copiar')}}
function bindBlock(node){if(node.closest('pre,code')||node.querySelector(':scope > .d7-book-block-tools'))return;const host=el('div',undefined,'d7-book-block-tools');host.setAttribute('data-book-tools','');host.append(button('Copiar',()=>copy(blockText(node))),button('Ler',()=>window.KOBLLUX_NEBULA_LIBRARIAN.speak(blockText(node))));node.prepend(host)}
function render(block,raw,explicitHTML=false){if(block.dataset.bookReady)return;block.dataset.bookReady='1';const tools=block.querySelector('.msg-tools');const root=el('article',undefined,'d7-book');const math=window.KOB_D7_MATH?.extract(raw);root.innerHTML=clean(math?.source||raw);callouts(root);if(math)window.KOB_D7_MATH.draw(root,math.saved);
 // Chapter folding follows the heading hierarchy without changing the order of the source.
 const frag=document.createDocumentFragment(),stack=[];let chapter=0;for(const child of [...root.childNodes]){if(child.nodeType===1&&/^H[1-6]$/.test(child.tagName)){const level=+child.tagName[1];while(stack.length&&stack.at(-1).level>=level)stack.pop();const d=el('details',undefined,'d7-book-chapter');d.open=true;const summary=el('summary');summary.append(child);const inside=el('div',undefined,'d7-book-chapter-content');d.append(summary,inside);(stack.at(-1)?.inside||frag).append(d);stack.push({level,inside});chapter++}else (stack.at(-1)?.inside||frag).append(child)}root.append(frag);
 for(const q of root.querySelectorAll('blockquote,.callout,ul,ol,table')){if(q.closest('pre,code')||q.parentElement.closest('blockquote,ul,ol,table'))continue;if(q.matches('ul,ol,table')){const w=el('div',undefined,'d7-book-list');q.before(w);w.append(q);bindBlock(w)}else bindBlock(q)}
 const bar=el('div',undefined,'d7-book-bar');bar.setAttribute('data-book-tools','');const title=el('strong',(root.querySelector('h1,h2,h3')?.textContent||'Livro Vivo').slice(0,80));const meta=el('small',raw.length+' ch · '+chapter+' capítulos');bar.append(title,meta);
 const ctrl=el('div',undefined,'d7-book-actions');ctrl.setAttribute('data-book-tools','');ctrl.append(button('Abrir tudo',()=>{root.querySelectorAll('details').forEach(x=>x.open=true);toast('Capítulos abertos')}),button('Fechar tudo',()=>{root.querySelectorAll('details').forEach(x=>x.open=false);toast('Capítulos recolhidos')}),button('JSON',()=>{const a=el('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({schema:'kobllux.livro.vivo.d7',source:raw,characters:raw.length,chapters:chapter},null,2)],{type:'application/json'}));a.download='livro-vivo.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1500);toast('JSON preparado')}));bar.append(ctrl);block.replaceChildren(bar,root);if(tools)block.append(tools);block.classList.add('d7-book-message');
 // Full HTML remains a static, sanitized book and keeps its original source available as code.
 if(explicitHTML){const details=el('details',undefined,'d7-book-chapter');details.append(el('summary','Código HTML original'));const pre=el('pre'),code=el('code',raw,'language-html');pre.append(code);details.append(pre);root.append(details)}
}
function readable(raw){if(!fullHTML(raw))return raw;const d=new DOMParser().parseFromString(raw,'text/html');d.querySelectorAll('script,style,button,form,template,noscript').forEach(n=>n.remove());return [...(d.querySelector('main')||d.body).children].map(n=>n.textContent).join('\n')}
window.KOB_D7_BOOK=Object.freeze({render,readable,fullHTML});
})();
