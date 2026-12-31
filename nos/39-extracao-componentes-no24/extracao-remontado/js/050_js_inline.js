/* Uma curva, três corpos. Reusa o path já produzido pelo esqueleto; nenhum novo catálogo. */
(()=>{
'use strict';
const get=id=>document.getElementById(id), root=document.documentElement, catalog=JSON.parse(get('orb-perfis').textContent).perfis;
const header=get('hudProfileRecord'), title=header.querySelector('strong'), sub=header.querySelector('span');
const panels=['hudControlPanel','hudSidePanel'].map(id=>{
 const panel=get(id),dl=document.createElement('dl');dl.className='hud-profile-data';dl.setAttribute('aria-label','Registro do perfil ativo');panel.querySelector('header').after(dl);return dl;
});
const SVG_NS='http://www.w3.org/2000/svg';
function scaledPath(d,size){
 return d.replace(/([ML])\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)/g,
 (_,cmd,x,y)=>cmd+(Number(x)*size/100).toFixed(3)+' '+(Number(y)*size/100).toFixed(3));
}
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
function sync(){
 const s=window.KOBLLUX_PROFILE_SKELETON.current(),p=catalog.find(x=>x.nome===s.selected),orb=get('avatarTarget').querySelector('.kbu-orb');
 title.textContent=s.selected||'IDENTIDADE';sub.textContent=s.frequencia_registro+' · n='+s.geometria.n;header.title=(p?.familia||'Identidade local')+' · '+sub.textContent;
 detail(s,p);
 if(!orb)return;
 const source=get('orb-geo-path').getAttribute('d'),size=parseFloat(orb.style.getPropertyValue('--kbu-s'))||64;
 const dots=[...orb.querySelectorAll('.kbu-dot')].map(dot=>({dot, color:dot.parentElement.style.getPropertyValue('--line')}));
 const path=scaledPath(source,size);
 const svg=document.createElementNS(SVG_NS,'svg');svg.setAttribute('class','hud-profile-trace');svg.setAttribute('viewBox','0 0 100 100');svg.setAttribute('aria-hidden','true');
 const trace=document.createElementNS(SVG_NS,'path');trace.setAttribute('d',source);svg.append(trace);orb.append(svg);
 // Um período compartilhado faz as três esferas seguirem a mesma geometria, separadas por 1/3 de percurso.
 const period=Math.max(3,Math.min(20,s.visual.periods[0]));
 dots.forEach(({dot,color},i)=>{
  orb.append(dot);dot.classList.add('hud-profile-sphere');
  dot.style.setProperty('--line',color);dot.style.setProperty('--orb-period',period+'s');
  dot.style.setProperty('--orb-start',(i*100/3)+'%');dot.style.setProperty('--orb-delay',(-period*i/3)+'s');
  dot.style.offsetPath='path("'+path+'")';
 });
 orb.dataset.orbitProfile=s.selected||'IDENTIDADE';orb.dataset.orbitN=String(s.geometria.n);orb.dataset.orbitSeed=String(s.seed);
}
document.addEventListener('kobllux:profile:resolved',sync);sync();
})();
