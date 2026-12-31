function colors(){const s=getComputedStyle(document.body);const chosen=root.dataset.d7Profile;
const c2=(chosen?s.getPropertyValue('--kb-profile-primary'):s.getPropertyValue('--kob-L-primary')).trim()||'#22d3ee';
const c3=(chosen?s.getPropertyValue('--kb-profile-secondary'):s.getPropertyValue('--kob-L-secondary')).trim()||'#818cf8';
for(const [k,v] of [['--kb-c1','#fff'],['--kb-c2',c2],['--kb-c3',c3],['--kb-c4',c3]])if(root.style.getPropertyValue(k)!==v)root.style.setProperty(k,v);
return [c2,c3]}