(()=>{'use strict';
const B=window.KOB_VOICE_ORB_BRIDGE,$=id=>document.getElementById(id),host=$('hudPage6Card2'),root=document.documentElement;
const profiles=JSON.parse($('orb-perfis').textContent).perfis;
const box=document.createElement('section');box.id='voiceOrbWorkflow';box.className='kchat-hud-control';box.innerHTML='<h3>∆7 · Actions interno × Orb × Voz</h3><p>3 Detectar · 6 Integrar · 9 Narrar · 7 Selar. A geometria segue a voz observada; a identidade continua intacta.</p><output id="voiceOrbStatus" aria-live="polite">Aguardando uma narração</output><details><summary>Recibo e origem</summary><pre id="voiceOrbReceipt"></pre></details><button type="button" id="voiceOrbExport">Exportar último recibo</button>';host.append(box);
const status=$('voiceOrbStatus'),debug=$('voiceOrbReceipt'),exportBtn=$('voiceOrbExport');exportBtn.disabled=true;
let visual=null,playing=null,last=null;
function restore(){
 if(visual){const {orb,path,d,stroke,dots}=visual;
  if(orb.isConnected){path.style.removeProperty('--d7-voice-trace');path.setAttribute('d',d);if(stroke===null)path.removeAttribute('stroke');else path.setAttribute('stroke',stroke);for(const {e,style} of dots)e.setAttribute('style',style);}
  visual=null;
 }
 root.removeAttribute('data-d7-voice-orb');
}
function clear(){restore();playing=null}
function draw(meta){restore();if(!meta?.catalog)return;const orb=$('avatarTarget').querySelector('.kbu-orb'),path=orb?.querySelector('.hud-profile-trace path');if(!path)return;
 const dots=[...orb.querySelectorAll('.hud-profile-sphere')].map(e=>({e,style:e.getAttribute('style')||''}));if(dots.length!==3)return;
 visual={orb,path,d:path.getAttribute('d'),stroke:path.getAttribute('stroke'),dots};
 const {n,phase,colors}=meta.catalog,d=B.path(n,phase),size=parseFloat(orb.style.getPropertyValue('--kbu-s'))||64;
 path.setAttribute('d',d);path.setAttribute('stroke',colors[1]);path.style.setProperty('--d7-voice-trace',colors[1]);
 dots.forEach(({e},i)=>{e.style.offsetPath='path("'+B.path(n,phase,size)+'")';e.style.setProperty('--line',colors[i%2])});
 root.dataset.d7VoiceOrb='playing';
}
function preview(kind,d){
 if(kind==='start'){playing=d.profile;draw(playing)}
 if(kind==='pause'){root.dataset.d7VoiceOrb='paused'}
 if(kind==='resume'&&playing){root.dataset.d7VoiceOrb='playing'}
 if(['end','error','retry','finish'].includes(kind))clear();
}
const bridge=B.create({persist:r=>{const k='kobllux:voice-orb:d7:'+r.id,v=JSON.stringify({...r,persisted:true});if(localStorage.getItem(k)!==null)return false;localStorage.setItem(k,v);return localStorage.getItem(k)===v},preview,observe:r=>{if(r.live){const e=r.event;status.textContent=e.kind+' · '+(e.profile?.arch||'')+' · '+r.completed+'/'+r.total+(e.voice?.name?' · '+e.voice.name:'');debug.textContent=JSON.stringify(r,null,2)}else{last=r;exportBtn.disabled=false;status.textContent=r.state+' · '+r.completed+'/'+r.total+' · '+(r.persisted?'recibo local':'recibo em memória');debug.textContent=JSON.stringify(r,null,2)}}});
document.addEventListener('kobllux:profile:resolved',()=>{if(playing&&root.dataset.d7VoiceOrb==='playing')draw(playing)});
exportBtn.onclick=()=>{if(!last)return;const url=URL.createObjectURL(new Blob([JSON.stringify(last,null,2)],{type:'application/json'}));const a=document.createElement('a');a.href=url;a.download='VOICE-ORB-'+last.id+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
window.KOB_VOICE_ORB_RUNTIME=Object.freeze({start:n=>bridge.start(n),event:(kind,detail)=>bridge.event(kind,detail),finish:s=>bridge.finish(s),resolve:arch=>B.resolve(arch,profiles,window.ARCHETYPES||[]),last:()=>bridge.last()});
})();
