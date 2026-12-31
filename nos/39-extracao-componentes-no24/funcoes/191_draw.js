function draw(meta){restore();if(!meta?.catalog)return;const orb=$('avatarTarget').querySelector('.kbu-orb'),path=orb?.querySelector('.hud-profile-trace path');if(!path)return;
 const dots=[...orb.querySelectorAll('.hud-profile-sphere')].map(e=>({e,style:e.getAttribute('style')||''}));if(dots.length!==3)return;
 visual={orb,path,d:path.getAttribute('d'),stroke:path.getAttribute('stroke'),dots};
 const {n,phase,colors}=meta.catalog,d=B.path(n,phase),size=parseFloat(orb.style.getPropertyValue('--kbu-s'))||64;
 path.setAttribute('d',d);path.setAttribute('stroke',colors[1]);path.style.setProperty('--d7-voice-trace',colors[1]);
 dots.forEach(({e},i)=>{e.style.offsetPath='path("'+B.path(n,phase,size)+'")';e.style.setProperty('--line',colors[i%2])});
 root.dataset.d7VoiceOrb='playing';
}