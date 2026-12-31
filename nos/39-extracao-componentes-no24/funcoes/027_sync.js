function sync(){
 const s=synthesize(r.dataset.diName||'Convidado',profileMap.has(r.dataset.arch)?r.dataset.arch:null);state=s;
 const c=s.colors;
 const vars={'--kob-L-primary':c[2],'--kob-L-secondary':c[3],'--kob-voice-primary':c[2],'--kob-voice-secondary':c[3],'--kb-c1':c[0],'--kb-c2':c[2],'--kb-c3':c[3],'--kb-c4':c[3],'--orb-n':String(s.geometria.n),'--orb-phase':s.geometria.phase+'rad','--orb-hz':String(s.frequencia_registro),'--orb-t1':s.visual.periods[0]+'s','--orb-t2':s.visual.periods[1]+'s','--orb-t3':s.visual.periods[2]+'s','--orb-t4':s.visual.periods[3]+'s'};
 for(const [key,v] of Object.entries(vars))if(r.style.getPropertyValue(key)!==v)r.style.setProperty(key,v);
 const target=$('avatarTarget');engine.render(target,s.chosen,64);
 target.dataset.kbuArch=s.selected||'identidade';target.dataset.seed=String(s.seed);target.dataset.geometry=String(s.geometria.n);
 $('orb-data').textContent=(s.selected||'IDENTIDADE')+' · n='+s.geometria.n+' · '+s.frequencia_registro;
 $('orb-source').textContent=s.zpr?'ZPR '+s.zpr.opcode+' · '+s.zpr.hz+' Hz (registro original)':'Catálogo visual · sem opcode ZPR confirmado';
 draw(s);
 // The CSS export uses only validated profile properties; metadata is JSON, never interpolated as arbitrary code.
 state={...s,variables:vars};delete state.chosen;
}