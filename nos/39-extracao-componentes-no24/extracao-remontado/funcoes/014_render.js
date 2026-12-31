function render(){
 const value=name.value.trim()||'Convidado'; const nameKey=norm(value.replace(/(?:[_\s-]*[∆Δ]\s*[³²1-9]+|[_\s-]*[∆Δ]+)$/u,'')); const auto=profiles.find(x=>norm(x.nome)===nameKey); const p=profiles.find(x=>x.nome===sel.value)||auto;
 const arch=p&&window.ARCHETYPES.find(a=>norm(a.name)===norm(p.nome)||norm(a.id)===norm(p.nome));
 const previous=$('avatarTarget').querySelector('.dual-orb-wrap')?.getAttribute('aria-label');
 if(previous!==value||!$('smallMiniAvatar').firstElementChild){
 for(const [id,size] of [['avatarTarget',64],['smallMiniAvatar',30],['actMiniAvatar',36]])$(id).innerHTML=window.makeOrbAvatar(value,size);
 }
 const sourceName=value;const seed=String(sourceName).split('').reduce((acc,ch)=>acc+ch.charCodeAt(0),0);const a='hsl('+(seed%360)+',100%,62%)',b='hsl('+((seed*37)%360)+',92%,48%)';
 const palette=arch?[arch.theme.primary,arch.theme.secondary]:p?.cores_propostas;const c2=palette?blend(a,palette[0]):hex(a),c3=palette?blend(b,palette[1]):hex(b);
 // No modification to the generator: the adapter binds its existing SVG stops and CSS vars.
 for(const id of ['avatarTarget','smallMiniAvatar','actMiniAvatar']){
   const wrap=$(id).querySelector('.dual-orb-wrap');
   wrap.style.setProperty('--orb-primary',c2);wrap.style.setProperty('--orb-secondary',c3);
   const stops=wrap.querySelectorAll('radialGradient stop');if(stops.length===3){stops[0].setAttribute('stop-color',c2);stops[1].setAttribute('stop-color',c3);stops[2].setAttribute('stop-color',c3)}
   const ring=wrap.querySelectorAll('linearGradient stop');if(ring.length===2){ring[0].setAttribute('stop-color',c2);ring[1].setAttribute('stop-color',c3)}
 }

 for(const [key,v] of [['--kob-voice-primary',c2],['--kob-voice-secondary',c3],['--kob-L-primary',c2],['--kob-L-secondary',c3],['--grad-a',c2],['--grad-b',c3]])root.style.setProperty(key,v);
 root.dataset.diName=value;root.dataset.arch=p?.nome||value;root.dataset.frequency=p?.frequencia_registro||'não confirmado';
 freq.textContent=p?(p.nome+' · '+(p.frequencia_registro||'não confirmado')+(!sel.value?' · nome':'')):'Nome → duas cores';
 const activation=createAsciiActivation(value);
 $('lblName').textContent=value;name.dataset.guest=String(value==='Convidado');
 $('smallText').textContent=value+' · canal ASCII';$('smallIdent').textContent='v:'+activation.root;
 $('actName').textContent=activation.displayName;$('actPre').textContent=activation.ascii;$('actBadge').textContent='v:'+activation.root;
 set('identity',{name:value,profile:sel.value});
 document.dispatchEvent(new CustomEvent('kobllux:profile:resolved',{detail:{name:value,profile:p?.nome||null}}));
}