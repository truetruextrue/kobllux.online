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