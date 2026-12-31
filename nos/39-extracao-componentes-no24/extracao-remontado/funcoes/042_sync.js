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