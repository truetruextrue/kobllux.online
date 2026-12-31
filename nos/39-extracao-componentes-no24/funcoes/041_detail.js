function detail(s,p){
 const rows=[
 ['Perfil',s.selected||'IDENTIDADE PELO NOME'],['Família',p?.familia||'Identidade local'],
 ['Símbolo',p?.simbolo_historico_ou_antologia||'não confirmado'],
 ['Geometria','n='+s.geometria.n+' · fase '+s.geometria.phase.toFixed(4)+' rad'+(p?' (proposta)':' (base visual)')],
 ['Frequência do catálogo',s.frequencia_registro],['ZPR (registro original)',s.zpr?s.zpr.opcode+' · '+s.zpr.hz+' Hz':'sem correspondência confirmada'],
 ['Cores da semente',s.colors[2]+' / '+s.colors[3]],['Estado',p?'Perfil do catálogo de 51; 52º não confirmado':'Identidade calculada pelo nome']
 ];
 panels.forEach(dl=>{const frag=document.createDocumentFragment();for(const [k,v] of rows){const dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=k;dd.textContent=v;frag.append(dt,dd)}dl.replaceChildren(frag)});
}