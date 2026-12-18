'use strict';
const el=id=>document.getElementById(id);
const f=el('amostra'), out=el('resultado');
function show(s,n){out.textContent='Amostra solicitada: '+n;f.src=s;}
el('noite').onclick=()=>show('amostra-night.html','Noite');
el('dia').onclick=()=>show('amostra-day.html','Dia');
const rows=[...document.querySelectorAll('tbody tr')];
el('filtro').onchange=e=>{const v=e.target.value;let count=0;for(const r of rows){r.hidden=v!=='Todas'&&!r.dataset.faixas.split(' / ').includes(v);if(!r.hidden)count++;}el('contagem').textContent=count+' de '+rows.length+' folhas';};
