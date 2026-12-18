'use strict';
const f=document.getElementById('tipo'),out=document.getElementById('total'),rows=[...document.querySelectorAll('tbody tr')];
f.onchange=()=>{let count=0;for(const r of rows){r.hidden=f.value!=='Todos'&&r.dataset.kind!==f.value;if(!r.hidden)count++;}out.textContent=count+' de '+rows.length+' scripts';};
