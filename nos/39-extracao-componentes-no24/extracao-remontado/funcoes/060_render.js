function render(){entries=safeList();const q=search.value.trim().toLocaleLowerCase('pt-BR'),rows=entries.filter(r=>(filter.value==='all'||r.type===filter.value)&&[r.key,r.profile,r.id].join(' ').toLocaleLowerCase('pt-BR').includes(q));
const measured=entries.reduce((n,x)=>n+(x.persisted??0),0),saved=entries.filter(x=>x.status==='LOCALSTORAGE').length;
meta.textContent=rows.length+' / '+entries.length+' registros · '+prettyBytes(measured)+' (UTF-8 dos valores persistidos; não é quota)';
storageStatus.textContent=saved+' persistidos · '+(entries.length-saved)+' em memória ou sem confirmação de storage';
list.replaceChildren(...rows.slice(0,limit).map(r=>{const item=el('div',undefined,'kblx_bauItem'),d=el('details'),head=el('summary',r.profile+' · '+r.type),info=el('div',r.status+' · '+prettyBytes(r.bytes_json)+' · '+new Date(r.at).toLocaleString('pt-BR'),'kblx_bauType'),key=el('div',r.key,'kblx_bauKey'),val=el('pre',undefined,'kblx_bauVal');
d.addEventListener('toggle',()=>{if(d.open)val.textContent=JSON.stringify(r.record,null,2)});d.append(head,info,key,val);item.append(d);return item}));
more.hidden=rows.length<=limit;}